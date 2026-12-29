"""Full static site builder for StackReceipt (EN + KO, calculators, GEO llms.txt, RSS, sitemap, /go/ router)."""
from __future__ import annotations

import html
import json
import shutil
from datetime import date, datetime, timezone
from email.utils import format_datetime
from pathlib import Path
from typing import Any

from .assets import APP_JS, STYLES_CSS
from .badges import generate_badges, render_datasets_page
from .charts import generate_og_image
from .comparisons import build_comparison_specs, render_comparison_page
from .config import CONTENT_DIR, DIST_DIR, ROOT, TOOLS_DIR, SiteConfig
from .rate_history import ARCHIVE, PAGE_UPDATED
from .content import Post, load_all_posts, render_markdown
from .sponsors import render_media_kit_page, render_sponsor_slot
from .stats_page import render_stats_page
from .templates import (
    UI,
    demo_anchor,
    render_calculator_widget,
    render_page_shell,
    render_post_card,
    render_post_page,
    render_product_cta_box,
    render_receipt_card,
    render_static_policy_page,
)


def _write(out: Path, rel: str, content: str) -> None:
    dest = out / rel.lstrip("/")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(content, encoding="utf-8")


def _load_tools(tools_dir: Path) -> list[dict[str, Any]]:
    if not tools_dir.is_dir():
        return []
    items = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(tools_dir.glob("*.json"))]
    items.sort(key=lambda x: x.get("order", 99))
    return items


def _page_date(updated: str | None, fallback: str) -> str:
    """Editorial change dates are independent of build time and pricing checks."""
    return date.fromisoformat(updated or fallback).isoformat()


def _policy_pages(cfg: SiteConfig, lang: str) -> list[tuple[str, str, str, str]]:
    email = cfg.site["brand"]["contact_email"]
    repo = cfg.site["brand"]["github_url"]
    pub = cfg.site["adsense"]["publisher_id"]
    verified = cfg.pricing["verified_date"]
    if lang == "ko":
        return [
            (
                "about",
                "스택영수증 소개",
                "AI 코딩 도구·로컬 자동화·1인 빌더 인프라의 실제 비용과 한도를 출처 기반으로 검증하는 독립 기술 리서치 블로그입니다.",
                f"""
<h2>왜 스택영수증을 만들었는가</h2>
<p>2026년 현재 AI 개발 도구와 클라우드 인프라 시장은 매달 새 요금제와 모델이 쏟아집니다. 대부분의 블로그 글은 보도자료를 베끼거나 "상황에 따라 다릅니다"로 끝납니다.</p>
<p><strong>스택영수증(StackReceipt)</strong>은 모든 글을 <strong>항목별 비용 영수증</strong>으로 시작합니다. 공식 요금표 원문, 소비전력·트래픽 한도, 12개월 총소유비용(TCO)을 계산하고 브라우저에서 직접 수치를 바꿔 볼 수 있는 인터랙티브 계산기를 함께 제공합니다.</p>
<h2>운영 원칙</h2>
<ul>
  <li><strong>원문 출처 필수</strong>: 모든 가격·한도·정책 수치는 검증 날짜({verified})와 공식 문서 링크를 함께 적습니다.</li>
  <li><strong>허구 경험 금지</strong>: 직접 실행·검증하지 않은 일화나 지어낸 벤치마크 숫자를 쓰지 않습니다.</li>
  <li><strong>영어·한국어 동시 발행</strong>: 글로벌 공식 문서의 정확한 수치를 영어 원문과 한국어 현지화 버전으로 함께 제공합니다.</li>
  <li><strong>오픈 빌드</strong>: 사이트 빌드 엔진과 검증 테스트는 <a href="{repo}" target="_blank" rel="noopener">GitHub 공개 저장소</a>에 투명하게 공개합니다.</li>
</ul>
<h2>문의</h2>
<p>가격 변동 제보, 오류 수정, 협찬·제휴 문의: <a href="mailto:{email}">{email}</a></p>
""",
            ),
            (
                "methodology",
                "검증 기준 및 자동 발행 파이프라인",
                "모든 영수증 수치와 비교 표가 어떤 절차를 거쳐 검증되고 갱신되는지 공개합니다.",
                f"""
<h2>1. 공식 출처 우선 원칙</h2>
<p>모든 LLM 토큰 단가, 구독 요금, VPS 단가, 호스팅 트래픽 한도는 제3자 요약이 아니라 각 공급자의 공식 요금표와 기술 문서를 확인한 뒤 <code>config/pricing-2026.json</code> 단일 진실 원본에 기록합니다. 현재 기준 검증일은 <strong>{verified}</strong>입니다.</p>
<h2>2. 재현 가능한 계산식</h2>
<p>기사 본문의 비용 표와 인터랙티브 계산기는 동일한 JSON 가격 데이터를 읽습니다. 사용량(일 요청 수, 캐시 적중률, 소비전력, 운영 개월 수)을 바꾸면 독자 본인의 실제 영수증이 즉시 재계산됩니다.</p>
<h2>3. 발행 전 3중 품질 관문</h2>
<ul>
  <li><strong>결정론적 감사(audit.py)</strong>: 깨진 링크, JSON-LD 스키마 오류, 영문↔국문 <code>hreflang</code> 누락, 출처 미기재, AI 상투어 남용, 비밀키·개인정보 유출 패턴을 자동 차단합니다.</li>
  <li><strong>교차 AI 비평 검토</strong>: 자동 생성 초안은 서로 다른 모델의 비평 검토를 통과하지 못하면 발행하지 않고 초안 폴더에 보류합니다(Fail-Closed).</li>
  <li><strong>지속적 신선도 갱신</strong>: 공개 피드 모니터링과 정기 가격 재점검을 통해 오래된 수치를 갱신합니다.</li>
</ul>
""",
            ),
            (
                "disclosure",
                "제휴 링크 및 AI 활용 고지",
                "수익화 구조(제휴 링크·자체 도구·광고·협찬)와 AI 자동화 활용 범위를 투명하게 밝힙니다.",
                f"""
<h2>수익화 및 제휴 고지</h2>
<p>스택영수증은 무료로 양질의 비용 계산기와 리서치를 유지하기 위해 아래 네 가지 방식으로 수익을 만듭니다.</p>
<ol>
  <li><strong>제휴 링크(/go/ 경로)</strong>: 일부 클라우드·SaaS·하드웨어 링크는 파트너 프로그램 활성화 시 소정의 수수료를 받을 수 있습니다. 독자에게 추가 비용이 발생하지 않으며, 링크에는 <code>rel="sponsored nofollow"</code> 속성을 부여합니다.</li>
  <li><strong>자체 제작 오프라인 도구 및 템플릿</strong>: 실무에서 서버 전송 없이 쓰는 브라우저 도구와 워크플로우 키트를 판매합니다.</li>
  <li><strong>디스플레이 광고 및 개발자 스폰서십</strong>: 향후 승인된 도메인에 비침해적 광고(Google AdSense 등) 또는 명확히 표시된 스폰서 배너를 배치할 수 있습니다.</li>
</ol>
<p><strong>편집 독립성</strong>: 어떠한 파트너나 광고주도 비용 영수증의 수치나 판정(BUY/SELF-HOST/SKIP)을 돈으로 바꿀 수 없습니다.</p>
<h2>AI 활용 투명성</h2>
<p>본 사이트의 리서치 수집, 영문↔한국어 번역 보조, 초안 작성 및 품질 감사에는 AI 도구와 자동화 파이프라인이 활용됩니다. 모든 수치와 출처는 자동 검증 스크립트와 교차 검토 관문을 거쳐 발행합니다.</p>
""",
            ),
            (
                "privacy",
                "개인정보처리방침",
                "스택영수증의 브라우저 로컬 계산 원칙, 쿠키, 광고 및 분석 도구 처리 기준을 안내합니다.",
                f"""
<h2>1. 입력 데이터는 서버로 전송되지 않습니다</h2>
<p>스택영수증의 모든 계산기(LLM 비용 계산기, 맥미니 vs VPS TCO 계산기, AI 코딩 스택 영수증)는 100% 사용자 브라우저(JavaScript) 안에서 동작합니다. 입력한 토큰 수, 요금, 설정값은 외부 서버로 전송되거나 저장되지 않습니다.</p>
<h2>2. 로컬 저장소(localStorage)</h2>
<p>라이트/다크 테마 선택(<code>sr-theme</code>)을 기억하기 위해 브라우저 <code>localStorage</code>만 사용합니다.</p>
<h2>3. 제3자 광고 및 분석(활성화 시)</h2>
<p>향후 Google AdSense(게시자 ID: <code>{pub}</code>) 등 제3자 광고 서비스가 활성화될 경우, Google 및 파트너는 쿠키를 사용하여 이전 방문 기록 기반 광고를 제공할 수 있습니다. 사용자는 <a href="https://adssettings.google.com/" target="_blank" rel="noopener">Google 광고 설정</a>에서 맞춤 광고를 해제할 수 있습니다.</p>
<h2>4. 외부 링크</h2>
<p>공식 요금표 및 제휴 링크(/go/)를 클릭해 이동한 외부 사이트의 개인정보 처리는 해당 사이트의 정책을 따릅니다.</p>
<h2>5. 문의처</h2>
<p>개인정보 관련 문의: <a href="mailto:{email}">{email}</a> (최종 개정: {verified})</p>
""",
            ),
            (
                "sponsor",
                "협찬·스폰서십 안내",
                "개발자·AI 빌더·솔로프리너 독자층에게 제품과 벤치마크를 투명하게 소개합니다.",
                f"""
<h2>독자층</h2>
<p>스택영수증 독자는 AI 코딩 도구, 클라우드 VPS, 자동화 스택, 로컬 인프라 구매 결정을 내리는 <strong>실무 개발자·1인 창업가·기술 팀장</strong>입니다. 영어권(글로벌)과 한국어권 독자 모두에게 노출됩니다.</p>
<h2>가능한 협업 형태</h2>
<ul>
  <li><strong>계산기·벤치마크 스폰서 슬롯</strong>: 관련 기둥(Pillar) 페이지와 계산기 하단에 텍스트 중심 스폰서 카드 배치 (팝업·침해형 배너 없음)</li>
  <li><strong>투명한 비용 검증 리뷰</strong>: 공식 요금표·한도·실사용 TCO를 동일 기준으로 검증하는 스폰서 표시 영수증 발행 (판정 조작 불가 조건)</li>
  <li><strong>뉴스레터·RSS 피드 스폰서</strong>: 영어/한국어 피드 구독자 대상 단일 스폰서 슬롯</li>
</ul>
<h2>문의</h2>
<p>제품 URL, 공식 요금표 링크, 희망 기간을 적어 <a href="mailto:{email}">{email}</a>로 보내 주세요.</p>
""",
            ),
        ]

    return [
        (
            "about",
            "About StackReceipt",
            "An independent empirical cost-breakdown and benchmark publication for AI developer tools, local automation, and solo-builder stacks.",
            f"""
<h2>Why StackReceipt Exists</h2>
<p>AI models, coding subscriptions, and cloud hosting tiers change every month. Most articles either paraphrase marketing copy or end with vague advice.</p>
<p><strong>StackReceipt</strong> leads every guide with an <strong>itemized cost receipt</strong>: verified official pricing, bandwidth or watt-level constraints, 12-month Total Cost of Ownership (TCO), and interactive browser calculators so builders can plug in their own workload.</p>
<h2>Editorial Principles</h2>
<ul>
  <li><strong>Official Sources First</strong>: Every pricing figure and limit links directly to the vendor's official pricing or documentation page with a verified date ({verified}).</li>
  <li><strong>Zero Fabricated Anecdotes</strong>: We never invent personal stories or synthetic benchmark claims. Calculations are transparent and reproducible.</li>
  <li><strong>Bilingual EN + KO Publishing</strong>: Every receipt is published in both English and Korean with synchronized data and proper <code>hreflang</code> linking.</li>
  <li><strong>Open Build &amp; Verification</strong>: Our static site generator and automated audit gate are open for inspection on <a href="{repo}" target="_blank" rel="noopener">GitHub</a>.</li>
</ul>
<h2>Contact</h2>
<p>Corrections, pricing updates, and sponsorship inquiries: <a href="mailto:{email}">{email}</a></p>
""",
        ),
        (
            "methodology",
            "Methodology & Automated Quality Gate",
            "How StackReceipt verifies pricing data, builds reproducible TCO math, and enforces fail-closed publishing quality.",
            f"""
<h2>1. Single Source of Truth Pricing</h2>
<p>All LLM API token prices, IDE subscription tiers, VPS plans, and hardware specs are stored in <code>config/pricing-2026.json</code> (last verified <strong>{verified}</strong>) with canonical vendor documentation URLs. Both our editorial receipts and interactive calculators read from the exact same dataset.</p>
<h2>2. Reproducible Formulas</h2>
<p>Every monthly cost, cache-savings estimate, and hardware break-even calculation is client-side inspectable JavaScript. No opaque black-box scoring.</p>
<h2>3. Three-Layer Pre-Publish Gate</h2>
<ul>
  <li><strong>Deterministic Audit (<code>audit.py</code>)</strong>: Verifies zero broken internal links, valid JSON-LD schemas, bilingual <code>hreflang</code> parity, official sources, anti-cliché checks, and secret/privacy leak protection.</li>
  <li><strong>Adversarial Multi-Model Review</strong>: Automated drafts undergo cross-model critique for factual accuracy and math consistency; drafts failing any gate stay unpublished (fail-closed).</li>
  <li><strong>Scheduled Freshness Monitoring</strong>: Public developer feeds and pricing baselines are checked continuously so guides stay current.</li>
</ul>
""",
        ),
        (
            "disclosure",
            "Affiliate & AI Transparency Disclosure",
            "Clear disclosure of how StackReceipt earns revenue and where AI automation is used in publishing.",
            f"""
<h2>Revenue &amp; Affiliate Disclosure</h2>
<p>StackReceipt keeps its calculators and guides free to read through four transparent channels:</p>
<ol>
  <li><strong>Affiliate Links (<code>/go/</code> routes)</strong>: Certain cloud, SaaS, and hardware links may earn a commission at zero extra cost to you once partner programs are active. All routed links carry <code>rel="sponsored nofollow"</code>.</li>
  <li><strong>First-Party Digital Toolkits</strong>: Offline privacy-first browser utilities and structured workflow kits built for solo builders and operators.</li>
  <li><strong>Non-Intrusive Ads &amp; Sponsorships</strong>: Approved display placements (such as Google AdSense or developer ad networks) and clearly labeled benchmark sponsorships.</li>
</ol>
<p><strong>Editorial Independence</strong>: Partners cannot purchase a favorable receipt verdict. All pricing numbers cite official documentation.</p>
<h2>AI Assistance Disclosure</h2>
<p>StackReceipt uses automated data collection, AI-assisted drafting/translation (English and Korean), and automated verification scripts to maintain bilingual coverage. Every published article must pass deterministic link, schema, source, and factual checks before deployment.</p>
""",
        ),
        (
            "privacy",
            "Privacy Policy",
            "How StackReceipt handles local browser calculations, theme preferences, cookies, and third-party ad networks.",
            f"""
<h2>1. Zero Server Uploads in Calculators</h2>
<p>All calculators on StackReceipt run 100% locally inside your web browser. Token volumes, subscription selections, and TCO inputs are never transmitted to or stored on any server.</p>
<h2>2. Local Storage</h2>
<p>We store a single preference key (<code>sr-theme</code>) in your browser's <code>localStorage</code> to remember dark or light mode.</p>
<h2>3. Advertising &amp; Cookies</h2>
<p>When Google AdSense (Publisher ID: <code>{pub}</code>) or developer advertising partners are enabled on a custom domain, third-party vendors may use cookies to serve relevant ads. You can manage personalized ad preferences at <a href="https://adssettings.google.com/" target="_blank" rel="noopener">Google Ads Settings</a>.</p>
<h2>4. External Outbound Links</h2>
<p>Outbound vendor and <code>/go/</code> redirect links lead to third-party sites governed by their own privacy policies.</p>
<h2>5. Contact</h2>
<p>Privacy questions: <a href="mailto:{email}">{email}</a> (Effective: {verified})</p>
""",
        ),
        (
            "sponsor",
            "Sponsor StackReceipt",
            "Reach high-intent developers, solo founders, and AI automation builders comparing tools right before purchase.",
            f"""
<h2>Audience</h2>
<p>StackReceipt serves technical decision-makers — full-stack engineers, indie hackers, and automation operators comparing AI APIs, coding agents, VPS providers, and local infrastructure across English and Korean markets.</p>
<h2>Sponsorship Formats</h2>
<ul>
  <li><strong>Calculator &amp; Pillar Sponsorship</strong>: Clean text-first sponsor placement beneath high-intent interactive calculators (zero intrusive popups).</li>
  <li><strong>Sponsored Benchmark Audit</strong>: Transparently labeled cost &amp; limit teardown evaluated with our exact public methodology (verdicts remain strictly independent).</li>
  <li><strong>RSS &amp; JSON Feed Placement</strong>: Dedicated sponsor note inside our English and Korean technical feeds.</li>
</ul>
<h2>Get in Touch</h2>
<p>Email <a href="mailto:{email}">{email}</a> with your product URL, official pricing page, and preferred dates.</p>
""",
        ),
    ]


TOOLKITS = ("csv-change-desk", "bilingual-srt-desk", "sku-photo-desk", "row-keeper", "long2short-studio", "next-session")


def _render_toolkits_section(cfg: SiteConfig, lang: str, full_page: bool = False) -> str:
    is_ko = lang == "ko"
    featured_keys = TOOLKITS if full_page else TOOLKITS[:2]
    cards = []
    for key in featured_keys:
        prod = cfg.routed_product(key)
        if not prod:
            continue
        name = prod["name_ko" if is_ko else "name_en"]
        desc = prod["desc_ko" if is_ko else "desc_en"]
        price = prod["price_label_ko" if is_ko else "price_label_en"]
        roi = prod.get("roi_badge_ko" if is_ko else "roi_badge_en", "")
        href = cfg.href(f"/go/{prod['go_slug']}/")
        cta = "Gumroad에서 구매 →" if is_ko else "Buy on Gumroad →"
        preview = demo_anchor(prod, lang, "pill-btn")
        cards.append(
            f'<div class="toolkit-card">'
            f'<div><div class="card-meta"><span class="badge badge-save">{"즉시 다운로드 · LIVE" if is_ko else "LIVE · ONE-TIME"}</span>'
            f'<span class="roi-pill">{html.escape(roi)}</span></div>'
            f'<h3 style="margin:10px 0 8px;font-size:1.22rem">{html.escape(name)}</h3>'
            f'<p style="margin:0;color:var(--ink-2);font-size:0.94rem">{html.escape(desc)}</p></div>'
            f'<div style="display:flex;justify-content:space-between;align-items:center;gap:14px;flex-wrap:wrap;padding-top:14px;border-top:1px dashed var(--border-strong)">'
            f'<span class="toolkit-price">{html.escape(price.split("·")[0].strip())}</span>'
            f'{preview}'
            f'<a class="btn btn-primary" href="{html.escape(href)}" target="_blank" rel="sponsored nofollow noopener">{html.escape(cta)}</a>'
            f'</div></div>'
        )
    if full_page:
        return f'<div class="grid-2">{"".join(cards)}</div>'
    return f"""
<section class="section">
  <div class="wrap">
    <div class="section-head">
      <div>
        <h2>{'구독료 대신 1회 결제 오프라인 실무 도구' if is_ko else 'One-Time Offline Toolkits (Live on Gumroad)'}</h2>
        <p>{'외부 서버 업로드 0% · 월 구독 0원 · 지금 바로 내려받아 쓰는 자체 제작 실무 키트입니다.' if is_ko else 'Zero cloud uploads, zero recurring monthly fees — first-party desktop kits built from our own workflow receipts.'}</p>
      </div>
      <a class="pill-btn" href="{html.escape(cfg.href(cfg.lang_path(lang, '/toolkits/')))}">{'도구 비교 보기 →' if is_ko else 'Compare toolkits →'}</a>
    </div>
    <div class="grid-2">{"".join(cards)}</div>
  </div>
</section>"""


def _render_toolkits_page(cfg: SiteConfig, posts: list[Post], lang: str) -> str:
    is_ko = lang == "ko"
    brand_name = cfg.site["brand"]["name_ko" if is_ko else "name"]
    title = "오프라인 실무 도구 (1회 결제 · 구독 없음)" if is_ko else "One-Time Offline Toolkits (Zero Subscriptions)"
    desc = (
        "CSV 비교, 상품 사진 파일명 정리, 이중 자막 병합, 쇼츠 편집, AI 대화 인수인계에 쓰는 오프라인 도구입니다. 상품별로 한 번 결제하며 가격은 4,990원부터입니다."
        if is_ko
        else "Compare CSV files, rename product photos by SKU, merge subtitles, edit short videos or hand off an AI session. Each download is sold separately, starting at ₩4,990."
    )
    cards_html = _render_toolkits_section(cfg, lang, full_page=True)
    disclosure = cfg.monetization["disclosure_ko" if is_ko else "disclosure_en"]

    ld_products = []
    for key in TOOLKITS:
        prod = cfg.routed_product(key)
        if not prod:
            continue
        ld_products.append(
            {
                "@context": "https://schema.org",
                "@type": "Product",
                "name": prod["name_ko" if is_ko else "name_en"],
                "description": prod["desc_ko" if is_ko else "desc_en"],
                "offers": {
                    "@type": "Offer",
                    "price": str(prod.get("price_krw", 0)),
                    "priceCurrency": "KRW",
                    "availability": "https://schema.org/InStock",
                    "url": prod["live_url"],
                },
            }
        )

    body = f"""
<header class="article-header">
  <div class="wrap">
    <p class="eyebrow">FIRST-PARTY OFFLINE SOFTWARE · UPDATED {_page_date(cfg.monetization.get("toolkits_updated"), cfg.pricing["verified_date"])}</p>
    <h1>{html.escape(title)}</h1>
    <p class="article-lead">{html.escape(desc)}</p>
  </div>
</header>
<div class="wrap" style="padding:28px 22px 60px">
  <div class="disclosure-bar" style="margin-top:0">{html.escape(disclosure)}</div>
  {cards_html}
  <section style="margin-top:40px">
    <h2 style="font-size:1.35rem;margin-bottom:14px">{'구매 전 무료 브라우저 도구로 먼저 검증해 보세요' if is_ko else 'Try Our Free Companion Browser Tools First'}</h2>
    <div class="grid-3">
      <a class="card" href="{html.escape(cfg.href(cfg.lang_path(lang, '/tools/srt-bilingual-checker/')))}">
        <div><div class="card-meta"><span class="badge badge-save">FREE TOOL</span></div>
        <h3>{'오프라인 한영 SRT 자막 검수기' if is_ko else 'Offline Bilingual SRT Checker'}</h3>
        <p>{'결제 전 내 .srt 자막의 타임코드 겹침·400ms 깜빡임·줄 길이를 0바이트 업로드로 바로 점검하세요.' if is_ko else 'Audit overlaps, <400ms flash cues, and line lengths locally before exporting Shorts.'}</p></div>
        <div class="card-foot"><span>0-Upload</span><strong>{'열기 →' if is_ko else 'Open →'}</strong></div>
      </a>
      <a class="card" href="{html.escape(cfg.href(cfg.lang_path(lang, '/tools/shorts-saas-tco/')))}">
        <div><div class="card-meta"><span class="badge badge-save">FREE TOOL</span></div>
        <h3>{'쇼츠 편집기 구독 vs 1회결제 계산기' if is_ko else 'Shorts SaaS vs One-Time TCO'}</h3>
        <p>{'OpusClip·CapCut·Vrew 12개월 구독 누적액과 49,900원 1회 결제의 본전 시점을 비교합니다.' if is_ko else 'Compare 12-month OpusClip/CapCut/Vrew bills against ₩49,900 one-time ownership.'}</p></div>
        <div class="card-foot"><span>Live Math</span><strong>{'열기 →' if is_ko else 'Open →'}</strong></div>
      </a>
      <a class="card" href="{html.escape(cfg.href(cfg.lang_path(lang, '/tools/prompt-token-estimator/')))}">
        <div><div class="card-meta"><span class="badge badge-save">FREE TOOL</span></div>
        <h3>{'프롬프트 토큰·문맥 낭비 계산기' if is_ko else 'Prompt Token & Context Estimator'}</h3>
        <p>{'긴 AI 세션을 다시 설명할 때 새는 토큰 비용을 12개 모델로 즉시 계산합니다.' if is_ko else 'Measure how many tokens and dollars unstructured chat repasting burns across 12 LLMs.'}</p></div>
        <div class="card-foot"><span>12 Models</span><strong>{'열기 →' if is_ko else 'Open →'}</strong></div>
      </a>
    </div>
  </section>
</div>"""
    return render_page_shell(
        cfg,
        lang=lang,
        title=f"{title} · {brand_name}",
        description=desc,
        logical_subpath="/toolkits/",
        body_html=body,
        og_image_rel=f"/og/home-{lang}.png",
        json_ld_blocks=ld_products,
    )


def _render_home(cfg: SiteConfig, posts: list[Post], tools: list[dict[str, Any]], lang: str) -> str:
    t = UI[lang]
    brand = cfg.site["brand"]
    brand_name = brand["name_ko" if lang == "ko" else "name"]
    tagline = brand["tagline_ko" if lang == "ko" else "tagline_en"]
    featured = posts[0] if posts else None

    hero_right = render_receipt_card(featured, lang, compact=False) if featured else ""
    post_cards = "".join(render_post_card(p, cfg, lang) for p in posts)
    tool_cards = "".join(
        f'<a class="card" href="{html.escape(cfg.href(cfg.lang_path(lang, f"/tools/{tool["slug"]}/")))}">'
        f'<div><div class="card-meta"><span class="badge badge-save">CALCULATOR</span>'
        f'<span>{"무료 · 오프라인" if lang == "ko" else "Free · Client-side"}</span></div>'
        f'<h3>{html.escape(tool["title_ko" if lang == "ko" else "title_en"])}</h3>'
        f'<p>{html.escape(tool["summary_ko" if lang == "ko" else "summary_en"])}</p></div>'
        f'<div class="card-foot"><span>{html.escape(tool["badge_ko" if lang == "ko" else "badge_en"])}</span>'
        f'<strong>{html.escape(t["open_tool"])}</strong></div></a>'
        for tool in tools
    )
    pillar_cards = "".join(
        f'<a class="card" href="{html.escape(cfg.href(cfg.lang_path(lang, f"/pillar/{p["slug"]}/")))}">'
        f'<div><div class="card-meta"><span class="badge">PILLAR</span>'
        f'<span>{sum(1 for x in posts if x.pillar == p["slug"])} {"편" if lang == "ko" else "receipts"}</span></div>'
        f'<h3>{html.escape(p["name_ko" if lang == "ko" else "name_en"])}</h3>'
        f'<p>{html.escape(p["desc_ko" if lang == "ko" else "desc_en"])}</p></div>'
        f'<div class="card-foot"><span>/{html.escape(p["slug"])}</span><strong>{"탐색 →" if lang == "ko" else "Explore →"}</strong></div></a>'
        for p in cfg.site["pillars"]
    )

    body = f"""
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">{html.escape(t["hero_eyebrow"])}</p>
      <h1>{html.escape(t["hero_title"])}</h1>
      <p class="lead">{html.escape(tagline)}</p>
      <div class="hero-cta">
        <a class="btn btn-primary" href="{html.escape(cfg.href(cfg.lang_path(lang, '/tools/')))}">{html.escape(t["hero_cta_primary"])}</a>
        <a class="btn btn-secondary" href="{html.escape(cfg.href(cfg.lang_path(lang, '/posts/')))}">{html.escape(t["hero_cta_secondary"])}</a>
      </div>
      <div class="hero-metrics">
        <div><strong>{len(posts)}</strong>{html.escape(t["stat_receipts"])}</div>
        <div><strong>{len(tools)}</strong>{html.escape(t["stat_tools"])}</div>
        <div><strong>EN + KO</strong>{html.escape(t["stat_bilingual"])}</div>
        <div><strong>0%</strong>{html.escape(t["stat_cost"])}</div>
      </div>
    </div>
    <div>{hero_right}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <div><h2>{html.escape(t["latest_title"])}</h2><p>{html.escape(t["latest_sub"])}</p></div>
      <a class="pill-btn" href="{html.escape(cfg.href(cfg.lang_path(lang, '/posts/')))}">{'전체 보기 →' if lang == 'ko' else 'All receipts →'}</a>
    </div>
    <div class="grid-2">{post_cards}</div>
  </div>
</section>

{_render_toolkits_section(cfg, lang, full_page=False)}

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <div><h2>{html.escape(t["tools_title"])}</h2><p>{html.escape(t["tools_sub"])}</p></div>
      <a class="pill-btn" href="{html.escape(cfg.href(cfg.lang_path(lang, '/tools/')))}">{'모든 계산기 →' if lang == 'ko' else 'All calculators →'}</a>
    </div>
    <div class="grid-3">{tool_cards}</div>
  </div>
</section>

<section class="section" style="border-bottom:none">
  <div class="wrap">
    <div class="section-head">
      <div><h2>{html.escape(t["pillars_title"])}</h2><p>{html.escape(t["pillars_sub"])}</p></div>
    </div>
    <div class="grid-4">{pillar_cards}</div>
  </div>
</section>
"""
    home_title = (
        f"{brand_name} — 2026 AI API·클라우드 DB·n8n·쇼츠 비용 계산기 & 영수증"
        if lang == "ko"
        else f"{brand_name} Ledger — 2026 AI API, Cloud DB, n8n & Solo-Infra TCO Calculators"
    )
    return render_page_shell(
        cfg,
        lang=lang,
        title=home_title,
        description=tagline,
        logical_subpath="/",
        body_html=body,
        og_image_rel=f"/og/home-{lang}.png",
        json_ld_blocks=[
            {
                "@context": "https://schema.org",
                "@type": "WebSite",
                "name": brand_name,
                "url": cfg.abs_url(cfg.lang_path(lang, "/")),
                "description": tagline,
                "inLanguage": lang,
            },
            {
                "@context": "https://schema.org",
                "@type": "Organization",
                "name": brand["name"],
                "url": cfg.abs_url("/"),
                "sameAs": [brand["github_url"]],
            },
        ],
    )


def _render_tool_page(cfg: SiteConfig, tool: dict[str, Any], posts: list[Post], lang: str) -> str:
    brand_name = cfg.site["brand"]["name_ko" if lang == "ko" else "name"]
    title = tool["title_ko" if lang == "ko" else "title_en"]
    summary = tool["summary_ko" if lang == "ko" else "summary_en"]
    guide_md = tool["guide_md_ko" if lang == "ko" else "guide_md_en"]
    guide_html, _ = render_markdown(guide_md, base_path=cfg.base_path)
    calc = render_calculator_widget(tool["slug"], cfg, lang)
    product_box = render_product_cta_box(str(tool.get("product_cta") or ""), cfg, lang)
    label = f'INTERACTIVE CALCULATOR · VERIFIED {cfg.pricing["verified_date"]}'
    if tool.get("updated"):
        changed = _page_date(tool["updated"], cfg.pricing["verified_date"])
        label = f"도구 업데이트 · {changed}" if lang == "ko" else f"INTERACTIVE TOOL · UPDATED {changed}"
    related = [p for p in posts if p.tool_slug == tool["slug"] or p.pillar == tool.get("pillar")][:2]
    rel_html = "".join(render_post_card(p, cfg, lang) for p in related)

    embed_url = cfg.abs_url(cfg.lang_path(lang, f"/embed/{tool['slug']}/"))
    iframe_code = f'<iframe src="{embed_url}" width="100%" height="680" style="border:1px solid #27272a;border-radius:12px" loading="lazy"></iframe>'
    embed_bar = (
        f'<div class="embed-bar">'
        f'<span>{"내 블로그·노션에 이 계산기 무료 임베드하기 (iframe)" if lang == "ko" else "Embed this live calculator on your blog or docs (free iframe)"}</span>'
        f'<button type="button" class="pill-btn" data-copy-snippet="{html.escape(iframe_code)}" '
        f'data-copied="{"복사됨 ✓" if lang == "ko" else "Copied ✓"}">'
        f'{"임베드 코드 복사" if lang == "ko" else "Copy Embed Code"}</button></div>'
    )
    sponsor_box = render_sponsor_slot(str(tool.get("pillar") or "ai-coding-economics"), cfg, lang)

    body = f"""
<header class="article-header">
  <div class="wrap">
    <p class="eyebrow">{html.escape(label)}</p>
    <h1>{html.escape(title)}</h1>
    <p class="article-lead">{html.escape(summary)}</p>
  </div>
</header>
<div class="wrap" style="padding:26px 22px 52px">
  {calc}
  {product_box}
  {embed_bar}
  {sponsor_box}
  <article class="prose" style="max-width:780px;margin-top:28px">{guide_html}</article>
  {f'<div style="margin-top:40px"><h2 style="font-size:1.35rem;margin-bottom:16px">{"관련 영수증 가이드" if lang == "ko" else "Companion Cost Receipts"}</h2><div class="grid-2">{rel_html}</div></div>' if rel_html else ''}
</div>"""
    return render_page_shell(
        cfg,
        lang=lang,
        title=f"{title} · {brand_name}",
        description=summary,
        logical_subpath=f"/tools/{tool['slug']}/",
        body_html=body,
        og_image_rel=f"/og/tool-{tool['slug']}-{lang}.png",
        include_pricing_json=True,
        json_ld_blocks=[
            {
                "@context": "https://schema.org",
                "@type": "SoftwareApplication",
                "name": title,
                "description": summary,
                "applicationCategory": "DeveloperApplication",
                "operatingSystem": "Web Browser",
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                "url": cfg.abs_url(cfg.lang_path(lang, f"/tools/{tool['slug']}/")),
            }
        ],
    )


def _render_go_redirect(cfg: SiteConfig, slug: str, target_url: str, entry: dict[str, Any]) -> str:
    safe_target = html.escape(target_url)
    name = html.escape(entry["name"])
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex,nofollow">
<title>Redirecting to {name} · StackReceipt</title>
<meta http-equiv="refresh" content="0;url={safe_target}">
<link rel="stylesheet" href="{html.escape(cfg.href('/assets/styles.css'))}">
</head>
<body>
<div class="wrap-narrow" style="padding:80px 22px;text-align:center">
  <p class="eyebrow">STACKRECEIPT OUTBOUND LINK</p>
  <h1 style="font-size:1.5rem">Opening {name}…</h1>
  <p style="color:var(--ink-2)">If your browser does not redirect automatically, click below:</p>
  <p><a class="btn btn-primary" href="{safe_target}" rel="sponsored nofollow noopener">{safe_target}</a></p>
  <p class="mono" style="font-size:0.78rem;color:var(--ink-3);margin-top:24px"><a href="{html.escape(cfg.href('/disclosure/'))}">Affiliate &amp; Transparency Disclosure</a></p>
</div>
<script>location.replace({json.dumps(target_url)});</script>
</body>
</html>"""


def _build_rss(cfg: SiteConfig, posts: list[Post], lang: str) -> str:
    brand = cfg.site["brand"]
    title = brand["name_ko" if lang == "ko" else "name"]
    desc = brand["tagline_ko" if lang == "ko" else "tagline_en"]
    link = cfg.abs_url(cfg.lang_path(lang, "/"))
    items = []
    for p in posts[:30]:
        dt = datetime.fromisoformat(p.date).replace(tzinfo=timezone.utc)
        purl = cfg.abs_url(cfg.lang_path(lang, f"/posts/{p.slug}/"))
        items.append(
            f"<item><title>{html.escape(p.title)}</title><link>{html.escape(purl)}</link>"
            f"<guid isPermaLink=\"true\">{html.escape(purl)}</guid>"
            f"<description>{html.escape(p.summary)} [{html.escape(p.verdict)} | {html.escape(p.total_monthly)}]</description>"
            f"<pubDate>{format_datetime(dt)}</pubDate></item>"
        )
    self_rss = cfg.abs_url("/ko/rss.xml" if lang == "ko" else "/rss.xml")
    return (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
        f"<title>{html.escape(title)}</title><link>{html.escape(link)}</link>"
        f'<atom:link href="{html.escape(self_rss)}" rel="self" type="application/rss+xml"/>'
        f'<atom:link href="https://pubsubhubbub.appspot.com/" rel="hub"/>'
        f"<description>{html.escape(desc)}</description><language>{lang}</language>"
        f"{''.join(items)}</channel></rss>"
    )


def _build_json_feed(cfg: SiteConfig, posts_en: list[Post], posts_ko: list[Post]) -> str:
    items = []
    for lang, plist in (("en", posts_en), ("ko", posts_ko)):
        for p in plist[:30]:
            purl = cfg.abs_url(cfg.lang_path(lang, f"/posts/{p.slug}/"))
            items.append(
                {
                    "id": purl,
                    "url": purl,
                    "title": p.title,
                    "summary": p.summary,
                    "date_published": f"{p.date}T00:00:00Z",
                    "date_modified": f"{p.updated}T00:00:00Z",
                    "language": lang,
                    "tags": p.tags,
                    "_stackreceipt": {
                        "verdict": p.verdict,
                        "total_monthly": p.total_monthly,
                        "total_annual": p.total_annual,
                        "receipt": p.receipt,
                    },
                }
            )
    payload = {
        "version": "https://jsonfeed.org/version/1.1",
        "title": cfg.site["brand"]["name"],
        "home_page_url": cfg.abs_url("/"),
        "feed_url": cfg.abs_url("/feed.json"),
        "description": cfg.site["brand"]["tagline_en"],
        "items": items,
    }
    return json.dumps(payload, ensure_ascii=False, indent=2)


def _build_llms_txt(
    cfg: SiteConfig,
    posts_en: list[Post],
    posts_ko: list[Post],
    tools: list[dict[str, Any]],
    comparisons: list[dict[str, Any]],
) -> tuple[str, str]:
    brand = cfg.site["brand"]
    lines = [
        f"# {brand['name']} ({brand['name_ko']})",
        "",
        f"> {brand['tagline_en']}",
        f"> Verified pricing baseline: {cfg.pricing['verified_date']}",
        "",
        "## Interactive Calculators",
    ]
    for tool in tools:
        t_url = cfg.abs_url(f"/tools/{tool['slug']}/")
        lines.append(f"- [{tool['title_en']}]({t_url}): {tool['summary_en']}")
    lines.extend(["", "## Head-to-Head Cost Comparisons"])
    for c in comparisons:
        c_url = cfg.abs_url(f"/compare/{c['slug']}/")
        lines.append(f"- [{c['title_en']}]({c_url}): {c['summary_en']} | Verdict: {c['verdict_en']}")
    lines.extend(["", "## English Cost Receipts"])
    for p in posts_en:
        lines.append(f"- [{p.title}]({cfg.abs_url(f'/posts/{p.slug}/')}): {p.summary} | Verdict: {p.verdict} | Est: {p.total_monthly}")
    lines.extend(["", "## Korean Cost Receipts (한국어)"])
    for p in posts_ko:
        lines.append(f"- [{p.title}]({cfg.abs_url(f'/ko/posts/{p.slug}/')}): {p.summary} | 판정: {p.verdict} | 비용: {p.total_monthly}")
    lines.extend(
        [
            "",
            "## Policies, Toolkits & Structured Feeds",
            f"- [Open Pricing Dataset & Live SVG Badges]({cfg.abs_url('/datasets/')})",
            f"- [Offline Toolkits Storefront]({cfg.abs_url('/toolkits/')})",
            f"- [Open Pricing Dataset JSON]({cfg.abs_url('/pricing.json')})",
            f"- [Measured Benchmarks JSON]({cfg.abs_url('/benchmarks.json')})",
            f"- [Methodology]({cfg.abs_url('/methodology/')})",
            f"- [Affiliate & AI Disclosure]({cfg.abs_url('/disclosure/')})",
            f"- [JSON Feed]({cfg.abs_url('/feed.json')})",
            f"- [Full Markdown Digest]({cfg.abs_url('/llms-full.txt')})",
        ]
    )
    llms_short = "\n".join(lines) + "\n"

    full_parts = [llms_short, "\n---\n# Full Receipt Summaries\n"]
    for p in posts_en:
        receipt_md = "\n".join(f"- {r.get('label')}: {r.get('value')}" for r in p.receipt)
        src_md = "\n".join(f"- {s.get('label')}: {s.get('url')}" for s in p.sources)
        full_parts.append(
            f"## {p.title}\nURL: {cfg.abs_url(f'/posts/{p.slug}/')}\nVerified: {p.updated}\n"
            f"Verdict: {p.verdict} ({p.verdict_detail})\nMonthly: {p.total_monthly} | 12-Month TCO: {p.total_annual}\n\n"
            f"### Itemized Receipt\n{receipt_md}\n\n### Summary\n{p.summary}\n\n### Sources\n{src_md}\n\n---\n"
        )
    return llms_short, "\n".join(full_parts)


def build_site(root: Path = ROOT, out_dir: Path | None = None) -> dict[str, Any]:
    cfg = SiteConfig.load(root)
    posts_by_lang = load_all_posts(root / "content", base_path=cfg.base_path)
    tools = _load_tools(root / "tools")
    comparisons = build_comparison_specs(cfg)
    target = out_dir or (root / "dist")
    tmp = target.parent / f".{target.name}-tmp"
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True, exist_ok=True)

    # Static assets
    _write(tmp, "assets/styles.css", STYLES_CSS.strip() + "\n")
    _write(tmp, "assets/app.js", APP_JS.strip() + "\n")
    _write(tmp, ".nojekyll", "")
    badges = generate_badges(cfg, tmp)

    slugs_en = {p.slug for p in posts_by_lang["en"]}
    slugs_ko = {p.slug for p in posts_by_lang["ko"]}
    sitemap_entries: list[tuple[str, str]] = []
    verified_date = cfg.pricing["verified_date"]
    catalog_date = _page_date(cfg.monetization.get("toolkits_updated"), verified_date)
    tool_dates = {tool["slug"]: _page_date(tool.get("updated"), verified_date) for tool in tools}
    directory_date = max(tool_dates.values(), default=verified_date)

    # Generate Home OG cards
    for lang in ("en", "ko"):
        generate_og_image(
            tmp / f"og/home-{lang}.png",
            title=UI[lang]["hero_title"],
            pillar_label="EN + KO COST LEDGER" if lang == "en" else "AI · 자동화 비용 영수증",
            verdict="VERIFIED DEC 2026" if lang == "en" else "2026-12 공식 출처 검증",
            verdict_tone="save",
            total_monthly=f"{len(posts_by_lang[lang])} Receipts · {len(tools)} Tools",
            verified_date=verified_date,
            lang=lang,
        )

    for lang in ("en", "ko"):
        posts = posts_by_lang[lang]
        other_slugs = slugs_ko if lang == "en" else slugs_en
        brand_name = cfg.site["brand"]["name_ko" if lang == "ko" else "name"]
        prefix = "" if lang == "en" else f"{lang}/"

        # Home page
        _write(tmp, f"{prefix}index.html", _render_home(cfg, posts, tools, lang))
        latest_date = posts[0].updated if posts else verified_date
        sitemap_entries.append((cfg.abs_url(cfg.lang_path(lang, "/")), max(latest_date, catalog_date, directory_date)))

        # All posts index (with instant search + pillar filter)
        all_cards = "".join(render_post_card(p, cfg, lang) for p in posts)
        filter_pills = (
            f'<button type="button" class="preset-btn on" data-filter-pillar="all">{"전체" if lang == "ko" else "All"} ({len(posts)})</button>'
            + "".join(
                f'<button type="button" class="preset-btn" data-filter-pillar="{html.escape(pl["slug"])}">{html.escape(pl["name_ko" if lang == "ko" else "name_en"])}</button>'
                for pl in cfg.site["pillars"]
            )
        )
        posts_body = f"""
<header class="article-header"><div class="wrap">
  <p class="eyebrow">ARCHIVE · {len(posts)} {'편' if lang == 'ko' else 'RECEIPTS'}</p>
  <h1>{'모든 스택 영수증' if lang == 'ko' else 'All Stack Receipts'}</h1>
  <p class="article-lead">{html.escape(UI[lang]['latest_sub'])}</p>
</div></header>
<section class="section" style="border-bottom:none"><div class="wrap" data-filter-root>
  <div class="search-bar">
    <input type="search" class="search-input" data-filter-input placeholder="{'키워드·도구·모델명으로 즉시 검색 (예: Claude, Mac mini, OpusClip, SRT)...' if lang == 'ko' else 'Filter receipts by tool, model, or keyword (e.g. Claude, Mac mini, OpusClip, SRT)...'}">
    <div class="filter-pills">{filter_pills}</div>
  </div>
  <div class="grid-2">{all_cards}</div>
</div></section>"""
        _write(
            tmp,
            f"{prefix}posts/index.html",
            render_page_shell(
                cfg,
                lang=lang,
                title=f"{'모든 스택 영수증' if lang == 'ko' else 'All Stack Receipts'} · {brand_name}",
                description=UI[lang]["latest_sub"],
                logical_subpath="/posts/",
                body_html=posts_body,
                og_image_rel=f"/og/home-{lang}.png",
            ),
        )
        sitemap_entries.append((cfg.abs_url(cfg.lang_path(lang, "/posts/")), latest_date))

        # Dedicated Toolkits storefront page
        _write(tmp, f"{prefix}toolkits/index.html", _render_toolkits_page(cfg, posts, lang))
        sitemap_entries.append((cfg.abs_url(cfg.lang_path(lang, "/toolkits/")), catalog_date))

        # Open Dataset & Live SVG Badges Hub (Schema.org Dataset JSON-LD)
        _write(tmp, f"{prefix}datasets/index.html", render_datasets_page(cfg, badges, lang))
        sitemap_entries.append((cfg.abs_url(cfg.lang_path(lang, "/datasets/")), max(verified_date, PAGE_UPDATED)))

        # Open Live Metrics & Conversion Transparency Page
        _write(
            tmp,
            f"{prefix}stats/index.html",
            render_stats_page(
                cfg,
                lang=lang,
                en_posts=len(posts_by_lang["en"]),
                ko_posts=len(posts_by_lang["ko"]),
                tools_count=len(tools),
                comparisons_count=len(comparisons) * 2,
                sitemap_urls=len(posts_by_lang["en"]) * 2 + len(comparisons) * 2 + len(tools) * 2 + 24,
            ),
        )
        sitemap_entries.append((cfg.abs_url(cfg.lang_path(lang, "/stats/")), verified_date))

        # Head-to-Head Comparisons Hub + 12 programmatic buyer comparison pages
        comp_cards = "".join(
            f'<a class="card" href="{html.escape(cfg.href(cfg.lang_path(lang, f"/compare/{c["slug"]}/")))}">'
            f'<div><div class="card-meta"><span class="badge">VS RECEIPT</span>'
            f'<span class="badge badge-{html.escape(c.get("verdict_tone", "save"))}">{html.escape(c["verdict_ko" if lang == "ko" else "verdict_en"])}</span></div>'
            f'<h3>{html.escape(c["title_ko" if lang == "ko" else "title_en"])}</h3>'
            f'<p>{html.escape(c["summary_ko" if lang == "ko" else "summary_en"])}</p></div>'
            f'<div class="card-foot"><span>{html.escape(verified_date)}</span><strong>{"비교 보기 →" if lang == "ko" else "Compare →"}</strong></div></a>'
            for c in comparisons
        )
        comp_hub_body = f"""
<header class="article-header"><div class="wrap">
  <p class="eyebrow">HEAD-TO-HEAD COST RECEIPTS · {len(comparisons)} {'쌍' if lang == 'ko' else 'COMPARISONS'}</p>
  <h1>{'1:1 비용·성능 비교 영수증' if lang == 'ko' else 'Head-to-Head Stack Cost Comparisons'}</h1>
  <p class="article-lead">{f'결제 직전 가장 많이 비교하는 AI API·쇼츠 편집기·VPS·호스팅 {len(comparisons)}개 조합을 공식 요금표 기준으로 정면 대조합니다.' if lang == 'ko' else f'Side-by-side itemized receipts for the {len(comparisons)} highest-intent AI API, Shorts editor, VPS, and static hosting comparisons.'}</p>
</div></header>
<section class="section" style="border-bottom:none"><div class="wrap"><div class="grid-2">{comp_cards}</div></div></section>"""
        comp_item_list = {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": "Head-to-Head Stack Cost Comparisons" if lang == "en" else "1:1 비용 비교 영수증",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": idx,
                    "name": c["title_ko" if lang == "ko" else "title_en"],
                    "url": cfg.abs_url(cfg.lang_path(lang, f"/compare/{c['slug']}/")),
                }
                for idx, c in enumerate(comparisons, 1)
            ],
        }
        _write(
            tmp,
            f"{prefix}compare/index.html",
            render_page_shell(
                cfg,
                lang=lang,
                title=f"{'1:1 비용 비교' if lang == 'ko' else 'Head-to-Head Cost Comparisons'} · {brand_name}",
                description="Side-by-side verified Dec 2026 cost receipts across AI APIs, Cloud DBs, n8n/Make, Shorts SaaS, VPS, and Dev Hardware." if lang == "en" else "AI API·클라우드 DB·n8n·쇼츠 편집기·NAS·VPS 24개 조합의 2026년 12월 공식 요금 1:1 비교 영수증.",
                logical_subpath="/compare/",
                body_html=comp_hub_body,
                og_image_rel=f"/og/home-{lang}.png",
                json_ld_blocks=[comp_item_list],
            ),
        )
        sitemap_entries.append((cfg.abs_url(cfg.lang_path(lang, "/compare/")), verified_date))

        for comp in comparisons:
            generate_og_image(
                tmp / f"og/vs-{comp['slug']}-{lang}.png",
                title=comp["title_ko" if lang == "ko" else "title_en"],
                pillar_label="HEAD-TO-HEAD RECEIPT" if lang == "en" else "1:1 비용 비교 영수증",
                verdict=comp["verdict_ko" if lang == "ko" else "verdict_en"],
                verdict_tone=comp.get("verdict_tone", "save"),
                total_monthly=f"Verified {verified_date}",
                verified_date=verified_date,
                lang=lang,
            )
            _write(tmp, f"{prefix}compare/{comp['slug']}/index.html", render_comparison_page(comp, cfg, lang))
            sitemap_entries.append((cfg.abs_url(cfg.lang_path(lang, f"/compare/{comp['slug']}/")), verified_date))

        # Individual posts + per-post OG PNGs
        for p in posts:
            pillar = cfg.pillars_by_slug().get(p.pillar, {})
            pillar_label = pillar.get("name_ko" if lang == "ko" else "name_en", p.pillar)
            generate_og_image(
                tmp / f"og/{p.slug}-{lang}.png",
                title=p.title,
                pillar_label=pillar_label,
                verdict=p.verdict,
                verdict_tone=p.verdict_tone,
                total_monthly=p.total_monthly,
                verified_date=p.updated,
                lang=lang,
            )
            page_html = render_post_page(p, posts, tools, cfg, lang, has_other_lang=(p.slug in other_slugs))
            _write(tmp, f"{prefix}posts/{p.slug}/index.html", page_html)
            group = cfg.monetization["products"].get(p.product_cta, {})
            modified = p.updated
            if group.get("members"):
                modified = max(modified, _page_date(group.get("verified_at"), p.updated))
            sitemap_entries.append((cfg.abs_url(cfg.lang_path(lang, f"/posts/{p.slug}/")), modified))

        # Pillar hub pages
        for pillar in cfg.site["pillars"]:
            p_posts = [x for x in posts if x.pillar == pillar["slug"]]
            pname = pillar["name_ko" if lang == "ko" else "name_en"]
            pdesc = pillar["desc_ko" if lang == "ko" else "desc_en"]
            cards_html = "".join(render_post_card(x, cfg, lang) for x in p_posts) or (
                f'<p style="color:var(--ink-3)">{"곧 첫 영수증이 발행됩니다." if lang == "ko" else "First receipt publishing soon."}</p>'
            )
            pbody = f"""
<header class="article-header"><div class="wrap">
  <p class="eyebrow">PILLAR // {html.escape(pillar["slug"].upper())}</p>
  <h1>{html.escape(pname)}</h1>
  <p class="article-lead">{html.escape(pdesc)}</p>
</div></header>
<section class="section" style="border-bottom:none"><div class="wrap"><div class="grid-2">{cards_html}</div></div></section>"""
            _write(
                tmp,
                f"{prefix}pillar/{pillar['slug']}/index.html",
                render_page_shell(
                    cfg,
                    lang=lang,
                    title=f"{pname} · {brand_name}",
                    description=pdesc,
                    logical_subpath=f"/pillar/{pillar['slug']}/",
                    body_html=pbody,
                    og_image_rel=f"/og/home-{lang}.png",
                ),
            )
            sitemap_entries.append((cfg.abs_url(cfg.lang_path(lang, f"/pillar/{pillar['slug']}/")), latest_date))

        # Tools index + individual calculators
        tool_cards = "".join(
            f'<a class="card" href="{html.escape(cfg.href(cfg.lang_path(lang, f"/tools/{tool["slug"]}/")))}">'
            f'<div><div class="card-meta"><span class="badge badge-save">CALCULATOR</span>'
            f'<span>{html.escape(tool["badge_ko" if lang == "ko" else "badge_en"])}</span></div>'
            f'<h3>{html.escape(tool["title_ko" if lang == "ko" else "title_en"])}</h3>'
            f'<p>{html.escape(tool["summary_ko" if lang == "ko" else "summary_en"])}</p></div>'
            f'<div class="card-foot"><span>Client-side JS</span><strong>{html.escape(UI[lang]["open_tool"])}</strong></div></a>'
            for tool in tools
        )
        tools_body = f"""
<header class="article-header"><div class="wrap">
  <p class="eyebrow">INTERACTIVE CALCULATORS · ZERO SERVER UPLOAD</p>
  <h1>{html.escape(UI[lang]["tools_title"])}</h1>
  <p class="article-lead">{html.escape(UI[lang]["tools_sub"])}</p>
</div></header>
<section class="section" style="border-bottom:none"><div class="wrap"><div class="grid-3">{tool_cards}</div></div></section>"""
        tools_item_list = {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": UI[lang]["tools_title"],
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": idx,
                    "name": tool["title_ko" if lang == "ko" else "title_en"],
                    "url": cfg.abs_url(cfg.lang_path(lang, f"/tools/{tool['slug']}/")),
                }
                for idx, tool in enumerate(tools, 1)
            ],
        }
        _write(
            tmp,
            f"{prefix}tools/index.html",
            render_page_shell(
                cfg,
                lang=lang,
                title=f"{UI[lang]['tools_title']} · {brand_name}",
                description=UI[lang]["tools_sub"],
                logical_subpath="/tools/",
                body_html=tools_body,
                og_image_rel=f"/og/home-{lang}.png",
                json_ld_blocks=[tools_item_list],
            ),
        )
        sitemap_entries.append((cfg.abs_url(cfg.lang_path(lang, "/tools/")), directory_date))

        for tool in tools:
            generate_og_image(
                tmp / f"og/tool-{tool['slug']}-{lang}.png",
                title=tool["title_ko" if lang == "ko" else "title_en"],
                pillar_label="INTERACTIVE CALCULATOR",
                verdict=tool["badge_ko" if lang == "ko" else "badge_en"],
                verdict_tone="save",
                total_monthly="Free · Client-side",
                verified_date=verified_date,
                lang=lang,
            )
            _write(tmp, f"{prefix}tools/{tool['slug']}/index.html", _render_tool_page(cfg, tool, posts, lang))
            sitemap_entries.append((cfg.abs_url(cfg.lang_path(lang, f"/tools/{tool['slug']}/")), tool_dates[tool["slug"]]))
            # Chromeless embeddable iframe version (noindex so main /tools/ keeps canonical SEO)
            tool_abs_url = cfg.abs_url(cfg.lang_path(lang, f"/tools/{tool['slug']}/"))
            sponsor_abs_url = cfg.abs_url(cfg.lang_path(lang, "/sponsor/"))
            embed_html = (
                f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8">'
                f'<meta name="viewport" content="width=device-width,initial-scale=1">'
                f'<meta name="robots" content="noindex,follow">'
                f'<title>{html.escape(tool["title_ko" if lang == "ko" else "title_en"])} · Embed</title>'
                f'<link rel="stylesheet" href="{html.escape(cfg.href("/assets/styles.css"))}">'
                f'</head><body style="padding:14px;background:var(--bg)">'
                f'{render_calculator_widget(tool["slug"], cfg, lang)}'
                f'<div style="text-align:right;margin-top:8px;font-family:var(--font-mono);font-size:0.75rem;color:var(--ink-3)">'
                f'Powered by <a href="{html.escape(tool_abs_url)}" target="_blank" rel="noopener" style="text-decoration:underline;color:var(--accent)">StackReceipt</a>'
                f' · <a href="{html.escape(sponsor_abs_url)}" target="_blank" rel="noopener" style="text-decoration:underline">{"스폰서 안내" if lang == "ko" else "Sponsor"}</a></div>'
                f'<script id="sr-pricing-data" type="application/json">{json.dumps(cfg.pricing, ensure_ascii=False)}</script>'
                f'<script src="{html.escape(cfg.href("/assets/app.js"))}" defer></script></body></html>'
            )
            _write(tmp, f"{prefix}embed/{tool['slug']}/index.html", embed_html)

        # Trust & policy pages (Media Kit replaces plain sponsor policy page)
        for slug, ptitle, pdesc, pbody in _policy_pages(cfg, lang):
            if slug == "sponsor":
                _write(
                    tmp,
                    f"{prefix}sponsor/index.html",
                    render_media_kit_page(
                        cfg,
                        lang=lang,
                        en_posts=len(posts_by_lang["en"]),
                        ko_posts=len(posts_by_lang["ko"]),
                        tools_count=len(tools),
                        comparisons_count=len(comparisons) * 2,
                        badges_count=len(badges),
                    ),
                )
            else:
                _write(
                    tmp,
                    f"{prefix}{slug}/index.html",
                    render_static_policy_page(cfg, lang=lang, slug=slug, title=ptitle, description=pdesc, body_html=pbody),
                )
            sitemap_entries.append((cfg.abs_url(cfg.lang_path(lang, f"/{slug}/")), verified_date))

        # Language RSS feed
        _write(tmp, f"{prefix}rss.xml", _build_rss(cfg, posts, lang))

    # /go/<slug>/ affiliate & vendor router
    for slug in cfg.monetization.get("links", {}):
        target_url, entry = cfg.resolve_outbound(slug)
        _write(tmp, f"go/{slug}/index.html", _render_go_redirect(cfg, slug, target_url, entry))

    # Open machine-readable datasets (pricing + reproducible local benchmarks) for GEO & dev backlinks
    _write(tmp, "pricing.json", json.dumps(cfg.pricing, ensure_ascii=False, indent=2) + "\n")
    _write(tmp, ARCHIVE, cfg.archived_rates)
    _write(tmp, "model-rates.csv", cfg.model_rates)
    bench_src = root / "data/benchmarks.json"
    if bench_src.is_file():
        _write(tmp, "benchmarks.json", bench_src.read_text(encoding="utf-8"))

    # Feeds, GEO llms.txt, Sitemap, Robots, Ads.txt, IndexNow, Cloudflare Pages headers, 404
    _write(tmp, "feed.json", _build_json_feed(cfg, posts_by_lang["en"], posts_by_lang["ko"]))
    llms_short, llms_full = _build_llms_txt(cfg, posts_by_lang["en"], posts_by_lang["ko"], tools, comparisons)
    _write(tmp, "llms.txt", llms_short)
    _write(tmp, "llms-full.txt", llms_full)

    sitemap_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{html.escape(u)}</loc><lastmod>{d}</lastmod></url>\n" for u, d in sitemap_entries)
        + "</urlset>\n"
    )
    _write(tmp, "sitemap.xml", sitemap_xml)

    robots = "\n".join(
        [
            "User-agent: *",
            "Allow: /",
            "Disallow: /go/",
            "",
            "# Explicitly welcome AI search & GEO crawlers",
            "User-agent: OAI-SearchBot",
            "Allow: /",
            "User-agent: PerplexityBot",
            "Allow: /",
            "User-agent: ClaudeBot",
            "Allow: /",
            "",
            f"Sitemap: {cfg.abs_url('/sitemap.xml')}",
        ]
    ) + "\n"
    _write(tmp, "robots.txt", robots)

    pub_id = cfg.site["adsense"]["publisher_id"]
    _write(tmp, "ads.txt", f"google.com, {pub_id}, DIRECT, f08c47fec0942fa0\n")

    in_key = cfg.site.get("indexnow_key", "").strip()
    if in_key:
        _write(tmp, f"{in_key}.txt", in_key)

    _write(
        tmp,
        "_headers",
        "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: DENY\n",
    )

    body_404 = f"""
<div class="wrap-narrow" style="padding:84px 22px;text-align:center">
  <p class="eyebrow">ERROR 404</p>
  <h1>Receipt not found</h1>
  <p style="color:var(--ink-2);margin-bottom:24px">The page may have moved or does not exist.</p>
  <a class="btn btn-primary" href="{html.escape(cfg.href('/'))}">Back to StackReceipt →</a>
</div>"""
    _write(
        tmp,
        "404.html",
        render_page_shell(
            cfg,
            lang="en",
            title="404 · StackReceipt",
            description="Page not found.",
            logical_subpath="/404",
            body_html=body_404,
            noindex=True,
            has_other_lang=False,
        ),
    )

    # Atomic swap
    old = target.parent / f".{target.name}-old"
    shutil.rmtree(old, ignore_errors=True)
    if target.exists():
        target.rename(old)
    tmp.rename(target)
    shutil.rmtree(old, ignore_errors=True)

    return {
        "en_posts": len(posts_by_lang["en"]),
        "ko_posts": len(posts_by_lang["ko"]),
        "comparisons": len(comparisons) * 2,
        "tools": len(tools),
        "sitemap_urls": len(sitemap_entries),
        "out_dir": str(target),
    }


def main() -> None:
    stats = build_site()
    print(json.dumps(stats, ensure_ascii=False))


if __name__ == "__main__":
    main()
