"""Canonical syndication adapter (Dev.to Forem API with canonical_url + UTM footer + social digest export)."""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.config import SiteConfig
from engine.content import load_post


def generate_social_digest(slug: str, root: Path = ROOT) -> Path:
    cfg = SiteConfig.load(root)
    en_post = load_post(root / f"content/en/{slug}.md", "en", base_path=cfg.base_path)
    ko_post = load_post(root / f"content/ko/{slug}.md", "ko", base_path=cfg.base_path)
    en_url = cfg.abs_url(f"/posts/{slug}/")
    ko_url = cfg.abs_url(f"/ko/posts/{slug}/")

    receipt_en = "\n".join(f"- {r['label']}: {r['value']}" for r in en_post.receipt[:4])
    receipt_ko = "\n".join(f"- {r['label']}: {r['value']}" for r in ko_post.receipt[:4])

    digest = f"""# Distribution Digest: {slug}

## Dev.to / Hashnode Canonical Target
- Canonical URL: {en_url}
- Tags: {', '.join(en_post.tags[:4])}

## X / Threads (English)
{en_post.title}

Receipt summary ({en_post.updated}):
{receipt_en}
Verdict: {en_post.verdict} — {en_post.total_monthly}

Full breakdown + live calculator: {en_url}?utm_source=social&utm_medium=post

## GeekNews / Threads / Disquiet (한국어)
{ko_post.title}

핵심 영수증 ({ko_post.updated} 공식 요금 기준):
{receipt_ko}
판정: {ko_post.verdict} ({ko_post.total_monthly})

전체 비교표와 무료 계산기: {ko_url}?utm_source=kr_community&utm_medium=post
"""
    out = root / f"reports/social/{slug}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(digest, encoding="utf-8")
    return out


def crosspost_devto(slug: str, root: Path = ROOT) -> dict[str, str | int]:
    api_key = os.environ.get("DEVTO_API_KEY", "").strip()
    if not api_key:
        return {"status": "skipped", "reason": "DEVTO_API_KEY not set"}

    cfg = SiteConfig.load(root)
    post = load_post(root / f"content/en/{slug}.md", "en", base_path=cfg.base_path)
    canonical = cfg.abs_url(f"/posts/{slug}/")
    utm_url = f"{canonical}?utm_source=devto&utm_medium=referral&utm_campaign=syndication"

    receipt_md = "\n".join(f"- **{r['label']}**: `{r['value']}`" for r in post.receipt)
    body = (
        f"*Originally published with live interactive calculators on [StackReceipt]({utm_url}).*\n\n"
        f"## Quick Stack Receipt ({post.updated})\n\n{receipt_md}\n\n"
        f"**Verdict:** `{post.verdict}` — {post.verdict_detail}\n\n---\n\n"
        f"{post.body_md}\n\n---\n\n"
        f"Run your own numbers with the interactive calculator on **[StackReceipt]({utm_url})**.\n"
    )
    clean_tags = ["".join(ch for ch in t.lower() if ch.isalnum())[:20] for t in post.tags if t][:4]
    payload = json.dumps(
        {
            "article": {
                "title": post.title,
                "published": True,
                "body_markdown": body,
                "canonical_url": canonical,
                "tags": clean_tags or ["webdev", "ai", "productivity"],
            }
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        "https://dev.to/api/articles",
        data=payload,
        method="POST",
        headers={"Content-Type": "application/json", "api-key": api_key, "User-Agent": "StackReceipt/1.0"},
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8", "replace"))
            return {"status": "published", "http": resp.status, "url": str(data.get("url") or "")}
    except urllib.error.HTTPError as exc:
        return {"status": "error", "http": exc.code, "reason": exc.read().decode("utf-8", "replace")[:200]}
    except (urllib.error.URLError, TimeoutError) as exc:
        return {"status": "error", "reason": str(exc)}


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: syndicate.py <slug>")
        return 1
    slug = sys.argv[1]
    digest_path = generate_social_digest(slug)
    devto = crosspost_devto(slug)
    print(json.dumps({"slug": slug, "digest": str(digest_path), "devto": devto}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
