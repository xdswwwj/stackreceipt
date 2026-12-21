"""Package zero-internet standalone offline HTML tools + 600-token handoff template into a GitHub Release ZIP."""
from __future__ import annotations

import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.assets import APP_JS, STYLES_CSS
from engine.config import SiteConfig
from engine.templates import render_calculator_widget


def _standalone_html(title: str, widget_html: str, cfg: SiteConfig, lang: str) -> str:
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} — StackReceipt Offline Tool</title>
<style>{STYLES_CSS}</style>
</head>
<body style="padding:24px;max-width:1080px;margin:0 auto">
  <h1 style="margin:0 0 8px">{title}</h1>
  <p style="color:var(--ink-2);margin:0 0 20px">100% Offline Single-File Tool (0 Bytes Uploaded) · StackReceipt</p>
  {widget_html}
  <footer style="margin-top:28px;padding-top:16px;border-top:1px solid var(--border);font-size:0.85rem;color:var(--ink-3)">
    Free offline lead-magnet from <a href="{cfg.abs_url('/')}" target="_blank">StackReceipt</a> ·
    Full Desktop Bilingual Shorts Editor (<a href="{cfg.abs_url('/go/buy-long2short/')}" target="_blank">Long2Short Studio ₩49,900</a>) ·
    AI Session Handoff Kit (<a href="{cfg.abs_url('/go/buy-next-session/')}" target="_blank">Next Session ₩12,000</a>)
  </footer>
  <script id="sr-pricing-data" type="application/json">{json.dumps(cfg.pricing, ensure_ascii=False)}</script>
  <script>{APP_JS}</script>
</body>
</html>
"""


HANDOFF_MD = """# 600-Token AI Coding Session Handoff Protocol (StackReceipt)
More free calculators & full kit: https://xdswwwj.github.io/stackreceipt/ko/toolkits/

## 1. Goal & Non-Negotiable Constraints
- Goal: <1-2 sentences>
- Hard rules: <files NOT to touch, privacy/security rules>

## 2. Confirmed Decisions (Do Not Re-Litigate)
- <Decision 1>
- <Decision 2>

## 3. Current Verified State
- Branch / commit: `<branch>` (`<sha>`)
- Key files touched: `path/to/file`
- Last passing verification command: `<command>`

## 4. Next Exact Action
1. <Immediate concrete action>
2. <Verification step>
"""

BUNDLE_README = """StackReceipt Offline Tools Bundle (100% Local · 0 Bytes Uploaded)
=================================================================

Double-click any .html file in Chrome, Edge, or Safari (works completely offline):

1. csv-diff-lite-ko.html         — Offline CSV Key-Diff + Excel UTF-8 BOM Export
2. srt-bilingual-checker-ko.html — Offline Bilingual SRT QA + Auto-Fix UTF-8 BOM Export
3. my-stack-receipt-en.html      — Monthly AI & SaaS Stack Receipt PNG Generator
4. ai-handoff-template.md        — 600-Token AI Coding Session Handoff Protocol

Live Online Calculators (10 Tools) & Verified 2026 Cost Receipts:
  EN: https://xdswwwj.github.io/stackreceipt/
  KO: https://xdswwwj.github.io/stackreceipt/ko/

Full One-Time Offline Toolkits (No Monthly Subscriptions):
  - Long2Short Studio (Windows + Mac Bilingual Shorts Editor, ₩49,900 once):
    https://xdswwwj.github.io/stackreceipt/go/buy-long2short/
  - Next Session (Korean Offline Handoff Editor + 3 Templates + Quick Card PDF, ₩12,000 once):
    https://xdswwwj.github.io/stackreceipt/go/buy-next-session/
"""


def build_bundle(root: Path = ROOT, out_zip: Path | None = None) -> Path:
    cfg = SiteConfig.load(root)
    dest = out_zip or (root / "dist/stackreceipt-offline-tools-v2.2.zip")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(dest, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("README.txt", BUNDLE_README)
        zf.writestr("ai-handoff-template.md", HANDOFF_MD)
        zf.writestr(
            "csv-diff-lite-ko.html",
            _standalone_html("오프라인 CSV 변경 대조기 Lite", render_calculator_widget("csv-diff-lite", cfg, "ko"), cfg, "ko"),
        )
        zf.writestr(
            "srt-bilingual-checker-ko.html",
            _standalone_html("오프라인 한영 SRT 자막 검수·자동보정기", render_calculator_widget("srt-bilingual-checker", cfg, "ko"), cfg, "ko"),
        )
        zf.writestr(
            "my-stack-receipt-en.html",
            _standalone_html("My Tech Stack Receipt PNG Generator", render_calculator_widget("my-stack-receipt", cfg, "en"), cfg, "en"),
        )
    return dest


if __name__ == "__main__":
    p = build_bundle()
    print(f"Built {p} ({p.stat().st_size:,} bytes)")
