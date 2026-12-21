"""Self-learning growth telemetry, live link health monitor, and revenue-weighted pillar optimizer."""
from __future__ import annotations

import json
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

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


def _http_status(url: str, timeout: int = 8) -> int:
    req = urllib.request.Request(url, headers={"User-Agent": "StackReceipt-HealthCheck/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return int(resp.status)
    except urllib.error.HTTPError as exc:
        return int(exc.code)
    except (urllib.error.URLError, TimeoutError):
        return 0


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

    # 2. Live URL & checkout health audit
    live_checks: dict[str, int] = {}
    broken_urls: list[str] = []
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
            cfg.abs_url("/go/buy-next-session/"),
            cfg.abs_url("/go/buy-long2short/"),
        ]
        if posts_by_lang["en"]:
            check_targets.append(cfg.abs_url(f"/posts/{posts_by_lang['en'][0].slug}/"))
        if posts_by_lang["ko"]:
            check_targets.append(cfg.abs_url(f"/ko/posts/{posts_by_lang['ko'][0].slug}/"))
        for prod in cfg.monetization.get("products", {}).values():
            if prod.get("live") and prod.get("live_url"):
                check_targets.append(prod["live_url"])
        for url in dict.fromkeys(check_targets):
            code = _http_status(url)
            live_checks[url] = code
            if code != 200:
                broken_urls.append(f"{code} {url}")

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
        f"- **{v['name_ko']}** (`₩{v.get('price_krw', 0):,}`) — `{'LIVE' if v.get('live') else 'OFF'}` · {v.get('live_url', '')}"
        for k, v in cfg.monetization.get("products", {}).items()
        if v.get("gumroad_id")
    )
    dashboard = f"""# StackReceipt Marketing & Revenue Scoreboard

Updated: `{telemetry['updated_at']}`

## Inventory & Live Monetization
- **Published Bilingual Receipts**: {telemetry['content']['en_posts']} EN + {telemetry['content']['ko_posts']} KO (**{telemetry['content']['total_articles']} total articles**)
- **Head-to-Head Buyer Comparison Pages**: {telemetry['content']['comparisons']} pages (12 EN + 12 KO)
- **Free Interactive Browser Tools**: {telemetry['content']['tools']} tools (0-upload PLG magnets + PNG Receipt Cards)
- **Live Paid First-Party Products**: {telemetry['content']['live_paid_products']} active Gumroad checkouts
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
