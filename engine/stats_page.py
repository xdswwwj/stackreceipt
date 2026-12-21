"""Open Live Metrics & Sponsor Transparency Dashboard (/stats/ & /ko/stats/)."""
from __future__ import annotations

import html
from typing import Any

from .config import SiteConfig
from .templates import render_page_shell


def render_stats_page(
    cfg: SiteConfig,
    *,
    lang: str,
    en_posts: int,
    ko_posts: int,
    tools_count: int,
    comparisons_count: int,
    sitemap_urls: int,
) -> str:
    is_ko = lang == "ko"
    brand_name = cfg.site["brand"]["name_ko" if is_ko else "name"]
    verified = cfg.pricing["verified_date"]
    title = (
        f"공개 라이브 지표 & 전환 대시보드 · {brand_name}"
        if is_ko
        else f"Open Live Metrics & Conversion Ledger · {brand_name}"
    )
    desc = (
        "스택영수증의 영·국문 발행량, 실시간 페이지뷰, 계산기 사용, Gumroad·제휴 클릭 및 GitHub 공개 지표를 투명하게 공개합니다."
        if is_ko
        else "Live cookieless visitor counts, interactive calculator usage, Gumroad & affiliate click counters, and verified open-source inventory."
    )

    def _hit_badge(key: str, label: str, color: str = "059669") -> str:
        url = f"https://hits.sh/xdswwwj.github.io/stackreceipt/{key}.svg?view=today-total&label={label}&color={color}&labelColor=18181b"
        return f'<img src="{html.escape(url)}" alt="{html.escape(label)}" height="24" loading="lazy">'

    body_html = f"""
<header class="article-header"><div class="wrap">
  <p class="eyebrow">OPEN METRICS · COOKIELESS REAL-TIME LEDGER · UPDATED {html.escape(verified)}</p>
  <h1>{'스택영수증 공개 라이브 지표' if is_ko else 'StackReceipt Open Live Metrics'}</h1>
  <p class="article-lead">{html.escape(desc)}</p>
  <div class="hero-cta" style="margin-top:16px">
    <a class="btn btn-primary" href="{html.escape(cfg.href(cfg.lang_path(lang, '/sponsor/')))}">{'협찬 미디어킷 보기 →' if is_ko else 'View Sponsor Media Kit →'}</a>
    <a class="btn btn-ghost" href="{html.escape(cfg.site['brand']['github_url'])}" target="_blank" rel="noopener">GitHub Repo</a>
  </div>
</div></header>

<section class="section"><div class="wrap">
  <div class="grid-4" style="margin-bottom:28px">
    <div class="card"><div><span class="badge badge-save">CONTENT</span><h3 style="margin-top:10px">{en_posts + ko_posts} {'편' if is_ko else 'Receipts'}</h3><p>{en_posts} EN + {ko_posts} KO</p></div></div>
    <div class="card"><div><span class="badge badge-save">TOOLS</span><h3 style="margin-top:10px">{tools_count} {'종' if is_ko else 'Calculators'}</h3><p>{'0% 업로드 브라우저 도구' if is_ko else 'Zero-upload client-side'}</p></div></div>
    <div class="card"><div><span class="badge badge-save">VS PAGES</span><h3 style="margin-top:10px">{comparisons_count} {'페이지' if is_ko else 'Comparisons'}</h3><p>{'결제 직전 1:1 비교' if is_ko else 'High-intent buyer VS'}</p></div></div>
    <div class="card"><div><span class="badge badge-save">INDEXABLE</span><h3 style="margin-top:10px">{sitemap_urls} URLs</h3><p>{'5개 IndexNow · 2개 WebSub' if is_ko else '5 IndexNow · 2 WebSub hubs'}</p></div></div>
  </div>

  <div class="prose" style="max-width:100%">
    <h2>{'1. 실시간 방문 · 전환 이벤트 카운터 (오늘 / 누적)' if is_ko else '1. Real-Time Cookieless Visitor & Funnel Counters (Today / Total)'}</h2>
    <p>{'봇·WebDriver·로컬 테스트를 제외한 실제 브라우저 방문과 클릭 이벤트만 기록합니다 (쿠키 0개, 개인정보 수집 0%).' if is_ko else 'Bot-filtered, zero-cookie counters recording live human browser pageviews, calculator runs, receipt PNG downloads, and checkout clicks.'}</p>
    <div class="grid-3" style="margin:18px 0 28px">
      <div class="badge-card">
        <strong>{'전체 트래픽 (오늘 / 누적)' if is_ko else 'Site Pageviews (Today / Total)'}</strong>
        <div style="display:flex;flex-wrap:wrap;gap:8px">
          {_hit_badge("pv-all", "Total+PV", "059669")}
          {_hit_badge("pv-en", "EN+PV", "0284c7")}
          {_hit_badge("pv-ko", "KO+PV", "4f46e5")}
        </div>
      </div>
      <div class="badge-card">
        <strong>{'핵심 퍼널 페이지 조회' if is_ko else 'Key Funnel Surface Views'}</strong>
        <div style="display:flex;flex-wrap:wrap;gap:8px">
          {_hit_badge("pv-tools", "Calculators", "059669")}
          {_hit_badge("pv-compare", "VS+Pages", "0284c7")}
          {_hit_badge("pv-sponsor", "Media+Kit", "d97706")}
          {_hit_badge("pv-toolkits", "Storefront", "7c3aed")}
        </div>
      </div>
      <div class="badge-card">
        <strong>{'실제 전환 · 상호작용 이벤트' if is_ko else 'Conversion & Interaction Events'}</strong>
        <div style="display:flex;flex-wrap:wrap;gap:8px">
          {_hit_badge("ev-tool-use", "Calc+Runs", "059669")}
          {_hit_badge("ev-png-save", "PNG+Exports", "0284c7")}
          {_hit_badge("ev-buy-long2short", "Long2Short", "d97706")}
          {_hit_badge("ev-buy-next-session", "NextSession", "d97706")}
          {_hit_badge("ev-go-outbound", "Vendor+/go/", "4f46e5")}
          {_hit_badge("ev-sponsor-inquiry", "Sponsor+Mail", "dc2626")}
        </div>
      </div>
    </div>

    <h2>{'2. GitHub 오픈소스 공개 신호 (실시간 API)' if is_ko else '2. Live GitHub Open-Source Signals'}</h2>
    <div class="card" style="margin-bottom:24px">
      <div id="gh-live-stats" class="mono" style="font-size:0.9rem;color:var(--ink-2)">{'GitHub 공개 지표 불러오는 중...' if is_ko else 'Loading live GitHub repo stats...'}</div>
    </div>
    <script>
    (async () => {{
      const el = document.getElementById("gh-live-stats");
      try {{
        const r = await fetch("https://api.github.com/repos/xdswwwj/stackreceipt");
        if (!r.ok) throw new Error("rate limit");
        const d = await r.json();
        el.textContent = `xdswwwj/stackreceipt  ·  Stars: ${{d.stargazers_count}}  ·  Forks: ${{d.forks_count}}  ·  Open Issues: ${{d.open_issues_count}}  ·  Updated: ${{(d.pushed_at || "").slice(0, 10)}}`;
      }} catch (_) {{
        el.textContent = "xdswwwj/stackreceipt  ·  Open Source on GitHub (API rate-limited)";
      }}
    }})();
    </script>
  </div>
</div></section>"""

    return render_page_shell(
        cfg,
        lang=lang,
        title=title,
        description=desc,
        logical_subpath="/stats/",
        body_html=body_html,
        og_image_rel=f"/og/home-{lang}.png",
    )
