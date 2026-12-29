"""Semantic HTML5, SEO/GEO JSON-LD, bilingual UI, calculators, and editorial page templates."""
from __future__ import annotations

import html
import json
from datetime import datetime, timezone
from typing import Any

from .charts import render_cost_chart_svg
from .config import SiteConfig
from .content import Post

UI = {
    "en": {
        "nav_guides": "Receipts",
        "nav_compare": "Compare",
        "nav_tools": "Calculators",
        "nav_toolkits": "Toolkits",
        "nav_method": "Methodology",
        "nav_sponsor": "Sponsor",
        "nav_about": "About",
        "other_lang": "한국어",
        "other_code": "ko",
        "theme_label": "Theme",
        "hero_eyebrow": "EMPIRICAL COST & BENCHMARK LEDGER · UPDATED DEC 2026",
        "hero_title": "Real cost receipts for AI dev tools & solo-builder stacks.",
        "hero_cta_primary": "Open Cost Calculators",
        "hero_cta_secondary": "Read Latest Receipts",
        "stat_receipts": "Verified Receipts",
        "stat_tools": "Live Calculators",
        "stat_bilingual": "Languages",
        "stat_cost": "Sponsored Bias",
        "latest_title": "Latest Stack Receipts",
        "latest_sub": "Every guide opens with itemized math, official source links, and a clear verdict.",
        "tools_title": "Interactive Cost Calculators",
        "tools_sub": "100% client-side. No signup, no server uploads, backed by verified Dec 2026 pricing.",
        "pillars_title": "Research Pillars",
        "pillars_sub": "Four focused clusters engineered for developers, indie builders, and automation teams.",
        "read_receipt": "Read receipt →",
        "open_tool": "Open calculator →",
        "min_read": "min read",
        "verified": "Verified",
        "updated": "Updated",
        "toc": "On this page",
        "quick_receipt": "Itemized Stack Receipt",
        "monthly_est": "Monthly Est.",
        "annual_tco": "12-Month TCO",
        "setup_time": "Setup Time",
        "verdict_lbl": "Verdict",
        "faq_title": "Frequently Asked Questions",
        "sources_title": "Verified Official Sources",
        "related_title": "Related Receipts",
        "companion_tool": "Interactive Companion Tool",
        "product_eyebrow": "OWN DIGITAL TOOLKIT",
        "product_live_cta": "Get the Kit →",
        "product_preview_cta": "Explore Workflow →",
        "sponsor_slot": "Reader-supported editorial · Zero intrusive popups · Interested in sponsoring a benchmark? See our Sponsor Kit →",
        "footer_col_1": "Pillars",
        "footer_col_2": "Calculators & Feeds",
        "footer_col_3": "Trust & Policies",
        "privacy": "Privacy Policy",
        "disclosure": "Affiliate & AI Disclosure",
        "copy_receipt": "Copy Receipt",
        "copied": "Copied!",
    },
    "ko": {
        "nav_guides": "영수증 글",
        "nav_compare": "1:1 비교",
        "nav_tools": "비용 계산기",
        "nav_toolkits": "실무 도구",
        "nav_method": "검증 기준",
        "nav_sponsor": "협찬·제휴",
        "nav_about": "소개",
        "other_lang": "EN",
        "other_code": "en",
        "theme_label": "테마",
        "hero_eyebrow": "실측 비용·벤치마크 영수증 · 2026년 12월 검증",
        "hero_title": "AI 개발 도구와 1인 빌더 스택의 진짜 비용 영수증.",
        "hero_cta_primary": "비용 계산기 바로 쓰기",
        "hero_cta_secondary": "최신 영수증 읽기",
        "stat_receipts": "검증된 영수증",
        "stat_tools": "인터랙티브 계산기",
        "stat_bilingual": "지원 언어",
        "stat_cost": "유료 왜곡",
        "latest_title": "최신 스택 영수증",
        "latest_sub": "모든 글은 항목별 비용 표, 공식 요금표 출처, 명확한 판정으로 시작합니다.",
        "tools_title": "실시간 비용 계산기",
        "tools_sub": "로그인·서버 전송 없이 브라우저에서 바로 계산합니다. 2026년 12월 공식 요금 기준.",
        "pillars_title": "핵심 주제 4축",
        "pillars_sub": "개발자·1인 빌더·자동화 운영자가 실제 지갑을 열기 전에 확인하는 4개 영역에 집중합니다.",
        "read_receipt": "영수증 보기 →",
        "open_tool": "계산기 열기 →",
        "min_read": "분 읽기",
        "verified": "검증일",
        "updated": "갱신일",
        "toc": "목차",
        "quick_receipt": "항목별 스택 영수증",
        "monthly_est": "월간 추정 비용",
        "annual_tco": "12개월 총비용",
        "setup_time": "초기 세팅",
        "verdict_lbl": "판정",
        "faq_title": "자주 묻는 질문",
        "sources_title": "검증된 공식 출처",
        "related_title": "함께 읽을 영수증",
        "companion_tool": "함께 쓰는 실시간 계산기",
        "product_eyebrow": "자체 제작 실무 도구",
        "product_live_cta": "도구 확인하기 →",
        "product_preview_cta": "워크플로우 보기 →",
        "sponsor_slot": "독자 지원 기반 운영 · 방해 팝업 없음 · 벤치마크 협찬·제휴 문의는 스폰서 안내에서 확인하세요 →",
        "footer_col_1": "주제별 모음",
        "footer_col_2": "계산기 & 피드",
        "footer_col_3": "신뢰 & 정책",
        "privacy": "개인정보처리방침",
        "disclosure": "제휴·AI 활용 고지",
        "copy_receipt": "영수증 복사",
        "copied": "복사됨!",
    },
}


def _e(text: Any) -> str:
    return html.escape(str(text or ""))


def _json_ld(payload: dict[str, Any] | list[dict[str, Any]]) -> str:
    dumped = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    return f'<script type="application/ld+json">{dumped}</script>'


def render_receipt_card(post: Post, lang: str, compact: bool = False) -> str:
    t = UI[lang]
    tone = post.verdict_tone if post.verdict_tone in ("save", "hybrid", "skip") else "save"
    rows = []
    if not compact:
        for item in post.receipt[:10]:
            rows.append(
                f'<li><span class="item-name">{_e(item.get("label"))}</span>'
                f'<span class="dots"></span>'
                f'<span class="item-val">{_e(item.get("value"))}</span></li>'
            )
    header_code = post.pillar.upper() if compact else post.slug.upper()
    lines_block = f'<ul class="receipt-lines">{"".join(rows)}</ul>' if rows else ""
    totals_cls = "receipt-totals compact" if compact else "receipt-totals"
    return (
        f'<aside class="receipt-card tone-{tone}" aria-label="{_e(t["quick_receipt"])}">'
        f'<div class="receipt-head"><span class="receipt-id">RECEIPT // {_e(header_code)}</span>'
        f'<span class="receipt-date">{_e(post.updated)}</span></div>'
        f'{lines_block}'
        f'<div class="{totals_cls}">'
        + (f'<div class="receipt-total-row big"><span>{_e(t["monthly_est"])}</span><span>{_e(post.total_monthly)}</span></div>' if post.total_monthly else "")
        + (f'<div class="receipt-total-row"><span>{_e(t["annual_tco"])}</span><span>{_e(post.total_annual)}</span></div>' if post.total_annual else "")
        + (f'<div class="receipt-total-row"><span>{_e(t["setup_time"])}</span><span>{_e(post.setup_time)}</span></div>' if post.setup_time else "")
        + f'</div><div class="receipt-stamp"><span>{_e(t["verdict_lbl"])}</span><span>{_e(post.verdict)}</span></div>'
        + (f'<p class="receipt-note">{_e(post.verdict_detail)}</p>' if post.verdict_detail and not compact else "")
        + "</aside>"
    )


def demo_anchor(product: dict[str, Any], lang: str, css: str, *, label: str = "") -> str:
    url = product.get(f"demo_url_{lang}") or product.get("demo_url")
    if not (product.get("live") and product.get("live_url") and url):
        return ""
    text = label or product[f"demo_{lang}"]
    return (f'<a class="{_e(css)}" href="{_e(url)}" '
            f'target="_blank" rel="noopener">{_e(text)}</a>')


def render_calculator_widget(tool_slug: str, cfg: SiteConfig, lang: str) -> str:
    t = UI[lang]
    is_ko = lang == "ko"
    if tool_slug in {"srt-bilingual-checker", "shorts-saas-tco"}:
        studio = cfg.routed_product("long2short-studio") or {}
        trial = demo_anchor(studio, lang, "pill-btn accent-pill",
                            label="내 MP4로 무음 2초 영상 만들기" if is_ko else "Try a silent 2-second cut from my MP4")
    if tool_slug == "llm-cost-calculator":
        opts = "".join(
            f'<option value="{_e(m["id"])}">{_e(m["provider"])} · {_e(m["name"])} (${m["input_per_m"]}/${m["output_per_m"]})</option>'
            for m in cfg.pricing["llm_apis"]
        )
        p1 = html.escape(json.dumps({"model": "claude-sonnet-5-5", "rpd": 150, "itok": 6000, "otok": 900, "cp": 70}))
        p2 = html.escape(json.dumps({"model": "gemini-3-8-flash", "rpd": 600, "itok": 4000, "otok": 600, "cp": 60}))
        p3 = html.escape(json.dumps({"model": "deepseek-v4-1-flash-offpeak", "rpd": 1000, "itok": 5000, "otok": 800, "cp": 80}))
        return f"""
<section class="calc-panel" data-calc="llm-cost" data-lang="{lang}">
  <p class="eyebrow">{'실시간 LLM API 비용 계산기' if is_ko else 'LIVE LLM API & CACHE RECEIPT CALCULATOR'}</p>
  <div class="calc-presets">
    <button type="button" class="preset-btn on" data-preset='{p1}'>{'1인 코딩 에이전트 (Sonnet 5.5)' if is_ko else 'Solo Agent (Sonnet 5.5)'}</button>
    <button type="button" class="preset-btn" data-preset='{p2}'>{'콘텐츠 자동화 (Gemini 3.8 Flash)' if is_ko else 'Content Ops (Gemini 3.8 Flash)'}</button>
    <button type="button" class="preset-btn" data-preset='{p3}'>{'대량 야간 배치 (DeepSeek Off-Peak)' if is_ko else 'Night Batch (DeepSeek Off-Peak)'}</button>
  </div>
  <div class="calc-grid">
    <div class="calc-controls">
      <div class="calc-field">
        <label>{'모델 선택 (공식 2026-12 요금)' if is_ko else 'Model (Verified Dec 2026 API Rate)'}</label>
        <select name="model">{opts}</select>
      </div>
      <div class="calc-field">
        <label>{'하루 요청 수' if is_ko else 'Requests per day'} <span data-val="requests_per_day">150</span></label>
        <input type="range" name="requests_per_day" min="10" max="3000" step="10" value="150">
      </div>
      <div class="calc-field">
        <label>{'요청당 평균 입력 토큰' if is_ko else 'Avg input tokens / call'} <span data-val="input_tokens">6,000</span></label>
        <input type="range" name="input_tokens" min="500" max="40000" step="500" value="6000">
      </div>
      <div class="calc-field">
        <label>{'요청당 평균 출력 토큰' if is_ko else 'Avg output tokens / call'} <span data-val="output_tokens">900</span></label>
        <input type="range" name="output_tokens" min="100" max="8000" step="100" value="900">
      </div>
      <div class="calc-field">
        <label>{'프롬프트 캐시 적중률' if is_ko else 'Prompt cache hit rate'} <span data-val="cache_pct">70%</span></label>
        <input type="range" name="cache_pct" min="0" max="95" step="5" value="70">
      </div>
      <div style="display:flex;gap:12px;align-items:center;flex-wrap:wrap">
        <label class="calc-check" style="flex:1"><span>{'Batch API 50% 할인 적용' if is_ko else 'Apply 50% Batch API discount'}</span><input type="checkbox" name="use_batch"></label>
        <select name="currency" style="width:110px;padding:9px;border-radius:8px;border:1px solid var(--border-strong);background:var(--bg);color:var(--ink);font-family:var(--font-mono)">
          <option value="USD">USD ($)</option>
          <option value="KRW" {'selected' if is_ko else ''}>KRW (₩)</option>
        </select>
      </div>
    </div>
    <div class="receipt-card tone-save">
      <div class="receipt-head"><span class="receipt-id">LIVE API RECEIPT</span><span class="receipt-date">{_e(cfg.pricing["verified_date"])}</span></div>
      <ul class="receipt-lines" data-out-lines></ul>
      <div class="receipt-totals">
        <div class="receipt-total-row big"><span>{_e(t["monthly_est"])}</span><span data-out-month>$0.00</span></div>
        <div class="receipt-total-row"><span>{_e(t["annual_tco"])}</span><span data-out-year>$0.00</span></div>
      </div>
      <div class="receipt-stamp"><span>{_e(t["verdict_lbl"])}</span><span data-out-verdict>-</span></div>
      <div class="receipt-actions">
        <button type="button" class="pill-btn" data-download-png="llm-api-receipt.png">{'영수증 PNG 저장' if is_ko else 'Save Receipt PNG'}</button>
        <button type="button" class="pill-btn" data-copy-receipt data-copied="{_e(t['copied'])}">{_e(t['copy_receipt'])}</button>
      </div>
    </div>
  </div>
</section>"""

    if tool_slug == "selfhost-vs-vps":
        return f"""
<section class="calc-panel" data-calc="selfhost-vps" data-lang="{lang}">
  <p class="eyebrow">{'맥미니 M4 vs 클라우드 VPS 손익분기 계산기' if is_ko else 'MAC MINI M4 VS CLOUD VPS BREAK-EVEN CALCULATOR'}</p>
  <div class="calc-grid">
    <div class="calc-controls">
      <div class="calc-field">
        <label>{'하드웨어 구매가 (USD)' if is_ko else 'Hardware upfront price (USD)'}</label>
        <input type="number" name="hw_cost" value="599" min="100" max="5000" step="50">
      </div>
      <div class="calc-field">
        <label>{'상시 평균 소비전력' if is_ko else 'Average 24/7 power draw'} <span data-val="avg_watts">10 W</span></label>
        <input type="range" name="avg_watts" min="4" max="65" step="1" value="10">
      </div>
      <div class="calc-field">
        <label>{'전기요금 단가 ($/kWh · 한국 평균 약 $0.14~$0.18)' if is_ko else 'Electricity rate ($/kWh)'}</label>
        <input type="number" name="kwh_rate" value="0.18" min="0.05" max="0.60" step="0.01">
      </div>
      <div class="calc-field">
        <label>{'비교할 Cloud VPS 월 요금' if is_ko else 'Comparable Cloud VPS monthly'} <span data-val="vps_monthly">$24/mo</span></label>
        <input type="range" name="vps_monthly" min="6" max="150" step="2" value="24">
      </div>
      <div class="calc-field">
        <label>{'운영 기간' if is_ko else 'Operating horizon'} <span data-val="months">24 {'개월' if is_ko else 'mo'}</span></label>
        <input type="range" name="months" min="6" max="48" step="6" value="24">
      </div>
      <div class="calc-field">
        <label>{'표시 통화' if is_ko else 'Currency'}</label>
        <select name="currency">
          <option value="USD">USD ($)</option>
          <option value="KRW" {'selected' if is_ko else ''}>KRW (₩)</option>
        </select>
      </div>
    </div>
    <div class="receipt-card tone-save">
      <div class="receipt-head"><span class="receipt-id">TCO RECEIPT // 24x7</span><span class="receipt-date">{_e(cfg.pricing["verified_date"])}</span></div>
      <ul class="receipt-lines" data-out-lines></ul>
      <div class="receipt-totals">
        <div class="receipt-total-row big"><span>{'로컬 총비용' if is_ko else 'Local Total TCO'}</span><span data-out-local>$0</span></div>
        <div class="receipt-total-row big"><span>{'클라우드 VPS 총비용' if is_ko else 'Cloud VPS Total'}</span><span data-out-cloud>$0</span></div>
      </div>
      <div class="receipt-stamp"><span>{_e(t["verdict_lbl"])}</span><span data-out-verdict>-</span></div>
      <div class="receipt-actions">
        <button type="button" class="pill-btn" data-download-png="selfhost-vs-vps-receipt.png">{'영수증 PNG 저장' if is_ko else 'Save Receipt PNG'}</button>
        <button type="button" class="pill-btn" data-copy-receipt data-copied="{_e(t['copied'])}">{_e(t['copy_receipt'])}</button>
      </div>
    </div>
  </div>
</section>"""

    if tool_slug in ("coding-stack-receipt", "prompt-token-estimator"):
        editor_demo = demo_anchor(cfg.routed_product("next-session") or {}, lang, "pill-btn accent-pill")

    if tool_slug == "coding-stack-receipt":
        items_html = []
        default_on = {"claude-pro", "chatgpt-plus"}
        for sub in cfg.pricing["subscriptions"]:
            checked = "checked" if sub["id"] in default_on else ""
            note = sub["notes_ko"] if is_ko else sub["notes_en"]
            items_html.append(
                f'<label class="calc-check">'
                f'<span><strong>{_e(sub["name"])}</strong><br><small style="color:var(--ink-3)">{_e(note)}</small></span>'
                f'<span class="mono" style="white-space:nowrap">${sub["monthly_usd"]} <input type="checkbox" data-sub-id="{_e(sub["id"])}" {checked}></span>'
                f"</label>"
            )
        return f"""
<section class="calc-panel" data-calc="coding-stack" data-lang="{lang}">
  <p class="eyebrow">{'1인 빌더 AI 코딩 구독 영수증 만들기' if is_ko else 'SOLO BUILDER AI CODING STACK RECEIPT'}</p>
  <div class="calc-grid">
    <div class="calc-controls">
      <div class="calc-checks">{"".join(items_html)}</div>
      <div class="calc-field">
        <label>{'추가 API / 자동화 예산' if is_ko else 'Extra API / automation buffer'} <span data-val="api_buffer">$15/mo</span></label>
        <input type="range" name="api_buffer" min="0" max="200" step="5" value="15">
      </div>
      <div class="calc-field">
        <label>{'표시 통화' if is_ko else 'Currency'}</label>
        <select name="currency">
          <option value="USD">USD ($)</option>
          <option value="KRW" {'selected' if is_ko else ''}>KRW (₩)</option>
        </select>
      </div>
    </div>
    <div class="receipt-card tone-hybrid">
      <div class="receipt-head"><span class="receipt-id">STACK SUBSCRIPTION RECEIPT</span><span class="receipt-date">{_e(cfg.pricing["verified_date"])}</span></div>
      <ul class="receipt-lines" data-out-lines></ul>
      <div class="receipt-totals">
        <div class="receipt-total-row big"><span>{_e(t["monthly_est"])}</span><span data-out-month>$0</span></div>
        <div class="receipt-total-row"><span>{_e(t["annual_tco"])}</span><span data-out-year>$0</span></div>
      </div>
      <div class="receipt-stamp"><span>{_e(t["verdict_lbl"])}</span><span data-out-verdict>-</span></div>
      <div class="receipt-actions">
        {editor_demo}
        <button type="button" class="pill-btn" data-download-png="coding-stack-receipt.png">{'영수증 PNG 저장' if is_ko else 'Save Receipt PNG'}</button>
        <button type="button" class="pill-btn" data-copy-receipt data-copied="{_e(t['copied'])}">{_e(t['copy_receipt'])}</button>
      </div>
    </div>
  </div>
</section>"""

    if tool_slug == "prompt-token-estimator":
        sample_txt = (
            "어제 공급사에서 받은 재고표가 있어요. 첫 번째 파일에는 품번마다 한 행이 있어요. "
            "오늘 받은 파일은 순서가 달라서 행 번호로 비교하면 틀려요. 품번을 기준으로 두 파일을 맞췄고 "
            "A17 재고가 12개에서 0개로 바뀐 건 확인했어요. B20은 오늘 표에 보이지 않아요. "
            "아직 단종인지 파일에서 빠진 건지 몰라요. 관리자 화면에 등록하기 전에 공급사에 물어봐 주세요."
            if is_ko else
            "I have yesterday’s stock export from our supplier. Each row has a product code. "
            "Today the order changed, so a row-by-row comparison gives the wrong result. "
            "We matched the two lists by SKU. I checked that A17 went from 12 units to zero. "
            "B20 is missing from the new list. It might be discontinued or left out by mistake. "
            "Please ask the supplier before updating the store."
        )
        sample_note = (
            "목표 · 재고 갱신\n확인 · 품번 기준 A17 12개 → 0개\n미확인 · B20 누락 이유\n다음 · 반영 전 공급사에 B20 문의"
            if is_ko else
            "Goal · Update stock\nChecked · By SKU, A17 fell from 12 to 0\nUnknown · Why B20 is absent\nNext · Ask the supplier about B20 before updating"
        )
        rate_count = len(cfg.pricing["llm_apis"])
        fx = cfg.pricing["usd_to_krw_ref"]
        return f"""
<section class="calc-panel" data-calc="prompt-tokens" data-lang="{lang}">
  <div class="calc-grid">
    <div class="calc-controls">
      <div class="calc-presets">
        <button type="button" class="preset-btn" data-sample-prompt="{_e(sample_txt)}" data-sample-note="{_e(sample_note)}">{'재고 확인 예시 넣기' if is_ko else 'Try a stock check example'}</button>
      </div>
      <div class="calc-field">
        <label for="prompt-text">{'대화 원문' if is_ko else 'Original chat'} <span data-full-count></span></label>
        <textarea id="prompt-text" name="prompt_text" autocomplete="off" spellcheck="false" placeholder="{'민감한 정보를 뺀 대화를 붙여 넣으세요.' if is_ko else 'Paste a chat without secrets or personal details.'}"></textarea>
      </div>
      <div class="calc-field">
        <label for="prompt-note">{'다음 대화에 보낼 메모' if is_ko else 'Note for the next chat'} <span data-note-count></span></label>
        <textarea id="prompt-note" name="handoff_text" autocomplete="off" spellcheck="false" placeholder="{'목표, 확인한 결과, 미확인 사항, 다음 행동을 직접 적어 보세요.' if is_ko else 'Write the goal, what you verified, an open question and the next action.'}"></textarea>
        <div class="receipt-actions">
          <button type="button" class="pill-btn" data-download-handoff>{'무료 빈 양식 받기' if is_ko else 'Free blank template'}</button>
          <button type="button" class="pill-btn accent-pill" data-save-note disabled>{'메모만 .md로 저장' if is_ko else 'Save note only (.md)'}</button>
        </div>
      </div>
      <div class="calc-field">
        <label for="prompt-turns">{'같은 내용을 보내는 횟수' if is_ko else 'Identical sends'} <span data-val="turns">1</span></label>
        <input id="prompt-turns" type="range" name="turns" min="1" max="200" step="1" value="1">
      </div>
      <div class="calc-field">
        <label for="prompt-currency">{'표시 통화' if is_ko else 'Display currency'}</label>
        <select id="prompt-currency" name="currency">
          <option value="USD">USD ($)</option>
          <option value="KRW" {'selected' if is_ko else ''}>KRW (₩{fx:,} / USD)</option>
        </select>
        <p class="receipt-note">{'입력한 글은 이 기기에서만 계산해요. 자동 저장이나 자동 요약은 하지 않아요.' if is_ko else 'Your text stays on this device. Save your own note before leaving. There is no automatic summary or autosave.'}</p>
      </div>
      <div>{editor_demo}</div>
    </div>
    <div class="receipt-card tone-hybrid">
      <div class="receipt-head"><span class="receipt-id">{'입력 단가 예시' if is_ko else 'Sample input rates'} · {rate_count}</span><span class="receipt-date">{_e(cfg.pricing["verified_date"])}</span></div>
      <div class="receipt-totals compact">
        <div class="receipt-total-row"><span>{'원문 → 메모 (추정 토큰)' if is_ko else 'Chat → note (est. tokens)'}</span><span data-out-tokens>—</span></div>
        <div class="receipt-total-row"><span>{'캐시 없는 전송 횟수' if is_ko else 'Uncached sends'}</span><span data-out-sends>1</span></div>
      </div>
      <div class="receipt-stamp" role="status"><span>{'메모 길이' if is_ko else 'Note size'}</span><span data-out-verdict>—</span></div>
      <p class="receipt-note">{'원문 → 메모 입력 비용 예시예요. 구독 한도와 실제 청구액은 다를 수 있어요.' if is_ko else 'Chat → note. Example API input costs only. Subscription limits and actual bills vary.'}</p>
      <ul class="receipt-lines" data-out-lines></ul>
      <div class="receipt-actions">
        <button type="button" class="pill-btn" data-download-png="prompt-token-receipt.png" disabled>{'계산 결과 PNG 저장' if is_ko else 'Save estimates as PNG'}</button>
        <button type="button" class="pill-btn" data-copy-receipt data-copied="{_e(t['copied'])}" disabled>{_e(t['copy_receipt'])}</button>
      </div>
    </div>
  </div>
</section>"""

    if tool_slug == "srt-bilingual-checker":
        pair = demo_anchor(cfg.routed_product("bilingual-srt-desk") or {}, lang, "pill-btn accent-pill")
        default_srt = "1\n00:00:00,200 --> 00:00:02,100\n서버 전송 없이 한영 자막 오류를 바로 검수하세요\nInspect bilingual SRT cues 100% offline\n\n2\n00:00:02,200 --> 00:00:04,500\n타임코드 겹침과 0.4초 미만 깜빡임 자막을 자동으로 찾습니다\nDetects overlaps, <400ms flashes, and long lines"
        return f"""
<section class="calc-panel" data-calc="srt-checker" data-lang="{lang}">
  <p class="eyebrow">{'내 기기에서 SRT 한 파일 검사' if is_ko else 'Check a single SRT file on this device'}</p>
  <div class="calc-presets">
    <button type="button" class="preset-btn" data-sample-srt>{'겹치는 자막 예제 열기' if is_ko else 'Try an overlap example'}</button>
    {pair}
  </div>
  <div class="calc-grid">
    <div class="calc-controls">
      <div class="calc-field">
        <label for="sr-file">{'파일 열기 · UTF-8, 최대 5 MB' if is_ko else 'Open a file · UTF-8, up to 5 MB'}</label>
        <input type="file" name="srt_file" id="sr-file" accept=".srt,.txt">
        <button type="button" class="preset-btn" data-srt-restore hidden>{'편집하던 자막으로 돌아가기' if is_ko else 'Resume previous edit'}</button>
      </div>
      <div class="calc-field">
        <label for="sr-text">{'자막 붙여넣기 또는 수정' if is_ko else 'Paste or edit SRT cues'}</label>
        <textarea name="srt_text" id="sr-text" autocomplete="off" spellcheck="false">{html.escape(default_srt)}</textarea>
      </div>
      <div class="calc-field">
        <label for="sr-offset">{'전체 자막 시간 이동' if is_ko else 'Shift all cue times'} <span data-val="shift_ms">0 ms</span></label>
        <input type="range" name="shift_ms" id="sr-offset" min="-2000" max="2000" step="50" value="0">
      </div>
      <div class="calc-field">
        <label for="sr-limit">{'한 줄 글자 수 기준' if is_ko else 'Line length limit'} <span data-val="max_chars">42 {'자' if is_ko else 'chars'}</span></label>
        <input type="range" name="max_chars" id="sr-limit" min="20" max="60" step="2" value="42">
      </div>
      <label class="srt-trim"><input type="checkbox" name="trim_overlap">
        {'겹친 자막은 다음 자막이 시작될 때 끝내기' if is_ko else 'End overlapping cues at the start of the next cue'}</label>
      <small>{'원본 파일은 유지됩니다. 짧은 자막의 길이는 자동으로 늘리지 않아요.' if is_ko else 'The original stays intact. Short cues are never extended.'}</small>
    </div>
    <div class="receipt-card tone-save">
      <div class="receipt-head"><span class="receipt-id">{'자막 검사 결과' if is_ko else 'SRT report'}</span><span class="receipt-date">{'내 기기에서 처리' if is_ko else 'On this device'}</span></div>
      <ul class="receipt-lines" data-out-lines></ul>
      <div class="receipt-totals">
        <div class="receipt-total-row big"><span>{'검사한 자막' if is_ko else 'Total cues'}</span><span data-out-cues>0</span></div>
        <div class="receipt-total-row"><span>{'진단 결과' if is_ko else 'QA Status'}</span><span data-out-health role="status">-</span></div>
      </div>
      <ul class="issue-list" data-out-issues aria-live="polite"></ul>
      <div class="receipt-actions">
        <button type="button" class="pill-btn" data-download-srt disabled>{'검사한 SRT 저장 (UTF-8 BOM)' if is_ko else 'Save checked SRT (UTF-8 BOM)'}</button>
        <button type="button" class="pill-btn" data-download-png="srt-qa-receipt.png">{'PNG 저장' if is_ko else 'Save PNG'}</button>
        <button type="button" class="pill-btn" data-copy-receipt data-copied="{_e(t['copied'])}">{_e(t['copy_receipt'])}</button>
      </div>
      {f'<div class="receipt-actions srt-film">{trial}</div>' if trial else ''}
    </div>
  </div>
</section>"""

    if tool_slug == "shorts-saas-tco":
        saas_opts = "".join(
            f'<option value="{_e(e["id"])}">{_e(e["name"])}</option>'
            for e in cfg.pricing.get("shorts_editors", [])
            if e.get("billing") != "one_time"
        )
        return f"""
<section class="calc-panel" data-calc="shorts-tco" data-lang="{lang}">
  <p class="eyebrow">{'다음 결제일부터 얼마나 낼까요?' if is_ko else 'What would you pay from your next renewal?'}</p>
  <div class="calc-grid">
    <div class="calc-controls">
      <div class="calc-field">
        <label for="video-plan">{'구독 요금 예시' if is_ko else 'Example subscription'}</label>
        <select id="video-plan" name="saas_plan">{saas_opts}</select>
      </div>
      <div class="calc-field">
        <label for="video-bill" data-bill-label>{'청구액' if is_ko else 'Bill amount'}</label>
        <input id="video-bill" type="number" name="bill" min="0" step="0.01" required inputmode="decimal" autocomplete="off">
        <small>{'다음 청구서의 실제 금액을 입력하세요. 무료로 쓰신다면 0을 입력하세요.' if is_ko else 'Enter your actual renewal amount. Use 0 for a free plan.'}</small>
      </div>
      <div class="calc-field">
        <label for="video-months">{'사용 기간' if is_ko else 'Months of use'} <span data-val="months">12 {'개월' if is_ko else 'mo'}</span></label>
        <input id="video-months" type="range" name="months" min="1" max="36" step="1" value="12">
      </div>
      <div class="calc-field">
        <label for="video-currency">{'통화' if is_ko else 'Currency'}</label>
        <select id="video-currency" name="currency">
          <option value="USD">USD ($)</option>
          <option value="KRW" {'selected' if is_ko else ''}>KRW (₩)</option>
        </select>
        <small>{'예시 환율' if is_ko else 'Reference rate'} · $1 ≈ ₩{cfg.pricing['usd_to_krw_ref']:,}</small>
      </div>
    </div>
    <div class="receipt-card tone-save">
      <div class="receipt-head"><span class="receipt-id">{'편집 비용 비교' if is_ko else 'Editing costs'}</span><span class="receipt-date">{_e(cfg.pricing["verified_date"])}</span></div>
      <ul class="receipt-lines" data-out-lines></ul>
      <div class="receipt-totals">
        <div class="receipt-total-row big"><span>{'구독료 합계' if is_ko else 'Subscription total'}</span><span data-out-saas>—</span></div>
        <div class="receipt-total-row big"><span>{'Long2Short Studio (1회)' if is_ko else 'Long2Short Studio (1x)'}</span><span data-out-local>₩49,900</span></div>
      </div>
      <div class="receipt-stamp" role="status"><span>{'가격 차이' if is_ko else 'Difference'}</span><span data-out-verdict>—</span></div>
      <p class="receipt-note">{'구독을 해지하고 편집기를 바꿀 때 기준입니다. 한국어 편집기로 필요한 작업을 할 수 있는지 먼저 확인하세요.' if is_ko else 'This assumes you can cancel at renewal. The Studio editor is in Korean. Check the workflow before switching.'}</p>
      <div class="receipt-actions">
        {trial}
        <button type="button" class="pill-btn" data-download-png="shorts-tco-receipt.png">{'영수증 PNG 저장' if is_ko else 'Save Receipt PNG'}</button>
        <button type="button" class="pill-btn" data-copy-receipt data-copied="{_e(t['copied'])}">{_e(t['copy_receipt'])}</button>
      </div>
    </div>
  </div>
</section>"""

    if tool_slug == "csv-diff-lite":
        products = cfg.monetization.get("products", {})
        desk = products.get("csv-change-desk", {})
        preview = demo_anchor(desk, lang, "pill-btn accent-pill",
                              label="큰 파일 무료 비교" if is_ko else "Preview larger files free")
        duplicate_check = demo_anchor(products.get("row-keeper", {}), lang, "pill-btn accent-pill")
        handoff = ""
        removed_example = ""
        if preview:
            note = (
                "CSV Change Desk에서 변경된 셀을 처음 5개까지 무료로 확인하세요. 파일당 데이터 20,000행, 128열, 5 MB까지 지원합니다. 붙여넣은 내용은 전송되지 않으니 새 탭에서 원본 파일 두 개를 선택해 주세요."
                if is_ko else
                "CSV Change Desk shows the first five changed cells free. Each file can have up to 20,000 data rows, 128 columns and 5 MB. Select both original files in the new tab. Your pasted data stays here."
            )
            handoff = (f'<div data-csv-handoff hidden><p class="receipt-note">{note}</p>'
                       f'<div class="receipt-actions">{preview}</div></div>')
            example = desk.get(f"example_url_{lang}") or desk.get("example_url")
            if example and cfg.routed_product("csv-change-desk"):
                detail = (
                    "REMOVE는 새 표에 없는 키를 표시해요. 무료 예제의 TENT-04를 보면 이전 가격과 수량을 열별로 확인할 수 있어요."
                    if is_ko else
                    "REMOVE marks missing keys. Need the old price and stock on separate lines? Find TENT-04 in the free example."
                )
                removed_example = (
                    f'<aside data-removed-example hidden><p class="receipt-note">{_e(detail)}</p>'
                    f'<p class="receipt-note"><a href="{_e(example)}" target="_blank" rel="noopener">{_e(desk[f"example_{lang}"])}</a></p>'
                    f'<p class="receipt-note">{_e(desk[f"name_{lang}"])} · {_e(desk[f"price_label_{lang}"])}</p></aside>'
                )
        if duplicate_check:
            note = (
                "새 탭에서 해당 파일 하나를 선택해 동일한 행과 값이 다른 행을 구분하세요. 원본은 기기에서만 읽고 그대로 둡니다. UTF-8 CSV·TSV 한 개당 5 MB, 데이터 20,000행, 100열, 머리글 포함 500,000셀까지 지원합니다."
                if is_ko else
                "Select the affected file in a new tab to tell matching rows from rows with different values. The original stays on your device, unchanged. One UTF-8 CSV or TSV up to 5 MB, 20,000 data rows, 100 columns and 500,000 cells including headers."
            )
            handoff += (f'<div data-duplicate-handoff hidden><p class="receipt-note">{note}</p>'
                        f'<div class="receipt-actions">{duplicate_check}</div></div>')
        sample_old = "sku,name,price,stock,updated_at\nA001,에코백 블랙,15000,40,2026-12-01\nB002,머그컵 화이트,12000,112,2026-12-01\nC003,노트북 파우치,24000,15,2026-12-01"
        sample_new = "sku,name,price,stock,updated_at\nB002,머그컵 화이트,12000,92,2026-12-18\nA001,에코백 블랙,16500,40,2026-12-18\nD004,키보드 파우치,19900,30,2026-12-18"
        if not is_ko:
            for name, translated in (("에코백 블랙", "Black tote"), ("머그컵 화이트", "White mug"),
                                     ("노트북 파우치", "Laptop case"), ("키보드 파우치", "Keyboard case")):
                sample_old = sample_old.replace(name, translated)
                sample_new = sample_new.replace(name, translated)
        return f"""
<section class="calc-panel" data-calc="csv-diff" data-lang="{lang}" id="compare-rates">
  <p class="eyebrow">{'오프라인 CSV 변경 대조기 Lite (서버 전송 0%)' if is_ko else 'OFFLINE CSV KEY-DIFF LITE (0-UPLOAD · EXCEL BOM EXPORT)'}</p>
  <p data-rate-note hidden>{'왼쪽은 2026년 12월 18일에 보관한 표, 오른쪽은 현재 표입니다. 모델 ID로 연결하고 개별 확인일은 제외했습니다. 아래 표의 단가를 바꾸면 차이를 확인할 수 있습니다.' if is_ko else 'The first table is the December 18, 2026 archive. The second is the current ledger. They are matched by model ID, excluding check dates. Edit a rate below to test the comparison.'}</p>
  <div class="calc-grid">
    <div class="calc-controls">
      <div class="calc-field">
        <label>{'이전 CSV 표 붙여넣기 (첫 줄 = 열 이름)' if is_ko else 'Old CSV table (header in row 1)'}</label>
        <textarea name="csv_old" data-rates="{_e(cfg.archived_rates)}" style="min-height:110px">{html.escape(sample_old)}</textarea>
      </div>
      <div class="calc-field">
        <label>{'새 CSV 표 붙여넣기 (행 순서가 달라도 자동 매칭)' if is_ko else 'New CSV table (row order independent)'}</label>
        <textarea name="csv_new" data-rates="{_e(cfg.model_rates)}" style="min-height:110px">{html.escape(sample_new)}</textarea>
      </div>
      <div class="csv-keys">
        <div class="calc-field">
          <label>{'기준 키 열 이름' if is_ko else 'Primary key column'}</label>
          <input type="text" name="key_col" value="sku" style="width:100%;padding:9px;border-radius:8px;border:1px solid var(--border-strong);background:var(--bg);color:var(--ink);font-family:var(--font-mono)">
        </div>
        <div class="calc-field">
          <label>{'비교 제외 열 (쉼표 구분)' if is_ko else 'Ignore columns (comma)'}</label>
          <input type="text" name="ignore_cols" value="updated_at" style="width:100%;padding:9px;border-radius:8px;border:1px solid var(--border-strong);background:var(--bg);color:var(--ink);font-family:var(--font-mono)">
        </div>
      </div>
    </div>
    <div class="receipt-card tone-save">
      <div class="receipt-head"><span class="receipt-id">CSV DIFF RECEIPT // LOCAL</span><span class="receipt-date">0 BYTES SENT</span></div>
      <ul class="receipt-lines" data-out-lines></ul>
      <div class="receipt-totals">
        <div class="receipt-total-row big"><span>{'검출된 변경 내역' if is_ko else 'Detected Changes'}</span><span data-out-total>0</span></div>
      </div>
      <div class="receipt-stamp" role="status"><span>{_e(t["verdict_lbl"])}</span><span data-out-verdict>-</span></div>
      {handoff}
      <div class="diff-table-wrap" tabindex="0" role="region" aria-label="{'변경 내역' if is_ko else 'CSV changes'}">
        <table class="diff-table"><thead><tr><th>TYPE</th><th>KEY</th><th>COL</th><th>FROM</th><th>TO</th></tr></thead><tbody data-out-tbody></tbody></table>
      </div>
      <div class="receipt-actions">
        <button type="button" class="pill-btn" data-download-csv>{'변경내역 CSV 받기 (BOM)' if is_ko else 'Export Diff CSV (BOM)'}</button>
        <button type="button" class="pill-btn" data-download-png="csv-diff-receipt.png">{'PNG 저장' if is_ko else 'Save PNG'}</button>
        <button type="button" class="pill-btn" data-copy-receipt data-copied="{_e(t['copied'])}">{_e(t['copy_receipt'])}</button>
      </div>
      {removed_example}
    </div>
  </div>
</section>"""

    if tool_slug == "saas-stack-tco":
        dh = cfg.pricing.get("databases_hosting", {})
        db_opts = "".join(
            f'<option value="{_e(d["id"])}">{_e(d["name"])} (${d["monthly_usd"]:.0f}/mo)</option>'
            for d in dh.get("databases", [])
        )
        host_opts = "".join(
            f'<option value="{_e(h["id"])}">{_e(h["name"])} (${h["monthly_usd"]:.0f}/mo)</option>'
            for h in dh.get("hosting", [])
        )
        return f"""
<section class="calc-panel" data-calc="saas-stack" data-lang="{lang}">
  <p class="eyebrow">{'1인 SaaS 데이터베이스 · 호스팅 월 고정비 계산기' if is_ko else 'SOLO SAAS INFRA & DATABASE TCO CALCULATOR'}</p>
  <div class="calc-grid">
    <div class="calc-controls">
      <div class="calc-field">
        <label>{'데이터베이스 선택' if is_ko else 'Database layer'}</label>
        <select name="db_id">{db_opts}</select>
      </div>
      <div class="calc-field">
        <label>{'웹 · 백엔드 호스팅' if is_ko else 'Hosting / PaaS layer'}</label>
        <select name="host_id">{host_opts}</select>
      </div>
      <div class="calc-checks">
        <label class="calc-check">
          <span><strong>Resend Pro (50k emails/mo)</strong><br><small style="color:var(--ink-3)">{'월 3,000통 이하는 무료($0)' if is_ko else 'Free under 3,000 emails/mo'}</small></span>
          <span class="mono">$20 <input type="checkbox" name="resend_pro"></span>
        </label>
        <label class="calc-check">
          <span><strong>Clerk Pro (10k+ MAU Auth)</strong><br><small style="color:var(--ink-3)">{'1만 MAU 이하는 무료($0)' if is_ko else 'Free under 10,000 MAU'}</small></span>
          <span class="mono">$25 <input type="checkbox" name="clerk_pro"></span>
        </label>
      </div>
      <div class="calc-field">
        <label>{'표시 통화' if is_ko else 'Currency'}</label>
        <select name="currency">
          <option value="USD">USD ($)</option>
          <option value="KRW" {'selected' if is_ko else ''}>KRW (₩)</option>
        </select>
      </div>
    </div>
    <div class="receipt-card tone-save">
      <div class="receipt-head"><span class="receipt-id">SAAS INFRA RECEIPT</span><span class="receipt-date">{_e(cfg.pricing["verified_date"])}</span></div>
      <ul class="receipt-lines" data-out-lines></ul>
      <div class="receipt-totals">
        <div class="receipt-total-row big"><span>{_e(t["monthly_est"])}</span><span data-out-month>$0</span></div>
        <div class="receipt-total-row"><span>{_e(t["annual_tco"])}</span><span data-out-year>$0</span></div>
      </div>
      <div class="receipt-stamp"><span>{_e(t["verdict_lbl"])}</span><span data-out-verdict>-</span></div>
      <div class="receipt-actions">
        <a class="pill-btn accent-pill" href="{_e(cfg.href('/go/supabase/'))}" target="_blank" rel="sponsored nofollow noopener">Supabase →</a>
        <a class="pill-btn" href="{_e(cfg.href('/go/railway/'))}" target="_blank" rel="sponsored nofollow noopener">Railway →</a>
        <button type="button" class="pill-btn" data-download-png="saas-stack-receipt.png">{'PNG 저장' if is_ko else 'Save PNG'}</button>
        <button type="button" class="pill-btn" data-copy-receipt data-copied="{_e(t['copied'])}">{_e(t['copy_receipt'])}</button>
      </div>
    </div>
  </div>
</section>"""

    if tool_slug == "automation-roi-calculator":
        return f"""
<section class="calc-panel" data-calc="automation-roi" data-lang="{lang}">
  <p class="eyebrow">{'n8n vs Make.com vs Zapier 월 실행 비용 비교 계산기' if is_ko else 'N8N VS MAKE.COM VS ZAPIER OPERATIONS COST CALCULATOR'}</p>
  <div class="calc-grid">
    <div class="calc-controls">
      <div class="calc-field">
        <label>{'월 워크플로우 실행 횟수' if is_ko else 'Monthly workflow executions'} <span data-val="runs">3,000</span></label>
        <input type="range" name="runs" min="250" max="50000" step="250" value="3000">
      </div>
      <div class="calc-field">
        <label>{'워크플로우당 평균 스텝(노드) 수' if is_ko else 'Average steps / actions per workflow'} <span data-val="steps">6</span></label>
        <input type="range" name="steps" min="2" max="20" step="1" value="6">
      </div>
      <div class="calc-field">
        <label>{'표시 통화' if is_ko else 'Currency'}</label>
        <select name="currency">
          <option value="USD">USD ($)</option>
          <option value="KRW" {'selected' if is_ko else ''}>KRW (₩)</option>
        </select>
      </div>
    </div>
    <div class="receipt-card tone-save">
      <div class="receipt-head"><span class="receipt-id">AUTOMATION RECEIPT</span><span class="receipt-date">{_e(cfg.pricing["verified_date"])}</span></div>
      <ul class="receipt-lines" data-out-lines></ul>
      <div class="receipt-totals">
        <div class="receipt-total-row big"><span>{'최저 월 비용 (Self-Host n8n)' if is_ko else 'Lowest Monthly (Self-Host n8n)'}</span><span data-out-low>$6.00</span></div>
        <div class="receipt-total-row"><span>{'Zapier 대비 연간 절감' if is_ko else 'Annual Savings vs Zapier'}</span><span data-out-save>$0</span></div>
      </div>
      <div class="receipt-stamp"><span>{_e(t["verdict_lbl"])}</span><span data-out-verdict>-</span></div>
      <div class="receipt-actions">
        <a class="pill-btn accent-pill" href="{_e(cfg.href('/go/n8n/'))}" target="_blank" rel="sponsored nofollow noopener">n8n →</a>
        <a class="pill-btn" href="{_e(cfg.href('/go/make/'))}" target="_blank" rel="sponsored nofollow noopener">Make.com →</a>
        <button type="button" class="pill-btn" data-download-png="automation-roi-receipt.png">{'PNG 저장' if is_ko else 'Save PNG'}</button>
        <button type="button" class="pill-btn" data-copy-receipt data-copied="{_e(t['copied'])}">{_e(t['copy_receipt'])}</button>
      </div>
    </div>
  </div>
</section>"""

    if tool_slug == "my-stack-receipt":
        presets = [
            ("claude-pro", "Claude Pro (+ Claude Code)", 20.0, "ai", True),
            ("chatgpt-plus", "ChatGPT Plus (+ Codex)", 20.0, "ai", True),
            ("cursor-prem", "Cursor Premium", 30.0, "ai", False),
            ("claude-max", "Claude Max (5x)", 100.0, "ai", False),
            ("supabase-pro", "Supabase Pro (DB+Auth)", 25.0, "infra", True),
            ("neon-launch", "Neon Launch (Serverless PG)", 12.0, "infra", False),
            ("railway-hobby", "Railway Hobby PaaS", 5.0, "infra", True),
            ("vercel-pro", "Vercel Pro (Commercial)", 20.0, "infra", False),
            ("hetzner-cx", "Hetzner CX 4GB VPS", 6.0, "infra", False),
            ("n8n-cloud", "n8n Cloud Starter", 24.0, "auto", False),
            ("make-core", "Make.com Core (10k ops)", 10.59, "auto", False),
            ("zapier-pro", "Zapier Professional", 29.99, "auto", False),
            ("opusclip-pro", "OpusClip Pro (Shorts)", 29.0, "creator", False),
            ("capcut-pro", "CapCut Pro (Shorts)", 19.99, "creator", False),
            ("vrew-std", "Vrew Paid Mid-Tier", 24.0, "creator", False),
        ]
        checks_html = "".join(
            f'<label class="calc-check"><span><strong>{_e(lbl)}</strong></span>'
            f'<span class="mono">${price:.2f} <input type="checkbox" data-stack-item="{_e(lbl)}" data-stack-price="{price}" data-stack-cat="{cat}" {"checked" if on else ""}></span></label>'
            for _id, lbl, price, cat, on in presets
        )
        return f"""
<section class="calc-panel" data-calc="my-stack-receipt" data-lang="{lang}">
  <p class="eyebrow">{'내 AI · 클라우드 · 자동화 월 구독 영수증 PNG 생성기' if is_ko else 'MY TECH STACK RECEIPT PNG GENERATOR & OVERPAY AUDITOR'}</p>
  <div class="calc-grid">
    <div class="calc-controls">
      <div class="calc-field">
        <label>{'영수증 상단 내 닉네임 / 프로젝트명' if is_ko else 'Your handle / project name on receipt'}</label>
        <input type="text" name="handle" value="@solo-builder" style="width:100%;padding:9px;border-radius:8px;border:1px solid var(--border-strong);background:var(--bg);color:var(--ink);font-family:var(--font-mono)">
      </div>
      <div class="calc-checks" style="max-height:330px;overflow:auto;padding-right:4px">{checks_html}</div>
      <div style="display:grid;grid-template-columns:2fr 1fr;gap:8px;margin-top:8px">
        <input type="text" name="custom_name" placeholder="{'직접 추가 (예: Notion Plus)' if is_ko else 'Custom tool (e.g. Linear)'}" style="padding:8px;border-radius:8px;border:1px solid var(--border-strong);background:var(--bg);color:var(--ink);font-family:var(--font-mono);font-size:0.82rem">
        <input type="number" name="custom_price" placeholder="$/mo" min="0" step="1" value="0" style="padding:8px;border-radius:8px;border:1px solid var(--border-strong);background:var(--bg);color:var(--ink);font-family:var(--font-mono);font-size:0.82rem">
      </div>
      <div class="calc-field">
        <label>{'표시 통화' if is_ko else 'Currency'}</label>
        <select name="currency">
          <option value="USD">USD ($)</option>
          <option value="KRW" {'selected' if is_ko else ''}>KRW (₩)</option>
        </select>
      </div>
    </div>
    <div class="receipt-card tone-save">
      <div class="receipt-head"><span class="receipt-id" data-out-handle>STACK RECEIPT // @SOLO-BUILDER</span><span class="receipt-date">{_e(cfg.pricing["verified_date"])}</span></div>
      <ul class="receipt-lines" data-out-lines></ul>
      <div class="receipt-totals">
        <div class="receipt-total-row big"><span>{_e(t["monthly_est"])}</span><span data-out-month>$0</span></div>
        <div class="receipt-total-row"><span>{_e(t["annual_tco"])}</span><span data-out-year>$0</span></div>
      </div>
      <div class="receipt-stamp"><span>{'과지출 진단' if is_ko else 'Audit'}</span><span data-out-verdict>-</span></div>
      <ul class="issue-list" data-out-tips></ul>
      <div class="receipt-actions">
        <button type="button" class="pill-btn accent-pill" data-download-png="my-2026-stack-receipt.png">{'1080px 영수증 PNG 저장' if is_ko else 'Download Receipt PNG'}</button>
        <button type="button" class="pill-btn" data-copy-receipt data-copied="{_e(t['copied'])}">{_e(t['copy_receipt'])}</button>
      </div>
    </div>
  </div>
</section>"""
    return ""


def render_workflows(group: dict[str, Any], cfg: SiteConfig, lang: str) -> str:
    """Free trials and separate, verified offers. A group has no checkout of its own."""
    rows = []
    for key in group["members"]:
        item = cfg.routed_product(key)
        if not item:
            continue
        route = item["go_slug"]
        trial = demo_anchor(item, lang, "workflow-demo")
        if not trial:
            continue
        example = ""
        if item.get("example_url"):
            sample_url = item.get(f"example_url_{lang}") or item["example_url"]
            example = (f'<a class="workflow-example" href="{_e(sample_url)}" '
                       f'target="_blank" rel="noopener">{_e(item[f"example_{lang}"])}</a>')
        href = cfg.href(f"/go/{route}/")
        name, price = item[f"name_{lang}"], item[f"price_label_{lang}"]
        rows.append(
            f'<li><div><strong>{_e(name)}</strong>{trial}{example}</div>'
            f'<a class="workflow-buy" href="{_e(href)}" target="_blank" rel="sponsored nofollow noopener">'
            f'{_e(price)}<small>Gumroad ↗</small></a></li>'
        )
    if not rows:
        return ""
    note = ("아래 체험과 예제는 무료입니다. 저희가 만든 PC용 앱은 각각 따로 구매할 수 있습니다."
            if lang == "ko" else "The demos and examples are free. We sell each desktop app separately on Gumroad.")
    return (f'<section class="workflow-list"><h2>{_e(group[f"name_{lang}"])}</h2>'
            f'<p>{_e(note)}</p><ul>{"".join(rows)}</ul></section>')


def render_product_cta_box(product_key: str, cfg: SiteConfig, lang: str) -> str:
    if not product_key or product_key not in cfg.monetization.get("products", {}):
        return ""
    t = UI[lang]
    prod = cfg.monetization["products"][product_key]
    if "members" in prod:
        return render_workflows(prod, cfg, lang)
    p_name = prod["name_ko" if lang == "ko" else "name_en"]
    p_desc = prod["desc_ko" if lang == "ko" else "desc_en"]
    p_price = prod["price_label_ko" if lang == "ko" else "price_label_en"]
    roi_badge = prod.get("roi_badge_ko" if lang == "ko" else "roi_badge_en", "")
    is_live = bool(prod.get("live") and prod.get("live_url"))
    if is_live and prod.get("go_slug"):
        if not cfg.routed_product(product_key):
            return ""
        target_href = cfg.href(f"/go/{prod['go_slug']}/")
    elif is_live:
        target_href = prod["live_url"]
    else:
        target_href = cfg.href(cfg.lang_path(lang, prod["fallback_url"]))
    cta_txt = ("Gumroad에서 바로 받기 →" if lang == "ko" else "Get Instant Download →") if is_live else t["product_preview_cta"]
    ext = ' target="_blank" rel="sponsored nofollow noopener"' if is_live else ""
    roi_html = f'<span class="roi-pill" style="margin-bottom:8px">{_e(roi_badge)}</span>' if roi_badge else ""
    preview = demo_anchor(prod, lang, "btn btn-secondary")
    if preview:
        cta_txt = "Gumroad에서 구매 →" if lang == "ko" else "Buy on Gumroad →"
    return (
        f'<section class="product-box"><div>'
        f'<p class="eyebrow" style="margin-bottom:4px">{_e(t["product_eyebrow"])} · {_e(p_price)}</p>'
        f'{roi_html}<h3>{_e(p_name)}</h3><p>{_e(p_desc)}</p></div>'
        f'<div class="hero-cta">{preview}<a class="btn btn-primary" href="{_e(target_href)}"{ext}>{_e(cta_txt)}</a></div></section>'
    )


def render_page_shell(
    cfg: SiteConfig,
    *,
    lang: str,
    title: str,
    description: str,
    logical_subpath: str,
    body_html: str,
    og_image_rel: str = "/og/home-en.png",
    og_type: str = "website",
    json_ld_blocks: list[dict[str, Any]] | None = None,
    has_other_lang: bool = True,
    include_pricing_json: bool = False,
    noindex: bool = False,
) -> str:
    t = UI[lang]
    brand = cfg.site["brand"]
    brand_display = brand["name_ko"] if lang == "ko" else brand["name"]
    other_lang = t["other_code"]

    self_path = cfg.lang_path(lang, logical_subpath)
    en_path = cfg.lang_path("en", logical_subpath)
    ko_path = cfg.lang_path("ko", logical_subpath)
    canonical = cfg.abs_url(self_path)
    og_abs = cfg.abs_url(og_image_rel)

    hreflangs = ""
    if has_other_lang and not noindex:
        hreflangs = (
            f'<link rel="alternate" hreflang="en" href="{_e(cfg.abs_url(en_path))}">\n'
            f'<link rel="alternate" hreflang="ko" href="{_e(cfg.abs_url(ko_path))}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{_e(cfg.abs_url(en_path))}">'
        )

    analytics = cfg.site.get("analytics", {})
    extra_head_tags: list[str] = []
    if analytics.get("google_site_verification"):
        extra_head_tags.append(f'<meta name="google-site-verification" content="{_e(analytics["google_site_verification"])}">')
    if analytics.get("naver_site_verification"):
        extra_head_tags.append(f'<meta name="naver-site-verification" content="{_e(analytics["naver_site_verification"])}">')
    if analytics.get("ga4_measurement_id"):
        gid = _e(analytics["ga4_measurement_id"])
        extra_head_tags.append(
            f'<script async src="https://www.googletagmanager.com/gtag/js?id={gid}"></script>'
            f'<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());gtag("config","{gid}");</script>'
        )
    if analytics.get("cloudflare_beacon_token"):
        tok = _e(analytics["cloudflare_beacon_token"])
        extra_head_tags.append(f'<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon=\'{{"token": "{tok}"}}\'></script>')
    if analytics.get("plausible_domain"):
        dom = _e(analytics["plausible_domain"])
        extra_head_tags.append(f'<script defer data-domain="{dom}" src="https://plausible.io/js/script.js"></script>')
    extra_head_html = "\n".join(extra_head_tags)

    adsense_tag = ""
    if cfg.site.get("adsense", {}).get("enabled"):
        pub = cfg.site["adsense"]["publisher_id"]
        adsense_tag = (
            f'<meta name="google-adsense-account" content="ca-{_e(pub)}">'
            f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-{_e(pub)}" crossorigin="anonymous"></script>'
        )

    ld_html = "\n".join(_json_ld(b) for b in (json_ld_blocks or []))
    pricing_script = (
        f'<script id="sr-pricing-data" type="application/json">{json.dumps(cfg.pricing, ensure_ascii=False)}</script>'
        if include_pricing_json
        else ""
    )
    robots_meta = '<meta name="robots" content="noindex,nofollow">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">'

    pillars = cfg.site["pillars"]
    pillar_links = "".join(
        f'<li><a href="{_e(cfg.href(cfg.lang_path(lang, f"/pillar/{p["slug"]}/")))}">{_e(p["name_ko"] if lang == "ko" else p["name_en"])}</a></li>'
        for p in pillars
    )
    switch_href = cfg.href(cfg.lang_path(other_lang, logical_subpath if has_other_lang else "/"))
    year = datetime.now(timezone.utc).year

    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{_e(title)}</title>
<meta name="description" content="{_e(description)}">
{robots_meta}
<link rel="canonical" href="{_e(canonical)}">
{hreflangs}
<meta property="og:type" content="{_e(og_type)}">
<meta property="og:title" content="{_e(title)}">
<meta property="og:description" content="{_e(description)}">
<meta property="og:url" content="{_e(canonical)}">
<meta property="og:site_name" content="{_e(brand_display)}">
<meta property="og:image" content="{_e(og_abs)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{_e(title)}">
<meta name="twitter:description" content="{_e(description)}">
<meta name="twitter:image" content="{_e(og_abs)}">
<link rel="alternate" type="application/rss+xml" title="StackReceipt RSS (EN)" href="{_e(cfg.href('/rss.xml'))}">
<link rel="alternate" type="application/rss+xml" title="스택영수증 RSS (KO)" href="{_e(cfg.href('/ko/rss.xml'))}">
<link rel="alternate" type="application/feed+json" title="StackReceipt JSON Feed" href="{_e(cfg.href('/feed.json'))}">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="{_e(cfg.href('/assets/styles.css'))}">
{adsense_tag}
{extra_head_html}
{ld_html}
</head>
<body>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{_e(cfg.href(cfg.lang_path(lang, '/')))}">
      <span class="brand-mark">SR</span>
      <span>{_e(brand_display)}</span>
      <span class="brand-tag">LEDGER</span>
    </a>
    <nav class="nav-links" aria-label="Main navigation">
      <a href="{_e(cfg.href(cfg.lang_path(lang, '/posts/')))}">{_e(t['nav_guides'])}</a>
      <a href="{_e(cfg.href(cfg.lang_path(lang, '/compare/')))}">{_e(t['nav_compare'])}</a>
      <a href="{_e(cfg.href(cfg.lang_path(lang, '/tools/')))}">{_e(t['nav_tools'])}</a>
      <a href="{_e(cfg.href(cfg.lang_path(lang, '/toolkits/')))}">{_e(t['nav_toolkits'])}</a>
      <a href="{_e(cfg.href(cfg.lang_path(lang, '/methodology/')))}">{_e(t['nav_method'])}</a>
      <a href="{_e(cfg.href(cfg.lang_path(lang, '/sponsor/')))}">{_e(t['nav_sponsor'])}</a>
    </nav>
    <div class="header-actions">
      <a class="pill-btn" href="{_e(switch_href)}" hreflang="{_e(other_lang)}">{_e(t['other_lang'])}</a>
      <button type="button" class="pill-btn" data-theme-toggle aria-label="{_e(t['theme_label'])}">◐</button>
    </div>
  </div>
</header>
<main>{body_html}</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <div class="brand" style="margin-bottom:10px"><span class="brand-mark">SR</span><span>{_e(brand_display)}</span></div>
        <p style="margin:0 0 12px;max-width:40ch">{_e(brand['tagline_ko'] if lang == 'ko' else brand['tagline_en'])}</p>
        <p class="mono" style="font-size:0.75rem;margin:0">AI Crawler Index: <a href="{_e(cfg.href('/llms.txt'))}" style="text-decoration:underline">/llms.txt</a> · <a href="{_e(cfg.href('/llms-full.txt'))}" style="text-decoration:underline">/llms-full.txt</a></p>
      </div>
      <div class="footer-col">
        <h4>{_e(t['footer_col_1'])}</h4>
        <ul>{pillar_links}</ul>
      </div>
      <div class="footer-col">
        <h4>{_e(t['footer_col_2'])}</h4>
        <ul>
          <li><a href="{_e(cfg.href(cfg.lang_path(lang, '/tools/llm-cost-calculator/')))}">{'LLM API 비용 계산기' if lang == 'ko' else 'LLM API Calculator'}</a></li>
          <li><a href="{_e(cfg.href(cfg.lang_path(lang, '/tools/selfhost-vs-vps/')))}">{'맥미니 vs VPS 계산기' if lang == 'ko' else 'Mac mini vs VPS TCO'}</a></li>
          <li><a href="{_e(cfg.href(cfg.lang_path(lang, '/tools/prompt-token-estimator/')))}">{'프롬프트 토큰 추정기' if lang == 'ko' else 'Prompt Token Estimator'}</a></li>
          <li><a href="{_e(cfg.href(cfg.lang_path(lang, '/tools/srt-bilingual-checker/')))}">{'오프라인 SRT 검수기' if lang == 'ko' else 'Offline SRT Checker'}</a></li>
          <li><a href="{_e(cfg.href(cfg.lang_path(lang, '/tools/csv-diff-lite/')))}">{'오프라인 CSV 대조기' if lang == 'ko' else 'Offline CSV Diff Lite'}</a></li>
          <li><a href="{_e(cfg.href(cfg.lang_path(lang, '/tools/shorts-saas-tco/')))}">{'쇼츠 구독 vs 1회결제' if lang == 'ko' else 'Shorts SaaS vs Local'}</a></li>
          <li><a href="{_e(cfg.href(cfg.lang_path(lang, '/tools/saas-stack-tco/')))}">{'1인 SaaS DB·호스팅 계산기' if lang == 'ko' else 'Solo SaaS Infra TCO'}</a></li>
          <li><a href="{_e(cfg.href(cfg.lang_path(lang, '/tools/automation-roi-calculator/')))}">{'n8n vs Make vs Zapier' if lang == 'ko' else 'n8n vs Make vs Zapier'}</a></li>
          <li><a href="{_e(cfg.href(cfg.lang_path(lang, '/compare/')))}">{'1:1 비용 비교 허브' if lang == 'ko' else 'Head-to-Head Compare'}</a></li>
          <li><a href="{_e(cfg.href(cfg.lang_path(lang, '/datasets/')))}">{'오픈 데이터셋 · SVG 배지' if lang == 'ko' else 'Open Dataset & SVG Badges'}</a></li>
          <li><a href="{_e(cfg.href(cfg.lang_path(lang, '/toolkits/')))}">{'오프라인 실무 도구 (Gumroad)' if lang == 'ko' else 'Offline Toolkits (Gumroad)'}</a></li>
          <li><a href="{_e(cfg.href('/pricing.json'))}">Open Pricing JSON</a></li>
          <li><a href="{_e(cfg.href('/ko/rss.xml' if lang == 'ko' else '/rss.xml'))}">RSS Feed</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>{_e(t['footer_col_3'])}</h4>
        <ul>
          <li><a href="{_e(cfg.href(cfg.lang_path(lang, '/about/')))}">{_e(t['nav_about'])}</a></li>
          <li><a href="{_e(cfg.href(cfg.lang_path(lang, '/methodology/')))}">{_e(t['nav_method'])}</a></li>
          <li><a href="{_e(cfg.href(cfg.lang_path(lang, '/disclosure/')))}">{_e(t['disclosure'])}</a></li>
          <li><a href="{_e(cfg.href(cfg.lang_path(lang, '/privacy/')))}">{_e(t['privacy'])}</a></li>
          <li><a href="{_e(cfg.href(cfg.lang_path(lang, '/sponsor/')))}">{_e(t['nav_sponsor'])}</a></li>
          <li><a href="{_e(cfg.href(cfg.lang_path(lang, '/stats/')))}">{'공개 지표 · 통계' if lang == 'ko' else 'Open Live Stats'}</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© {year} {_e(brand['name'])} · Open Source Build on <a href="{_e(brand['github_url'])}" target="_blank" rel="noopener" style="text-decoration:underline">GitHub</a></span>
      <span>Contact: <a href="mailto:{_e(brand['contact_email'])}" style="text-decoration:underline">{_e(brand['contact_email'])}</a></span>
    </div>
  </div>
</footer>
{pricing_script}
<script src="{_e(cfg.href('/assets/app.js'))}" defer></script>
</body>
</html>"""


def render_post_card(post: Post, cfg: SiteConfig, lang: str) -> str:
    t = UI[lang]
    pillar = cfg.pillars_by_slug().get(post.pillar, {})
    pillar_name = pillar.get("name_ko" if lang == "ko" else "name_en", post.pillar)
    tone = post.verdict_tone if post.verdict_tone in ("save", "hybrid", "skip") else "save"
    href = cfg.href(cfg.lang_path(lang, f"/posts/{post.slug}/"))
    search_blob = f"{post.title} {post.summary} {' '.join(post.tags)} {post.verdict} {pillar_name}"
    return (
        f'<a class="card" href="{_e(href)}" data-card-item data-pillar="{_e(post.pillar)}" data-search="{_e(search_blob)}">'
        f'<div><div class="card-meta"><span class="badge">{_e(pillar_name)}</span>'
        f'<span class="badge badge-{tone}">{_e(post.verdict)}</span></div>'
        f'<h3>{_e(post.title)}</h3><p>{_e(post.summary)}</p></div>'
        f'<div class="card-foot"><span>{_e(post.date)} · {post.reading_minutes}{_e(t["min_read"])}</span>'
        f'<strong>{_e(post.total_monthly or t["read_receipt"])}</strong></div></a>'
    )


def render_post_page(
    post: Post,
    all_lang_posts: list[Post],
    tools_meta: list[dict[str, Any]],
    cfg: SiteConfig,
    lang: str,
    has_other_lang: bool,
) -> str:
    t = UI[lang]
    pillar = cfg.pillars_by_slug().get(post.pillar, {})
    pillar_name = pillar.get("name_ko" if lang == "ko" else "name_en", post.pillar)
    pillar_href = cfg.href(cfg.lang_path(lang, f"/pillar/{post.pillar}/"))
    home_href = cfg.href(cfg.lang_path(lang, "/"))

    toc_html = ""
    if post.toc:
        toc_items = "".join(f'<li><a href="#{_e(hid)}">{_e(label)}</a></li>' for hid, label in post.toc)
        toc_html = f'<div class="side-box"><h4>{_e(t["toc"])}</h4><ul class="toc-list">{toc_items}</ul></div>'

    disclosure = cfg.monetization["disclosure_ko" if lang == "ko" else "disclosure_en"]
    chart_html = render_cost_chart_svg(post.chart)
    calc_html = render_calculator_widget(post.tool_slug, cfg, lang) if post.tool_slug else ""
    product_html = render_product_cta_box(post.product_cta, cfg, lang)

    # High-converting mid-article contextual offer strip for readers who don't reach footer
    mid_cta_html = ""
    if post.product_cta and post.product_cta in cfg.monetization.get("products", {}):
        mp = cfg.monetization["products"][post.product_cta]
        if "members" in mp:
            mid_cta_html, product_html = product_html, ""
        elif cfg.routed_product(post.product_cta):
            mp_name = mp["name_ko" if lang == "ko" else "name_en"].split("(")[0].strip()
            mp_roi = mp.get("roi_badge_ko" if lang == "ko" else "roi_badge_en", "")
            mp_href = cfg.href(f"/go/{mp['go_slug']}/")
            mid_cta_html = (
                f'<div class="mid-cta"><p><strong>{_e(mp_name)}</strong>'
                f'<small>{_e(mp_roi)} · {_e(mp["price_label_ko" if lang == "ko" else "price_label_en"].split("·")[0].strip())}</small></p>'
                f'<a class="btn btn-primary" style="padding:9px 14px;font-size:0.86rem" href="{_e(mp_href)}" target="_blank" rel="sponsored nofollow noopener">'
                f'{"바로 보기 →" if lang == "ko" else "View Kit →"}</a></div>'
            )

    canonical_post_url = cfg.abs_url(cfg.lang_path(lang, f"/posts/{post.slug}/"))
    from urllib.parse import quote as _q

    share_text = _q(f"{post.title} — {post.verdict} ({post.total_monthly})")
    share_url = _q(canonical_post_url)
    share_bar_html = (
        f'<div class="share-bar"><span>{"이 영수증 공유하기" if lang == "ko" else "SHARE THIS RECEIPT"}</span>'
        f'<div class="share-btns">'
        f'<button type="button" class="pill-btn" data-download-png="receipt-{_e(post.slug)}.png">{"영수증 PNG 저장" if lang == "ko" else "Save PNG"}</button>'
        f'<button type="button" class="pill-btn" data-share-copy data-copied="{_e(t["copied"])}">{"링크 복사" if lang == "ko" else "Copy Link"}</button>'
        f'<a class="pill-btn" href="https://twitter.com/intent/tweet?text={share_text}&url={share_url}" target="_blank" rel="noopener">X</a>'
        f'<a class="pill-btn" href="https://www.threads.net/intent/post?text={share_text}%20{share_url}" target="_blank" rel="noopener">Threads</a>'
        f"</div></div>"
    )

    faq_html = ""
    if post.faqs:
        items = "".join(
            f'<details class="faq-item"><summary>{_e(f["q"])}</summary><p>{_e(f["a"])}</p></details>'
            for f in post.faqs
        )
        faq_html = f'<section id="faq"><h2>{_e(t["faq_title"])}</h2><div class="faq-list">{items}</div></section>'

    sources_html = ""
    if post.sources:
        sitems = "".join(
            f'<li><a href="{_e(s["url"])}" target="_blank" rel="noopener">{_e(s["label"])}</a>'
            + (f' <span class="mono" style="color:var(--ink-3);font-size:0.8em">({_e(s.get("checked", post.updated))})</span>' if s.get("checked") or post.updated else "")
            + "</li>"
            for s in post.sources
        )
        sources_html = f'<section class="sources-box"><h3>{_e(t["sources_title"])}</h3><ul>{sitems}</ul></section>'

    related = sorted(
        (p for p in all_lang_posts if p.slug != post.slug),
        key=lambda x: (x.pillar == post.pillar, len(set(x.tags) & set(post.tags)), x.date),
        reverse=True,
    )[:3]
    related_html = ""
    if related:
        rcards = "".join(render_post_card(r, cfg, lang) for r in related)
        related_html = f'<section class="section" style="border-bottom:none"><div class="wrap"><div class="section-head"><h2>{_e(t["related_title"])}</h2></div><div class="grid-3">{rcards}</div></div></section>'

    tool_side = ""
    if post.tool_slug:
        tmeta = next((x for x in tools_meta if x["slug"] == post.tool_slug), None)
        if tmeta:
            tname = tmeta["title_ko" if lang == "ko" else "title_en"]
            thref = cfg.href(cfg.lang_path(lang, f"/tools/{post.tool_slug}/"))
            tool_side = (
                f'<div class="side-box"><h4>{_e(t["companion_tool"])}</h4>'
                f'<p style="margin:0 0 10px;font-size:0.88rem;color:var(--ink-2)">{_e(tname)}</p>'
                f'<a class="btn btn-secondary" style="width:100%;justify-content:center;padding:8px 12px;font-size:0.84rem" href="{_e(thref)}">{_e(t["open_tool"])}</a></div>'
            )

    from .comparisons import build_comparison_specs
    from .sponsors import render_sponsor_slot

    pillar_vs = [c for c in build_comparison_specs(cfg) if c.get("pillar") == post.pillar][:4]
    vs_mesh_html = ""
    if pillar_vs:
        vs_links = "".join(
            f'<a class="card" style="padding:14px 16px" href="{_e(cfg.href(cfg.lang_path(lang, f"/compare/{c["slug"]}/")))}">'
            f'<div><div class="card-meta"><span class="badge">VS RECEIPT</span>'
            f'<span class="badge badge-{_e(c.get("verdict_tone", "save"))}">{_e(c["verdict_ko" if lang == "ko" else "verdict_en"])}</span></div>'
            f'<h3 style="font-size:0.96rem;margin:6px 0 4px">{_e(c["title_ko" if lang == "ko" else "title_en"])}</h3></div>'
            f'<div class="card-foot"><span>{"1:1 비교" if lang == "ko" else "Compare"}</span><strong>→</strong></div></a>'
            for c in pillar_vs
        )
        vs_mesh_html = (
            f'<section style="margin:30px 0 18px">'
            f'<h2 style="font-size:1.18rem;margin-bottom:12px">{"관련 1:1 비용 비교 영수증" if lang == "ko" else "Related Head-to-Head Cost Comparisons"}</h2>'
            f'<div class="grid-2">{vs_links}</div></section>'
        )

    sponsor_side = render_sponsor_slot(post.pillar, cfg, lang, compact=True)
    body = f"""
<header class="article-header">
  <div class="wrap">
    <nav class="breadcrumbs" aria-label="Breadcrumb">
      <a href="{_e(home_href)}">{'홈' if lang == 'ko' else 'Home'}</a><span>/</span>
      <a href="{_e(pillar_href)}">{_e(pillar_name)}</a><span>/</span>
      <span>{_e(post.slug)}</span>
    </nav>
    <h1>{_e(post.title)}</h1>
    <p class="article-lead">{_e(post.summary)}</p>
    <div class="byline">
      <span>{_e(cfg.site["brand"]["author_ko" if lang == "ko" else "author"])}</span>
      <span>· {_e(t["verified"])} {_e(post.date)}</span>
      <span>· {_e(t["updated"])} {_e(post.updated)}</span>
      <span>· {post.reading_minutes} {_e(t["min_read"])}</span>
    </div>
  </div>
</header>
<div class="wrap article-layout">
  <article class="prose">
    {render_receipt_card(post, lang, compact=False)}
    {share_bar_html}
    <div class="disclosure-bar">{_e(disclosure)}</div>
    {chart_html}
    {mid_cta_html}
    {post.body_html}
    {calc_html}
    {product_html}
    {vs_mesh_html}
    {faq_html}
    {sources_html}
    {render_sponsor_slot(post.pillar, cfg, lang, compact=False)}
  </article>
  <aside class="sidebar">
    {toc_html}
    {render_receipt_card(post, lang, compact=True)}
    {tool_side}
    {sponsor_side}
  </aside>
</div>
{related_html}
"""

    canonical = cfg.abs_url(cfg.lang_path(lang, f"/posts/{post.slug}/"))
    og_rel = f"/og/{post.slug}-{lang}.png"
    ld_blocks: list[dict[str, Any]] = [
        {
            "@context": "https://schema.org",
            "@type": "TechArticle",
            "headline": post.title,
            "description": post.summary,
            "inLanguage": lang,
            "datePublished": post.date,
            "dateModified": post.updated,
            "image": cfg.abs_url(og_rel),
            "mainEntityOfPage": canonical,
            "author": {"@type": "Organization", "name": cfg.site["brand"]["author"]},
            "publisher": {"@type": "Organization", "name": cfg.site["brand"]["name"], "url": cfg.abs_url("/")},
            "keywords": ", ".join(post.tags),
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": cfg.abs_url(cfg.lang_path(lang, "/"))},
                {"@type": "ListItem", "position": 2, "name": pillar_name, "item": cfg.abs_url(cfg.lang_path(lang, f"/pillar/{post.pillar}/"))},
                {"@type": "ListItem", "position": 3, "name": post.title, "item": canonical},
            ],
        },
    ]
    if post.faqs:
        ld_blocks.append(
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}}
                    for f in post.faqs
                ],
            }
        )

    brand_name = cfg.site["brand"]["name_ko" if lang == "ko" else "name"]
    return render_page_shell(
        cfg,
        lang=lang,
        title=f"{post.title} · {brand_name}",
        description=post.summary,
        logical_subpath=f"/posts/{post.slug}/",
        body_html=body,
        og_image_rel=og_rel,
        og_type="article",
        json_ld_blocks=ld_blocks,
        has_other_lang=has_other_lang,
        include_pricing_json=bool(post.tool_slug),
    )


def render_static_policy_page(
    cfg: SiteConfig,
    *,
    lang: str,
    slug: str,
    title: str,
    description: str,
    body_html: str,
) -> str:
    brand_name = cfg.site["brand"]["name_ko" if lang == "ko" else "name"]
    wrapped = f"""
<header class="article-header">
  <div class="wrap-narrow">
    <p class="eyebrow">{_e(brand_name.upper())} // {_e(slug.upper())}</p>
    <h1>{_e(title)}</h1>
    <p class="article-lead">{_e(description)}</p>
  </div>
</header>
<div class="wrap-narrow" style="padding:32px 22px 64px">
  <article class="prose">{body_html}</article>
</div>"""
    return render_page_shell(
        cfg,
        lang=lang,
        title=f"{title} · {brand_name}",
        description=description,
        logical_subpath=f"/{slug}/",
        body_html=wrapped,
        og_image_rel=f"/og/home-{lang}.png",
        json_ld_blocks=[
            {
                "@context": "https://schema.org",
                "@type": "WebPage",
                "name": title,
                "description": description,
                "url": cfg.abs_url(cfg.lang_path(lang, f"/{slug}/")),
                "inLanguage": lang,
            }
        ],
    )
