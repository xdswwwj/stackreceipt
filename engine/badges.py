"""Build-time live SVG pricing badges + Schema.org Dataset hub (/datasets/ & /ko/datasets/).

Every SVG badge is computed deterministically from config/pricing-2026.json so external READMEs,
wikis, and blogs that embed a StackReceipt badge always display verified pricing and link back.
"""
from __future__ import annotations

import html
from pathlib import Path
from typing import Any

from .config import SiteConfig
from .rate_history import ARCHIVE, BASELINE, PAGE_UPDATED, REVISION
from .templates import render_page_shell, render_product_cta_box


def _badge_svg(label: str, value: str, color: str = "#10b981") -> str:
    l_esc = html.escape(label)
    v_esc = html.escape(value)
    # Approximate crisp monospace-proportional widths (DejaVu Sans / Verdana 11px)
    lw = max(56, int(len(label) * 6.5) + 18)
    vw = max(56, int(len(value) * 6.5) + 18)
    total = lw + vw
    lx = lw / 2
    vx = lw + vw / 2
    title = html.escape(f"{label}: {value}")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{total}" height="22" role="img" aria-label="{title}">
  <title>{title}</title>
  <linearGradient id="s" x2="0" y2="100%">
    <stop offset="0" stop-color="#fff" stop-opacity=".12"/>
    <stop offset="1" stop-opacity=".12"/>
  </linearGradient>
  <clipPath id="r"><rect width="{total}" height="22" rx="4" fill="#fff"/></clipPath>
  <g clip-path="url(#r)">
    <rect width="{lw}" height="22" fill="#18181b"/>
    <rect x="{lw}" width="{vw}" height="22" fill="{color}"/>
    <rect width="{total}" height="22" fill="url(#s)"/>
  </g>
  <g fill="#fff" text-anchor="middle" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="11" font-weight="600">
    <text x="{lx:.1f}" y="15">{l_esc}</text>
    <text x="{vx:.1f}" y="15">{v_esc}</text>
  </g>
</svg>
"""


def generate_badges(cfg: SiteConfig, out_dir: Path) -> list[dict[str, Any]]:
    apis = {m["id"]: m for m in cfg.pricing.get("llm_apis", [])}
    verified = cfg.pricing["verified_date"]

    def _fmt_api(mid: str) -> str:
        m = apis[mid]
        return f"${m['input_per_m']:.2f} / ${m['output_per_m']:.2f} per 1M"

    specs: list[dict[str, Any]] = [
        {
            "slug": "verified-date",
            "label": "StackReceipt Pricing",
            "value": f"Verified {verified}",
            "color": "#059669",
            "target": "/datasets/",
            "desc_en": "Live pricing baseline freshness stamp",
            "desc_ko": "공식 요금표 최신 검증일 배지",
        },
        {
            "slug": "claude-sonnet-5-5",
            "label": "Claude Sonnet 5.5",
            "value": _fmt_api("claude-sonnet-5-5"),
            "color": "#059669",
            "target": "/tools/llm-cost-calculator/",
            "desc_en": "Anthropic Claude Sonnet 5.5 input/output per 1M tokens",
            "desc_ko": "Claude Sonnet 5.5 입력/출력 100만 토큰 단가",
        },
        {
            "slug": "claude-opus-5-5",
            "label": "Claude Opus 5.5",
            "value": _fmt_api("claude-opus-5-5"),
            "color": "#d97706",
            "target": "/compare/claude-opus-vs-gemini-carbon-vs-gpt5/",
            "desc_en": "Anthropic Claude Opus 5.5 flagship API rate",
            "desc_ko": "Claude Opus 5.5 플래그십 API 단가",
        },
        {
            "slug": "claude-haiku-5-5",
            "label": "Claude Haiku 5.5",
            "value": _fmt_api("claude-haiku-5-5"),
            "color": "#059669",
            "target": "/compare/claude-haiku-vs-deepseek-flash/",
            "desc_en": "Anthropic Claude Haiku 5.5 ultra-low-cost API rate",
            "desc_ko": "Claude Haiku 5.5 초저가 API 단가",
        },
        {
            "slug": "gemini-3-8-flash",
            "label": "Gemini 3.8 Flash",
            "value": _fmt_api("gemini-3-8-flash"),
            "color": "#0284c7",
            "target": "/compare/claude-sonnet-vs-gemini-flash/",
            "desc_en": "Google Gemini 3.8 Flash input/output per 1M tokens",
            "desc_ko": "Gemini 3.8 Flash 입력/출력 100만 토큰 단가",
        },
        {
            "slug": "gemini-4-carbon",
            "label": "Gemini 4 Carbon",
            "value": _fmt_api("gemini-4-carbon"),
            "color": "#2563eb",
            "target": "/compare/claude-opus-vs-gemini-carbon-vs-gpt5/",
            "desc_en": "Google Gemini 4 Carbon flagship API rate",
            "desc_ko": "Gemini 4 Carbon 플래그십 API 단가",
        },
        {
            "slug": "gpt-5",
            "label": "GPT-5 API",
            "value": _fmt_api("gpt-5-base"),
            "color": "#4f46e5",
            "target": "/compare/gpt5-vs-claude-sonnet/",
            "desc_en": "OpenAI GPT-5 standard API rate per 1M tokens",
            "desc_ko": "OpenAI GPT-5 표준 API 단가",
        },
        {
            "slug": "deepseek-v4-flash",
            "label": "DeepSeek V4.1 Flash",
            "value": _fmt_api("deepseek-v4-1-flash-peak"),
            "color": "#059669",
            "target": "/compare/claude-haiku-vs-deepseek-flash/",
            "desc_en": "DeepSeek V4.1 Flash peak rate (50% off off-peak)",
            "desc_ko": "DeepSeek V4.1 Flash 피크 단가 (오프피크 50% 할인)",
        },
        {
            "slug": "mac-mini-m4-tco",
            "label": "Mac mini M4 vs 16GB VPS",
            "value": "9.6 mo break-even",
            "color": "#059669",
            "target": "/tools/selfhost-vs-vps/",
            "desc_en": "Mac mini M4 ($599, 10W) vs $64/mo 16GB Cloud VPS payback",
            "desc_ko": "맥미니 M4($599) vs 16GB VPS($64/월) 손익분기",
        },
        {
            "slug": "long2short-breakeven",
            "label": "Local Shorts vs OpusClip",
            "value": "1.2 mo break-even",
            "color": "#059669",
            "target": "/compare/opusclip-vs-capcut-pro/",
            "desc_en": "One-time offline Shorts editing (₩49,900) vs $29/mo OpusClip Pro",
            "desc_ko": "로컬 1회 결제(49,900원) vs OpusClip Pro($29/월) 본전 기간",
        },
    ]

    badges_dir = out_dir / "badges"
    badges_dir.mkdir(parents=True, exist_ok=True)
    for spec in specs:
        svg = _badge_svg(spec["label"], spec["value"], spec["color"])
        (badges_dir / f"{spec['slug']}.svg").write_text(svg, encoding="utf-8")
    return specs


def render_datasets_page(cfg: SiteConfig, badges: list[dict[str, Any]], lang: str) -> str:
    is_ko = lang == "ko"
    verified = cfg.pricing["verified_date"]
    brand_name = cfg.site["brand"]["name_ko" if is_ko else "name"]
    title = (
        f"오픈 가격 데이터셋 · 라이브 SVG 배지 (2026-12 검증) · {brand_name}"
        if is_ko
        else f"Open AI Stack Pricing Dataset & Live SVG Badges (Dec 2026) · {brand_name}"
    )
    desc = (
        "12개 LLM API 토큰 단가, AI 코딩 구독료, 쇼츠 편집기 요금표, 실측 로컬 벤치마크 JSON과 README용 실시간 SVG 가격 배지 모음입니다."
        if is_ko
        else "Machine-readable Dec 2026 JSON pricing for 12 LLM APIs, AI coding plans, Shorts editors, reproducible benchmarks, and live embeddable SVG badges."
    )

    api_rows = []
    for m in cfg.pricing.get("llm_apis", []):
        save_pct = round((1.0 - (m["cached_input_per_m"] / m["input_per_m"])) * 100) if m["input_per_m"] else 0
        api_rows.append(
            f"<tr><td><strong>{html.escape(m['name'])}</strong></td>"
            f'<td><a href="{html.escape(m["source_url"], quote=True)}">{html.escape(m["provider"])}</a></td>'
            f"<td class='mono'>${m['input_per_m']:.2f}</td>"
            f"<td class='mono'>${m['cached_input_per_m']:.3f} (-{save_pct}%)</td>"
            f"<td class='mono'>${m['output_per_m']:.2f}</td>"
            f"<td class='mono'>{html.escape(str(m.get('tier', '-')))}</td>"
            f"<td>{html.escape(m.get('model_checked_on') or '—')}</td></tr>"
        )

    shorts_rows = []
    for s in cfg.pricing.get("shorts_editors", []):
        cost_12m = s["one_time_usd"] if s.get("billing") == "one_time" else round(s["monthly_usd"] * 12, 2)
        note = s["credits_note_ko" if is_ko else "credits_note_en"]
        shorts_rows.append(
            f"<tr><td><strong>{html.escape(s['name'])}</strong></td>"
            f"<td class='mono'>${s['monthly_usd']:.2f}/mo</td>"
            f"<td class='mono'>${cost_12m:.2f}</td>"
            f"<td>{html.escape(note)}</td></tr>"
        )

    badge_cards = []
    for b in badges:
        img_rel = cfg.href(f"/badges/{b['slug']}.svg")
        img_abs = cfg.abs_url(f"/badges/{b['slug']}.svg")
        target_abs = cfg.abs_url(cfg.lang_path(lang, b["target"]))
        md_snippet = f"[![{b['label']}: {b['value']}]({img_abs})]({target_abs})"
        bdesc = b["desc_ko" if is_ko else "desc_en"]
        copy_lbl = "마크다운 복사" if is_ko else "Copy Markdown"
        copied_lbl = "복사됨 ✓" if is_ko else "Copied ✓"
        badge_cards.append(
            f'<div class="badge-card">'
            f'<div><img src="{html.escape(img_rel)}" alt="{html.escape(b["label"] + ": " + b["value"])}" height="22"></div>'
            f'<p style="margin:0;font-size:0.86rem;color:var(--ink-2)">{html.escape(bdesc)}</p>'
            f'<div class="badge-code">{html.escape(md_snippet)}</div>'
            f'<div><button type="button" class="pill-btn" data-copy-snippet="{html.escape(md_snippet)}" data-copied="{copied_lbl}">{copy_lbl}</button></div>'
            f'</div>'
        )

    dataset_ld = {
        "@context": "https://schema.org",
        "@type": "Dataset",
        "name": "StackReceipt Verified AI API, Coding Subscription & Solo-Infra Pricing Dataset (Dec 2026)",
        "description": desc,
        "url": cfg.abs_url(cfg.lang_path(lang, "/datasets/")),
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "isAccessibleForFree": True,
        "temporalCoverage": "2026-12",
        "dateModified": max(verified, PAGE_UPDATED),
        "creator": {
            "@type": "Organization",
            "name": cfg.site["brand"]["name"],
            "url": cfg.abs_url("/"),
        },
        "keywords": [
            "LLM API pricing 2026",
            "Claude 5.5 pricing",
            "Gemini 4 pricing",
            "GPT-5 pricing",
            "DeepSeek V4 pricing",
            "Mac mini M4 TCO",
            "OpusClip vs CapCut pricing",
        ],
        "variableMeasured": [
            "USD per 1M input tokens",
            "USD per 1M cached input tokens",
            "USD per 1M output tokens",
            "12-month SaaS vs one-time TCO",
            "Apple Silicon local CSV/SRT latency (ms)",
        ],
        "distribution": [
            {
                "@type": "DataDownload",
                "encodingFormat": "text/csv",
                "contentUrl": cfg.abs_url("/model-rates.csv"),
                "name": "Model rates by stable ID",
            },
            {
                "@type": "DataDownload",
                "encodingFormat": "application/json",
                "contentUrl": cfg.abs_url("/pricing.json"),
                "name": "Verified Dec 2026 Pricing JSON",
            },
            {
                "@type": "DataDownload",
                "encodingFormat": "application/json",
                "contentUrl": cfg.abs_url("/benchmarks.json"),
                "name": "Reproducible Local Benchmark Dataset JSON",
            },
        ],
    }

    body_html = f"""
<header class="article-header"><div class="wrap">
  <p class="eyebrow">OPEN DATA · CC-BY-4.0 · {'전체 표 기준일' if is_ko else 'LEDGER BASELINE'} {html.escape(verified)}</p>
  <h1>{'오픈 가격 데이터셋 & 라이브 SVG 배지' if is_ko else 'Open AI Stack Pricing Dataset & Live SVG Badges'}</h1>
  <p class="article-lead">{html.escape(desc)}</p>
  <div class="hero-cta" style="margin-top:18px">
    <a class="btn btn-primary" href="{html.escape(cfg.href('/pricing.json'))}">pricing.json →</a>
    <a class="btn btn-ghost" href="{html.escape(cfg.href('/benchmarks.json'))}">benchmarks.json</a>
    <a class="btn btn-ghost" href="{html.escape(cfg.href('/llms.txt'))}">/llms.txt</a>
  </div>
</div></header>

<section class="section"><div class="wrap prose" style="max-width:100%">
  <section id="rate-history">
    <h2>{'이전 영수증과 비교하려면' if is_ko else 'Comparing an older receipt?'}</h2>
    <p>{'전체 표의 기준일은 <code>verified_date</code>입니다. 모델 하나를 확인하면 해당 행의 <code>model_checked_on</code>만 기록합니다. 빈칸이나 — 표시는 모델별 확인일 기록이 없다는 뜻입니다. 제공사의 요금 변경일은 별도입니다.' if is_ko else 'The ledger baseline is <code>verified_date</code>. Checking one model updates only its <code>model_checked_on</code>. A blank or a dash means no individual check was recorded. A vendor’s effective date can differ.'}</p>
    <p>{'두 표를 <code>id</code>로 맞추고 날짜 열을 제외하면 요금과 출처의 차이를 확인할 수 있습니다.' if is_ko else 'Match the two tables by <code>id</code> and skip the check date to see changed rates and sources.'}
      <a href="https://github.com/xdswwwj/stackreceipt/blob/{REVISION}/config/pricing-2026.json">{BASELINE} {'원본 JSON' if is_ko else 'original JSON'}</a></p>
    <div class="hero-cta">
      <a class="btn btn-primary" href="{html.escape(cfg.href(cfg.lang_path(lang, '/tools/csv-diff-lite/')))}?example=api-rates#compare-rates">{'두 표 무료 비교' if is_ko else 'Compare the two tables'}</a>
      <a class="btn btn-ghost" download href="{html.escape(cfg.href('/' + ARCHIVE))}">{BASELINE} CSV</a>
      <a class="btn btn-ghost" download href="{html.escape(cfg.href('/model-rates.csv'))}">{'현재 표 CSV' if is_ko else 'Current CSV'}</a>
    </div>
  </section>
  <h2>{'1. GitHub README · 블로그용 라이브 SVG 가격 배지' if is_ko else '1. Live Embeddable SVG Pricing Badges for READMEs & Docs'}</h2>
  <p>{'배지는 이 사이트를 배포할 때 저장된 가격표로 다시 만듭니다. 과거 영수증을 보관하려면 발행 당시의 JSON도 저장하세요.' if is_ko else 'Badges are rebuilt from the saved ledger when this site is published. To preserve an old receipt, keep the JSON used to generate it.'}</p>
  <div class="badge-grid">{"".join(badge_cards)}</div>

  <h2>{'2. 2026년 12월 LLM API 공식 단가표 (100만 토큰당 USD)' if is_ko else '2. Verified Dec 2026 LLM API Rates (USD per 1M Tokens)'}</h2>
  <div class="table-wrap"><table>
    <thead><tr>
      <th>{'모델' if is_ko else 'Model'}</th>
      <th>{'제공사' if is_ko else 'Provider'}</th>
      <th>{'입력 / 1M' if is_ko else 'Input / 1M'}</th>
      <th>{'캐시 입력 / 1M' if is_ko else 'Cached Input'}</th>
      <th>{'출력 / 1M' if is_ko else 'Output / 1M'}</th>
      <th>{'티어' if is_ko else 'Tier'}</th>
      <th>{'모델별 확인일' if is_ko else 'Model checked'}</th>
    </tr></thead>
    <tbody>{"".join(api_rows)}</tbody>
  </table></div>

  <h2>{'3. 쇼츠 자막 편집기 12개월 비용 데이터' if is_ko else '3. Shorts Subtitle Editor 12-Month Cost Matrix'}</h2>
  <div class="table-wrap"><table>
    <thead><tr>
      <th>{'편집기 / 플랜' if is_ko else 'Editor / Plan'}</th>
      <th>{'월 환산' if is_ko else 'Monthly'}</th>
      <th>{'12개월 누적' if is_ko else '12-Month Total'}</th>
      <th>{'크레딧 · 비고' if is_ko else 'Notes'}</th>
    </tr></thead>
    <tbody>{"".join(shorts_rows)}</tbody>
  </table></div>

  {render_product_cta_box("next-session", cfg, lang)}
</div></section>"""

    return render_page_shell(
        cfg,
        lang=lang,
        title=title,
        description=desc,
        logical_subpath="/datasets/",
        body_html=body_html,
        og_image_rel=f"/og/home-{lang}.png",
        json_ld_blocks=[dataset_ld],
    )
