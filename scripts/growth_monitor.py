"""Self-learning growth telemetry, live link health monitor, and revenue-weighted pillar optimizer."""
from __future__ import annotations

import html
import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.comparisons import build_comparison_specs
from engine.config import SiteConfig
from engine.content import load_all_posts


def _gh_api(endpoint: str) -> Any:
    try:
        proc = subprocess.run(
            ["gh", "api", endpoint],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            return json.loads(proc.stdout)
    except (OSError, subprocess.TimeoutExpired, ValueError):
        pass
    return None


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        # A changed route must never send this probe to a tracked checkout.
        return None


def _fetch(url: str, timeout: int = 8) -> tuple[int, str]:
    target = urlsplit(url)
    if target.scheme != "https" or target.netloc not in {"xdswwwj.github.io", "dev-do.dev"} or target.query:
        return 0, ""
    req = urllib.request.Request(url, headers={"User-Agent": "StackReceipt-HealthCheck/1.0"})
    try:
        with urllib.request.build_opener(_NoRedirect()).open(req, timeout=timeout) as resp:
            return int(resp.status), resp.read(512_000).decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        exc.close()
        return int(exc.code), ""
    except OSError:
        return 0, ""


def _offer_checks(cfg: SiteConfig, checks: dict[str, int], errors: list[str]) -> int:
    """Compare the published redirect with the seller-verified public offer, off checkout."""
    verified = 0
    for key, info in cfg.monetization.get("products", {}).items():
        if not info.get("live"):
            continue
        product = cfg.routed_product(key)
        if not product or not all(re.fullmatch(r"[a-z0-9-]+", x or "") for x in (key, product.get("go_slug"))):
            errors.append(f"Offer route missing or misconfigured: {key}")
            continue
        seller = "https://9342836683147.gumroad.com/l/" + product["gumroad_id"]
        target = product["live_url"]
        if target.partition("?")[0] != seller:
            errors.append(f"Unexpected listing: {key}")
            continue
        route = cfg.abs_url(f"/go/{product['go_slug']}/")
        slug = product.get("store_slug", key)
        if not isinstance(slug, str) or not re.fullmatch(r"[a-z0-9-]+", slug):
            errors.append(f"Bad store path: {key}")
            continue
        store = f"https://dev-do.dev/tools/{slug}/"
        checks[route], redirect = _fetch(route)
        checks[store], page = _fetch(store)
        if checks[route] != 200 or checks[store] != 200:
            errors.append(f"Offer unavailable: {key} (route {checks[route]}, store {checks[store]})")
            continue
        escaped = html.escape(target)
        if not all(token in redirect for token in (
            f'content="0;url={escaped}"', f'href="{escaped}"', f"location.replace({json.dumps(target)})"
        )):
            errors.append(f"Published redirect differs from the configured listing: {key}")
            continue
        match = re.search(r'<script type="application/ld\+json">(.*?)</script>', page, re.S)
        try:
            record = json.loads(match[1]) if match else {}
        except ValueError:
            record = {}
        offer = record.get("offers") if isinstance(record, dict) else None
        if (not isinstance(offer, dict) or record.get("@type") != "Product"
                or offer.get("@type") != "Offer" or offer.get("url") != seller
                or offer.get("availability") != "https://schema.org/InStock"
                or offer.get("priceCurrency") != "KRW" or offer.get("price") != product.get("price_krw")):
            errors.append(f"Missing or mismatched store offer: {key}")
            continue
        verified += 1
    return verified


def run_growth_monitor(root: Path = ROOT, check_live: bool = True) -> dict[str, Any]:
    cfg = SiteConfig.load(root)
    repo = cfg.site["brand"]["github_repo"]
    posts_by_lang = load_all_posts(root / "content", base_path=cfg.base_path)
    now = datetime.now(timezone.utc)

    # 1. GitHub traffic & discovery telemetry (when gh auth is available)
    views = _gh_api(f"repos/{repo}/traffic/views") or {}
    clones = _gh_api(f"repos/{repo}/traffic/clones") or {}
    referrers = _gh_api(f"repos/{repo}/traffic/popular/referrers") or []
    paths = _gh_api(f"repos/{repo}/traffic/popular/paths") or []
    repo_info = _gh_api(f"repos/{repo}") or {}

    # 2. Never request a Gumroad URL or run the site's client-side redirects.
    live_checks: dict[str, int] = {}
    broken_urls: list[str] = []
    offers_verified = 0
    if check_live:
        check_targets = [
            cfg.abs_url("/"),
            cfg.abs_url("/ko/"),
            cfg.abs_url("/toolkits/"),
            cfg.abs_url("/ko/toolkits/"),
            cfg.abs_url("/tools/"),
            cfg.abs_url("/tools/my-stack-receipt/"),
            cfg.abs_url("/ko/tools/my-stack-receipt/"),
            cfg.abs_url("/stats/"),
            cfg.abs_url("/ko/stats/"),
            cfg.abs_url("/tools/csv-diff-lite/"),
            cfg.abs_url("/ko/tools/csv-diff-lite/"),
            cfg.abs_url("/tools/saas-stack-tco/"),
            cfg.abs_url("/ko/tools/saas-stack-tco/"),
            cfg.abs_url("/tools/automation-roi-calculator/"),
            cfg.abs_url("/ko/tools/automation-roi-calculator/"),
            cfg.abs_url("/embed/saas-stack-tco/"),
            cfg.abs_url("/sponsor/"),
            cfg.abs_url("/ko/sponsor/"),
            cfg.abs_url("/compare/"),
            cfg.abs_url("/ko/compare/"),
            cfg.abs_url("/ko/compare/opusclip-vs-capcut-pro/"),
            cfg.abs_url("/ko/compare/vrew-vs-capcut-pro/"),
            cfg.abs_url("/datasets/"),
            cfg.abs_url("/ko/datasets/"),
            cfg.abs_url("/badges/claude-sonnet-5-5.svg"),
            cfg.abs_url("/pricing.json"),
            cfg.abs_url("/llms.txt"),
            cfg.abs_url("/sitemap.xml"),
        ]
        if posts_by_lang["en"]:
            check_targets.append(cfg.abs_url(f"/posts/{posts_by_lang['en'][0].slug}/"))
        if posts_by_lang["ko"]:
            check_targets.append(cfg.abs_url(f"/ko/posts/{posts_by_lang['ko'][0].slug}/"))
        for url in dict.fromkeys(check_targets):
            code, _ = _fetch(url)
            live_checks[url] = code
            if code != 200:
                broken_urls.append(f"{code} {url}")
        offers_verified = _offer_checks(cfg, live_checks, broken_urls)

    # 3. Compute self-learning pillar weights:
    #    - Revenue proximity bonus (+12) for pillars with LIVE paid first-party products
    #    - Traffic referrer boost (+10) if GitHub popular paths match a pillar's slugs
    live_products = [k for k, v in cfg.monetization.get("products", {}).items() if v.get("live") and v.get("live_url")]
    pillar_weights: dict[str, int] = {}
    popular_blob = " ".join(str(x.get("path", "")).lower() for x in (paths if isinstance(paths, list) else []))
    for pillar in cfg.site["pillars"]:
        pslug = pillar["slug"]
        bonus = 0
        # Pillars directly feeding live paid kits earn higher monetization weight
        pillar_posts = [p for p in posts_by_lang["en"] if p.pillar == pslug]
        if any(p.product_cta in live_products for p in pillar_posts):
            bonus += 10
        if pslug in ("offline-workflows", "ai-coding-economics") and live_products:
            bonus += 5
        if any(p.slug in popular_blob for p in pillar_posts):
            bonus += 8
        pillar_weights[pslug] = bonus

    weights_payload = {
        "updated_at": now.isoformat(timespec="seconds"),
        "live_products": live_products,
        "pillar_bonus": pillar_weights,
    }
    (root / "data/growth-weights.json").write_text(json.dumps(weights_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # 4. Pricing freshness check
    verified_dt = datetime.fromisoformat(cfg.pricing["verified_date"]).replace(tzinfo=timezone.utc)
    pricing_age_days = max(0, (now - verified_dt).days)

    comparisons_count = len(build_comparison_specs(cfg)) * 2
    telemetry = {
        "updated_at": now.isoformat(timespec="seconds"),
        "content": {
            "en_posts": len(posts_by_lang["en"]),
            "ko_posts": len(posts_by_lang["ko"]),
            "total_articles": len(posts_by_lang["en"]) + len(posts_by_lang["ko"]),
            "comparisons": comparisons_count,
            "tools": len(list((root / "tools").glob("*.json"))),
            "live_paid_products": len({v.get("gumroad_id") for v in cfg.monetization.get("products", {}).values() if v.get("live") and v.get("gumroad_id")}),
            "active_affiliates": sum(1 for v in cfg.monetization.get("links", {}).values() if v.get("active_affiliate")),
        },
        "github_traffic_14d": {
            "views": views.get("count", 0) if isinstance(views, dict) else 0,
            "unique_visitors": views.get("uniques", 0) if isinstance(views, dict) else 0,
            "clones": clones.get("count", 0) if isinstance(clones, dict) else 0,
            "stars": repo_info.get("stargazers_count", 0) if isinstance(repo_info, dict) else 0,
            "top_referrers": referrers[:5] if isinstance(referrers, list) else [],
        },
        "health": {
            "checked_urls": len(live_checks),
            "offers_verified": offers_verified if check_live else None,
            "broken_urls": broken_urls,
            "pricing_age_days": pricing_age_days,
            "pricing_refresh_due": pricing_age_days >= 21,
        },
        "pillar_bonus": pillar_weights,
    }

    reports_dir = root / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)
    (reports_dir / "growth-telemetry.json").write_text(json.dumps(telemetry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Render concise Markdown scoreboard
    ref_lines = "\n".join(f"- `{r.get('referrer')}`: {r.get('count')} views ({r.get('uniques')} uniques)" for r in telemetry["github_traffic_14d"]["top_referrers"]) or "- Collecting initial 14-day traffic window..."
    prod_lines = "\n".join(
        f"- **{v['name_ko']}** (`₩{v.get('price_krw', 0):,}`) · `{'LIVE' if v.get('live') else 'OFF'}`"
        for k, v in cfg.monetization.get("products", {}).items()
        if v.get("gumroad_id")
    )
    dashboard = f"""# StackReceipt Marketing & Revenue Scoreboard

Updated: `{telemetry['updated_at']}`

## Inventory & Live Monetization
- **Published Bilingual Receipts**: {telemetry['content']['en_posts']} EN + {telemetry['content']['ko_posts']} KO (**{telemetry['content']['total_articles']} total articles**)
- **Comparison pages** {telemetry['content']['comparisons']} across both languages
- **Browser tools** {telemetry['content']['tools']}
- **Listed products** {telemetry['content']['live_paid_products']} on Gumroad
- **Matching product links and prices** {offers_verified if check_live else 'Check skipped'}. The monitor checks the public store and the links in the page source. It never opens the checkout.
- **Active Third-Party Affiliate Links**: {telemetry['content']['active_affiliates']} configured

### Live Checkout Inventory
{prod_lines}

## 14-Day GitHub Discovery & Traffic
- **Views**: {telemetry['github_traffic_14d']['views']} ({telemetry['github_traffic_14d']['unique_visitors']} uniques)
- **Clones**: {telemetry['github_traffic_14d']['clones']} · **Stars**: {telemetry['github_traffic_14d']['stars']}
- **Top Referrers**:
{ref_lines}

## Site & Pricing Health
- **Live URL Checks**: {telemetry['health']['checked_urls']} checked · **{len(broken_urls)} broken**
- **Pricing Baseline Age**: {pricing_age_days} days (`verified_date: {cfg.pricing['verified_date']}`)
- **Self-Learning Pillar Weights**: `{json.dumps(pillar_weights)}`
"""
    (reports_dir / "marketing-dashboard.md").write_text(dashboard, encoding="utf-8")
    return telemetry


def main() -> int:
    skip_live = "--offline" in sys.argv
    res = run_growth_monitor(ROOT, check_live=not skip_live)
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
