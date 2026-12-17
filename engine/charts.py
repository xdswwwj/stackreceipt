"""Programmatic inline SVG cost charts and 1200x630 PNG Open Graph social cards."""
from __future__ import annotations

import html
import textwrap
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont

FONT_CANDIDATES_KO = [
    "/System/Library/Fonts/AppleSDGothicNeo.ttc",
    "/System/Library/Fonts/Supplemental/AppleGothic.ttf",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/truetype/nanum/NanumGothicBold.ttf",
]
FONT_CANDIDATES_EN = [
    "/System/Library/Fonts/SFNS.ttf",
    "/System/Library/Fonts/HelveticaNeue.ttc",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]
FONT_CANDIDATES_MONO = [
    "/System/Library/Fonts/SFNSMono.ttf",
    "/System/Library/Fonts/Menlo.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf",
]


def _pick_font(candidates: list[str], size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for fp in candidates:
        if Path(fp).is_file():
            try:
                return ImageFont.truetype(fp, size)
            except OSError:
                continue
    return ImageFont.load_default()


def render_cost_chart_svg(chart: dict[str, Any] | None) -> str:
    """Render a crisp, accessible, zero-JS horizontal bar chart SVG from post frontmatter."""
    if not chart or not chart.get("bars"):
        return ""
    title = str(chart.get("title", "Cost Comparison"))
    subtitle = str(chart.get("subtitle", ""))
    unit = str(chart.get("unit", "$"))
    bars = chart["bars"]
    max_val = max((float(b.get("value", 0)) for b in bars), default=1.0) or 1.0

    row_h = 54
    pad_top = 68
    pad_bot = 28
    width = 760
    height = pad_top + len(bars) * row_h + pad_bot
    label_x = 18
    bar_x = 250
    bar_max_w = 385

    tone_fill = {
        "best": "#059669",
        "warn": "#D97706",
        "high": "#DC2626",
        "neutral": "#475569",
    }

    rows_svg = []
    for idx, bar in enumerate(bars):
        y = pad_top + idx * row_h
        val = float(bar.get("value", 0))
        w = max(8.0, (val / max_val) * bar_max_w) if val > 0 else 8.0
        tone = str(bar.get("tone", "neutral"))
        fill = tone_fill.get(tone, tone_fill["neutral"])
        label = html.escape(str(bar.get("label", "")))
        display = html.escape(str(bar.get("display") or f"{unit}{val:,.2f}"))
        sub = html.escape(str(bar.get("sub", "")))

        rows_svg.append(
            f'<g transform="translate(0,{y})">'
            f'<text x="{label_x}" y="18" class="sr-chart-label">{label}</text>'
            + (f'<text x="{label_x}" y="34" class="sr-chart-sub">{sub}</text>' if sub else "")
            + f'<rect x="{bar_x}" y="6" width="{bar_max_w}" height="22" rx="4" class="sr-chart-track"/>'
            f'<rect x="{bar_x}" y="6" width="{w:.1f}" height="22" rx="4" fill="{fill}"/>'
            f'<text x="{bar_x + bar_max_w + 14}" y="22" class="sr-chart-val">{display}</text>'
            f"</g>"
        )

    return (
        f'<figure class="sr-chart-wrap">'
        f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="{html.escape(title)}" class="sr-chart">'
        f"<title>{html.escape(title)}</title>"
        f'<text x="{label_x}" y="26" class="sr-chart-title">{html.escape(title)}</text>'
        + (f'<text x="{label_x}" y="46" class="sr-chart-subtitle">{html.escape(subtitle)}</text>' if subtitle else "")
        + "".join(rows_svg)
        + "</svg></figure>"
    )


def generate_og_image(
    out_path: Path,
    *,
    title: str,
    pillar_label: str,
    verdict: str,
    verdict_tone: str,
    total_monthly: str,
    verified_date: str,
    lang: str = "en",
) -> None:
    """Generate a crisp 1200x630 dark-ledger Open Graph PNG card."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    w, h = 1200, 630
    img = Image.new("RGB", (w, h), (11, 13, 18))
    draw = ImageDraw.Draw(img)

    # Subtle ledger grid lines
    for gx in range(0, w, 60):
        draw.line([(gx, 0), (gx, h)], fill=(22, 27, 38), width=1)
    for gy in range(0, h, 60):
        draw.line([(0, gy), (w, gy)], fill=(22, 27, 38), width=1)

    # Outer receipt card panel
    draw.rounded_rectangle([(48, 42), (w - 48, h - 42)], radius=20, fill=(18, 22, 31), outline=(45, 55, 72), width=2)

    tone_rgb = {
        "save": (16, 185, 129),
        "hybrid": (245, 158, 11),
        "skip": (239, 68, 68),
    }.get(verdict_tone, (16, 185, 129))

    # Top accent stripe
    draw.rounded_rectangle([(48, 42), (w - 48, 52)], radius=4, fill=tone_rgb)

    font_title = _pick_font(FONT_CANDIDATES_KO if lang == "ko" else FONT_CANDIDATES_EN, 44 if lang == "ko" else 46)
    font_meta = _pick_font(FONT_CANDIDATES_KO if lang == "ko" else FONT_CANDIDATES_EN, 24)
    font_mono = _pick_font(FONT_CANDIDATES_MONO, 24)
    font_est = font_meta if lang == "ko" else font_mono
    font_brand = _pick_font(FONT_CANDIDATES_MONO, 28)

    # Brand + Pillar header
    draw.text((92, 86), "STACKRECEIPT // COST LEDGER", fill=(148, 163, 184), font=font_brand)
    draw.rounded_rectangle([(92, 136), (520, 178)], radius=8, fill=(30, 41, 59))
    draw.text((108, 145), pillar_label[:30], fill=(226, 232, 240), font=font_meta)

    # Wrapped Title (full card width)
    wrap_width = 30 if lang == "ko" else 38
    wrapped = textwrap.wrap(title, width=wrap_width)
    if len(wrapped) > 3:
        lines = wrapped[:2] + [wrapped[2][: wrap_width - 1].rstrip() + "…"]
    else:
        lines = wrapped
    ty = 210
    for line in lines:
        draw.text((92, ty), line, fill=(248, 250, 252), font=font_title)
        ty += 64

    # Bottom receipt summary bar
    draw.line([(92, 466), (w - 92, 466)], fill=(51, 65, 85), width=2)
    draw.rounded_rectangle([(92, 492), (510, 552)], radius=10, fill=tone_rgb)
    draw.text((112, 507), verdict[:30], fill=(11, 13, 18), font=font_meta)

    if total_monthly:
        draw.text((540, 494), f"EST: {total_monthly[:28]}", fill=(248, 250, 252), font=font_est)
    draw.text((540, 532), f"VERIFIED {verified_date}  |  EN + KO", fill=(148, 163, 184), font=font_mono)

    img.save(out_path, format="PNG", optimize=True)
