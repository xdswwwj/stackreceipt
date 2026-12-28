"""AI-powered bilingual distribution copywriter & sponsor pitch generator for StackReceipt.

Invokes local authenticated AI CLIs (agy / codex via scripts.autoblog.call_llm at $0 marginal cost)
wherever editorial judgment & channel-native phrasing matter:
1. Per-article channel copy (GitHub Discussions intro, X/Bluesky/Mastodon, Threads/GeekNews KO, Reddit/HN opener)
   saved to data/ai-copy/<slug>.json and reports/social/<slug>.md.
2. Receipt-backed B2B sponsor outreach hooks tailored to the latest published articles & calculators
   saved to reports/ai-sponsor-pitches.md.

Always fail-safe: falls back cleanly to deterministic templates if --offline or CLI error occurs.
"""
from __future__ import annotations

import argparse
import json
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.config import SiteConfig
from engine.content import load_all_posts, load_post
from scripts import autoblog


def _copy_prompt(en_post: Any, ko_post: Any, en_url: str, ko_url: str) -> str:
    receipt_en = "\n".join(f"- {r['label']}: {r['value']}" for r in en_post.receipt[:6])
    receipt_ko = "\n".join(f"- {r['label']}: {r['value']}" for r in ko_post.receipt[:6])
    return f"""You are the Senior Developer Relations & Editorial Copywriter for StackReceipt (스택영수증).
Write sharp, non-promotional, high-signal distribution copy for the bilingual cost-receipt article below.

## Article Facts (STRICTLY use only these verified numbers — zero fabrication)
- Slug: {en_post.slug}
- EN Title: {en_post.title}
- KO Title: {ko_post.title}
- EN Summary: {en_post.summary}
- KO Summary: {ko_post.summary}
- Verdict: {en_post.verdict} — {en_post.verdict_detail}
- Monthly / Annual: {en_post.total_monthly} · {en_post.total_annual}
- EN URL: {en_url}
- KO URL: {ko_url}
- EN Receipt lines:
{receipt_en}
- KO Receipt lines:
{receipt_ko}

## Rules
- Sound like a sharp staff engineer sharing real math, NEVER like an AI marketer.
- ZERO hype clichés ("game-changer", "delve into", "revolutionize", "혁신적인", "놓치지 마세요").
- Include concrete numbers from the receipt in every variant.
- Respect character limits tightly:
  - `x_post`: <= 220 chars (URL will be appended automatically)
  - `bluesky_post`: <= 220 chars (URL will be appended automatically)
  - `threads_ko`: <= 360 chars (URL will be appended automatically)
  - `github_intro`: 2 concise English sentences explaining the exact cost inflection point
  - `geeknews_ko`: 3-4 concise Korean bullet points + 1-line break-even takeaway for GeekNews / Disquiet
  - `reddit_en`: 1 concise technical Show-and-Tell paragraph (no clickbait) inviting builders to challenge the math

Respond with ONE valid JSON object ONLY:
{{
  "github_intro": "...",
  "x_post": "...",
  "bluesky_post": "...",
  "threads_ko": "...",
  "geeknews_ko": "...",
  "reddit_en": "..."
}}"""


def generate_ai_copy(slug: str, root: Path = ROOT, *, backend: str = "agy", offline: bool = False) -> dict[str, Any]:
    """Generate bespoke AI copy for a published bilingual slug; writes data/ai-copy/<slug>.json and reports/social/<slug>.md."""
    cfg = SiteConfig.load(root)
    en_post = load_post(root / f"content/en/{slug}.md", "en", base_path=cfg.base_path)
    ko_post = load_post(root / f"content/ko/{slug}.md", "ko", base_path=cfg.base_path)
    en_url = cfg.abs_url(f"/posts/{slug}/")
    ko_url = cfg.abs_url(f"/ko/posts/{slug}/")

    fallback = {
        "github_intro": f"{en_post.summary} Break-even takeaway: {en_post.verdict_detail}",
        "x_post": f"{en_post.title}\nVerdict: {en_post.verdict} ({en_post.total_monthly})",
        "bluesky_post": f"{en_post.title}\nVerdict: {en_post.verdict} ({en_post.total_monthly})",
        "threads_ko": f"{ko_post.title}\n판정: {ko_post.verdict} ({ko_post.total_monthly}) — {ko_post.verdict_detail}",
        "geeknews_ko": "\n".join(f"- {r['label']}: {r['value']}" for r in ko_post.receipt[:4]) + f"\n- 판정: {ko_post.verdict} ({ko_post.total_monthly})",
        "reddit_en": f"{en_post.summary} Verified math across official pricing tiers ({en_post.total_monthly}). Verdict: {en_post.verdict} — {en_post.verdict_detail}",
    }

    copy_data = dict(fallback)
    used_backend = "template_fallback"

    if not offline:
        prompt = _copy_prompt(en_post, ko_post, en_url, ko_url)
        with tempfile.TemporaryDirectory(prefix="sr-copy-") as td:
            try:
                raw, used_backend = autoblog.call_llm(prompt, backend=backend, allow_web=False, cwd=Path(td))
                parsed = autoblog._extract_json(raw)
                for key in fallback:
                    val = str(parsed.get(key) or "").strip()
                    if val:
                        copy_data[key] = val
            except Exception:
                used_backend = "template_fallback"

    payload = {
        "slug": slug,
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "ai_backend": used_backend,
        "en_url": en_url,
        "ko_url": ko_url,
        **copy_data,
    }

    out_json = root / f"data/ai-copy/{slug}.json"
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Also upgrade the human-readable social digest markdown with the AI-tailored variants
    receipt_en = "\n".join(f"- {r['label']}: {r['value']}" for r in en_post.receipt[:5])
    receipt_ko = "\n".join(f"- {r['label']}: {r['value']}" for r in ko_post.receipt[:5])
    digest = f"""# AI-Crafted Distribution Digest: {slug}

- Generated by: `{used_backend}` (`{payload['generated_at']}`)
- Canonical EN: {en_url}
- Canonical KO: {ko_url}
- Tags: {', '.join(en_post.tags[:4])}

## GitHub Discussions / Dev.to Lead-In (EN)
{copy_data['github_intro']}

## X / Twitter (EN)
{copy_data['x_post']}
{en_url}?utm_source=x&utm_medium=social

## Bluesky / Mastodon (EN)
{copy_data['bluesky_post']}
{en_url}?utm_source=bluesky&utm_medium=social

## Threads (KO)
{copy_data['threads_ko']}
{ko_url}?utm_source=threads&utm_medium=social

## GeekNews / Disquiet (KO)
{ko_post.title}

{copy_data['geeknews_ko']}

전체 영수증 & 무료 계산기: {ko_url}?utm_source=kr_community&utm_medium=post

## Reddit / Hacker News Technical Opener (EN)
{copy_data['reddit_en']}

Full receipt ({en_post.updated}):
{receipt_en}

## Korean Receipt Reference
{receipt_ko}
"""
    digest_path = root / f"reports/social/{slug}.md"
    digest_path.parent.mkdir(parents=True, exist_ok=True)
    digest_path.write_text(digest, encoding="utf-8")
    return payload


def generate_ai_sponsor_pitches(root: Path = ROOT, *, backend: str = "agy", offline: bool = False) -> Path:
    """Invoke AI to craft bespoke, receipt-backed top-3 sponsor pitch emails from the latest live articles."""
    cfg = SiteConfig.load(root)
    posts_en = load_all_posts(root / "content", base_path=cfg.base_path)["en"]
    sponsor_data = json.loads((root / "config/sponsor-targets.json").read_text(encoding="utf-8"))
    p0_targets = [t for t in sponsor_data.get("targets", []) if t.get("priority") == "P0"][:6]
    recent_posts = [
        {
            "slug": p.slug,
            "title": p.title,
            "pillar": p.pillar,
            "verdict": p.verdict,
            "monthly": p.total_monthly,
            "url": cfg.abs_url(f"/posts/{p.slug}/"),
        }
        for p in posts_en[:6]
    ]
    media_kit_en = cfg.abs_url("/sponsor/")
    media_kit_ko = cfg.abs_url("/ko/sponsor/")

    used_backend = "template_fallback"
    pitches: list[dict[str, str]] = []

    if not offline and p0_targets:
        prompt = f"""You are the Head of B2B Sponsorships at StackReceipt (bilingual EN+KO developer cost-receipt & interactive calculator publication).
Using ONLY the real live published articles and P0 target brands below, write 3 ultra-concise, credible, non-spammy sponsor/DevRel outreach emails (2 EN, 1 KO).

## P0 Target Brands
{json.dumps(p0_targets, ensure_ascii=False, indent=2)}

## Latest Live Published Receipts
{json.dumps(recent_posts, ensure_ascii=False, indent=2)}

## Real Assets
- Sponsor Media Kit EN: {media_kit_en}
- Sponsor Media Kit KO: {media_kit_ko}
- Open Pricing JSON: {cfg.abs_url('/pricing.json')}
- Contact Email: {cfg.site['brand']['contact_email']}

## Rules
- NEVER invent fake traffic numbers or fake revenue claims. Focus on verified live calculators, bilingual EN+KO developer reach, accuracy verification ask, and transparent launch slot pricing ($350/mo).
- Sign emails naturally as "Dohyun (StackReceipt)" (EN) or "스택영수증 운영자 드림" (KO), never pompous corporate titles.
- Keep each email under 130 words so a busy DevRel lead actually reads it.

Respond with ONE valid JSON object ONLY:
{{"pitches": [{{"brand": "...", "lang": "en|ko", "subject": "...", "body": "..."}}]}}"""
        with tempfile.TemporaryDirectory(prefix="sr-pitch-") as td:
            try:
                raw, used_backend = autoblog.call_llm(prompt, backend=backend, allow_web=False, cwd=Path(td))
                parsed = autoblog._extract_json(raw)
                for item in (parsed.get("pitches") or [])[:3]:
                    if isinstance(item, dict) and item.get("brand") and item.get("subject") and item.get("body"):
                        pitches.append(
                            {
                                "brand": str(item["brand"]).strip(),
                                "lang": str(item.get("lang") or "en").strip(),
                                "subject": str(item["subject"]).strip(),
                                "body": str(item["body"]).strip(),
                            }
                        )
            except Exception:
                used_backend = "template_fallback"

    if not pitches:
        used_backend = "template_fallback"
        for t in p0_targets[:3]:
            pitches.append(
                {
                    "brand": t["brand"],
                    "lang": "en",
                    "subject": f"Verified {t['brand']} TCO Receipt & Live Calculator on StackReceipt (EN+KO)",
                    "body": (
                        f"Hi {t['brand']} DevRel team,\n\n"
                        f"We published a live verified cost receipt and zero-upload calculator comparing {t['brand']}: {cfg.abs_url(t['matched_page'])}\n"
                        f"Could you confirm our pricing tiers in {cfg.abs_url('/pricing.json')} look accurate? "
                        f"We also have a $350/mo launch native sponsor slot open ({media_kit_en}).\n\nBest,\nDohyun ({cfg.site['brand']['contact_email']})"
                    ),
                }
            )

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    blocks = []
    for idx, p in enumerate(pitches, 1):
        blocks.append(f"## {idx}. {p['brand']} (`{p['lang'].upper()}`)\n**Subject:** `{p['subject']}`\n\n```text\n{p['body']}\n```\n")

    md = (
        f"# StackReceipt AI-Tailored Sponsor Pitches\n\n"
        f"- Updated: `{now}` · AI Engine: `{used_backend}` · Live Receipts: **{len(posts_en) * 2}** (EN+KO)\n"
        f"- Media Kit: [EN]({media_kit_en}) · [KO]({media_kit_ko})\n\n"
        + "\n".join(blocks)
    )
    out = root / "reports/ai-sponsor-pitches.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(md, encoding="utf-8")
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="StackReceipt AI Distribution Copywriter & Sponsor Pitch Generator")
    ap.add_argument("slug", nargs="?", default="", help="Published article slug to craft AI distribution copy for")
    ap.add_argument("--pitches", action="store_true", help="Also regenerate AI-tailored sponsor pitches")
    ap.add_argument("--backend", default="agy", choices=["agy", "codex", "claude", "auto"])
    ap.add_argument("--offline", action="store_true")
    args = ap.parse_args()

    out: dict[str, Any] = {}
    if args.slug:
        out["copy"] = generate_ai_copy(args.slug, ROOT, backend=args.backend, offline=args.offline)
    if args.pitches or not args.slug:
        out["pitches_file"] = str(generate_ai_sponsor_pitches(ROOT, backend=args.backend, offline=args.offline))
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
