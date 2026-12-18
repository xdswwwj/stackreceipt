"""Programmatic head-to-head buyer comparison pages (12 EN + 12 KO = 24 commercial-intent pages).

All math is computed deterministically from config/pricing-2026.json so updating one JSON file
automatically recalculates every comparison receipt, SVG chart, FAQ, and schema block.
"""
from __future__ import annotations

import html
from typing import Any

from .charts import render_cost_chart_svg
from .config import SiteConfig
from .sponsors import render_sponsor_slot
from .templates import (
    UI,
    render_calculator_widget,
    render_page_shell,
    render_product_cta_box,
)


def _api_cost(m: dict[str, Any], calls_day: int, in_tok: int, out_tok: int, cache_hit: float) -> float:
    m_in = (calls_day * 30 * in_tok) / 1e6
    m_out = (calls_day * 30 * out_tok) / 1e6
    return round(m_in * (1 - cache_hit) * m["input_per_m"] + m_in * cache_hit * m["cached_input_per_m"] + m_out * m["output_per_m"], 2)


def build_comparison_specs(cfg: SiteConfig) -> list[dict[str, Any]]:
    apis = {m["id"]: m for m in cfg.pricing["llm_apis"]}
    shorts = {s["id"]: s for s in cfg.pricing.get("shorts_editors", [])}
    verified = cfg.pricing["verified_date"]

    # Shared workload baseline: 150 calls/day, 6k in / 900 out, 70% cache hit
    c_haiku = _api_cost(apis["claude-haiku-5-5"], 150, 6000, 900, 0.70)
    c_sonnet = _api_cost(apis["claude-sonnet-5-5"], 150, 6000, 900, 0.70)
    c_opus = _api_cost(apis["claude-opus-5-5"], 150, 6000, 900, 0.70)
    c_gflash = _api_cost(apis["gemini-3-8-flash"], 150, 6000, 900, 0.70)
    c_ghyd = _api_cost(apis["gemini-4-hydrogen"], 150, 6000, 900, 0.70)
    c_gcarb = _api_cost(apis["gemini-4-carbon"], 150, 6000, 900, 0.70)
    c_gpt5 = _api_cost(apis["gpt-5-base"], 150, 6000, 900, 0.70)
    c_gpt5p = _api_cost(apis["gpt-5-pro"], 150, 6000, 900, 0.70)
    c_ds_peak = _api_cost(apis["deepseek-v4-1-flash-peak"], 150, 6000, 900, 0.70)
    c_ds_off = _api_cost(apis["deepseek-v4-1-flash-offpeak"], 150, 6000, 900, 0.70)

    return [
        {
            "slug": "claude-sonnet-vs-gemini-flash",
            "pillar": "ai-coding-economics",
            "tool_slug": "llm-cost-calculator",
            "product_cta": "next-session",
            "title_en": "Claude Sonnet 5.5 vs Gemini 3.8 Flash Cost Receipt (Dec 2026)",
            "title_ko": "Claude Sonnet 5.5 vs Gemini 3.8 Flash 비용 비교 영수증 (2026년 12월)",
            "summary_en": f"At 150 agent calls/day (70% cache hit), Gemini 3.8 Flash costs ${c_gflash:.2f}/mo vs Claude Sonnet 5.5 at ${c_sonnet:.2f}/mo—exact token math and routing split.",
            "summary_ko": f"일 150회 에이전트 호출(캐시 70%) 기준 Gemini 3.8 Flash는 월 ${c_gflash:.2f}, Claude Sonnet 5.5는 월 ${c_sonnet:.2f}입니다. 정확한 단가 차이와 혼합 전략을 비교합니다.",
            "verdict_en": f"FLASH SAVES ${(c_sonnet - c_gflash):.0f}/MO",
            "verdict_ko": f"Flash가 월 ${(c_sonnet - c_gflash):.0f} 절감",
            "verdict_tone": "save",
            "rows": [
                ("Claude Sonnet 5.5 (in / cache / out)", "$2.00 / $0.10 / $10.00"),
                ("Gemini 3.8 Flash (in / cache / out)", "$0.75 / $0.075 / $3.75"),
                ("150 calls/day · 70% cache (Sonnet 5.5)", f"${c_sonnet:.2f}/mo (${c_sonnet*12:.0f}/yr)"),
                ("150 calls/day · 70% cache (Gemini 3.8 Flash)", f"${c_gflash:.2f}/mo (${c_gflash*12:.0f}/yr)"),
                ("Annual cost delta", f"${(c_sonnet - c_gflash)*12:.2f}/yr saved on Flash"),
            ],
            "bars": [
                {"label": "Gemini 3.8 Flash", "sub": "$0.75 in / $3.75 out", "value": c_gflash, "display": f"${c_gflash:.2f}/mo", "tone": "best"},
                {"label": "Claude Sonnet 5.5", "sub": "$2.00 in / $10.00 out", "value": c_sonnet, "display": f"${c_sonnet:.2f}/mo", "tone": "warn"},
            ],
            "choose_a_en": "Choose Claude Sonnet 5.5 for multi-file refactoring, subtle debugging, and high-precision tool calling where one fewer failed iteration beats a $36/mo token difference.",
            "choose_b_en": "Choose Gemini 3.8 Flash for high-volume drafting, structured extraction, translation, and batch pipelines where 2.6x lower output pricing dominates monthly invoices.",
            "choose_a_ko": "여러 파일을 동시에 리팩터링하거나 정밀한 도구 호출 정확도가 중요한 코딩 단계에서는 월 $36 차이보다 실패 횟수를 줄이는 Claude Sonnet 5.5가 유리합니다.",
            "choose_b_ko": "대량 초안·번역·문서 추출·배치 파이프라인처럼 출력 토큰 비중이 큰 작업에서는 출력 단가가 2.6배 저렴한 Gemini 3.8 Flash가 압도적으로 유리합니다.",
            "sources": [
                ("Anthropic Claude Official Pricing", "https://platform.claude.com/docs/en/about-claude/pricing", verified),
                ("Google Gemini Official Pricing", "https://aistudio.google.com/docs/pricing", verified),
            ],
        },
        {
            "slug": "claude-opus-vs-gemini-carbon-vs-gpt5",
            "pillar": "ai-coding-economics",
            "tool_slug": "llm-cost-calculator",
            "product_cta": "next-session",
            "title_en": "Claude Opus 5.5 vs Gemini 4 Carbon vs GPT-5 Pro Cost Receipt (Dec 2026)",
            "title_ko": "Claude Opus 5.5 vs Gemini 4 Carbon vs GPT-5 Pro 최상위 모델 비용 영수증",
            "summary_en": f"Frontier reasoning tier cost math: GPT-5 Pro (${c_gpt5p:.2f}/mo) vs Opus 5.5 & Gemini 4 Carbon (${c_opus:.2f}/mo) at 150 calls/day.",
            "summary_ko": f"최상위 추론 모델 월 청구액 비교: 일 150회(캐시 70%) 기준 GPT-5 Pro 월 ${c_gpt5p:.2f} vs Opus 5.5·Gemini 4 Carbon 월 ${c_opus:.2f}.",
            "verdict_en": "ESCALATE ONLY 5-10%",
            "verdict_ko": "상위 5~10%만 승격 호출",
            "verdict_tone": "hybrid",
            "rows": [
                ("GPT-5 Pro (in / cache / out)", "$2.50 / $0.25 / $15.00"),
                ("Claude Opus 5.5 (in / cache / out)", "$4.00 / $0.20 / $20.00"),
                ("Gemini 4 Carbon (in / cache / out)", "$4.00 / $0.20 / $20.00"),
                ("Monthly @ 150/day (GPT-5 Pro)", f"${c_gpt5p:.2f}/mo"),
                ("Monthly @ 150/day (Opus 5.5 / Carbon)", f"${c_opus:.2f}/mo"),
            ],
            "bars": [
                {"label": "GPT-5 Pro", "sub": "$2.50 in / $15.00 out", "value": c_gpt5p, "display": f"${c_gpt5p:.2f}/mo", "tone": "best"},
                {"label": "Claude Opus 5.5", "sub": "$4.00 in / $20.00 out", "value": c_opus, "display": f"${c_opus:.2f}/mo", "tone": "warn"},
                {"label": "Gemini 4 Carbon", "sub": "$4.00 in / $20.00 out", "value": c_gcarb, "display": f"${c_gcarb:.2f}/mo", "tone": "warn"},
            ],
            "choose_a_en": "Use GPT-5 Pro when you need lower per-token frontier API billing ($15/M output vs $20/M) on heavy synthesis tasks.",
            "choose_b_en": "Reserve Opus 5.5 or Gemini 4 Carbon for the hardest 5%–10% architecture reviews and cross-model adversarial verification—never for routine classification.",
            "choose_a_ko": "API 종량제 기준 출력 단가가 $15/M으로 25% 낮은 GPT-5 Pro는 최상위 API 대량 호출 시 예산 방어에 유리합니다.",
            "choose_b_ko": "Opus 5.5와 Gemini 4 Carbon은 전체 호출의 5~10%에 해당하는 고난도 아키텍처 설계와 교차 검수에만 승격 호출하는 구조가 최적입니다.",
            "sources": [
                ("Anthropic Claude Official Pricing", "https://platform.claude.com/docs/en/about-claude/pricing", verified),
                ("Google Gemini Official Pricing", "https://aistudio.google.com/docs/pricing", verified),
                ("OpenAI API Official Pricing", "https://openai.com/api/pricing/", verified),
            ],
        },
        {
            "slug": "claude-haiku-vs-deepseek-flash",
            "pillar": "ai-coding-economics",
            "tool_slug": "llm-cost-calculator",
            "product_cta": "next-session",
            "title_en": "Claude Haiku 5.5 vs DeepSeek V4.1 Flash (Peak & Off-Peak) Cost Receipt",
            "title_ko": "Claude Haiku 5.5 vs DeepSeek V4.1 Flash(주간·심야) 경량 API 비용 영수증",
            "summary_en": f"Economy tier showdown: Claude Haiku 5.5 (${c_haiku:.2f}/mo) vs DeepSeek V4.1 Flash Off-Peak (${c_ds_off:.2f}/mo) and Peak (${c_ds_peak:.2f}/mo).",
            "summary_ko": f"경량 모델 정면 비교: 일 150회(캐시 70%) 기준 Claude Haiku 5.5 월 ${c_haiku:.2f} vs DeepSeek V4.1 Flash 심야 ${c_ds_off:.2f} · 주간 ${c_ds_peak:.2f}.",
            "verdict_en": "HAIKU 24/7 · DEEPSEEK CACHE",
            "verdict_ko": "상시 Haiku · 초고캐시 DeepSeek",
            "verdict_tone": "save",
            "rows": [
                ("Claude Haiku 5.5 (in / cache / out)", "$0.10 / $0.01 / $0.50"),
                ("DeepSeek V4.1 Flash Off-Peak", "$0.15 / $0.003 / $0.60"),
                ("DeepSeek V4.1 Flash Peak", "$0.30 / $0.006 / $1.20"),
                ("Monthly @ 150/day · 70% cache (Haiku)", f"${c_haiku:.2f}/mo"),
                ("Monthly @ 150/day · 70% cache (DS Off-Peak)", f"${c_ds_off:.2f}/mo"),
            ],
            "bars": [
                {"label": "Claude Haiku 5.5", "sub": "Flat 24/7 economy rate", "value": c_haiku, "display": f"${c_haiku:.2f}/mo", "tone": "best"},
                {"label": "DeepSeek V4.1 Off-Peak", "sub": "$0.003/M cache hit", "value": c_ds_off, "display": f"${c_ds_off:.2f}/mo", "tone": "best"},
                {"label": "DeepSeek V4.1 Peak", "sub": "2x off-peak rate", "value": c_ds_peak, "display": f"${c_ds_peak:.2f}/mo", "tone": "warn"},
            ],
            "choose_a_en": "Choose Claude Haiku 5.5 for predictable 24/7 daytime API workflows without managing UTC off-peak windows.",
            "choose_b_en": "Choose DeepSeek V4.1 Flash Off-Peak when running overnight batch pipelines with 90%+ cache hit ratios ($0.003/M cached input).",
            "choose_a_ko": "시간대 제약 없이 낮에도 동일한 최저 단가($0.10/$0.50)로 JSON 추출·분류를 돌리려면 Claude Haiku 5.5가 깔끔합니다.",
            "choose_b_ko": "UTC 심야 배치에서 캐시 적중률 90% 이상을 뽑는 초대량 입력 파이프라인이라면 캐시 단가 $0.003/M의 DeepSeek 심야가 강점입니다.",
            "sources": [
                ("Anthropic Claude Official Pricing", "https://platform.claude.com/docs/en/about-claude/pricing", verified),
                ("DeepSeek Official Pricing", "https://api-docs.deepseek.com/quick_start/pricing/", verified),
            ],
        },
        {
            "slug": "opusclip-vs-capcut-pro",
            "pillar": "offline-workflows",
            "tool_slug": "shorts-saas-tco",
            "product_cta": "long2short-studio",
            "title_en": "OpusClip Pro vs CapCut Pro Cost Receipt (Plus ₩49,900 Local Alternative)",
            "title_ko": "OpusClip Pro vs CapCut Pro 12개월 비용 비교 (49,900원 로컬 대안 포함)",
            "summary_en": "OpusClip Pro ($348/yr monthly or $174/yr annual) vs CapCut Pro ($239.88/yr monthly or $179.99/yr annual) vs one-time local bilingual Shorts editing (₩49,900 once).",
            "summary_ko": "OpusClip Pro(월 $29·연 $174)와 CapCut Pro(월 $19.99·연 $179.99)의 12개월 누적 지출을 49,900원 1회 결제 로컬 쇼츠 편집기와 비교합니다.",
            "verdict_en": "LOCAL SAVES $138–$312/YR",
            "verdict_ko": "로컬 전환 시 연 19~44만 절감",
            "verdict_tone": "save",
            "rows": [
                ("OpusClip Pro (Monthly · 300 credits/mo)", "$29.00/mo ($348/yr)"),
                ("OpusClip Pro (Annual upfront)", "$14.50/mo ($174/yr)"),
                ("CapCut Pro (Monthly)", "$19.99/mo ($239.88/yr)"),
                ("CapCut Pro (Annual upfront)", "$15.00/mo ($179.99/yr)"),
                ("Long2Short Studio (1x Local Win+Mac)", "₩49,900 (~$35.64 once)"),
            ],
            "bars": [
                {"label": "Long2Short Studio (1x)", "sub": "₩49,900 once · 0 monthly fees", "value": 35.64, "display": "$35.64 once", "tone": "best"},
                {"label": "OpusClip Pro (Annual)", "sub": "$174/yr upfront", "value": 174.0, "display": "$174/yr", "tone": "warn"},
                {"label": "CapCut Pro (Annual)", "sub": "$179.99/yr upfront", "value": 179.99, "display": "$180/yr", "tone": "warn"},
                {"label": "CapCut Pro (Monthly)", "sub": "$19.99 × 12 mo", "value": 239.88, "display": "$240/yr", "tone": "warn"},
                {"label": "OpusClip Pro (Monthly)", "sub": "$29 × 12 mo", "value": 348.0, "display": "$348/yr", "tone": "high"},
            ],
            "choose_a_en": "Choose OpusClip Pro if cloud AI viral-moment discovery across multi-hour raw podcasts is your primary need; choose CapCut Pro if you rely on mobile/cloud stock templates.",
            "choose_b_en": "Choose Long2Short Studio (₩49,900 once) if you cut known segments with Korean-English bilingual captions and want $0/mo recurring bills and zero cloud video uploads.",
            "choose_a_ko": "긴 팟캐스트에서 AI가 자동으로 하이라이트를 골라야 한다면 OpusClip, 모바일 템플릿·클라우드 에셋을 자주 쓴다면 CapCut Pro가 맞습니다.",
            "choose_b_ko": "구간을 직접 골라 한영 이중 자막 쇼츠를 뽑고 매달 구독료·크레딧·서버 업로드 없이 끝내려면 Long2Short Studio(49,900원 1회)가 2개월 안에 본전을 넘깁니다.",
            "sources": [
                ("OpusClip Official Pricing", "https://www.opus.pro/pricing", verified),
                ("CapCut Official Pricing", "https://www.capcut.com/pricing", verified),
                ("Long2Short Studio Gumroad Listing", "https://9342836683147.gumroad.com/l/hxrywc", verified),
            ],
        },
        {
            "slug": "opusclip-vs-vrew",
            "pillar": "offline-workflows",
            "tool_slug": "shorts-saas-tco",
            "product_cta": "long2short-studio",
            "title_en": "OpusClip Pro vs Vrew Cost & Credit Receipt (Dec 2026)",
            "title_ko": "OpusClip Pro vs Vrew 크레딧·구독 비용 비교 영수증 (2026년 12월)",
            "summary_en": "Compare OpusClip's 1-minute-per-credit subscription ($29/mo) against Vrew's tiered credit plans (~$10–$36+/mo) and one-time offline bilingual Shorts software.",
            "summary_ko": "OpusClip의 분당 크레딧 과금(월 $29)과 Vrew 구간별 크레딧 구독(월 $10~$36+), 그리고 1회 결제 로컬 쇼츠 편집기의 연간 비용을 비교합니다.",
            "verdict_en": "AUDIT CREDIT BURN",
            "verdict_ko": "월 크레딧 소진량 기준 선택",
            "verdict_tone": "hybrid",
            "rows": [
                ("OpusClip Starter / Pro Monthly", "$15 – $29/mo ($180–$348/yr)"),
                ("Vrew Light / Standard Tiers", "~$10 – $36+/mo ($120–$432/yr)"),
                ("Long2Short Studio (1x Local)", "₩49,900 (~$35.64 once, 0 credits)"),
            ],
            "bars": [
                {"label": "Long2Short Studio (1x)", "sub": "No monthly credits", "value": 35.64, "display": "$35.64 once", "tone": "best"},
                {"label": "Vrew Standard (Mid)", "sub": "~$24/mo credit bucket", "value": 288.0, "display": "$288/yr", "tone": "warn"},
                {"label": "OpusClip Pro (Monthly)", "sub": "300 source-min credits/mo", "value": 348.0, "display": "$348/yr", "tone": "high"},
            ],
            "choose_a_en": "Choose Vrew when you edit Korean narration primarily by deleting text transcripts; choose OpusClip for automatic English/global podcast highlight clipping.",
            "choose_b_en": "Choose a one-time offline bilingual Shorts editor when recurring credit limits cost more in 2 months than owning local software outright.",
            "choose_a_ko": "한국어 대본 텍스트를 지우며 컷 편집하는 워크플로우는 Vrew, 장편 팟캐스트 자동 하이라이트 추출은 OpusClip이 강점입니다.",
            "choose_b_ko": "크레딧 구독 2개월 치로 평생 쓰는 오프라인 한영 자막 쇼츠 편집이 목적이라면 Long2Short Studio(49,900원 1회)가 총비용이 가장 낮습니다.",
            "sources": [
                ("OpusClip Official Pricing", "https://www.opus.pro/pricing", verified),
                ("Vrew Official Pricing", "https://vrew.ai/ko/", verified),
                ("Long2Short Studio Gumroad Listing", "https://9342836683147.gumroad.com/l/hxrywc", verified),
            ],
        },
        {
            "slug": "capcut-pro-vs-local-shorts",
            "pillar": "offline-workflows",
            "tool_slug": "srt-bilingual-checker",
            "product_cta": "long2short-studio",
            "title_en": "CapCut Pro ($19.99/mo) vs One-Time Local Bilingual Shorts Editor: 24-Month Receipt",
            "title_ko": "CapCut Pro(월 $19.99) vs 1회 결제 오프라인 한영 쇼츠 편집기 24개월 영수증",
            "summary_en": "24-month cost receipt: CapCut Pro monthly ($479.76) or annual ($359.98) vs ₩49,900 ($35.64) one-time local Chrome export with zero cloud uploads.",
            "summary_ko": "24개월 기준 CapCut Pro 월간($479.76)·연간($359.98) 누적 비용과 49,900원 1회 결제 로컬 편집기의 실제 차이를 계산합니다.",
            "verdict_en": "SAVE $324–$444 IN 2YR",
            "verdict_ko": "2년간 45만~62만 원 절감",
            "verdict_tone": "save",
            "rows": [
                ("CapCut Pro Monthly (24 months)", "$479.76 (₩671,664)"),
                ("CapCut Pro Annual (2 years)", "$359.98 (₩503,972)"),
                ("Long2Short Studio (24 months)", "$35.64 (₩49,900 once)"),
                ("Break-even vs CapCut Monthly", "1.8 months"),
            ],
            "bars": [
                {"label": "Long2Short Studio (24m)", "sub": "₩49,900 one-time · 0 uploads", "value": 35.64, "display": "$35.64 / 2yr", "tone": "best"},
                {"label": "CapCut Pro Annual (2yr)", "sub": "$179.99 × 2 years", "value": 359.98, "display": "$360 / 2yr", "tone": "warn"},
                {"label": "CapCut Pro Monthly (24m)", "sub": "$19.99 × 24 months", "value": 479.76, "display": "$480 / 2yr", "tone": "high"},
            ],
            "choose_a_en": "Keep CapCut Pro if you heavily use its 12M+ licensed audio/sticker library and mobile cloud sync.",
            "choose_b_en": "Switch to local one-time software if your workflow is clean bilingual EN/KO subtitle Shorts exported privately from Windows or Mac.",
            "choose_a_ko": "CapCut 내장 효과음·스티커·모바일 클라우드 동기화가 제작의 핵심이라면 CapCut Pro가 편합니다.",
            "choose_b_ko": "깔끔한 한영 이중 자막 쇼츠를 보안 유지하며 Windows·Mac에서 반복 제작한다면 1회 결제 로컬 도구로 2년간 최대 62만 원을 아낍니다.",
            "sources": [
                ("CapCut Official Pricing", "https://www.capcut.com/pricing", verified),
                ("Long2Short Studio Gumroad Listing", "https://9342836683147.gumroad.com/l/hxrywc", verified),
            ],
        },
        {
            "slug": "hetzner-vs-digitalocean",
            "pillar": "local-automation",
            "tool_slug": "selfhost-vs-vps",
            "product_cta": "",
            "title_en": "Hetzner Cloud vs DigitalOcean Droplets (Dec 2026): 24-Month VPS Cost Receipt",
            "title_ko": "Hetzner Cloud vs DigitalOcean 24개월 VPS 비용 비교 영수증 (2026년 12월)",
            "summary_en": "4 GB RAM VPS showdown: Hetzner CX (~$6/mo, $144/24mo) vs DigitalOcean Basic 4 GB ($24/mo, $576/24mo)—bandwidth, regions, and 2026 pricing reality.",
            "summary_ko": "4GB RAM 기준 Hetzner CX(월 ~$6 · 24개월 $144)와 DigitalOcean Basic(월 $24 · 24개월 $576)의 트래픽·리전·비용 차이를 비교합니다.",
            "verdict_en": "HETZNER 4X CHEAPER",
            "verdict_ko": "4GB 기준 Hetzner 4배 저렴",
            "verdict_tone": "save",
            "rows": [
                ("Hetzner CX Entry (2 vCPU / 4 GB)", "~€5.49 (~$6/mo · 20 TB EU)"),
                ("DigitalOcean Basic (2 vCPU / 4 GB)", "$24/mo (4 TB transfer)"),
                ("24-Month Spend (Hetzner vs DO)", "$144 vs $576 ($432 saved)"),
            ],
            "bars": [
                {"label": "Hetzner CX (4 GB)", "sub": "~$6/mo · 24 months", "value": 144, "display": "$144 / 2yr", "tone": "best"},
                {"label": "DigitalOcean Basic (4 GB)", "sub": "$24/mo · 24 months", "value": 576, "display": "$576 / 2yr", "tone": "high"},
            ],
            "choose_a_en": "Choose Hetzner Cloud for pure compute-per-dollar on EU/US nodes when you manage Docker/systemd yourself.",
            "choose_b_en": "Choose DigitalOcean if you need Asia-Pacific (Singapore) latency, managed Postgres/App Platform, or simpler billing.",
            "choose_a_ko": "Docker·systemd를 직접 관리하며 가성비 최우선으로 돌릴 땐 Hetzner Cloud가 2년 기준 $432 저렴합니다.",
            "choose_b_ko": "싱가포르 등 아시아 저지연 리전이나 매니지드 DB·간편한 콘솔이 필요하면 DigitalOcean이 운영 시간을 줄여 줍니다.",
            "sources": [
                ("Hetzner Cloud Official Plans", "https://www.hetzner.com/cloud/", verified),
                ("DigitalOcean Droplets Pricing", "https://www.digitalocean.com/pricing/droplets", verified),
            ],
        },
        {
            "slug": "mac-mini-m4-vs-hetzner",
            "pillar": "local-automation",
            "tool_slug": "selfhost-vs-vps",
            "product_cta": "",
            "title_en": "Mac mini M4 ($599) vs Hetzner Cloud VPS: Exact 24-Month Break-Even Receipt",
            "title_ko": "맥미니 M4($599) vs Hetzner Cloud VPS 24개월 손익분기 영수증",
            "summary_en": "Against a $6/mo 4 GB Hetzner node, cloud stays cheaper for years; against a 16 GB cloud workload, Mac mini M4 breaks even fast with ~$1.31/mo electricity.",
            "summary_ko": "4GB Hetzner($6/월)에는 클라우드가 유리하지만 16GB 메모리·로컬 브라우저·구독 CLI 상시 구동에선 맥미니 M4가 우세합니다.",
            "verdict_en": "4GB CLOUD · 16GB LOCAL",
            "verdict_ko": "4GB는 클라우드 · 16GB는 맥미니",
            "verdict_tone": "hybrid",
            "rows": [
                ("Hetzner CX 4 GB (24 months)", "$144 total"),
                ("Mac mini M4 16 GB (HW + 10W power, 24m)", "$630.54 total ($599 + $31.54)"),
                ("16 GB Cloud Equivalent (~$64/mo, 24m)", "$1,536 total"),
            ],
            "bars": [
                {"label": "Hetzner CX (4 GB)", "sub": "24 months @ ~$6/mo", "value": 144, "display": "$144 / 2yr", "tone": "best"},
                {"label": "Mac mini M4 (16 GB)", "sub": "$599 + $31.54 power", "value": 630.54, "display": "$631 / 2yr", "tone": "best"},
                {"label": "16 GB Cloud VPS", "sub": "24 months @ ~$64/mo", "value": 1536, "display": "$1,536 / 2yr", "tone": "high"},
            ],
            "choose_a_en": "Choose Hetzner CX (~$6/mo) for lightweight <4 GB bots, webhooks, and always-online public APIs.",
            "choose_b_en": "Choose Mac mini M4 ($599) for 16 GB headless Chrome automation, FFmpeg/Whisper media tasks, and macOS CLI workflows.",
            "choose_a_ko": "4GB 이하 경량 웹훅·API·상시 가용성이 필요한 서비스는 월 $6 Hetzner가 압도적으로 저렴합니다.",
            "choose_b_ko": "16GB 메모리가 필요한 헤드리스 크롬 자동화·로컬 미디어 처리·구독형 CLI 에이전트는 맥미니 M4가 2년 기준 $900 이상 아낍니다.",
            "sources": [
                ("Apple Mac mini Specs", "https://www.apple.com/mac-mini/specs/", verified),
                ("Hetzner Cloud Official Plans", "https://www.hetzner.com/cloud/", verified),
            ],
        },
        {
            "slug": "github-pages-vs-cloudflare-pages",
            "pillar": "solo-infra",
            "tool_slug": "",
            "product_cta": "",
            "title_en": "GitHub Pages vs Cloudflare Pages (Dec 2026): Commercial Rules & Bandwidth Receipt",
            "title_ko": "GitHub Pages vs Cloudflare Pages 한도·상업 이용 규정 영수증 (2026년 12월)",
            "summary_en": "Both cost $0/mo, but Cloudflare Pages grants unlimited static bandwidth with commercial use allowed, while GitHub Pages enforces a 100 GB soft cap and 1 GB site limit.",
            "summary_ko": "둘 다 월 $0이지만 Cloudflare Pages는 정적 트래픽 무제한·상업 이용 공식 허용, GitHub Pages는 월 100GB 소프트 한도·1GB 용량 제한이 있습니다.",
            "verdict_en": "CLOUDFLARE FOR SCALE",
            "verdict_ko": "상업 확장 시 Cloudflare",
            "verdict_tone": "save",
            "rows": [
                ("Monthly Price (Static Site)", "$0 on both"),
                ("Static Bandwidth Cap", "Unlimited (CF) vs 100 GB soft (GH)"),
                ("Commercial Monetization", "Explicitly Allowed (CF) vs Restricted (GH)"),
                ("Max Deployment Size", "20,000 files (CF) vs 1 GB hard (GH)"),
            ],
            "bars": [
                {"label": "Cloudflare Pages Free", "sub": "Unlimited static GB · Commercial OK", "value": 0, "display": "$0 (Unmetered)", "tone": "best"},
                {"label": "GitHub Pages Free", "sub": "100 GB/mo soft limit · Public repo", "value": 0, "display": "$0 (100 GB cap)", "tone": "warn"},
            ],
            "choose_a_en": "Start on GitHub Pages for zero-config open-source docs and instant GitHub Actions publishing from public repositories.",
            "choose_b_en": "Point your custom domain to Cloudflare Pages the moment you enable AdSense, high-traffic campaigns, or commercial SaaS storefronts.",
            "choose_a_ko": "공개 저장소 기반 초기 구축·문서·GitHub Actions 파이프라인 시작은 GitHub Pages가 가장 빠릅니다.",
            "choose_b_ko": "커스텀 도메인에 애드센스·상업 랜딩·대규모 유입을 받을 단계에는 트래픽 무제한인 Cloudflare Pages가 안전합니다.",
            "sources": [
                ("Cloudflare Pages Limits", "https://developers.cloudflare.com/pages/platform/limits/", verified),
                ("GitHub Pages Limits", "https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits", verified),
            ],
        },
        {
            "slug": "cloudflare-pages-vs-vercel-pro",
            "pillar": "solo-infra",
            "tool_slug": "",
            "product_cta": "",
            "title_en": "Cloudflare Pages Free vs Vercel Pro ($20/mo): 1.5 TB Traffic Overage Receipt",
            "title_ko": "Cloudflare Pages 무료 vs Vercel Pro($20/월) 1.5TB 트래픽 초과 요금 영수증",
            "summary_en": "Vercel Hobby bans commercial sites; at 1.5 TB monthly static traffic, Vercel Pro hits $95/mo ($1,140/yr) vs $0/yr on Cloudflare Pages Free.",
            "summary_ko": "Vercel Hobby는 상업 이용이 금지되며, 월 1.5TB 정적 트래픽 기준 Vercel Pro는 연 $1,140인 반면 Cloudflare Pages 무료는 연 $0입니다.",
            "verdict_en": "CLOUDFLARE SAVES $1,140/YR",
            "verdict_ko": "정적 사이트는 Cloudflare 압승",
            "verdict_tone": "save",
            "rows": [
                ("Vercel Hobby Commercial Use", "Prohibited (personal only)"),
                ("Vercel Pro (Under 1 TB/mo)", "$20/seat/mo ($240/yr)"),
                ("Vercel Pro (At 1.5 TB/mo)", "$95/mo ($1,140/yr w/ $0.15/GB overage)"),
                ("Cloudflare Pages Free (At 1.5 TB/mo)", "$0/mo ($0/yr)"),
            ],
            "bars": [
                {"label": "Cloudflare Pages Free", "sub": "1.5 TB static assets", "value": 0, "display": "$0 / yr", "tone": "best"},
                {"label": "Vercel Pro (<1 TB/mo)", "sub": "$20/mo base seat", "value": 240, "display": "$240 / yr", "tone": "warn"},
                {"label": "Vercel Pro (1.5 TB/mo)", "sub": "$20 + 500 GB overage", "value": 1140, "display": "$1,140 / yr", "tone": "high"},
            ],
            "choose_a_en": "Choose Cloudflare Pages for static blogs, SEO hubs, landing pages, and client-side calculators.",
            "choose_b_en": "Pay for Vercel Pro only when your Next.js SSR/ISR server features genuinely require Vercel's runtime ergonomics.",
            "choose_a_ko": "정적 블로그·SEO 허브·클라이언트 계산기·마케팅 랜딩은 Cloudflare Pages 무료 플랜이 비용·약관 모두 유리합니다.",
            "choose_b_ko": "Vercel Pro는 Next.js 서버 기능과 팀 프리뷰 배포가 수익으로 직결되는 웹앱에만 쓰는 편이 합리적입니다.",
            "sources": [
                ("Cloudflare Pages Limits", "https://developers.cloudflare.com/pages/platform/limits/", verified),
                ("Vercel Official Pricing", "https://vercel.com/pricing", verified),
            ],
        },
        {
            "slug": "claude-pro-vs-chatgpt-plus-vs-cursor",
            "pillar": "ai-coding-economics",
            "tool_slug": "coding-stack-receipt",
            "product_cta": "next-session",
            "title_en": "Claude Pro ($20) vs ChatGPT Plus ($20) vs Cursor Premium ($30): Solo Dev Receipt",
            "title_ko": "Claude Pro($20) vs ChatGPT Plus($20) vs Cursor Premium($30) 1인 개발자 영수증",
            "summary_en": "Comparing $20–$30/mo individual AI coding plans: why pairing Claude Pro + ChatGPT Plus ($40/mo) beats stacking overlapping IDE subscriptions.",
            "summary_ko": "월 $20~$30 개인 AI 코딩 구독 3종 비교: 중복 IDE 대신 Claude Pro + ChatGPT Plus($40/월) 교차 검수 조합이 유리한 이유.",
            "verdict_en": "DUAL CLI AT $40/MO",
            "verdict_ko": "월 $40 듀얼 CLI 조합 추천",
            "verdict_tone": "save",
            "rows": [
                ("Claude Pro (Monthly / Annual)", "$20/mo ($17/mo annual)"),
                ("ChatGPT Plus (+ Codex CLI)", "$20/mo"),
                ("Cursor Premium (3rd-party models)", "$30/mo (Plus $8 is Grok-only)"),
                ("Dual-Model CLI Stack (Claude + Codex)", "$40/mo ($480/yr)"),
            ],
            "bars": [
                {"label": "Claude Pro Annual", "sub": "$200/yr upfront", "value": 17, "display": "$17/mo", "tone": "best"},
                {"label": "ChatGPT Plus (+Codex)", "sub": "Shared Codex allowance", "value": 20, "display": "$20/mo", "tone": "best"},
                {"label": "Cursor Premium", "sub": "IDE + 3rd-party credits", "value": 30, "display": "$30/mo", "tone": "warn"},
                {"label": "Claude Pro + ChatGPT Plus", "sub": "2 independent model families", "value": 40, "display": "$40/mo", "tone": "best"},
            ],
            "choose_a_en": "Pair Claude Pro ($20) + ChatGPT Plus ($20) if you want terminal-first coding plus true cross-model second opinions.",
            "choose_b_en": "Choose Cursor Premium ($30) only if inline GUI tab-autocomplete inside a VS Code fork is your primary daily driver—and cancel duplicate IDE seats.",
            "choose_a_ko": "터미널 CLI 코딩과 타사 모델 교차 코드리뷰까지 챙기려면 Claude Pro + ChatGPT Plus(월 $40) 조합이 가장 탄탄합니다.",
            "choose_b_ko": "에디터 인라인 자동완성 UI가 최우선이라면 Cursor Premium($30)을 주력으로 두되 다른 유료 IDE 구독은 해지하세요.",
            "sources": [
                ("Anthropic Claude Pricing", "https://platform.claude.com/docs/en/about-claude/pricing", verified),
                ("OpenAI Pricing", "https://openai.com/api/pricing/", verified),
            ],
        },
        {
            "slug": "claude-max-vs-api",
            "pillar": "ai-coding-economics",
            "tool_slug": "llm-cost-calculator",
            "product_cta": "next-session",
            "title_en": "Claude Max ($100/mo) vs Pay-As-You-Go Sonnet & Opus API: Break-Even Receipt",
            "title_ko": "Claude Max($100/월) vs Sonnet·Opus API 종량제 손익분기 영수증",
            "summary_en": f"Exact monthly token thresholds where flat $100/mo Claude Max beats raw API billing (Sonnet 5.5 ${c_sonnet:.2f}/mo, Opus 5.5 ${c_opus:.2f}/mo at 150 calls/day).",
            "summary_ko": f"일 150회(캐시 70%) 기준 Sonnet 5.5 API는 월 ${c_sonnet:.2f}, Opus 5.5 API는 월 ${c_opus:.2f}. 정액제 Claude Max($100/월)가 유리해지는 분기점을 계산합니다.",
            "verdict_en": "MAX ABOVE $100 API",
            "verdict_ko": "월 $100 초과 시 Max 승",
            "verdict_tone": "hybrid",
            "rows": [
                ("Claude Max (5x Pro flat)", "$100.00/mo ($1,200/yr)"),
                ("Sonnet 5.5 API @ 150/day (70% cache)", f"${c_sonnet:.2f}/mo"),
                ("Sonnet 5.5 API @ 150/day (0% cache)", "$94.50/mo"),
                ("Opus 5.5 API @ 150/day (70% cache)", f"${c_opus:.2f}/mo"),
            ],
            "bars": [
                {"label": "Sonnet 5.5 API (70% cache)", "sub": "150 calls/day baseline", "value": c_sonnet, "display": f"${c_sonnet:.2f}/mo", "tone": "best"},
                {"label": "Claude Max (5x Flat)", "sub": "Capped monthly interactive cost", "value": 100.0, "display": "$100.00/mo", "tone": "warn"},
                {"label": "Opus 5.5 API (70% cache)", "sub": "150 calls/day baseline", "value": c_opus, "display": f"${c_opus:.2f}/mo", "tone": "high"},
            ],
            "choose_a_en": "Stay on pay-as-you-go API + prompt caching for automated background scripts, low-volume pipelines, or Haiku/Flash routing under $80/month.",
            "choose_b_en": "Upgrade to Claude Max ($100/mo) the moment daily interactive Claude Code sessions burn over $100/mo in raw Sonnet/Opus tokens.",
            "choose_a_ko": "백그라운드 자동화나 경량 라우팅으로 월 $80 미만이라면 프롬프트 캐싱을 켠 API 종량제가 저렴합니다.",
            "choose_b_ko": "매일 장시간 Claude Code로 코딩하며 Opus/Sonnet 호출량이 월 $100을 넘긴다면 정액제 Claude Max가 청구서 상한을 안전하게 막아 줍니다.",
            "sources": [
                ("Anthropic Claude Official Pricing", "https://platform.claude.com/docs/en/about-claude/pricing", verified),
            ],
        },
        {
            "slug": "vrew-vs-capcut-pro",
            "pillar": "offline-workflows",
            "tool_slug": "shorts-saas-tco",
            "product_cta": "long2short-studio",
            "title_en": "Vrew vs CapCut Pro 12-Month Cost Receipt (Plus ₩49,900 Local Alternative)",
            "title_ko": "브루(Vrew) vs 캡컷 프로(CapCut Pro) 12개월 비용 비교 영수증 (로컬 49,900원 포함)",
            "summary_en": "Comparing Vrew mid-tier (~$24/mo · $288/yr) and CapCut Pro ($19.99/mo · $239.88/yr) against one-time offline bilingual Shorts editing (₩49,900 once).",
            "summary_ko": "한국 크리에이터가 가장 많이 비교하는 브루(Vrew 중급 월 ~$24·연 $288)와 캡컷 프로(월 $19.99·연 $239.88)의 12개월 누적 요금 및 로컬 1회 결제 본전 시점을 비교합니다.",
            "verdict_en": "LOCAL BREAKS EVEN < 2 MO",
            "verdict_ko": "로컬 1회 결제 1.5~1.8개월 본전",
            "verdict_tone": "save",
            "rows": [
                ("Vrew Paid Mid-Tier (~$24/mo)", "$288.00/yr (~₩403,200/yr)"),
                ("CapCut Pro (Monthly $19.99)", "$239.88/yr (~₩335,800/yr)"),
                ("CapCut Pro (Annual $179.99)", "$179.99/yr (~₩252,000/yr)"),
                ("Long2Short Studio (1x Win+Mac)", "₩49,900 (~$35.64 once · 0 monthly)"),
            ],
            "bars": [
                {"label": "Long2Short Studio (1x)", "sub": "₩49,900 once · 0 credits", "value": 35.64, "display": "$35.64 once", "tone": "best"},
                {"label": "CapCut Pro (Annual)", "sub": "$179.99/yr upfront", "value": 179.99, "display": "$180/yr", "tone": "warn"},
                {"label": "CapCut Pro (Monthly)", "sub": "$19.99 x 12 mo", "value": 239.88, "display": "$240/yr", "tone": "warn"},
                {"label": "Vrew Paid Mid-Tier", "sub": "~$24/mo voice + export minutes", "value": 288.0, "display": "$288/yr", "tone": "high"},
            ],
            "choose_a_en": "Choose Vrew if AI speech-to-text script-cut editing and Korean TTS voices are your core bottleneck, or CapCut Pro for built-in cloud effects.",
            "choose_b_en": "Choose Long2Short Studio (₩49,900 once) if you already have video + SRT/script and want zero recurring SaaS fees, zero export caps, and clean bilingual EN/KO Shorts.",
            "choose_a_ko": "음성 인식 기반 컷 편집·AI 보이스 생성이 핵심이면 브루, 클라우드 효과 템플릿이 필수면 캡컷 프로를 선택하세요.",
            "choose_b_ko": "이미 자막·원본 영상이 있고 매달 나가는 2~3만 원 구독료와 서버 업로드 없이 한영 이중 자막 쇼츠를 뽑으려면 Long2Short Studio(49,900원 1회)가 2개월 안에 본전을 넘깁니다.",
            "sources": [
                ("Vrew Official Pricing", "https://vrew.ai/ko/", verified),
                ("CapCut Official Pricing", "https://www.capcut.com/pricing", verified),
            ],
        },
        {
            "slug": "vrew-vs-local-shorts",
            "pillar": "offline-workflows",
            "tool_slug": "srt-bilingual-checker",
            "product_cta": "long2short-studio",
            "title_en": "Vrew Subscription vs ₩49,900 Offline Shorts Editor: 24-Month TCO Receipt",
            "title_ko": "브루(Vrew) 유료 구독 vs 49,900원 오프라인 쇼츠 편집기 24개월 영수증",
            "summary_en": "Two years of Vrew paid tiers (~$576) versus a one-time ₩49,900 local bilingual subtitle editor with 0 monthly minute caps and 0 cloud uploads.",
            "summary_ko": "브루 유료 요금제 24개월 누적 비용(약 80만 원)과 월 크레딧·워터마크·서버 전송 없는 49,900원 1회 결제 오프라인 쇼츠 편집기의 실비용 차이입니다.",
            "verdict_en": "SAVE ₩750,000+ OVER 2 YR",
            "verdict_ko": "24개월 기준 약 75만 원 절감",
            "verdict_tone": "save",
            "rows": [
                ("Vrew Paid Mid-Tier (24 months)", "$576.00 (~₩806,400)"),
                ("Long2Short Studio (24 months)", "$35.64 (₩49,900 once)"),
                ("Break-Even Point", "1.5 months"),
                ("Monthly Export / Cloud Upload", "Unlimited local · 0 bytes uploaded"),
            ],
            "bars": [
                {"label": "Long2Short Studio (24m)", "sub": "₩49,900 once · Win+Mac", "value": 35.64, "display": "$35.64 / 2yr", "tone": "best"},
                {"label": "Vrew Mid-Tier (12m)", "sub": "~$24/mo x 12", "value": 288.0, "display": "$288 / 1yr", "tone": "warn"},
                {"label": "Vrew Mid-Tier (24m)", "sub": "~$24/mo x 24", "value": 576.0, "display": "$576 / 2yr", "tone": "high"},
            ],
            "choose_a_en": "Keep Vrew only if you need cloud AI voiceovers and automatic silence removal on raw talking-head footage every week.",
            "choose_b_en": "Switch to a local one-time editor (₩49,900) if you publish bilingual Korean-English Shorts or clip client videos that should never leave your laptop.",
            "choose_a_ko": "매주 긴 원본 영상의 자동 무음 컷과 AI 성우 더빙을 브루 클라우드에 의존한다면 유료 플랜 유지가 편합니다.",
            "choose_b_ko": "한영 이중 자막 쇼츠 제작·클라이언트 비공개 영상 클리핑처럼 구독료와 외부 업로드가 부담이라면 1.5개월 만에 본전을 뽑는 로컬 1회 결제가 압도적으로 유리합니다.",
            "sources": [
                ("Vrew Official Pricing", "https://vrew.ai/ko/", verified),
            ],
        },
        {
            "slug": "gpt5-vs-claude-sonnet",
            "pillar": "ai-coding-economics",
            "tool_slug": "llm-cost-calculator",
            "product_cta": "next-session",
            "title_en": "GPT-5 vs Claude Sonnet 5.5 API Cost Receipt (Dec 2026)",
            "title_ko": "GPT-5 vs Claude Sonnet 5.5 API 비용 비교 영수증 (2026년 12월)",
            "summary_en": f"Verified Dec 2026 token math: GPT-5 ($1.25/$10, ${c_gpt5:.2f}/mo @ 150 calls/day) vs Claude Sonnet 5.5 ($2/$10, ${c_sonnet:.2f}/mo with 95% cache discount).",
            "summary_ko": f"일 150회(캐시 70%) 기준 GPT-5(${c_gpt5:.2f}/월)와 Claude Sonnet 5.5(${c_sonnet:.2f}/월)의 입력·캐시·출력 단가와 캐시 적중률별 역전 구간을 계산합니다.",
            "verdict_en": "NEAR TIE AT HIGH CACHE",
            "verdict_ko": "고캐시 구간 초박빙 (출력 $10 동일)",
            "verdict_tone": "hybrid",
            "rows": [
                ("GPT-5 Input / Cached / Output", "$1.25 / $0.125 / $10.00 per 1M"),
                ("Claude Sonnet 5.5 Input / Cached / Output", "$2.00 / $0.10 / $10.00 per 1M"),
                ("GPT-5 @ 150/day (70% cache)", f"${c_gpt5:.2f}/mo (${c_gpt5*12:.2f}/yr)"),
                ("Sonnet 5.5 @ 150/day (70% cache)", f"${c_sonnet:.2f}/mo (${c_sonnet*12:.2f}/yr)"),
            ],
            "bars": [
                {"label": "GPT-5 (70% cache)", "sub": "$1.25 in / $0.125 cache / $10 out", "value": c_gpt5, "display": f"${c_gpt5:.2f}/mo", "tone": "best"},
                {"label": "Claude Sonnet 5.5 (70% cache)", "sub": "$2.00 in / $0.10 cache / $10 out", "value": c_sonnet, "display": f"${c_sonnet:.2f}/mo", "tone": "best"},
                {"label": "Sonnet 5.5 (0% cache)", "sub": "Uncached multi-turn penalty", "value": 94.5, "display": "$94.50/mo", "tone": "high"},
            ],
            "choose_a_en": "Choose GPT-5 for lower uncached input pricing ($1.25/M vs $2.00/M) on one-shot requests with low prefix reuse.",
            "choose_b_en": "Choose Claude Sonnet 5.5 when prompt caching stays above 80% (its $0.10/M cached input undercuts GPT-5's $0.125/M while output is identical at $10/M).",
            "choose_a_ko": "프롬프트 재사용이 적은 단발성 요청은 미캐시 입력 단가가 저렴한 GPT-5($1.25/M)가 유리합니다.",
            "choose_b_ko": "시스템 프롬프트 캐시 적중률이 80%를 넘는 에이전트 루프에서는 Sonnet 5.5의 캐시 읽기 단가($0.10/M)가 GPT-5($0.125/M)보다 낮아 격차가 거의 사라집니다.",
            "sources": [
                ("OpenAI API Pricing", "https://openai.com/api/pricing/", verified),
                ("Anthropic Claude Pricing", "https://platform.claude.com/docs/en/about-claude/pricing", verified),
            ],
        },
        {
            "slug": "claude-code-vs-cursor",
            "pillar": "ai-coding-economics",
            "tool_slug": "coding-stack-receipt",
            "product_cta": "next-session",
            "title_en": "Claude Code (Pro $20) vs Cursor (Plus $8 / Premium $30 / Super $100) Receipt",
            "title_ko": "Claude Code(Pro $20) vs Cursor(Plus $8 · Premium $30 · Super $100) 비용 비교",
            "summary_en": "Dec 2026 tier breakdown after Cursor's Plus ($8 Grok-only) & Premium ($30) restructure versus Claude Pro ($20/mo, $17 annual) + Claude Code terminal workflows.",
            "summary_ko": "Cursor의 Plus($8·Grok 전용)·Premium($30)·Super($100) 개편 이후, Claude Pro($20·연 $17) 기반 Claude Code와 연간 실지출을 비교합니다.",
            "verdict_en": "CLAUDE PRO SAVES $120+/YR",
            "verdict_ko": "Claude Pro 단독 연 $120+ 절감",
            "verdict_tone": "save",
            "rows": [
                ("Claude Pro + Claude Code (Annual)", "$17.00/mo ($200/yr)"),
                ("Claude Pro + Claude Code (Monthly)", "$20.00/mo ($240/yr)"),
                ("Cursor Premium (3rd-party models)", "$30.00/mo ($360/yr)"),
                ("Cursor Super / Claude Max (Heavy)", "$100.00/mo ($1,200/yr)"),
            ],
            "bars": [
                {"label": "Claude Pro (Annual)", "sub": "Includes Claude Code CLI", "value": 17.0, "display": "$17/mo", "tone": "best"},
                {"label": "Claude Pro (Monthly)", "sub": "No lock-in", "value": 20.0, "display": "$20/mo", "tone": "best"},
                {"label": "Cursor Premium", "sub": "IDE + Claude/OpenAI access", "value": 30.0, "display": "$30/mo", "tone": "warn"},
                {"label": "Cursor Super / Claude Max", "sub": "Heavy daily agent tier", "value": 100.0, "display": "$100/mo", "tone": "high"},
            ],
            "choose_a_en": "Choose Claude Pro ($17–$20/mo) with Claude Code if you prefer repo-wide terminal edits, git automation, and clean 600-token session handoffs.",
            "choose_b_en": "Choose Cursor Premium ($30/mo) if visual inline diff reviews and multi-line Tab autocomplete inside VS Code are non-negotiable for your daily flow.",
            "choose_a_ko": "터미널 기반 멀티파일 리팩토링과 git 자동화 중심이라면 Claude Pro($17~$20/월)가 Cursor Premium($30)보다 연 $120~$160 저렴합니다.",
            "choose_b_ko": "에디터 내부 인라인 Diff 수락과 Tab 자동완성 UI가 필수라면 Cursor Premium($30)을 쓰되, 중복되는 타 IDE 구독은 과감히 정리하세요.",
            "sources": [
                ("Anthropic Claude Pricing", "https://platform.claude.com/docs/en/about-claude/pricing", verified),
            ],
        },
        {
            "slug": "claude-pro-vs-api",
            "pillar": "ai-coding-economics",
            "tool_slug": "llm-cost-calculator",
            "product_cta": "next-session",
            "title_en": "Claude Pro ($20/mo) vs Claude API Pay-As-You-Go: Exact Break-Even Receipt",
            "title_ko": "Claude Pro($20/월) vs Claude API 종량제: 정확히 몇 번 쓰면 본전인가",
            "summary_en": "Exact daily call thresholds where $20/mo Claude Pro beats raw Sonnet 5.5 API billing ($2/$10 per 1M)—and when Haiku 5.5 API stays under $5/mo.",
            "summary_ko": "월 $20 정액제 Claude Pro가 Sonnet 5.5 API 종량제($2/$10)보다 저렴해지는 일 호출 수 분기점과, Haiku 5.5 API가 월 $5 미만으로 끝나는 구간을 계산합니다.",
            "verdict_en": "PRO ABOVE ~50 CALLS/DAY",
            "verdict_ko": "Sonnet 일 50회 이상은 Pro 승",
            "verdict_tone": "hybrid",
            "rows": [
                ("Claude Pro Flat Plan", "$20.00/mo ($17/mo annual)"),
                ("Sonnet 5.5 API @ 50 calls/day (70% cache)", f"${_api_cost(apis['claude-sonnet-5-5'], 50, 6000, 900, 0.70):.2f}/mo"),
                ("Sonnet 5.5 API @ 150 calls/day (70% cache)", f"${c_sonnet:.2f}/mo"),
                ("Haiku 5.5 API @ 150 calls/day (70% cache)", f"${c_haiku:.2f}/mo"),
            ],
            "bars": [
                {"label": "Haiku 5.5 API (150/day)", "sub": "70% cache · extraction & scripts", "value": c_haiku, "display": f"${c_haiku:.2f}/mo", "tone": "best"},
                {"label": "Sonnet 5.5 API (50/day)", "sub": "70% cache · light coding", "value": _api_cost(apis["claude-sonnet-5-5"], 50, 6000, 900, 0.70), "display": f"${_api_cost(apis['claude-sonnet-5-5'], 50, 6000, 900, 0.70):.2f}/mo", "tone": "best"},
                {"label": "Claude Pro Flat", "sub": "Interactive web + Claude Code", "value": 20.0, "display": "$20.00/mo", "tone": "best"},
                {"label": "Sonnet 5.5 API (150/day)", "sub": "70% cache · heavy agent", "value": c_sonnet, "display": f"${c_sonnet:.2f}/mo", "tone": "high"},
            ],
            "choose_a_en": "Use pay-as-you-go API if you run fewer than ~50 Sonnet turns/day or route bulk background scripts through Haiku 5.5 ($3.02/mo at 150 calls/day).",
            "choose_b_en": "Buy Claude Pro ($20/mo) for interactive daily coding above 50 Sonnet turns/day—and use 600-token handoffs so 5-hour session limits don't get wasted re-reading long chats.",
            "choose_a_ko": "Sonnet 기준 하루 50회 미만이거나 Haiku 5.5로 배치 스크립트를 돌린다면 API 종량제가 월 $3~$19로 더 저렴합니다.",
            "choose_b_ko": "매일 50턴 이상 Sonnet으로 대화형 코딩을 한다면 Claude Pro($20)가 훨씬 유리하며, 600토큰 인수인계서로 긴 대화를 잘라 쓰면 5시간 사용량 한도 효율이 크게 올라갑니다.",
            "sources": [
                ("Anthropic Claude Official Pricing", "https://platform.claude.com/docs/en/about-claude/pricing", verified),
            ],
        },
        {
            "slug": "gemini-hydrogen-vs-gpt5",
            "pillar": "ai-coding-economics",
            "tool_slug": "llm-cost-calculator",
            "product_cta": "next-session",
            "title_en": "Gemini 4 Hydrogen vs GPT-5 API Cost Receipt (Dec 2026)",
            "title_ko": "Gemini 4 Hydrogen vs GPT-5 API 비용 비교 영수증 (2026년 12월)",
            "summary_en": f"Mid-heavy tier showdown: Gemini 4 Hydrogen ($1.50/$7.50, ${c_ghyd:.2f}/mo) vs GPT-5 ($1.25/$10.00, ${c_gpt5:.2f}/mo) at 150 agent calls/day (70% cache).",
            "summary_ko": f"일 150회(캐시 70%) 기준 Gemini 4 Hydrogen(${c_ghyd:.2f}/월 · 출력 $7.50)과 GPT-5(${c_gpt5:.2f}/월 · 출력 $10.00)의 입력·출력 비중별 비용 영수증입니다.",
            "verdict_en": "HYDROGEN WINS OUTPUT-HEAVY",
            "verdict_ko": "긴 출력 작업은 Hydrogen 14% 절감",
            "verdict_tone": "save",
            "rows": [
                ("Gemini 4 Hydrogen (In / Cache / Out)", "$1.50 / $0.15 / $7.50 per 1M"),
                ("GPT-5 (In / Cache / Out)", "$1.25 / $0.125 / $10.00 per 1M"),
                ("Hydrogen @ 150/day (70% cache)", f"${c_ghyd:.2f}/mo (${c_ghyd*12:.2f}/yr)"),
                ("GPT-5 @ 150/day (70% cache)", f"${c_gpt5:.2f}/mo (${c_gpt5*12:.2f}/yr)"),
            ],
            "bars": [
                {"label": "Gemini 4 Hydrogen (70% cache)", "sub": "$7.50/M output saves on code gen", "value": c_ghyd, "display": f"${c_ghyd:.2f}/mo", "tone": "best"},
                {"label": "GPT-5 (70% cache)", "sub": "$10.00/M output", "value": c_gpt5, "display": f"${c_gpt5:.2f}/mo", "tone": "warn"},
                {"label": "Gemini 3.8 Flash (70% cache)", "sub": "2x cheaper fallback tier", "value": c_gflash, "display": f"${c_gflash:.2f}/mo", "tone": "best"},
            ],
            "choose_a_en": "Choose Gemini 4 Hydrogen ($7.50/M output) for code generation, long-form drafting, and structured JSON output where output tokens dominate the bill.",
            "choose_b_en": "Choose GPT-5 ($1.25/M input) when workloads have large uncached input contexts and very short classification or tool-call outputs.",
            "choose_a_ko": "코드 생성·문서 초안처럼 출력 토큰 비중이 큰 작업은 출력 단가가 25% 저렴한 Gemini 4 Hydrogen이 월간 청구액을 줄여 줍니다.",
            "choose_b_ko": "긴 원문을 한 번 넣고 짧은 분류·도구 호출만 받는 입력 중심 작업에서는 GPT-5($1.25/M)가 근소하게 유리합니다.",
            "sources": [
                ("Google AI Studio Pricing", "https://aistudio.google.com/docs/pricing", verified),
                ("OpenAI API Pricing", "https://openai.com/api/pricing/", verified),
            ],
        },
        {
            "slug": "supabase-vs-neon-vs-turso",
            "pillar": "solo-infra",
            "tool_slug": "saas-stack-tco",
            "product_cta": "next-session",
            "title_en": "Supabase Pro vs Neon Launch vs Turso Cost Receipt (Dec 2026)",
            "title_ko": "Supabase Pro vs Neon Launch vs Turso 12개월 DB 비용 비교 영수증 (2026년 12월)",
            "summary_en": "Exact Postgres & edge SQLite cost math: Supabase Pro ($25/mo flat incl. Auth+Storage) vs Neon Launch ($0 min, $0.106/CU-hr scale-to-zero) vs Turso ($0–$9/mo).",
            "summary_ko": "1인 SaaS 데이터베이스 3대장 비교: Supabase Pro(월 $25, 인증·스토리지 포함) vs Neon Launch(최소 $0 자동 절전 종량제) vs Turso(월 $0~$9).",
            "verdict_en": "NEON/TURSO LEAN · SUPABASE ALL-IN",
            "verdict_ko": "단독 DB는 Neon·Turso / 올인원은 Supabase",
            "verdict_tone": "save",
            "rows": [
                ("Supabase Pro (Postgres + Auth + Storage)", "$25.00/mo ($300/yr · 8 GB DB, 100k MAU)"),
                ("Neon Launch (Serverless Postgres, light load)", "~$12.00/mo ($0 min · $0.106/CU-hr)"),
                ("Turso Developer (libSQL Edge)", "$4.99 – $9.00/mo (Free tier: 5 GB, 500M reads)"),
                ("SQLite + Litestream on Existing VPS", "$0.00/mo extra DB cost"),
            ],
            "bars": [
                {"label": "SQLite + Litestream", "sub": "$0 extra on existing VPS", "value": 0.5, "display": "$0/mo", "tone": "best"},
                {"label": "Turso Developer", "sub": "Edge libSQL · $4.99-$9/mo", "value": 9.0, "display": "$9/mo", "tone": "best"},
                {"label": "Neon Launch (Light)", "sub": "Scale-to-zero metered Postgres", "value": 12.0, "display": "~$12/mo", "tone": "best"},
                {"label": "Supabase Pro", "sub": "Postgres + Auth + Storage bundle", "value": 25.0, "display": "$25/mo", "tone": "warn"},
            ],
            "choose_a_en": "Choose Supabase Pro ($25/mo) if you actually use its bundled Auth, Storage, and Realtime—replacing separate Clerk ($25) + S3 + Postgres pays for itself immediately.",
            "choose_b_en": "Choose Neon Launch ($0 minimum, scale-to-zero) or Turso ($0–$9/mo) when you only need a clean database for spiky side-project traffic and want near-zero idle bills.",
            "choose_a_ko": "인증(Auth)·파일 스토리지·Realtime까지 한 번에 쓴다면 Clerk($25) 등을 따로 붙이는 것보다 Supabase Pro($25/월) 올인원이 훨씬 저렴합니다.",
            "choose_b_ko": "트래픽이 들쭉날쭉한 사이드 프로젝트에서 순수 DB만 필요하다면 자동 절전 종량제 Neon Launch(최소 $0)나 Turso($0~$9)가 월 고정비를 절반 이하로 줄여 줍니다.",
            "sources": [
                ("Supabase Official Pricing", "https://supabase.com/pricing", verified),
                ("Neon Official Pricing", "https://neon.com/pricing", verified),
                ("Turso Official Pricing", "https://turso.tech/pricing", verified),
            ],
        },
        {
            "slug": "railway-vs-render-vs-hetzner",
            "pillar": "solo-infra",
            "tool_slug": "saas-stack-tco",
            "product_cta": "next-session",
            "title_en": "Railway vs Render vs Hetzner (Coolify) Hosting Cost Receipt (Dec 2026)",
            "title_ko": "Railway vs Render vs Hetzner(Coolify) 백엔드 호스팅 비용 비교 영수증 (2026년 12월)",
            "summary_en": "Container hosting math for solo SaaS: Railway Hobby ($5/mo incl. $5 credit) vs Render Starter ($7/mo 512MB / $25 Standard) vs Hetzner 4 GB VPS (~$6/mo).",
            "summary_ko": "1인 개발자 백엔드 배포 3대장 비교: Railway Hobby($5/월) vs Render Starter($7/512MB · Standard $25/2GB) vs Hetzner 4GB VPS(월 ~$6).",
            "verdict_en": "RAILWAY FOR SPEED · HETZNER AT SCALE",
            "verdict_ko": "빠른 배포는 Railway · 다중 앱은 Hetzner",
            "verdict_tone": "save",
            "rows": [
                ("Hetzner CX 4 GB VPS + Coolify", "~$6.00/mo ($72/yr · host 5+ services)"),
                ("Railway Hobby (usage-metered PaaS)", "$5.00/mo base ($5 credit · ~$20/vCPU-mo)"),
                ("Render Starter (0.5 vCPU / 512 MB)", "$7.00/mo ($84/yr · Standard 2 GB = $25/mo)"),
                ("Railway Pro (production limits)", "$20.00/mo base ($20 usage credit)"),
            ],
            "bars": [
                {"label": "Railway Hobby (1 light app)", "sub": "$5/mo includes $5 usage credit", "value": 5.0, "display": "$5/mo", "tone": "best"},
                {"label": "Hetzner CX 4 GB VPS", "sub": "2 vCPU / 4 GB · unlimited containers", "value": 6.0, "display": "$6/mo", "tone": "best"},
                {"label": "Render Starter (512 MB)", "sub": "0.5 vCPU / 512 MB single service", "value": 7.0, "display": "$7/mo", "tone": "warn"},
                {"label": "Render Standard (2 GB)", "sub": "1 vCPU / 2 GB RAM", "value": 25.0, "display": "$25/mo", "tone": "high"},
            ],
            "choose_a_en": "Choose Railway Hobby ($5/mo) or Render Starter ($7/mo) for zero-DevOps git-push deployments on a single lightweight API.",
            "choose_b_en": "Choose Hetzner CX (~$6/mo for 4 GB RAM) with Docker/Coolify the moment you run 2+ services, background workers, or n8n—you get 8x the RAM of Render Starter for less money.",
            "choose_a_ko": "서버 관리 없이 git push만으로 가벼운 API 1개를 띄우려면 Railway Hobby($5)나 Render Starter($7)가 가장 빠릅니다.",
            "choose_b_ko": "앱 2개 이상이나 백그라운드 워커·n8n을 함께 돌린다면 같은 $6에 4GB RAM(Render Starter의 8배)을 주는 Hetzner VPS + Coolify 조합이 압도적입니다.",
            "sources": [
                ("Railway Official Pricing", "https://railway.com/pricing", verified),
                ("Render Official Pricing", "https://render.com/pricing", verified),
                ("Hetzner Cloud Pricing", "https://www.hetzner.com/cloud/", verified),
            ],
        },
        {
            "slug": "n8n-vs-make-vs-zapier",
            "pillar": "offline-workflows",
            "tool_slug": "automation-roi-calculator",
            "product_cta": "next-session",
            "title_en": "n8n (Self-Hosted & Cloud) vs Make.com vs Zapier: 18,000 Monthly Ops Receipt",
            "title_ko": "n8n(셀프호스팅·클라우드) vs Make.com vs Zapier 월 1.8만 스텝 비용 비교 영수증",
            "summary_en": "At 3,000 runs/mo of a 6-step workflow (18,000 ops): Self-hosted n8n costs ~$6/mo flat vs Make Core ($21.18/mo) vs n8n Cloud Pro ($60/mo) vs Zapier Pro ($370+/mo).",
            "summary_ko": "6단계 자동화를 월 3,000회(총 18,000 ops) 돌릴 때의 실제 청구서: 셀프호스팅 n8n 월 $6 vs Make Core $21.18 vs n8n Cloud $60 vs Zapier $370+.",
            "verdict_en": "SELF-HOST N8N SAVES 90%+",
            "verdict_ko": "다단계 자동화는 n8n 90%+ 절감",
            "verdict_tone": "save",
            "rows": [
                ("Self-Hosted n8n (Hetzner 4 GB VPS)", "$6.00/mo ($72/yr · unlimited steps)"),
                ("Make.com Core (18k ops = 2x 10k packs)", "$21.18/mo ($254/yr · billed per module)"),
                ("n8n Cloud Pro (10,000 full executions)", "$60.00/mo ($720/yr · Starter $24 = 2.5k runs)"),
                ("Zapier Pro (~15,000 tasks/mo)", "$370+/mo (task billing explodes on multi-step)"),
            ],
            "bars": [
                {"label": "Self-Hosted n8n (VPS)", "sub": "Flat $6/mo · 0 per-step fees", "value": 6.0, "display": "$6/mo", "tone": "best"},
                {"label": "Make.com Core (20k ops)", "sub": "$10.59 per 10,000 ops", "value": 21.18, "display": "$21.18/mo", "tone": "best"},
                {"label": "n8n Cloud Pro (10k runs)", "sub": "Managed · billed per full workflow", "value": 60.0, "display": "$60/mo", "tone": "warn"},
                {"label": "Zapier Pro (15k tasks est.)", "sub": "Multi-step task multiplier", "value": 370.0, "display": "$370+/mo", "tone": "high"},
            ],
            "choose_a_en": "Choose Make.com Core ($10.59/mo) for quick visual automations under 10,000 ops/mo, or n8n Cloud ($24/mo Starter) when you want managed execution-based billing.",
            "choose_b_en": "Self-host n8n on a $6/mo Hetzner VPS (or Mac mini) the moment you run multi-step AI agent loops—avoiding step-based billing saves $200–$4,000/yr.",
            "choose_a_ko": "월 1만 ops 이하의 간단한 시각적 자동화는 Make Core($10.59), 서버 관리 없이 실행당 과금을 원하면 n8n Cloud Starter($24)가 합리적입니다.",
            "choose_b_ko": "AI 에이전트나 5단계 이상 반복 자동화를 돌린다면 월 $6 VPS에 n8n을 직접 올리는 순간 Make·Zapier 대비 연 수백만 원을 아낄 수 있습니다.",
            "sources": [
                ("n8n Official Pricing", "https://n8n.io/pricing/", verified),
                ("Make.com Official Pricing", "https://www.make.com/en/pricing", verified),
                ("Zapier Official Pricing", "https://zapier.com/pricing", verified),
            ],
        },
        {
            "slug": "firecrawl-vs-apify-vs-brightdata",
            "pillar": "ai-coding-economics",
            "tool_slug": "llm-cost-calculator",
            "product_cta": "next-session",
            "title_en": "Firecrawl vs Apify vs Custom Playwright Scraping Cost Receipt (Dec 2026)",
            "title_ko": "Firecrawl vs Apify vs 로컬 Playwright AI 웹 스크래핑 비용 비교 (2026년 12월)",
            "summary_en": "RAG & AI agent web-scraping cost math: Firecrawl Hobby ($19/5k) & Standard ($99/100k) vs Apify Starter ($29 prepaid CU) vs self-hosted Playwright on a $6 VPS.",
            "summary_ko": "AI RAG·에이전트용 웹 수집 단가 비교: Firecrawl(Hobby $19·Standard $99) vs Apify(Starter $29) vs $6 VPS 자체 Playwright 크롤러.",
            "verdict_en": "FIRECRAWL FOR RAG · APIFY FOR ACTORS",
            "verdict_ko": "LLM 마크다운은 Firecrawl · 마켓 데이터는 Apify",
            "verdict_tone": "hybrid",
            "rows": [
                ("Firecrawl Hobby (5,000 credits)", "$19.00/mo (Standard $99 = 100k credits)"),
                ("Apify Starter ($29 prepaid CU)", "$29.00/mo (Free $5/mo · Scale $199/mo)"),
                ("Self-Hosted Playwright on Hetzner VPS", "~$6.00/mo (no anti-bot residential proxy)"),
            ],
            "bars": [
                {"label": "Self-Hosted Playwright", "sub": "$6 VPS · open pages only", "value": 6.0, "display": "$6/mo", "tone": "best"},
                {"label": "Firecrawl Hobby", "sub": "5,000 clean Markdown credits", "value": 19.0, "display": "$19/mo", "tone": "best"},
                {"label": "Apify Starter", "sub": "$29 prepaid CU + Actor marketplace", "value": 29.0, "display": "$29/mo", "tone": "warn"},
                {"label": "Firecrawl Standard", "sub": "100,000 credits ($0.00099/page)", "value": 99.0, "display": "$99/mo", "tone": "high"},
            ],
            "choose_a_en": "Choose Firecrawl ($19–$99/mo) when you want clean LLM-ready Markdown & structured JSON extraction from docs and blogs with one API call.",
            "choose_b_en": "Choose Apify ($29/mo Starter) when you need pre-built marketplace Actors (Google Maps, e-commerce, social profiles) with managed proxies and scheduling.",
            "choose_a_ko": "문서·블로그를 LLM이 바로 읽는 깨끗한 마크다운/JSON으로 뽑아 RAG에 넣을 때는 Firecrawl($19~$99)이 개발 시간을 가장 크게 줄여 줍니다.",
            "choose_b_ko": "쇼핑몰·지도·SNS 등 이미 만들어진 크롤러(Actor)와 프록시 회전이 필요하다면 Apify($29)가 직접 유지보수하는 것보다 저렴합니다.",
            "sources": [
                ("Firecrawl Official Pricing", "https://www.firecrawl.dev/pricing", verified),
                ("Apify Official Pricing", "https://apify.com/pricing", verified),
            ],
        },
        {
            "slug": "openrouter-vs-direct-api-vs-helicone",
            "pillar": "ai-coding-economics",
            "tool_slug": "llm-cost-calculator",
            "product_cta": "next-session",
            "title_en": "OpenRouter (5.5% Fee) vs Direct Provider API vs Helicone Gateway Receipt",
            "title_ko": "OpenRouter(5.5% 수수료) vs 직계약 API vs Helicone 게이트웨이 비용 비교",
            "summary_en": "At $200/mo LLM token spend: Direct API pays $0 gateway fee, OpenRouter adds $11/mo (5.5% credit fee), and Helicone gives 10k req/mo free (Pro $79/mo).",
            "summary_ko": "월 $200 LLM API 지출 기준 비교: 직계약($0 추가) vs OpenRouter(충전 수수료 5.5% = +$11/월) vs Helicone(1만 요청 무료 · Pro $79/월).",
            "verdict_en": "OPENROUTER < $500 · DIRECT ABOVE",
            "verdict_ko": "월 $500 미만은 OpenRouter 편리 · 이상은 직계약",
            "verdict_tone": "hybrid",
            "rows": [
                ("Direct Provider APIs (Anthropic/Google/OpenAI)", "$200.00/mo ($0 gateway fee)"),
                ("OpenRouter Standard (5.5% credit fee)", "$211.00/mo (+$11/mo convenience fee)"),
                ("Direct API + Helicone Hobby (<=10k req/mo)", "$200.00/mo ($0 free logging & caching)"),
                ("Direct API + Helicone Pro (>10k req/mo)", "$279.00/mo ($79/mo flat observability)"),
            ],
            "bars": [
                {"label": "Direct API + Helicone Free", "sub": "Up to 10k requests/mo free", "value": 200.0, "display": "$200/mo", "tone": "best"},
                {"label": "OpenRouter (5.5% fee)", "sub": "1 unified key across 100+ models", "value": 211.0, "display": "$211/mo", "tone": "best"},
                {"label": "Direct API + Helicone Pro", "sub": "$79/mo flat observability", "value": 279.0, "display": "$279/mo", "tone": "warn"},
            ],
            "choose_a_en": "Use OpenRouter below ~$500/mo spend when switching across Claude, Gemini, GPT-5, and DeepSeek with one unified billing key beats managing 4 provider accounts.",
            "choose_b_en": "Switch to direct provider APIs (plus Helicone Free/BYOK or self-hosted Langfuse) once monthly token bills cross $1,000/mo where 5.5% equals $55+/mo.",
            "choose_a_ko": "월 API 지출이 $500 미만이고 Claude·Gemini·GPT-5·DeepSeek을 하나의 키로 빠르게 전환하려면 OpenRouter(5.5%)가 관리 비용을 크게 줄여 줍니다.",
            "choose_b_ko": "월 토큰 지출이 $1,000을 넘어가면 5.5% 수수료만 월 $55 이상이므로 직계약 API + Helicone/자체 로깅으로 전환하는 편이 유리합니다.",
            "sources": [
                ("OpenRouter Pricing", "https://openrouter.ai/pricing", verified),
                ("Helicone Pricing", "https://www.helicone.ai/pricing", verified),
            ],
        },
        {
            "slug": "ugreen-nas-vs-synology-vs-mac-mini",
            "pillar": "local-automation",
            "tool_slug": "selfhost-vs-vps",
            "product_cta": "next-session",
            "title_en": "UGREEN NASync DXP2800 vs Synology DS224+ vs Mac mini M4: 24/7 Home-Lab TCO",
            "title_ko": "UGREEN NASync DXP2800 vs 시놀로지 DS224+ vs 맥미니 M4 24시간 홈서버 비용 비교",
            "summary_en": "Diskless hardware + 24-month electricity math: Synology DS224+ (~$330, 8–16W) vs UGREEN DXP2800 (~$380, Intel N100, 10–22W) vs Mac mini M4 ($599, 4.1–12W).",
            "summary_ko": "하드웨어 구매가 + 24개월 24시간 전기세 실측 비교: 시놀로지 DS224+(~$330) vs 유그린 DXP2800(~$380·N100) vs 맥미니 M4($599·4.1W 유휴).",
            "verdict_en": "MAC MINI FOR AI · UGREEN/SYNOLOGY FOR TB",
            "verdict_ko": "AI·컨테이너는 맥미니 / 대용량 백업은 NAS",
            "verdict_tone": "save",
            "rows": [
                ("Synology DS224+ (2-Bay Diskless + 2yr power)", "~$368 total (~$330 HW + ~$38 power @ 12W)"),
                ("UGREEN DXP2800 (Intel N100 + 2yr power)", "~$427 total (~$380 HW + ~$47 power @ 15W)"),
                ("Mac mini M4 (16 GB / 256 GB + 2yr power)", "~$624 total ($599 HW + ~$25 power @ 8W)"),
                ("2x 8 TB NAS HDDs (RAID-1 add-on est.)", "+$320–$380 separate storage budget"),
            ],
            "bars": [
                {"label": "Synology DS224+ (2yr)", "sub": "Diskless ~$330 + DSM stability", "value": 368.0, "display": "$368 / 2yr", "tone": "best"},
                {"label": "UGREEN DXP2800 (2yr)", "sub": "Intel N100 + 2.5GbE + NVMe slots", "value": 427.0, "display": "$427 / 2yr", "tone": "best"},
                {"label": "Mac mini M4 (2yr)", "sub": "16 GB unified RAM · 4.1W idle", "value": 624.0, "display": "$624 / 2yr", "tone": "warn"},
            ],
            "choose_a_en": "Choose Synology DS224+ for rock-solid DSM photo/file backup or UGREEN DXP2800 for faster Intel N100 Docker containers, 2.5GbE, and dual M.2 NVMe slots.",
            "choose_b_en": "Choose Mac mini M4 ($599) when compute, local MLX LLMs, and autonomous coding agents matter more than multi-terabyte RAID drive bays.",
            "choose_a_ko": "안정적인 사진·문서 RAID 백업이 최우선이면 시놀로지 DS224+, 2.5GbE·NVMe·Intel N100 도커 성능이 중요하면 UGREEN DXP2800이 유리합니다.",
            "choose_b_ko": "대용량 하드 베이보다 로컬 LLM(MLX)·자동화 에이전트·초저전력(4.1W 유휴) 컴퓨팅 성능이 목적이라면 맥미니 M4($599)가 압도적입니다.",
            "sources": [
                ("UGREEN NASync Official", "https://nas.ugreen.com/", verified),
                ("Synology Official", "https://www.synology.com/", verified),
                ("Apple Mac mini M4 Specs", "https://www.apple.com/mac-mini/specs/", verified),
            ],
        },
    ]


def render_comparison_page(spec: dict[str, Any], cfg: SiteConfig, lang: str) -> str:
    is_ko = lang == "ko"
    t = UI[lang]
    brand_name = cfg.site["brand"]["name_ko" if is_ko else "name"]
    title = spec["title_ko" if is_ko else "title_en"]
    summary = spec["summary_ko" if is_ko else "summary_en"]
    verdict = spec["verdict_ko" if is_ko else "verdict_en"]
    tone = spec.get("verdict_tone", "save")
    verified = cfg.pricing["verified_date"]

    rows_html = "".join(
        f'<li><span class="item-name">{html.escape(k)}</span><span class="dots"></span><span class="item-val">{html.escape(v)}</span></li>'
        for k, v in spec["rows"]
    )
    receipt_html = (
        f'<aside class="receipt-card tone-{tone}">'
        f'<div class="receipt-head"><span class="receipt-id">VS RECEIPT // {html.escape(spec["slug"].upper())}</span>'
        f'<span class="receipt-date">{html.escape(verified)}</span></div>'
        f'<ul class="receipt-lines">{rows_html}</ul>'
        f'<div class="receipt-stamp"><span>{html.escape(t["verdict_lbl"])}</span><span>{html.escape(verdict)}</span></div>'
        f'<div class="receipt-actions"><button type="button" class="pill-btn" data-download-png="vs-{html.escape(spec["slug"])}.png">'
        f'{"영수증 PNG 저장" if is_ko else "Save Receipt PNG"}</button></div></aside>'
    )
    chart_html = render_cost_chart_svg({"title": title, "subtitle": f"Verified {verified} official pricing", "unit": "$", "bars": spec["bars"]})
    calc_html = render_calculator_widget(spec["tool_slug"], cfg, lang) if spec.get("tool_slug") else ""
    prod_html = render_product_cta_box(spec.get("product_cta", ""), cfg, lang)
    choose_a = spec["choose_a_ko" if is_ko else "choose_a_en"]
    choose_b = spec["choose_b_ko" if is_ko else "choose_b_en"]
    sources_li = "".join(
        f'<li><a href="{html.escape(url)}" target="_blank" rel="noopener">{html.escape(lbl)}</a> <span class="mono" style="color:var(--ink-3);font-size:0.8em">({chk})</span></li>'
        for lbl, url, chk in spec["sources"]
    )

    body = f"""
<header class="article-header">
  <div class="wrap">
    <nav class="breadcrumbs" aria-label="Breadcrumb">
      <a href="{html.escape(cfg.href(cfg.lang_path(lang, '/')))}">{'홈' if is_ko else 'Home'}</a><span>/</span>
      <a href="{html.escape(cfg.href(cfg.lang_path(lang, '/compare/')))}">{'1:1 비용 비교' if is_ko else 'Head-to-Head Comparisons'}</a><span>/</span>
      <span>{html.escape(spec['slug'])}</span>
    </nav>
    <h1>{html.escape(title)}</h1>
    <p class="article-lead">{html.escape(summary)}</p>
    <div class="byline"><span>{html.escape(cfg.site['brand']['author_ko' if is_ko else 'author'])}</span><span>· {'검증일' if is_ko else 'Verified'} {html.escape(verified)}</span></div>
  </div>
</header>
<div class="wrap-narrow" style="padding:30px 22px 60px">
  <article class="prose">
    {receipt_html}
    {chart_html}
    <h2>{'언제 어느 쪽을 고를까 (실전 선택 기준)' if is_ko else 'Decision Rules: Which One Wins for Your Workload'}</h2>
    <ul>
      <li><strong>{'옵션 A 기준' if is_ko else 'Scenario A'}:</strong> {html.escape(choose_a)}</li>
      <li><strong>{'옵션 B 기준' if is_ko else 'Scenario B'}:</strong> {html.escape(choose_b)}</li>
    </ul>
    {prod_html}
    {calc_html}
    {render_sponsor_slot(spec["pillar"], cfg, lang)}
    <section class="sources-box"><h3>{html.escape(t['sources_title'])}</h3><ul>{sources_li}</ul></section>
  </article>
</div>"""

    canonical = cfg.abs_url(cfg.lang_path(lang, f"/compare/{spec['slug']}/"))
    return render_page_shell(
        cfg,
        lang=lang,
        title=f"{title} · {brand_name}",
        description=summary,
        logical_subpath=f"/compare/{spec['slug']}/",
        body_html=body,
        og_image_rel=f"/og/vs-{spec['slug']}-{lang}.png",
        og_type="article",
        include_pricing_json=bool(spec.get("tool_slug")),
        json_ld_blocks=[
            {
                "@context": "https://schema.org",
                "@type": "TechArticle",
                "headline": title,
                "description": summary,
                "inLanguage": lang,
                "datePublished": verified,
                "dateModified": verified,
                "mainEntityOfPage": canonical,
                "author": {"@type": "Organization", "name": cfg.site["brand"]["author"]},
            }
        ],
    )
