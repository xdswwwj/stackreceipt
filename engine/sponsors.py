"""Carbon-style native Developer Sponsor Slots & full B2B Media Kit (/sponsor/ & /ko/sponsor/)."""
from __future__ import annotations

import html
import urllib.parse
from typing import Any

from .config import SiteConfig
from .templates import render_page_shell


def render_sponsor_slot(pillar_slug: str, cfg: SiteConfig, lang: str, *, compact: bool = False) -> str:
    """Render either an active paid sponsor or a clean self-serve 'Sponsor this slot' house card."""
    is_ko = lang == "ko"
    slots = (cfg.sponsors or {}).get("slots", {})
    slot = slots.get(pillar_slug) or slots.get("ai-coding-economics") or {}
    if not slot:
        return ""

    if slot.get("active") and slot.get("url"):
        badge = "SPONSORED" if not is_ko else "스폰서"
        name = slot.get("sponsor_name", "Partner")
        tagline = slot.get("tagline_ko" if is_ko else "tagline_en", "")
        cta = slot.get("cta_ko" if is_ko else "cta_en", "Learn more →")
        href = slot["url"]
        rel_attrs = ' target="_blank" rel="sponsored nofollow noopener"'
    else:
        badge = "SPONSOR SLOT · OPEN" if not is_ko else "협찬 슬롯 · 예약 가능"
        name = slot.get("house_title_ko" if is_ko else "house_title_en", "Sponsor StackReceipt")
        tagline = slot.get("house_desc_ko" if is_ko else "house_desc_en", "")
        cta = "미디어킷 · 단가 보기 →" if is_ko else "View Media Kit →"
        href = cfg.href(cfg.lang_path(lang, "/sponsor/"))
        rel_attrs = ""

    cls = "sponsor-card compact" if compact else "sponsor-card"
    return (
        f'<aside class="{cls}" aria-label="Sponsor">'
        f'<div class="sponsor-meta"><span class="sponsor-tag">{html.escape(badge)}</span>'
        f'<a class="sponsor-why" href="{html.escape(cfg.href(cfg.lang_path(lang, "/sponsor/")))}">'
        f'{"협찬 안내" if is_ko else "Advertise"}</a></div>'
        f'<strong class="sponsor-title">{html.escape(name)}</strong>'
        f'<p class="sponsor-desc">{html.escape(tagline)}</p>'
        f'<a class="sponsor-cta" href="{html.escape(href)}"{rel_attrs}>{html.escape(cta)}</a>'
        f'</aside>'
    )


def render_media_kit_page(
    cfg: SiteConfig,
    *,
    lang: str,
    en_posts: int,
    ko_posts: int,
    tools_count: int,
    comparisons_count: int,
    badges_count: int,
) -> str:
    is_ko = lang == "ko"
    brand_name = cfg.site["brand"]["name_ko" if is_ko else "name"]
    email = (cfg.sponsors or {}).get("booking_email") or cfg.site["brand"]["contact_email"]
    verified = cfg.pricing["verified_date"]
    pledge = (cfg.sponsors or {}).get("editorial_pledge_ko" if is_ko else "editorial_pledge_en", "")

    title = (
        f"협찬 · 스폰서십 미디어킷 (Media Kit) · {brand_name}"
        if is_ko
        else f"Sponsor & Partner Media Kit · {brand_name}"
    )
    desc = (
        "AI 개발툴·클라우드 DB·업무 자동화·개발자 하드웨어 결제 직전 독자에게 닿는 스택영수증(영문+한국어) 협찬 패키지, 슬롯 구조, 공개 지표 안내."
        if is_ko
        else "Sponsor interactive TCO calculators, head-to-head buyer comparisons, and reproducible bilingual cost receipts reaching AI engineers and solo SaaS founders."
    )

    pkg_cards = []
    for pkg in (cfg.sponsors or {}).get("packages", []):
        pname = pkg["name_ko" if is_ko else "name_en"]
        pprice = pkg["price_ko" if is_ko else "price_en"]
        pplace = pkg["placement_ko" if is_ko else "placement_en"]
        pfit = pkg["best_for_ko" if is_ko else "best_for_en"]
        subj = urllib.parse.quote(f"[StackReceipt Sponsor Inquiry] {pkg['name_en']}")
        body_q = urllib.parse.quote(
            f"Brand / Product URL:\nPreferred Package: {pkg['name_en']}\nTarget Pillar / Calculator:\nOfficial Pricing Page URL:\nDesired Launch Month:"
        )
        mailto = f"mailto:{email}?subject={subj}&body={body_q}"
        pkg_cards.append(
            f'<div class="toolkit-card">'
            f'<div><span class="roi-pill">{html.escape(pkg["id"].upper())}</span>'
            f'<h3 style="margin:10px 0 6px">{html.escape(pname)}</h3>'
            f'<div class="toolkit-price" style="margin-bottom:10px">{html.escape(pprice)}</div>'
            f'<p style="color:var(--ink-2);font-size:0.92rem">{html.escape(pplace)}</p>'
            f'<p style="color:var(--ink-3);font-size:0.82rem;margin-top:8px"><strong>{"추천 브랜드:" if is_ko else "Ideal for:"}</strong> {html.escape(pfit)}</p>'
            f'</div>'
            f'<a class="btn btn-primary" href="{html.escape(mailto)}">{"이 슬롯 문의하기 →" if is_ko else "Book This Slot →"}</a>'
            f'</div>'
        )

    pillar_rows = []
    for p in cfg.site["pillars"]:
        pname = p["name_ko" if is_ko else "name_en"]
        pdesc = p["desc_ko" if is_ko else "desc_en"]
        slot_state = "BOOKED" if (cfg.sponsors or {}).get("slots", {}).get(p["slug"], {}).get("active") else ("예약 가능" if is_ko else "OPEN")
        pillar_rows.append(
            f"<tr><td><strong>{html.escape(pname)}</strong></td>"
            f"<td>{html.escape(pdesc)}</td>"
            f"<td><span class='badge badge-save'>{html.escape(slot_state)}</span></td></tr>"
        )

    body_html = f"""
<header class="article-header"><div class="wrap">
  <p class="eyebrow">SPONSOR MEDIA KIT · EN + KO TECHNICAL AUDIENCE · UPDATED {html.escape(verified)}</p>
  <h1>{'스택영수증 협찬 · 스폰서십 미디어킷' if is_ko else 'StackReceipt Sponsor & Partner Media Kit'}</h1>
  <p class="article-lead">{html.escape(desc)}</p>
  <div class="hero-cta" style="margin-top:18px">
    <a class="btn btn-primary" href="mailto:{html.escape(email)}?subject=StackReceipt%20Sponsorship%20Inquiry">{'협찬·제휴 직접 문의 →' if is_ko else 'Direct Sponsor Inquiry →'}</a>
    <a class="btn btn-ghost" href="{html.escape(cfg.href(cfg.lang_path(lang, '/tools/')))}">{'계산기 9종 미리보기' if is_ko else 'Preview Live Calculators'}</a>
    <a class="btn btn-ghost" href="{html.escape(cfg.site['brand']['github_url'])}/discussions/1" target="_blank" rel="noopener">GitHub Discussions</a>
  </div>
</div></header>

<section class="section"><div class="wrap">
  <div class="grid-3" style="margin-bottom:32px">
    <div class="card"><div><span class="badge badge-save">VERIFIED INVENTORY</span><h3 style="margin-top:10px">{en_posts + ko_posts} {'영·국문 영수증 글' if is_ko else 'Bilingual Cost Receipts'}</h3><p>{'공식 요금표 출처와 실행 코드를 포함한 심층 분석(영어 + 한국어 동시 발행).' if is_ko else 'Deep-dive EN + KO breakdowns backed by official pricing tables and reproducible code.'}</p></div></div>
    <div class="card"><div><span class="badge badge-save">HIGH BUYER INTENT</span><h3 style="margin-top:10px">{tools_count} {'무료 계산기' if is_ko else 'Interactive Tools'} · {comparisons_count} {'1:1 비교' if is_ko else 'VS Pages'}</h3><p>{'실제로 결제 직전 비용을 계산해 보는 개발자·1인 SaaS 창업자·팀장 유입.' if is_ko else 'High-intent visitors calculating real monthly spend right before choosing a vendor.'}</p></div></div>
    <div class="card"><div><span class="badge badge-save">OPEN DATA & GEO</span><h3 style="margin-top:10px">{badges_count} {'라이브 SVG 배지' if is_ko else 'Live SVG Badges'} · JSON</h3><p>{'Schema.org Dataset, /pricing.json, /llms.txt, GitHub Gists & Discussions 멀티 배포.' if is_ko else 'Schema.org Dataset, open pricing JSON, /llms.txt, and public GitHub developer distribution.'}</p></div></div>
  </div>

  <div class="prose" style="max-width:100%">
    <h2>{'1. 투명 협찬 패키지 & 단가표' if is_ko else '1. Transparent Sponsorship Packages'}</h2>
    <p>{'팝업·방해형 배너 없이 개발자가 신뢰하는 Carbon Ads 스타일 네이티브 카드와 재현 가능한 실측 리뷰만 운영합니다.' if is_ko else 'Zero popups, zero intrusive ad networks. Only Carbon-style native developer cards and reproducible benchmark receipts.'}</p>
  </div>
  <div class="grid-3" style="margin:18px 0 36px">{"".join(pkg_cards)}</div>

  <div class="prose" style="max-width:100%">
    <h2>{'2. 4대 협찬 타깃 기둥 & 슬롯 현황' if is_ko else '2. Four Sponsor-First Content Pillars & Slot Availability'}</h2>
    <div class="table-wrap"><table>
      <thead><tr>
        <th>{'기둥 (카테고리)' if is_ko else 'Pillar'}</th>
        <th>{'핵심 커버 영역 & 매칭 스폰서' if is_ko else 'Coverage & Ideal Sponsors'}</th>
        <th>{'상태' if is_ko else 'Slot Status'}</th>
      </tr></thead>
      <tbody>{"".join(pillar_rows)}</tbody>
    </table></div>

    <h2>{'3. 편집 독립성 원칙' if is_ko else '3. Editorial Independence Pledge'}</h2>
    <div class="disclosure-bar">{html.escape(pledge)}</div>
    <p>{'제품 대여(NAS·미니PC·모니터·키보드·독), SaaS 크레딧/제휴 파트너 등록, 또는 유료 스폰서 슬롯 예약은 ' if is_ko else 'For hardware review units (NAS, mini PCs, docks, monitors, keyboards), SaaS affiliate partnerships, or paid sponsor slots, email '}<a href="mailto:{html.escape(email)}"><strong>{html.escape(email)}</strong></a>{'로 공식 요금표·제품 URL과 희망 일정을 보내 주세요.' if is_ko else ' with your product URL, official pricing page, and preferred launch window.'}</p>
  </div>
</div></section>"""

    return render_page_shell(
        cfg,
        lang=lang,
        title=title,
        description=desc,
        logical_subpath="/sponsor/",
        body_html=body_html,
        og_image_rel=f"/og/home-{lang}.png",
    )
