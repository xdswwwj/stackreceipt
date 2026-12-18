"""Design system CSS and zero-dependency client JS (theme toggle + live calculators)."""
from __future__ import annotations

STYLES_CSS = r"""
:root {
  --bg: #FAF9F6;
  --surface: #FFFFFF;
  --surface-alt: #F3F1EC;
  --receipt-bg: #FFFDF8;
  --ink: #111318;
  --ink-2: #3F4654;
  --ink-3: #6B7280;
  --border: #E5E2DC;
  --border-strong: #C9C3B8;
  --accent: #059669;
  --accent-soft: rgba(5, 150, 105, 0.10);
  --amber: #D97706;
  --amber-soft: rgba(217, 119, 6, 0.12);
  --red: #DC2626;
  --red-soft: rgba(220, 38, 38, 0.10);
  --blue: #2563EB;
  --shadow: 0 1px 2px rgba(17, 19, 24, 0.05), 0 8px 24px rgba(17, 19, 24, 0.04);
  --radius: 12px;
  --font-sans: "Pretendard Variable", Pretendard, "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
}

[data-theme="dark"] {
  --bg: #0B0D12;
  --surface: #121620;
  --surface-alt: #181D2A;
  --receipt-bg: #141925;
  --ink: #F3F5F8;
  --ink-2: #CBD2DF;
  --ink-3: #8A95A8;
  --border: #232A3B;
  --border-strong: #364159;
  --accent: #10B981;
  --accent-soft: rgba(16, 185, 129, 0.14);
  --amber: #F59E0B;
  --amber-soft: rgba(245, 158, 11, 0.15);
  --red: #F87171;
  --red-soft: rgba(248, 113, 113, 0.14);
  --blue: #60A5FA;
  --shadow: 0 1px 2px rgba(0, 0, 0, 0.4), 0 12px 32px rgba(0, 0, 0, 0.35);
}

*, *::before, *::after { box-sizing: border-box; }
html { scroll-behavior: smooth; font-size: 16px; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font-family: var(--font-sans);
  line-height: 1.72;
  -webkit-font-smoothing: antialiased;
  text-rendering: optimizeLegibility;
}
a { color: inherit; text-decoration: none; }
img, svg { max-width: 100%; height: auto; display: block; }
code, pre, .mono { font-family: var(--font-mono); font-variant-numeric: tabular-nums; }

.wrap { max-width: 1140px; margin: 0 auto; padding: 0 22px; }
.wrap-narrow { max-width: 820px; margin: 0 auto; padding: 0 22px; }

/* Header */
.site-header {
  position: sticky; top: 0; z-index: 40;
  background: color-mix(in srgb, var(--bg) 90%, transparent);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--border);
}
.header-inner {
  display: flex; align-items: center; justify-content: space-between;
  gap: 16px; min-height: 62px; flex-wrap: wrap; padding: 8px 0;
}
.brand {
  display: inline-flex; align-items: center; gap: 10px;
  font-family: var(--font-mono); font-weight: 700; font-size: 1rem; letter-spacing: -0.02em;
}
.brand-mark {
  display: inline-grid; place-items: center;
  width: 28px; height: 28px; border-radius: 7px;
  background: var(--ink); color: var(--bg); font-size: 0.78rem;
}
.brand-tag {
  font-size: 0.72rem; font-weight: 600; padding: 2px 7px; border-radius: 999px;
  background: var(--accent-soft); color: var(--accent);
}
.nav-links {
  display: flex; align-items: center; gap: 18px; flex-wrap: wrap;
  font-size: 0.9rem; font-weight: 500; color: var(--ink-2);
}
.nav-links a:hover, .nav-links a.active { color: var(--ink); }
.header-actions { display: flex; align-items: center; gap: 8px; }
.pill-btn {
  display: inline-flex; align-items: center; gap: 6px;
  padding: 6px 11px; border-radius: 8px; border: 1px solid var(--border);
  background: var(--surface); color: var(--ink-2); font-size: 0.82rem; font-weight: 600;
  font-family: var(--font-mono); cursor: pointer; transition: border-color .15s, color .15s;
}
.pill-btn:hover { border-color: var(--border-strong); color: var(--ink); }

/* Hero */
.hero { padding: 54px 0 40px; border-bottom: 1px solid var(--border); }
.hero-grid { display: grid; grid-template-columns: minmax(0, 1.35fr) minmax(0, 1fr); gap: 36px; align-items: start; }
.eyebrow {
  font-family: var(--font-mono); font-size: 0.75rem; font-weight: 700;
  text-transform: uppercase; letter-spacing: 0.08em; color: var(--accent); margin: 0 0 12px;
}
.hero h1 {
  font-size: clamp(2rem, 4vw, 3rem); line-height: 1.16; letter-spacing: -0.03em; margin: 0 0 18px;
}
.hero .lead { font-size: 1.08rem; color: var(--ink-2); margin: 0 0 24px; max-width: 58ch; }
.hero-cta { display: flex; flex-wrap: wrap; gap: 10px; }
.btn {
  display: inline-flex; align-items: center; gap: 8px;
  padding: 11px 18px; border-radius: 9px; font-weight: 600; font-size: 0.92rem;
  border: 1px solid transparent; cursor: pointer; transition: transform .12s, background .15s;
}
.btn:hover { transform: translateY(-1px); }
.btn-primary { background: var(--ink); color: var(--bg); }
.btn-secondary { background: var(--surface); color: var(--ink); border-color: var(--border-strong); }
.hero-metrics {
  display: flex; flex-wrap: wrap; gap: 22px; margin-top: 26px; padding-top: 20px;
  border-top: 1px dashed var(--border-strong); font-family: var(--font-mono); font-size: 0.82rem; color: var(--ink-3);
}
.hero-metrics strong { color: var(--ink); font-size: 0.96rem; display: block; }

/* Signature Thermal Receipt Card */
.receipt-card {
  position: relative;
  background: var(--receipt-bg);
  border: 1px solid var(--border-strong);
  border-radius: var(--radius);
  box-shadow: var(--shadow);
  padding: 20px 22px;
  font-family: var(--font-mono);
}
.receipt-card::before {
  content: ""; position: absolute; left: 0; right: 0; top: 0; height: 4px;
  border-radius: var(--radius) var(--radius) 0 0; background: var(--accent);
}
.receipt-card.tone-hybrid::before { background: var(--amber); }
.receipt-card.tone-skip::before { background: var(--red); }
.receipt-head {
  display: flex; justify-content: space-between; align-items: baseline; gap: 8px;
  padding-bottom: 12px; border-bottom: 1px dashed var(--border-strong); margin-bottom: 12px;
}
.receipt-id { font-size: 0.74rem; color: var(--ink-3); letter-spacing: 0.06em; text-transform: uppercase; }
.receipt-date { font-size: 0.74rem; color: var(--ink-3); }
.receipt-lines { list-style: none; margin: 0; padding: 0; display: grid; gap: 8px; font-size: 0.84rem; }
.prose ul.receipt-lines { margin: 0; padding-left: 0; list-style: none; }
.prose ul.receipt-lines li { margin-bottom: 0; }
.receipt-lines li {
  display: flex; align-items: baseline; gap: 8px; justify-content: space-between;
}
.receipt-lines .dots { flex: 1; border-bottom: 1px dotted var(--border-strong); min-width: 12px; transform: translateY(-3px); }
.receipt-lines .item-name { color: var(--ink-2); }
.receipt-lines .item-val { font-weight: 700; color: var(--ink); white-space: nowrap; }
.receipt-totals {
  margin-top: 14px; padding-top: 12px; border-top: 1px dashed var(--border-strong);
  display: grid; gap: 6px; font-size: 0.86rem;
}
.receipt-totals.compact { margin-top: 0; padding-top: 0; border-top: none; }
.receipt-total-row { display: flex; justify-content: space-between; gap: 12px; flex-wrap: wrap; }
.receipt-total-row.big { font-size: 1rem; font-weight: 700; color: var(--ink); }
.receipt-stamp {
  margin-top: 14px; padding: 10px 12px; border-radius: 8px;
  display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap;
  font-size: 0.8rem; font-weight: 700;
}
.tone-save .receipt-stamp { background: var(--accent-soft); color: var(--accent); border: 1px solid color-mix(in srgb, var(--accent) 30%, transparent); }
.tone-hybrid .receipt-stamp { background: var(--amber-soft); color: var(--amber); border: 1px solid color-mix(in srgb, var(--amber) 30%, transparent); }
.tone-skip .receipt-stamp { background: var(--red-soft); color: var(--red); border: 1px solid color-mix(in srgb, var(--red) 30%, transparent); }
.receipt-note { margin: 10px 0 0; font-family: var(--font-sans); font-size: 0.84rem; color: var(--ink-2); line-height: 1.5; }

/* Sections & Grids */
.section { padding: 48px 0; border-bottom: 1px solid var(--border); }
.section-head { display: flex; justify-content: space-between; align-items: flex-end; gap: 16px; flex-wrap: wrap; margin-bottom: 24px; }
.section-head h2 { margin: 0; font-size: 1.55rem; letter-spacing: -0.02em; }
.section-head p { margin: 6px 0 0; color: var(--ink-3); font-size: 0.94rem; }
.grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px; }
.grid-3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; }
.grid-4 { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; }

/* Cards */
.card {
  display: flex; flex-direction: column; justify-content: space-between;
  background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
  padding: 20px; transition: border-color .15s, transform .15s, box-shadow .15s;
}
.card:hover { border-color: var(--border-strong); transform: translateY(-2px); box-shadow: var(--shadow); }
.card-meta {
  display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap;
  font-family: var(--font-mono); font-size: 0.74rem; color: var(--ink-3); margin-bottom: 10px;
}
.badge {
  display: inline-block; padding: 2px 8px; border-radius: 6px;
  font-family: var(--font-mono); font-size: 0.72rem; font-weight: 700;
  background: var(--surface-alt); color: var(--ink-2);
}
.badge-save { background: var(--accent-soft); color: var(--accent); }
.badge-hybrid { background: var(--amber-soft); color: var(--amber); }
.badge-skip { background: var(--red-soft); color: var(--red); }
.card h3 { margin: 0 0 8px; font-size: 1.12rem; line-height: 1.35; letter-spacing: -0.015em; }
.card p { margin: 0 0 14px; font-size: 0.92rem; color: var(--ink-2); line-height: 1.55; }
.card-foot {
  margin-top: auto; padding-top: 12px; border-top: 1px dashed var(--border);
  display: flex; justify-content: space-between; align-items: center; gap: 10px;
  font-family: var(--font-mono); font-size: 0.78rem; color: var(--ink-3);
}
.card-foot strong { color: var(--ink); }

/* Article Layout */
.article-header { padding: 40px 0 28px; border-bottom: 1px solid var(--border); }
.breadcrumbs {
  display: flex; flex-wrap: wrap; gap: 8px; align-items: center;
  font-family: var(--font-mono); font-size: 0.78rem; color: var(--ink-3); margin-bottom: 14px;
}
.article-header h1 { font-size: clamp(1.75rem, 3.6vw, 2.55rem); line-height: 1.2; letter-spacing: -0.025em; margin: 0 0 14px; max-width: 24ch; }
.article-lead { font-size: 1.06rem; color: var(--ink-2); max-width: 68ch; margin: 0 0 18px; }
.byline {
  display: flex; flex-wrap: wrap; gap: 14px; align-items: center;
  font-family: var(--font-mono); font-size: 0.8rem; color: var(--ink-3);
}
.article-layout {
  display: grid; grid-template-columns: minmax(0, 1fr) 310px; gap: 38px;
  padding: 34px 0 56px; align-items: start;
}
.sidebar { position: sticky; top: 82px; display: grid; gap: 18px; }
.side-box {
  background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius); padding: 16px 18px;
}
.side-box h4 {
  margin: 0 0 10px; font-family: var(--font-mono); font-size: 0.74rem;
  text-transform: uppercase; letter-spacing: 0.08em; color: var(--ink-3);
}
.toc-list { list-style: none; margin: 0; padding: 0; display: grid; gap: 7px; font-size: 0.86rem; }
.toc-list a { color: var(--ink-2); line-height: 1.4; }
.toc-list a:hover { color: var(--accent); }

/* Prose */
.prose { font-size: 1.01rem; color: var(--ink); min-width: 0; }
.prose h2 {
  font-size: 1.48rem; line-height: 1.3; letter-spacing: -0.02em;
  margin: 2.2rem 0 0.85rem; padding-top: 0.6rem; border-top: 1px solid var(--border);
}
.prose h3 { font-size: 1.15rem; margin: 1.6rem 0 0.6rem; }
.prose p { margin: 0 0 1.1rem; color: var(--ink-2); }
.prose strong { color: var(--ink); }
.prose ul, .prose ol { margin: 0 0 1.2rem; padding-left: 1.35rem; color: var(--ink-2); }
.prose li { margin-bottom: 0.45rem; }
.prose a { color: var(--blue); text-decoration: underline; text-underline-offset: 3px; }
.prose blockquote {
  margin: 1.4rem 0; padding: 14px 18px; border-left: 3px solid var(--accent);
  background: var(--surface-alt); border-radius: 0 8px 8px 0; color: var(--ink-2);
}
.prose blockquote p:last-child { margin-bottom: 0; }
.prose pre {
  background: #111520; color: #E5E7EB; padding: 16px 18px; border-radius: 10px;
  overflow-x: auto; font-size: 0.86rem; line-height: 1.6; border: 1px solid #262E42;
}
.prose code {
  background: var(--surface-alt); color: var(--ink); padding: 2px 6px; border-radius: 5px; font-size: 0.88em;
}
.prose pre code { background: transparent; color: inherit; padding: 0; font-size: inherit; }
.prose table {
  width: 100%; border-collapse: collapse; margin: 1.4rem 0; font-size: 0.9rem;
  display: block; overflow-x: auto; border: 1px solid var(--border); border-radius: 10px;
}
.prose th, .prose td {
  padding: 10px 13px; text-align: left; border-bottom: 1px solid var(--border); white-space: nowrap;
}
.prose th {
  background: var(--surface-alt); font-family: var(--font-mono); font-size: 0.78rem;
  text-transform: uppercase; letter-spacing: 0.04em; color: var(--ink-2);
}
.prose tr:last-child td { border-bottom: none; }

/* Charts */
.sr-chart-wrap {
  margin: 26px 0; padding: 16px; background: var(--surface);
  border: 1px solid var(--border); border-radius: var(--radius);
}
.sr-chart { width: 100%; height: auto; }
.sr-chart-title { font-family: var(--font-sans); font-size: 16px; font-weight: 700; fill: var(--ink); }
.sr-chart-subtitle { font-family: var(--font-mono); font-size: 11px; fill: var(--ink-3); }
.sr-chart-label { font-family: var(--font-sans); font-size: 13px; font-weight: 600; fill: var(--ink); }
.sr-chart-sub { font-family: var(--font-mono); font-size: 10.5px; fill: var(--ink-3); }
.sr-chart-track { fill: var(--surface-alt); }
.sr-chart-val { font-family: var(--font-mono); font-size: 12.5px; font-weight: 700; fill: var(--ink); }

/* Interactive Calculators */
.calc-panel {
  margin: 28px 0; background: var(--surface); border: 1px solid var(--border-strong);
  border-radius: var(--radius); padding: 24px; box-shadow: var(--shadow);
}
.calc-grid { display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, 0.9fr); gap: 24px; align-items: start; }
.calc-controls { display: grid; gap: 14px; }
.calc-field label {
  display: flex; justify-content: space-between; font-size: 0.86rem; font-weight: 600; margin-bottom: 6px; color: var(--ink-2);
}
.calc-field label span { font-family: var(--font-mono); color: var(--ink); }
.calc-field input[type="range"] { width: 100%; accent-color: var(--accent); cursor: pointer; }
.calc-field select, .calc-field input[type="number"], .calc-field textarea {
  width: 100%; padding: 9px 11px; border-radius: 8px; border: 1px solid var(--border-strong);
  background: var(--bg); color: var(--ink); font-family: var(--font-mono); font-size: 0.88rem;
}
.calc-field textarea { min-height: 150px; resize: vertical; line-height: 1.5; }
.search-bar {
  display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 22px; align-items: center;
}
.search-input {
  flex: 1; min-width: 220px; padding: 11px 14px; border-radius: 9px;
  border: 1px solid var(--border-strong); background: var(--surface); color: var(--ink);
  font-family: var(--font-sans); font-size: 0.94rem;
}
.filter-pills { display: flex; flex-wrap: wrap; gap: 6px; }
.toolkit-card {
  background: linear-gradient(145deg, var(--surface) 0%, var(--receipt-bg) 100%);
  border: 1px solid var(--border-strong); border-radius: var(--radius); padding: 24px;
  display: flex; flex-direction: column; justify-content: space-between; gap: 16px;
  box-shadow: var(--shadow); position: relative;
}
.toolkit-card::before {
  content: ""; position: absolute; left: 0; right: 0; top: 0; height: 4px;
  border-radius: var(--radius) var(--radius) 0 0; background: var(--accent);
}
.toolkit-price {
  font-family: var(--font-mono); font-size: 1.35rem; font-weight: 800; color: var(--ink);
}
.roi-pill {
  display: inline-block; padding: 4px 10px; border-radius: 999px;
  background: var(--accent-soft); color: var(--accent);
  font-family: var(--font-mono); font-size: 0.76rem; font-weight: 700;
}
.issue-list { list-style: none; margin: 10px 0 0; padding: 0; display: grid; gap: 6px; font-size: 0.82rem; font-family: var(--font-mono); }
.issue-list li { padding: 6px 9px; border-radius: 6px; background: var(--surface-alt); color: var(--ink-2); }
.issue-list li.warn { background: var(--amber-soft); color: var(--amber); }
.issue-list li.bad { background: var(--red-soft); color: var(--red); }
.calc-presets { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 12px; }
.preset-btn {
  padding: 5px 10px; border-radius: 7px; border: 1px solid var(--border-strong);
  background: var(--surface-alt); color: var(--ink-2); font-family: var(--font-mono); font-size: 0.76rem; cursor: pointer;
}
.preset-btn:hover, .preset-btn.on { background: var(--ink); color: var(--bg); border-color: var(--ink); }
.calc-checks { display: grid; gap: 8px; }
.calc-check {
  display: flex; align-items: center; justify-content: space-between; gap: 10px;
  padding: 9px 12px; border: 1px solid var(--border); border-radius: 8px; background: var(--bg);
  font-size: 0.88rem; cursor: pointer;
}
.calc-check input { accent-color: var(--accent); width: 16px; height: 16px; }

/* Monetization & Trust Callouts */
.disclosure-bar {
  margin: 18px 0; padding: 11px 14px; border-radius: 8px;
  background: var(--surface-alt); border: 1px solid var(--border);
  font-size: 0.8rem; color: var(--ink-3); line-height: 1.5;
}
.product-box {
  margin: 28px 0; padding: 20px 22px; border-radius: var(--radius);
  background: linear-gradient(135deg, var(--surface) 0%, var(--surface-alt) 100%);
  border: 1px solid var(--border-strong);
  display: flex; justify-content: space-between; align-items: center; gap: 20px; flex-wrap: wrap;
}
.product-box h3 { margin: 4px 0 6px; font-size: 1.08rem; }
.product-box p { margin: 0; font-size: 0.9rem; color: var(--ink-2); max-width: 56ch; }
.ad-slot {
  margin: 24px 0; padding: 14px; border-radius: 10px;
  border: 1px dashed var(--border-strong); background: var(--surface-alt);
  text-align: center; font-family: var(--font-mono); font-size: 0.78rem; color: var(--ink-3);
}

/* FAQ & Sources */
.faq-list { display: grid; gap: 10px; margin: 18px 0 28px; }
.faq-item {
  border: 1px solid var(--border); border-radius: 10px; background: var(--surface); padding: 14px 16px;
}
.faq-item summary { font-weight: 700; cursor: pointer; list-style: none; display: flex; justify-content: space-between; gap: 12px; }
.faq-item summary::after { content: "+"; font-family: var(--font-mono); color: var(--accent); }
.faq-item[open] summary::after { content: "−"; }
.faq-item p { margin: 10px 0 0; font-size: 0.93rem; color: var(--ink-2); }
.sources-box {
  margin-top: 26px; padding: 18px 20px; border-radius: 10px;
  background: var(--surface-alt); border: 1px solid var(--border);
}
.sources-box h3 { margin: 0 0 10px; font-size: 0.94rem; font-family: var(--font-mono); text-transform: uppercase; letter-spacing: 0.05em; }
.sources-box ul { margin: 0; padding-left: 1.2rem; font-size: 0.88rem; }

/* Footer */
.site-footer { padding: 44px 0 56px; color: var(--ink-3); font-size: 0.88rem; }
.footer-grid { display: grid; grid-template-columns: 1.6fr 1fr 1fr 1fr; gap: 28px; padding-bottom: 28px; border-bottom: 1px solid var(--border); }
.footer-col h4 { font-family: var(--font-mono); font-size: 0.74rem; text-transform: uppercase; letter-spacing: 0.08em; color: var(--ink); margin: 0 0 12px; }
.footer-col ul { list-style: none; margin: 0; padding: 0; display: grid; gap: 7px; }
.footer-col a:hover { color: var(--ink); }
.footer-bottom { padding-top: 20px; display: flex; justify-content: space-between; gap: 14px; flex-wrap: wrap; font-family: var(--font-mono); font-size: 0.78rem; }

@media (max-width: 960px) {
  .hero-grid, .article-layout, .calc-grid, .footer-grid { grid-template-columns: 1fr; }
  .sidebar { position: static; }
  .grid-3, .grid-4 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 640px) {
  .grid-2, .grid-3, .grid-4 { grid-template-columns: 1fr; }
  .hero { padding: 34px 0 28px; }
  .nav-links { gap: 12px; font-size: 0.84rem; }
}
"""

APP_JS = r"""
(() => {
  const root = document.documentElement;
  const saved = localStorage.getItem("sr-theme");
  if (saved === "dark" || saved === "light") {
    root.setAttribute("data-theme", saved);
  } else if (window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches) {
    root.setAttribute("data-theme", "dark");
  }

  document.querySelectorAll("[data-theme-toggle]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      localStorage.setItem("sr-theme", next);
    });
  });

  const pricingEl = document.getElementById("sr-pricing-data");
  if (!pricingEl) return;
  const PRICING = JSON.parse(pricingEl.textContent);
  const KRW = PRICING.usd_to_krw_ref || 1400;

  const fmt = (usd, currency) => {
    if (currency === "KRW") return "₩" + Math.round(usd * KRW).toLocaleString("en-US");
    return "$" + usd.toFixed(2);
  };

  const bindCopy = (container, getter) => {
    const btn = container.querySelector("[data-copy-receipt]");
    if (!btn) return;
    btn.addEventListener("click", async () => {
      const text = getter();
      try {
        await navigator.clipboard.writeText(text);
        const orig = btn.textContent;
        btn.textContent = btn.dataset.copied || "Copied";
        setTimeout(() => { btn.textContent = orig; }, 1600);
      } catch (_) {}
    });
  };

  // Calculator 1: LLM API & Prompt Caching Cost Calculator
  document.querySelectorAll('[data-calc="llm-cost"]').forEach((box) => {
    const isKo = box.dataset.lang === "ko";
    const modelSel = box.querySelector('[name="model"]');
    const reqInput = box.querySelector('[name="requests_per_day"]');
    const inTok = box.querySelector('[name="input_tokens"]');
    const outTok = box.querySelector('[name="output_tokens"]');
    const cachePct = box.querySelector('[name="cache_pct"]');
    const batchChk = box.querySelector('[name="use_batch"]');
    const currSel = box.querySelector('[name="currency"]');

    const outLines = box.querySelector("[data-out-lines]");
    const outMonth = box.querySelector("[data-out-month]");
    const outYear = box.querySelector("[data-out-year]");
    const outVerdict = box.querySelector("[data-out-verdict]");

    let lastSummary = "";

    const render = () => {
      const m = PRICING.llm_apis.find((x) => x.id === modelSel.value) || PRICING.llm_apis[0];
      const rpd = Number(reqInput.value);
      const itok = Number(inTok.value);
      const otok = Number(outTok.value);
      const cp = Number(cachePct.value) / 100;
      const batch = batchChk.checked ? (1 - (m.batch_discount || 0)) : 1;
      const cur = currSel.value;

      box.querySelector('[data-val="requests_per_day"]').textContent = rpd.toLocaleString();
      box.querySelector('[data-val="input_tokens"]').textContent = itok.toLocaleString();
      box.querySelector('[data-val="output_tokens"]').textContent = otok.toLocaleString();
      box.querySelector('[data-val="cache_pct"]').textContent = Math.round(cp * 100) + "%";

      const monthlyReq = rpd * 30;
      const mInM = (monthlyReq * itok) / 1e6;
      const mOutM = (monthlyReq * otok) / 1e6;

      const freshInCost = mInM * (1 - cp) * m.input_per_m * batch;
      const cachedInCost = mInM * cp * m.cached_input_per_m * batch;
      const outCost = mOutM * m.output_per_m * batch;
      const noCacheCost = (mInM * m.input_per_m + mOutM * m.output_per_m) * batch;
      const total = freshInCost + cachedInCost + outCost;
      const saved = Math.max(0, noCacheCost - total);

      outLines.innerHTML = [
        [isKo ? "선택 모델" : "Model", m.name],
        [isKo ? "월간 요청 수" : "Monthly calls", monthlyReq.toLocaleString()],
        [isKo ? "신규 입력 토큰" : "Uncached input", `${(mInM * (1 - cp)).toFixed(2)}M (${fmt(freshInCost, cur)})`],
        [isKo ? "캐시 적중 입력" : "Cached input", `${(mInM * cp).toFixed(2)}M (${fmt(cachedInCost, cur)})`],
        [isKo ? "출력 토큰" : "Output tokens", `${mOutM.toFixed(2)}M (${fmt(outCost, cur)})`],
        [isKo ? "캐시 절감액" : "Cache savings", "-" + fmt(saved, cur)]
      ].map(([k, v]) => `<li><span class="item-name">${k}</span><span class="dots"></span><span class="item-val">${v}</span></li>`).join("");

      outMonth.textContent = fmt(total, cur) + (isKo ? " / 월" : " / mo");
      outYear.textContent = fmt(total * 12, cur) + (isKo ? " / 년" : " / yr");

      let verdict = "";
      if (total < 18) {
        verdict = isKo ? "API 종량제가 $20 구독보다 저렴합니다" : "Pay-as-you-go API beats a $20 subscription";
      } else if (total <= 100) {
        verdict = isKo ? "구독($20~$100) 또는 경량 모델 혼합 라우팅 검토" : "Compare $20-$100 subscription or hybrid routing";
      } else {
        verdict = isKo ? "상위 모델 단독 호출 과다 — Haiku/Flash 1차 라우팅 권장" : "High spend — route routine steps to Haiku/Flash";
      }
      outVerdict.textContent = verdict;
      lastSummary = `StackReceipt LLM Cost (${m.name}): ${fmt(total, cur)}/mo (${fmt(total * 12, cur)}/yr) @ ${rpd} req/day, ${Math.round(cp * 100)}% cache hit.`;
    };

    box.querySelectorAll("[data-preset]").forEach((pbtn) => {
      pbtn.addEventListener("click", () => {
        const p = JSON.parse(pbtn.dataset.preset);
        if (p.model) modelSel.value = p.model;
        if (p.rpd) reqInput.value = p.rpd;
        if (p.itok) inTok.value = p.itok;
        if (p.otok) outTok.value = p.otok;
        if (p.cp !== undefined) cachePct.value = p.cp;
        box.querySelectorAll("[data-preset]").forEach((x) => x.classList.remove("on"));
        pbtn.classList.add("on");
        render();
      });
    });

    [modelSel, reqInput, inTok, outTok, cachePct, batchChk, currSel].forEach((el) => el.addEventListener("input", render));
    render();
    bindCopy(box, () => lastSummary);
  });

  // Calculator 2: Mac mini M4 vs Cloud VPS Break-Even Calculator
  document.querySelectorAll('[data-calc="selfhost-vps"]').forEach((box) => {
    const isKo = box.dataset.lang === "ko";
    const hwCost = box.querySelector('[name="hw_cost"]');
    const watts = box.querySelector('[name="avg_watts"]');
    const kwh = box.querySelector('[name="kwh_rate"]');
    const vpsMo = box.querySelector('[name="vps_monthly"]');
    const months = box.querySelector('[name="months"]');
    const currSel = box.querySelector('[name="currency"]');

    const outLines = box.querySelector("[data-out-lines]");
    const outLocal = box.querySelector("[data-out-local]");
    const outCloud = box.querySelector("[data-out-cloud]");
    const outVerdict = box.querySelector("[data-out-verdict]");
    let lastSummary = "";

    const render = () => {
      const hw = Number(hwCost.value);
      const w = Number(watts.value);
      const rate = Number(kwh.value);
      const vps = Number(vpsMo.value);
      const m = Number(months.value);
      const cur = currSel.value;

      box.querySelector('[data-val="avg_watts"]').textContent = w + " W";
      box.querySelector('[data-val="vps_monthly"]').textContent = "$" + vps + "/mo";
      box.querySelector('[data-val="months"]').textContent = m + (isKo ? "개월" : " mo");

      const monthlyKwh = (w * 24 * 30.44) / 1000;
      const monthlyPower = monthlyKwh * rate;
      const totalLocal = hw + monthlyPower * m;
      const totalCloud = vps * m;
      const delta = totalCloud - totalLocal;
      const breakEvenMo = vps > monthlyPower ? hw / (vps - monthlyPower) : Infinity;

      outLines.innerHTML = [
        [isKo ? "하드웨어 일시불" : "Hardware upfront", fmt(hw, cur)],
        [isKo ? "월간 전력 소비" : "Monthly power", `${monthlyKwh.toFixed(1)} kWh (${fmt(monthlyPower, cur)}/mo)`],
        [isKo ? `${m}개월 전기요금` : `${m}-mo electricity`, fmt(monthlyPower * m, cur)],
        [isKo ? "비교 Cloud VPS" : "Cloud VPS rate", fmt(vps, cur) + (isKo ? "/월" : "/mo")],
        [isKo ? "손익분기점" : "Break-even", Number.isFinite(breakEvenMo) ? `${breakEvenMo.toFixed(1)} ${isKo ? "개월" : "months"}` : (isKo ? "회수 불가" : "Never")]
      ].map(([k, v]) => `<li><span class="item-name">${k}</span><span class="dots"></span><span class="item-val">${v}</span></li>`).join("");

      outLocal.textContent = fmt(totalLocal, cur);
      outCloud.textContent = fmt(totalCloud, cur);

      if (delta > 0) {
        outVerdict.textContent = isKo
          ? `로컬 맥미니 승 — ${m}개월 기준 ${fmt(delta, cur)} 절감`
          : `Local Mac mini wins — saves ${fmt(delta, cur)} over ${m} mo`;
      } else {
        outVerdict.textContent = isKo
          ? `클라우드 VPS 승 — ${m}개월 기준 ${fmt(-delta, cur)} 저렴`
          : `Cloud VPS wins — ${fmt(-delta, cur)} cheaper over ${m} mo`;
      }
      lastSummary = `StackReceipt TCO (${m}mo): Local ${fmt(totalLocal, cur)} vs VPS ${fmt(totalCloud, cur)} (Break-even: ${Number.isFinite(breakEvenMo) ? breakEvenMo.toFixed(1) + "mo" : "N/A"}).`;
    };

    [hwCost, watts, kwh, vpsMo, months, currSel].forEach((el) => el.addEventListener("input", render));
    render();
    bindCopy(box, () => lastSummary);
  });

  // Calculator 3: Solo Builder AI Coding Stack Receipt
  document.querySelectorAll('[data-calc="coding-stack"]').forEach((box) => {
    const isKo = box.dataset.lang === "ko";
    const checks = Array.from(box.querySelectorAll('input[type="checkbox"][data-sub-id]'));
    const apiBuf = box.querySelector('[name="api_buffer"]');
    const currSel = box.querySelector('[name="currency"]');

    const outLines = box.querySelector("[data-out-lines]");
    const outMonth = box.querySelector("[data-out-month]");
    const outYear = box.querySelector("[data-out-year]");
    const outVerdict = box.querySelector("[data-out-verdict]");
    let lastSummary = "";

    const render = () => {
      const cur = currSel.value;
      const buf = Number(apiBuf.value);
      box.querySelector('[data-val="api_buffer"]').textContent = "$" + buf + "/mo";
      let total = buf;
      const rows = [];
      checks.forEach((chk) => {
        if (!chk.checked) return;
        const sub = PRICING.subscriptions.find((s) => s.id === chk.dataset.subId);
        if (!sub) return;
        total += sub.monthly_usd;
        rows.push([sub.name, fmt(sub.monthly_usd, cur)]);
      });
      if (buf > 0) rows.push([isKo ? "API 초과·자동화 예산" : "API overflow / automation", fmt(buf, cur)]);
      if (!rows.length) rows.push([isKo ? "선택된 유료 구독 없음" : "No paid tools selected", fmt(0, cur)]);

      outLines.innerHTML = rows.map(([k, v]) => `<li><span class="item-name">${k}</span><span class="dots"></span><span class="item-val">${v}</span></li>`).join("");
      outMonth.textContent = fmt(total, cur) + (isKo ? " / 월" : " / mo");
      outYear.textContent = fmt(total * 12, cur) + (isKo ? " / 년" : " / yr");

      if (total <= 40) {
        outVerdict.textContent = isKo ? "슬림 1인 빌더 스택 (월 $40 이하)" : "Lean solo-builder stack (<= $40/mo)";
      } else if (total <= 120) {
        outVerdict.textContent = isKo ? "표준 풀타임 빌더 스택 — 중복 IDE 구독 점검 권장" : "Full-time builder tier — check overlapping IDEs";
      } else {
        outVerdict.textContent = isKo ? "고비용 스택 — CLI 1개 + 저가 API 라우팅으로 압축 권장" : "Heavy spend — consolidate duplicate IDE seats";
      }
      lastSummary = `StackReceipt AI Coding Stack: ${fmt(total, cur)}/mo (${fmt(total * 12, cur)}/yr) across ${rows.length} items.`;
    };

    [...checks, apiBuf, currSel].forEach((el) => el.addEventListener("input", render));
    render();
    bindCopy(box, () => lastSummary);
  });

  // Calculator 4: Prompt Token & Context-Rot Estimator
  document.querySelectorAll('[data-calc="prompt-tokens"]').forEach((box) => {
    const isKo = box.dataset.lang === "ko";
    const ta = box.querySelector('[name="prompt_text"]');
    const turnsEl = box.querySelector('[name="turns"]');
    const currSel = box.querySelector('[name="currency"]');
    const outLines = box.querySelector("[data-out-lines]");
    const outTokens = box.querySelector("[data-out-tokens]");
    const outSonnet = box.querySelector("[data-out-sonnet]");
    const outVerdict = box.querySelector("[data-out-verdict]");
    let lastSummary = "";

    const estimateTokens = (text) => {
      const hangul = (text.match(/[가-힣ㄱ-ㅎㅏ-ㅣ]/g) || []).length;
      const other = Math.max(0, text.length - hangul);
      return Math.max(1, Math.round(hangul / 1.7 + other / 3.8));
    };

    const render = () => {
      const text = ta.value || "";
      const turns = Number(turnsEl.value);
      const cur = currSel.value;
      box.querySelector('[data-val="turns"]').textContent = turns + (isKo ? " 턴" : " turns");

      const chars = text.length;
      const tok = text.trim() ? estimateTokens(text) : 0;
      const topIds = ["claude-haiku-5-5", "deepseek-v4-1-flash-offpeak", "gemini-3-8-flash", "gpt-5-base", "claude-sonnet-5-5", "claude-opus-5-5"];
      const rows = [
        [isKo ? "글자 수 / 추정 토큰" : "Chars / Est. tokens", `${chars.toLocaleString()} / ~${tok.toLocaleString()} tok`],
      ];
      let sonnetTurns = 0;
      topIds.forEach((id) => {
        const m = PRICING.llm_apis.find((x) => x.id === id);
        if (!m) return;
        const cost = (tok * turns / 1e6) * m.input_per_m;
        if (id === "claude-sonnet-5-5") sonnetTurns = cost;
        rows.push([`${m.name} (${turns}x)`, fmt(cost, cur)]);
      });
      outLines.innerHTML = rows.map(([k, v]) => `<li><span class="item-name">${k}</span><span class="dots"></span><span class="item-val">${v}</span></li>`).join("");
      outTokens.textContent = `~${tok.toLocaleString()} tokens`;
      outSonnet.textContent = fmt(sonnetTurns, cur);

      if (tok > 4000) {
        outVerdict.textContent = isKo
          ? "4,000+ 토큰 — 매 세션 복붙 대신 600토큰 인수인계서로 압축 시 입력비 85%+ 절감"
          : "4,000+ tokens — replace raw repasting with a 600-token structured handoff to cut input spend 85%+";
      } else {
        outVerdict.textContent = isKo
          ? "적정 프롬프트 크기 — 고정 지침은 앞쪽에 배치해 캐시 적중률 확보"
          : "Lean prompt size — pin static instructions at the top to maximize prefix cache hits";
      }
      lastSummary = `StackReceipt Token Estimate: ~${tok} tokens (${chars} chars), ${turns} uncached turns on Sonnet 5.5 = ${fmt(sonnetTurns, cur)}.`;
    };

    box.querySelectorAll("[data-sample-prompt]").forEach((btn) => {
      btn.addEventListener("click", () => {
        ta.value = btn.dataset.samplePrompt;
        render();
      });
    });
    [ta, turnsEl, currSel].forEach((el) => el.addEventListener("input", render));
    render();
    bindCopy(box, () => lastSummary);
  });

  // Calculator 5: Offline Bilingual SRT Timing & Shorts Readability Checker
  document.querySelectorAll('[data-calc="srt-checker"]').forEach((box) => {
    const isKo = box.dataset.lang === "ko";
    const ta = box.querySelector('[name="srt_text"]');
    const fileIn = box.querySelector('[name="srt_file"]');
    const shiftEl = box.querySelector('[name="shift_ms"]');
    const maxLenEl = box.querySelector('[name="max_chars"]');
    const outLines = box.querySelector("[data-out-lines]");
    const outCues = box.querySelector("[data-out-cues]");
    const outHealth = box.querySelector("[data-out-health]");
    const outIssues = box.querySelector("[data-out-issues]");
    let lastSummary = "";

    const tsRe = /(\d{2}):(\d{2}):(\d{2})[,.](\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2})[,.](\d{3})/;
    const toMs = (h, m, s, ms) => (((+h * 3600) + (+m * 60) + (+s)) * 1000) + (+ms);

    const render = () => {
      const shift = Number(shiftEl.value);
      const maxChars = Number(maxLenEl.value);
      box.querySelector('[data-val="shift_ms"]').textContent = (shift >= 0 ? "+" : "") + shift + " ms";
      box.querySelector('[data-val="max_chars"]').textContent = maxChars + (isKo ? " 자" : " chars");

      const blocks = (ta.value || "").replace(/\r\n/g, "\n").trim().split(/\n{2,}/).filter(Boolean);
      let cues = 0, shortCues = 0, overlaps = 0, longLines = 0, clipped = 0;
      let prevEnd = -1;
      const issueRows = [];

      blocks.forEach((blk, idx) => {
        const lines = blk.split("\n");
        const tsLineIdx = lines.findIndex((l) => tsRe.test(l));
        if (tsLineIdx < 0) return;
        const m = lines[tsLineIdx].match(tsRe);
        if (!m) return;
        cues += 1;
        let s = toMs(m[1], m[2], m[3], m[4]) + shift;
        let e = toMs(m[5], m[6], m[7], m[8]) + shift;
        if (s < 0) { clipped += 1; s = 0; }
        if (e < 0) e = 0;
        const dur = e - s;
        if (dur < 400) {
          shortCues += 1;
          if (issueRows.length < 6) issueRows.push({ cls: "warn", msg: `#${idx + 1}: ${dur}ms (<400ms flash cue)` });
        }
        if (s < prevEnd) {
          overlaps += 1;
          if (issueRows.length < 6) issueRows.push({ cls: "bad", msg: `#${idx + 1}: timestamp overlap (${prevEnd - s}ms collision)` });
        }
        prevEnd = e;
        const textLines = lines.slice(tsLineIdx + 1);
        textLines.forEach((tl) => {
          const clean = tl.replace(/<[^>]+>/g, "").trim();
          if (clean.length > maxChars) {
            longLines += 1;
            if (issueRows.length < 6) issueRows.push({ cls: "warn", msg: `#${idx + 1}: line length ${clean.length} > ${maxChars}` });
          }
        });
      });

      const totalIssues = shortCues + overlaps + longLines + clipped;
      outLines.innerHTML = [
        [isKo ? "인식된 자막 큐" : "Parsed cues", `${cues}`],
        [isKo ? "400ms 미만 깜빡임" : "<400ms flash cues", `${shortCues}`],
        [isKo ? "타임코드 겹침" : "Timestamp overlaps", `${overlaps}`],
        [isKo ? `${maxChars}자 초과 줄` : `Lines > ${maxChars} chars`, `${longLines}`],
        [isKo ? "0초 미만 절삭" : "Clipped < 0ms", `${clipped}`],
      ].map(([k, v]) => `<li><span class="item-name">${k}</span><span class="dots"></span><span class="item-val">${v}</span></li>`).join("");

      outCues.textContent = `${cues} ${isKo ? "큐" : "cues"}`;
      outHealth.textContent = totalIssues === 0
        ? (isKo ? "통과 (오류 0건)" : "CLEAN (0 issues)")
        : (isKo ? `수정 필요 ${totalIssues}건 발견` : `${totalIssues} issue(s) flagged`);
      outIssues.innerHTML = issueRows.length
        ? issueRows.map((x) => `<li class="${x.cls}">${x.msg}</li>`).join("")
        : `<li>${isKo ? "검출된 자막 결함이 없습니다 (0바이트 로컬 처리)." : "No defects detected (0 bytes uploaded)."}</li>`;
      lastSummary = `StackReceipt SRT QA: ${cues} cues, ${overlaps} overlaps, ${shortCues} <400ms cues, ${longLines} long lines.`;
    };

    if (fileIn) {
      fileIn.addEventListener("change", () => {
        const f = fileIn.files && fileIn.files[0];
        if (!f) return;
        const reader = new FileReader();
        reader.onload = () => { ta.value = String(reader.result || ""); render(); };
        reader.readAsText(f);
      });
    }
    box.querySelectorAll("[data-sample-srt]").forEach((btn) => {
      btn.addEventListener("click", () => {
        ta.value = "1\n00:00:00,200 --> 00:00:01,900\n긴 영상에서 한영 자막 쇼츠를 로컬로 뽑는 법\nHow to export bilingual shorts locally\n\n2\n00:00:01,700 --> 00:00:02,000\n짧고 겹치는 테스트 자막 (200ms 겹침 + 300ms)\nShort overlapping cue test\n\n3\n00:00:02,400 --> 00:00:05,200\n모바일 9:16 세로 화면에서 너무 긴 한 줄 자막은 3줄로 접혀서 UI와 겹치게 됩니다\nThis deliberately over-length English subtitle line exceeds 42 characters for mobile Shorts";
        render();
      });
    });
    [ta, shiftEl, maxLenEl].forEach((el) => el.addEventListener("input", render));
    render();
    bindCopy(box, () => lastSummary);
  });

  // Calculator 6: Shorts SaaS vs One-Time Local TCO
  document.querySelectorAll('[data-calc="shorts-tco"]').forEach((box) => {
    const isKo = box.dataset.lang === "ko";
    const planSel = box.querySelector('[name="saas_plan"]');
    const monthsEl = box.querySelector('[name="months"]');
    const currSel = box.querySelector('[name="currency"]');
    const outLines = box.querySelector("[data-out-lines]");
    const outSaas = box.querySelector("[data-out-saas]");
    const outLocal = box.querySelector("[data-out-local]");
    const outVerdict = box.querySelector("[data-out-verdict]");
    let lastSummary = "";

    const render = () => {
      const editors = PRICING.shorts_editors || [];
      const saas = editors.find((x) => x.id === planSel.value) || editors[0];
      const local = editors.find((x) => x.id === "long2short-studio") || { one_time_usd: 35.64, one_time_krw: 49900 };
      const m = Number(monthsEl.value);
      const cur = currSel.value;
      box.querySelector('[data-val="months"]').textContent = m + (isKo ? "개월" : " mo");

      const saasTotal = saas.monthly_usd * m;
      const localUsd = local.one_time_usd;
      const savings = saasTotal - localUsd;
      const breakEven = saas.monthly_usd > 0 ? localUsd / saas.monthly_usd : 0;

      outLines.innerHTML = [
        [isKo ? "비교 클라우드 SaaS" : "Cloud SaaS plan", saas.name],
        [isKo ? "SaaS 월 환산 단가" : "SaaS monthly rate", fmt(saas.monthly_usd, cur) + (isKo ? "/월" : "/mo")],
        [isKo ? "Long2Short Studio (1회)" : "Long2Short Studio (1x)", cur === "KRW" ? "₩49,900" : fmt(localUsd, cur)],
        [isKo ? "본전 회수 시점" : "Break-even point", `${breakEven.toFixed(1)} ${isKo ? "개월" : "months"}`],
        [isKo ? `${m}개월 순절감액` : `${m}-mo net savings`, savings >= 0 ? fmt(savings, cur) : "-" + fmt(-savings, cur)],
      ].map(([k, v]) => `<li><span class="item-name">${k}</span><span class="dots"></span><span class="item-val">${v}</span></li>`).join("");

      outSaas.textContent = fmt(saasTotal, cur);
      outLocal.textContent = cur === "KRW" ? "₩49,900" : fmt(localUsd, cur);
      outVerdict.textContent = savings > 0
        ? (isKo ? `1회 결제 승 — ${m}개월 기준 ${fmt(savings, cur)} 절감` : `One-time wins — saves ${fmt(savings, cur)} over ${m} mo`)
        : (isKo ? "초단기 1개월 테스트는 월 구독 검토" : "1-month test favors monthly billing");
      lastSummary = `StackReceipt Shorts TCO (${m}mo): ${saas.name} ${fmt(saasTotal, cur)} vs Long2Short Studio ₩49,900 (Break-even: ${breakEven.toFixed(1)} mo).`;
    };

    [planSel, monthsEl, currSel].forEach((el) => el.addEventListener("input", render));
    render();
    bindCopy(box, () => lastSummary);
  });

  // Instant Archive Search & Pillar Filter
  document.querySelectorAll("[data-filter-root]").forEach((rootEl) => {
    const input = rootEl.querySelector("[data-filter-input]");
    const pills = Array.from(rootEl.querySelectorAll("[data-filter-pillar]"));
    const cards = Array.from(rootEl.querySelectorAll("[data-card-item]"));
    let activePillar = "all";

    const apply = () => {
      const q = (input ? input.value : "").trim().toLowerCase();
      cards.forEach((card) => {
        const matchPillar = activePillar === "all" || card.dataset.pillar === activePillar;
        const matchQ = !q || (card.dataset.search || "").toLowerCase().includes(q);
        card.style.display = (matchPillar && matchQ) ? "" : "none";
      });
    };
    if (input) input.addEventListener("input", apply);
    pills.forEach((p) => {
      p.addEventListener("click", () => {
        activePillar = p.dataset.filterPillar;
        pills.forEach((x) => x.classList.toggle("on", x === p));
        apply();
      });
    });
  });
})();
"""
