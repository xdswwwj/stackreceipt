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
.csv-keys { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; }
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
[data-calc="prompt-tokens"] :is(.calc-controls, .receipt-card, .calc-field, .receipt-lines) { min-width:0; }
[data-calc="prompt-tokens"] input[type="range"] { margin:0; }
[data-calc="prompt-tokens"] :is(.calc-field label,.receipt-lines li,.receipt-head) { flex-wrap:wrap; gap:4px 8px; }
[data-calc="prompt-tokens"] .receipt-lines { margin-top:14px; }
[data-calc="prompt-tokens"] .receipt-lines li { border-bottom:1px solid var(--border); padding-bottom:6px; }
[data-calc="prompt-tokens"] .item-val { margin-left:auto; font-variant-numeric:tabular-nums; white-space:normal; overflow-wrap:anywhere; }
[data-calc="prompt-tokens"] :is(.pill-btn, .preset-btn) { max-width:100%; white-space:normal; overflow-wrap:anywhere; }
[data-calc="prompt-tokens"] button:disabled { opacity:.55; cursor:default; }
@media(max-width:520px) {
  [data-calc="prompt-tokens"] { padding:14px; }
  [data-calc="prompt-tokens"] .receipt-card { padding:12px; }
}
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
.receipt-actions { display: flex; flex-wrap: wrap; gap: 8px; justify-content: flex-end; margin-top: 12px; }
.pill-btn.accent-pill {
  background: var(--accent); color: #fff; border-color: var(--accent); font-weight: 700; text-decoration: none;
}
.pill-btn.accent-pill:hover { opacity: 0.92; color: #fff; }
.badge-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(310px, 1fr)); gap: 16px; margin: 20px 0 32px; }
.badge-card {
  background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
  padding: 16px; display: flex; flex-direction: column; gap: 10px;
}
.badge-code {
  font-family: var(--font-mono); font-size: 0.74rem; padding: 8px 10px; border-radius: 7px;
  background: var(--surface-alt); border: 1px solid var(--border); color: var(--ink-2);
  overflow-x: auto; white-space: nowrap;
}
.sponsor-card {
  margin: 22px 0; padding: 16px 18px; border-radius: var(--radius);
  background: linear-gradient(135deg, var(--surface) 0%, var(--receipt-bg) 100%);
  border: 1px dashed var(--border-strong);
  display: flex; flex-direction: column; gap: 6px;
}
.sponsor-card.compact { margin: 16px 0 0; padding: 14px 15px; }
.sponsor-meta { display: flex; justify-content: space-between; align-items: center; gap: 8px; font-family: var(--font-mono); font-size: 0.7rem; }
.sponsor-tag { padding: 2px 7px; border-radius: 999px; background: var(--accent-soft); color: var(--accent); font-weight: 700; letter-spacing: 0.04em; }
.sponsor-why { color: var(--ink-3); text-decoration: underline; }
.sponsor-title { font-size: 0.96rem; color: var(--ink); }
.sponsor-desc { margin: 0; font-size: 0.84rem; color: var(--ink-2); line-height: 1.45; }
.sponsor-cta { font-family: var(--font-mono); font-size: 0.8rem; font-weight: 700; color: var(--accent); margin-top: 4px; }
.sponsor-cta:hover { text-decoration: underline; }
.embed-bar {
  margin-top: 14px; padding: 10px 12px; border-radius: 8px;
  background: var(--surface-alt); border: 1px solid var(--border);
  display: flex; justify-content: space-between; align-items: center; gap: 10px; flex-wrap: wrap;
  font-family: var(--font-mono); font-size: 0.75rem; color: var(--ink-3);
}
.share-bar {
  display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap;
  margin: 22px 0; padding: 12px 16px; border-radius: 10px;
  background: var(--surface); border: 1px solid var(--border);
  font-family: var(--font-mono); font-size: 0.78rem; color: var(--ink-3);
}
.share-btns { display: flex; flex-wrap: wrap; gap: 6px; }
.mid-cta {
  margin: 26px 0; padding: 16px 20px; border-radius: var(--radius);
  background: var(--accent-soft); border: 1px solid color-mix(in srgb, var(--accent) 35%, transparent);
  display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap;
}
.mid-cta p { margin: 0; color: var(--ink); font-size: 0.92rem; line-height: 1.45; }
.mid-cta small { display: block; color: var(--ink-2); font-size: 0.82rem; margin-top: 3px; }
.diff-table-wrap { margin-top: 14px; max-height: 260px; overflow: auto; border: 1px solid var(--border); border-radius: 8px; }
.diff-table { width: 100%; border-collapse: collapse; font-family: var(--font-mono); font-size: 0.78rem; }
.diff-table th, .diff-table td { padding: 7px 10px; border-bottom: 1px solid var(--border); text-align: left; }
.diff-table th { background: var(--surface-alt); position: sticky; top: 0; }
[data-calc="csv-diff"] .calc-grid > *,
[data-calc="csv-diff"] .calc-field { min-width: 0; }
[data-calc="csv-diff"] .item-val { white-space: normal; overflow-wrap: anywhere; }
[data-calc="csv-diff"] .receipt-actions button:disabled { opacity: .48; cursor: default; }
[data-calc="csv-diff"] .diff-table td { overflow-wrap: anywhere; min-width: 72px; }
[data-removed-example] { margin-top: 16px; padding-top: 4px; border-top: 1px dashed var(--border-strong); word-break: keep-all; overflow-wrap: anywhere; }
[data-removed-example] a { display: inline-block; padding: 6px 0; color: var(--ink); font-weight: 650; text-decoration: underline; text-underline-offset: 4px; }
[data-removed-example] a:hover { text-decoration-thickness: 2px; }
[data-removed-example] p:last-child { margin-top: 0; }
[data-calc="shorts-tco"] :is(.calc-field, .calc-grid > *),
[data-calc="srt-checker"] :is(.calc-field, .calc-grid > *) { min-width: 0; }
[data-calc="srt-checker"] input[type="file"] { width:100%; max-width:100%; }
[data-calc="srt-checker"] .srt-trim { display:flex; align-items:center; gap:9px; font-size:.9rem; cursor:pointer; }
[data-calc="srt-checker"] .srt-trim input { flex:none; width:17px; height:17px; accent-color:var(--accent); }
[data-calc="srt-checker"] .srt-film { border-top:1px dashed var(--border-strong); padding-top:12px; }
[data-calc="srt-checker"] :is(small,.issue-list li,.receipt-total-row,.receipt-lines li) { overflow-wrap:anywhere; flex-wrap:wrap; }
[data-calc="srt-checker"] small { color:var(--ink-2); }
[data-calc="srt-checker"] button:disabled { opacity:.48; cursor:default; }
[data-calc="srt-checker"] .receipt-actions .pill-btn { max-width:100%; white-space:normal; }
[data-calc="srt-checker"] .calc-presets { align-items:center; }
[data-calc="srt-checker"] .issue-list li { color:var(--ink); font-family:var(--font-sans); font-size:.9rem; }
[data-calc="srt-checker"] .issue-list li.bad { border-inline-start:3px solid var(--red); }
[data-calc="srt-checker"] .issue-list li.warn { border-inline-start:3px solid var(--amber); }
[data-calc="srt-checker"] .receipt-head { flex-wrap:wrap; }
[data-calc="srt-checker"] :is(.receipt-id,.receipt-date) { color:var(--ink-2); }
:is([data-calc="shorts-tco"], [data-calc="srt-checker"]) input[type="range"] { margin-inline: 0; }
:is([data-calc="shorts-tco"], [data-calc="srt-checker"]) .accent-pill {
  color:var(--bg); background:var(--ink); border-color:var(--ink); min-height:40px;
  text-align:center; white-space:normal; justify-content:center; line-height:1.4;
}
:is([data-calc="shorts-tco"], [data-calc="srt-checker"]) .accent-pill:hover { color:var(--bg); opacity:.88; }
[data-calc="shorts-tco"] .calc-field small { color:var(--ink-2); font-size:.8rem; }
[data-calc="shorts-tco"] .receipt-actions .accent-pill { width:100%; }
[data-calc="shorts-tco"] .receipt-lines li { flex-wrap:wrap; }
[data-calc="shorts-tco"] .item-val { white-space:normal; overflow-wrap:anywhere; }
[data-calc="shorts-tco"] .receipt-stamp { flex-wrap:wrap; overflow-wrap:anywhere; }
[data-calc="shorts-tco"] button:disabled { opacity:.48; cursor:default; }
html:lang(ko):has([data-calc="shorts-tco"],[data-calc="srt-checker"]) :is(.article-header, .calc-panel, .product-box) {
  word-break:keep-all; overflow-wrap:anywhere;
}
.tag-add { color: var(--accent); font-weight: 700; }
.tag-edit { color: var(--amber); font-weight: 700; }
.tag-remove { color: var(--red); font-weight: 700; }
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
.workflow-list { margin: 2rem 0; }
.workflow-list h2 { margin-bottom: 0.45rem; }
.workflow-list p { font-size: 0.92rem; }
.workflow-list ul { list-style: none; padding: 0; border-block: 1px solid var(--border-strong); }
.workflow-list li { display: flex; flex-wrap: wrap; gap: 10px 24px; justify-content: space-between;
  align-items: center; margin: 0; padding: 16px 0; }
.workflow-list li + li { border-top: 1px solid var(--border); }
.workflow-list li div { display: grid; flex: 1 1 245px; gap: 4px; }
.workflow-list a { font-size: 0.94rem; width: fit-content; }
.workflow-list .workflow-example { color: var(--ink-2); font-size: 0.85rem; }
.workflow-list .workflow-buy { color: var(--ink); font-weight: 650; text-underline-offset: 4px; }
.workflow-buy small { display: block; font-size: 0.8rem; margin-top: 4px; color: var(--ink-2); }
.workflow-list a:hover { color: var(--accent); }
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
  .site-header { position: static; }
  .site-header .header-inner { padding: 12px 18px; gap: 12px; }
  .site-header .nav-links { order: 3; width: 100%; flex-wrap: nowrap; overflow-x: auto; white-space: nowrap; padding: 5px 0; }
  .site-header .brand-tag { display: none; }
  [data-calc="csv-diff"] { padding: 14px; }
  [data-calc="csv-diff"] .receipt-card { padding: 18px 12px; }
  [data-calc="csv-diff"] .calc-controls .csv-keys { grid-template-columns: 1fr; }
  .product-box .hero-cta { width: 100%; }
  .product-box .btn { width: 100%; justify-content: center; }
  .hero { padding: 34px 0 28px; }
  .nav-links { gap: 12px; font-size: 0.84rem; }
}
"""

APP_JS = r"""
(() => {
  const root = document.documentElement;
  let saved;
  try { saved = localStorage.getItem("sr-theme"); } catch { /* Storage may be disabled. */ }
  if (saved === "dark" || saved === "light") {
    root.setAttribute("data-theme", saved);
  } else if (window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches) {
    root.setAttribute("data-theme", "dark");
  }

  document.querySelectorAll("[data-theme-toggle]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try { localStorage.setItem("sr-theme", next); } catch { /* Keep the choice in this tab. */ }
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

  const downloadBlob = (filename, content, mime) => {
    const blob = content instanceof Blob ? content : new Blob([content], { type: mime || "text/plain;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  };

  // Viral 1-Click Thermal Receipt PNG Generator (pure Canvas, zero external libs)
  const renderReceiptPng = (cardEl, filename) => {
    const headerId = cardEl.querySelector(".receipt-id")?.textContent?.trim() || "STACKRECEIPT";
    const headerDate = cardEl.querySelector(".receipt-date")?.textContent?.trim() || "";
    const lines = Array.from(cardEl.querySelectorAll(".receipt-lines li")).map((li) => [
      li.querySelector(".item-name")?.textContent?.trim() || "",
      li.querySelector(".item-val")?.textContent?.trim() || "",
    ]);
    const totals = Array.from(cardEl.querySelectorAll(".receipt-total-row")).map((row) => {
      const spans = row.querySelectorAll("span");
      return [spans[0]?.textContent?.trim() || "", spans[1]?.textContent?.trim() || ""];
    });
    const stampSpans = cardEl.querySelectorAll(".receipt-stamp span");
    const verdict = stampSpans[1]?.textContent?.trim() || stampSpans[0]?.textContent?.trim() || "";

    const w = 1080;
    const h = Math.max(760, 420 + lines.length * 56 + totals.length * 60);
    const canvas = document.createElement("canvas");
    canvas.width = w;
    canvas.height = h;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    ctx.fillStyle = "#0B0D12";
    ctx.fillRect(0, 0, w, h);

    // Subtle grid
    ctx.strokeStyle = "#161B26";
    ctx.lineWidth = 1;
    for (let x = 0; x < w; x += 54) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, h); ctx.stroke(); }
    for (let y = 0; y < h; y += 54) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(w, y); ctx.stroke(); }

    // Card shell
    ctx.fillStyle = "#141925";
    ctx.strokeStyle = "#364159";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.roundRect(56, 56, w - 112, h - 112, 22);
    ctx.fill();
    ctx.stroke();

    // Emerald top bar
    ctx.fillStyle = "#10B981";
    ctx.fillRect(56, 56, w - 112, 10);

    const mono = '600 24px ui-monospace, SFMono-Regular, Menlo, monospace';
    const sans = '600 26px "Pretendard Variable", Pretendard, -apple-system, sans-serif';
    const bold = '700 32px "Pretendard Variable", Pretendard, -apple-system, sans-serif';

    ctx.fillStyle = "#94A3B8";
    ctx.font = mono;
    ctx.fillText(headerId, 96, 128);
    ctx.textAlign = "right";
    ctx.fillText(headerDate, w - 96, 128);
    ctx.textAlign = "left";

    ctx.strokeStyle = "#334155";
    ctx.setLineDash([8, 8]);
    ctx.beginPath(); ctx.moveTo(96, 156); ctx.lineTo(w - 96, 156); ctx.stroke();
    ctx.setLineDash([]);

    let y = 216;
    const paired = cardEl.closest('[data-calc="prompt-tokens"]');
    lines.forEach(([k, v]) => {
      ctx.font = sans;
      ctx.fillStyle = "#CBD2DF";
      ctx.fillText(k.slice(0, 34), 96, y, paired ? 434 : w);
      ctx.textAlign = "right";
      ctx.fillStyle = "#F8FAFC";
      ctx.fillText(paired ? v : v.slice(0, 28), w - 96, y, paired ? 434 : w);
      ctx.textAlign = "left";
      y += 56;
    });

    y += 10;
    ctx.strokeStyle = "#334155";
    ctx.setLineDash([8, 8]);
    ctx.beginPath(); ctx.moveTo(96, y); ctx.lineTo(w - 96, y); ctx.stroke();
    ctx.setLineDash([]);
    y += 56;

    totals.forEach(([k, v]) => {
      ctx.font = bold;
      ctx.fillStyle = "#F8FAFC";
      ctx.fillText(k.slice(0, 24), 96, y);
      ctx.textAlign = "right";
      ctx.fillStyle = "#10B981";
      ctx.fillText(v.slice(0, 26), w - 96, y);
      ctx.textAlign = "left";
      y += 58;
    });

    if (verdict) {
      ctx.fillStyle = "rgba(16,185,129,0.16)";
      ctx.beginPath();
      ctx.roundRect(96, y, w - 192, 72, 12);
      ctx.fill();
      ctx.fillStyle = "#10B981";
      ctx.font = '700 24px "Pretendard Variable", Pretendard, -apple-system, sans-serif';
      ctx.fillText(verdict.slice(0, 48), 120, y + 45);
    }

    ctx.fillStyle = "#8A95A8";
    ctx.font = '600 20px ui-monospace, SFMono-Regular, Menlo, monospace';
    ctx.fillText("STACKRECEIPT  ·  xdswwwj.github.io/stackreceipt", 96, h - 86);

    canvas.toBlob((blob) => {
      if (blob) downloadBlob(filename || "stackreceipt.png", blob, "image/png");
    }, "image/png");
  };

  document.querySelectorAll("[data-download-png]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const card = btn.closest(".receipt-card") || document.querySelector(".receipt-card");
      if (card) renderReceiptPng(card, btn.dataset.downloadPng || "stackreceipt.png");
    });
  });

  // Universal Share Bar
  document.querySelectorAll("[data-share-copy]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(location.href);
        const orig = btn.textContent;
        btn.textContent = btn.dataset.copied || "Copied!";
        setTimeout(() => { btn.textContent = orig; }, 1600);
      } catch (_) {}
    });
  });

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

  // Estimate only the two texts provided. No chat plan or session history is inferred.
  document.querySelectorAll('[data-calc="prompt-tokens"]').forEach((box) => {
    const isKo = box.dataset.lang === "ko";
    const get = selector => box.querySelector(selector);
    const chat = get('[name="prompt_text"]'), note = get('[name="handoff_text"]');
    const turns = get('[name="turns"]'), currency = get('[name="currency"]');
    const example = get("[data-sample-prompt]"), save = get("[data-save-note]");
    const lines = get("[data-out-lines]"), verdict = get("[data-out-verdict]");
    const tokens = get("[data-out-tokens]");
    const actions = [get("[data-download-png]"), get("[data-copy-receipt]")];
    let summary = "";

    function estimate(text) {
      if (!text.trim()) return 0;
      let hangul = 0, other = 0;
      for (const c of text) {
        if (/[가-힣ㄱ-ㅎㅏ-ㅣ]/.test(c)) hangul++;
        else other++;
      }
      return Math.max(1, Math.round(hangul / 1.7 + other / 3.8));
    }

    function money(usd) {
      const krw = currency.value === "KRW";
      const amount = krw ? usd * KRW : usd;
      const mark = krw ? "₩" : "$";
      const digits = krw ? 4 : 6;
      if (amount > 0 && amount < 10 ** -digits) return "<" + mark + (10 ** -digits).toFixed(digits);
      return mark + amount.toLocaleString("en-US", {
        minimumFractionDigits: krw ? 0 : 2, maximumFractionDigits: digits,
      });
    }

    function render() {
      const full = estimate(chat.value), brief = estimate(note.value);
      const n = Number(turns.value);
      const size = v => v ? "~" + v.toLocaleString() : "—";
      example.disabled = !!(chat.value || note.value);
      save.disabled = !brief;
      actions.forEach(button => { button.disabled = !full && !brief; });
      get('[data-val="turns"]').textContent = get("[data-out-sends]").textContent = String(n);
      get("[data-full-count]").textContent = size(full);
      get("[data-note-count]").textContent = size(brief);
      tokens.textContent = size(full) + " → " + size(brief);
      let message = isKo ? "두 글을 입력하면 비교할 수 있어요." : "Add both texts to compare.";
      if (full && brief) {
        const delta = Math.abs(full - brief).toLocaleString();
        message = isKo ? "추정 토큰 수가 같아요." : "Same estimated token count.";
        if (brief < full) message = delta + (isKo ? "토큰 감소" : " fewer tokens");
        if (brief > full) message = delta + (isKo ? "토큰 증가" : " more tokens");
      }
      verdict.textContent = message;
      box.querySelector(".receipt-card").classList.toggle("tone-save", !!brief && brief < full);
      box.querySelector(".receipt-card").classList.toggle("tone-hybrid", !brief || brief >= full);
      lines.replaceChildren();
      summary = "";
      if (!full && !brief) return;
      const report = [
        (isKo ? "입력 비용 예시 · 원문 → 메모" : "Sample API input costs · chat → note") + " · " + PRICING.verified_date,
        tokens.textContent + (isKo ? " 토큰 · 전송 " + n + "회" : " tokens · " + n + " sends"),
      ];
      for (const model of PRICING.llm_apis) {
        const price = count => count ? money(count * n * model.input_per_m / 1e6) : "—";
        const row = document.createElement("li");
        const name = document.createElement("span"), cost = document.createElement("span");
        name.className = "item-name";
        cost.className = "item-val";
        name.textContent = model.name;
        cost.textContent = price(full) + " → " + price(brief);
        row.append(name, cost);
        lines.append(row);
        report.push(model.name + "  " + cost.textContent);
      }
      summary = report.join("\n");
    }

    example.addEventListener("click", () => {
      if (chat.value || note.value) return;
      chat.value = example.dataset.samplePrompt;
      note.value = example.dataset.sampleNote;
      render();
    });
    get("[data-download-handoff]").addEventListener("click", () => {
      const headings = isKo
        ? ["목표 및 완료 기준", "확인한 결과와 근거", "아직 모르는 점과 제약", "다음에 할 일"]
        : ["Goal and done criteria", "Verified results and evidence", "Open questions and constraints", "Next action"];
      const template = headings.map(h => "## " + h + "\n- \n").join("\n");
      downloadBlob("stackreceipt-handoff-template.md", template, "text/markdown;charset=utf-8");
    });
    save.addEventListener("click", () => {
      if (note.value.trim()) downloadBlob("handoff.md", note.value, "text/markdown;charset=utf-8");
    });
    [chat, note, turns, currency].forEach(el => el.addEventListener("input", render));
    render();
    bindCopy(box, () => summary);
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

    const trim = box.querySelector('[name="trim_overlap"]');
    const restore = box.querySelector("[data-srt-restore]");
    const dlSrt = box.querySelector("[data-download-srt]");
    const say = (en, ko) => isKo ? ko : en;
    const timestamp = /^(\d{1,3}):([0-5]\d):([0-5]\d)[,.](\d{3})[ \t]*-->[ \t]*(\d{1,3}):([0-5]\d):([0-5]\d)[,.](\d{3})[ \t]*$/;
    const toMs = (m,i) => ((+m[i]*60 + +m[i+1])*60 + +m[i+2])*1000 + +m[i+3];
    const fmtMs = t => [Math.floor(t/3600000), Math.floor(t/60000)%60, Math.floor(t/1000)%60]
      .map(v => String(v).padStart(2,"0")).join(":") + "," + String(t%1000).padStart(3,"0");
    const byteLimit = 5000000;
    const tooLarge = say("Use a UTF-8 file up to 5 MB.", "5 MB 이하의 UTF-8 파일을 선택하세요.");
    let checkedFile = "", revision = 0, fileError = "";
    const stop = message => {
      checkedFile = "";
      dlSrt.disabled = true;
      outLines.replaceChildren();
      outCues.textContent = "—";
      outHealth.textContent = say("Export paused", "저장 보류");
      const item = document.createElement("li");
      item.className = "bad";
      item.textContent = message;
      outIssues.replaceChildren(item);
      lastSummary = message;
    };
    const render = () => {
      const shift = Number(shiftEl.value), maxChars = Number(maxLenEl.value);
      box.querySelector('[data-val="shift_ms"]').textContent = (shift >= 0 ? "+" : "") + shift + " ms";
      box.querySelector('[data-val="max_chars"]').textContent = maxChars + say(" chars"," 자");
      restore.hidden = !fileError || !ta.value;
      if (fileError) return stop(fileError);
      checkedFile = "";
      dlSrt.disabled = true;
      if (!ta.value.trim()) return stop(say("Open or paste an SRT track.", "SRT 파일을 열거나 자막을 붙여 넣으세요."));
      if (ta.value.length > byteLimit || new TextEncoder().encode(ta.value).length > byteLimit)
        return stop(tooLarge);
      const blocks = ta.value.replace(/^\uFEFF/,"").replace(/\r\n?/g,"\n")
        .replace(/^(?:[ \t]*\n)+/,"").replace(/\n[ \t]*$/,"")
        .split(/\n[ \t]*\n(?:[ \t]*\n)*/, 20001);
      if (blocks.at(-1) === "") blocks.pop();
      if (blocks.length > 20000)
        return stop(say("Use up to 20,000 cues.", "자막 20,000개까지 검사할 수 있습니다."));
      const cues = [];
      let overlaps = 0, short = 0, long = 0;
      for (const [i,block] of blocks.entries()) {
        const prefix = "#" + (i+1) + " · ";
        const row = block.replace(/^\d+[ \t]*\n/, "");
        const split = row.indexOf("\n");
        const match = split > 0 && timestamp.exec(row.slice(0,split));
        const text = row.slice(split+1);
        const missingBreak = /^(?:[ \t]*\d{1,3}:\d{1,2}:\d{1,2}(?:[,.]\d+)?[ \t]*[-–—→]|.*-->[ \t]*\d+:\d+:)/m.test(text);
        if (!match || !text.trim() || missingBreak || /[\u0000\uFFFD]/.test(text)) {
          return stop(prefix + say("Check the timecode, cue text and blank line between cues. Use plain UTF-8 SRT.",
            "시간 표기, 자막 내용과 자막 사이의 빈 줄을 확인하세요. 기본 UTF-8 SRT 형식을 사용하세요."));
        }
        const start = toMs(match,1) + shift, end = toMs(match,5) + shift;
        if (end <= start) return stop(prefix + say("End must be after start.", "종료 시각을 시작 시각보다 늦게 설정하세요."));
        if (start < 0 || end >= 3600000000) return stop(prefix + say(
          "This offset takes a cue outside the supported timeline. Reduce the offset.",
          "이동한 시간이 0초 미만이거나 1,000시간 이상입니다. 이동값을 줄이세요."));
        const prev = cues.at(-1);
        if (prev && start <= prev.start) return stop(prefix + say(
          "Start times must increase. Review the order or combine simultaneous lines.",
          "시작 시각이 같거나 앞 자막보다 빠릅니다. 순서를 확인하거나 동시에 나오는 자막을 합치세요."));
        if (prev && prev.end > start) {
          overlaps++;
          prev.overlap = prev.end - start;
          if (trim.checked) prev.end = start;
        }
        cues.push({start,end,text,number:i+1});
      }

      const issues = [];
      const issue = (n, msg, bad=false) => {
        if (issues.length >= 6) return;
        const li = document.createElement("li");
        li.className = bad ? "bad" : "warn";
        li.textContent = "#" + n + " · " + msg;
        issues.push(li);
      };
      for (const c of cues) {
        if (c.overlap) issue(c.number, c.overlap + (trim.checked ?
          say(" ms trimmed", " ms 줄임") : say(" ms overlap", " ms 겹침")), !trim.checked);
        if (c.end - c.start < 400) {
          short++;
          issue(c.number, (c.end-c.start) + say(" ms on screen"," ms 동안 표시"));
        }
        for (const line of c.text.split("\n")) {
          const plain = line.replace(/<\/?(?:i|b|u|s|font)(?: [^<>\n]*)?>/gi,"").trim();
          const length = Array.from(plain).length;
          if (length > maxChars) {
            long++;
            issue(c.number,length + say(" characters","자") + " > " + maxChars);
          }
        }
      }
      const blocked = overlaps > 0 && !trim.checked;
      if (blocked) {
        const note = document.createElement("li");
        note.className = "bad";
        note.textContent = say("Fix overlaps or tick the box below the sliders to shorten overlapping cues.", "겹친 시간을 직접 수정하거나 조절 막대 아래의 체크 상자를 선택하세요.");
        issues.unshift(note);
      } else {
        checkedFile = "\uFEFF" + cues.map(c => [c.number,fmtMs(c.start)+" --> "+fmtMs(c.end),
          c.text.replace(/\n/g,"\r\n")].join("\r\n")).join("\r\n\r\n") + "\r\n";
        dlSrt.disabled = false;
      }
      const counts = [
        [say("Under 400 ms","400 ms 미만"), short],
        [trim.checked ? say("Ends shortened","종료 시간 조정") : say("Overlaps","시간 겹침"), overlaps],
        [say("Lines over " + maxChars, maxChars + "자 초과 줄"),long],
      ];
      outLines.innerHTML = counts.map(([name,num]) => '<li><span class="item-name">'+name+
        '</span><span class="dots"></span><span class="item-val">'+num+'</span></li>').join("");
      outCues.textContent = cues.length + say(" cues","개");
      outHealth.textContent = blocked ? say("Export paused","저장 보류") :
        (short+overlaps+long ? say("Review flags","확인 필요") : say("Checks passed","검사 통과"));
      outIssues.replaceChildren(...issues);
      lastSummary = [outCues.textContent, outHealth.textContent, ...counts.map(row=>row.join(" ")),
        shift + " ms"].join(" · ");
    };

    const resetTiming = () => { trim.checked = false; shiftEl.value = "0"; };
    fileIn.addEventListener("change", async () => {
      const file = fileIn.files?.[0];
      if (!file) return;
      const id = ++revision;
      fileError = file.size > byteLimit ? tooLarge : say("Reading your file…","파일을 읽는 중입니다.");
      render();
      if (file.size > byteLimit) { fileIn.value = ""; return; }
      try {
        const bytes = await file.arrayBuffer();
        if (revision !== id) return;
        const value = new TextDecoder("utf-8",{fatal:true}).decode(bytes);
        if (!value.trim()) {
          fileIn.value = "";
          fileError = say("The file is empty.", "파일이 비어 있습니다.");
          return render();
        }
        ta.value = value;
        resetTiming();
        fileError = "";
      } catch {
        if (revision !== id) return;
        fileIn.value = "";
        fileError = say("Save the subtitle file in UTF-8 and reopen it.", "파일을 UTF-8로 저장하고 다시 열어 주세요.");
      }
      render();
    });
    const edit = () => { revision++; fileError = ""; fileIn.value = ""; render(); };
    restore.addEventListener("click", edit);
    ta.addEventListener("beforeinput", e => {
      if (e.inputType === "insertFromPaste" && ta.selectionStart === 0 && ta.selectionEnd === ta.value.length)
        resetTiming();
    });
    box.querySelectorAll("[data-sample-srt]").forEach(btn => {
      btn.addEventListener("click", () => {
        resetTiming();
        ta.value = "1\n00:00:00,200 --> 00:00:01,900\n일출을 보러 왔다\nI came for sunrise.\n\n2\n00:00:01,700 --> 00:00:02,000\n구름이 먼저 왔다\nThe clouds got there first.\n\n3\n00:00:02,400 --> 00:00:05,200\n그래서 해가 지고 밤이 올 때까지 산 위에서 기다렸다\nSo I stayed on the mountain until the last light faded.";
        edit();
      });
    });
    dlSrt.addEventListener("click", () => {
      if (checkedFile) downloadBlob("checked-utf8.srt",checkedFile,"text/plain;charset=utf-8");
    });
    ta.addEventListener("input", edit);
    trim.addEventListener("change", render);
    [shiftEl,maxLenEl].forEach(el => el.addEventListener("input",render));
    render();
    bindCopy(box, () => lastSummary);
  });

  // Calculator 7: Offline CSV Key-Diff Lite + Excel UTF-8 BOM Export
  document.querySelectorAll('[data-calc="csv-diff"]').forEach((box) => {
    const isKo = box.dataset.lang === "ko";
    const oldEl = box.querySelector('[name="csv_old"]');
    const newEl = box.querySelector('[name="csv_new"]');
    const keyEl = box.querySelector('[name="key_col"]');
    const ignEl = box.querySelector('[name="ignore_cols"]');
    // The URL selects a fixed local example. Never read user table values from the URL.
    const rateNote = box.querySelector("[data-rate-note]");
    if (window.location?.search && rateNote && oldEl.dataset.rates && newEl.dataset.rates &&
        new URLSearchParams(window.location.search).get("example") === "api-rates" &&
        oldEl.value === oldEl.defaultValue && newEl.value === newEl.defaultValue) {
      oldEl.value = oldEl.dataset.rates;
      newEl.value = newEl.dataset.rates;
      keyEl.value = "id";
      ignEl.value = "model_checked_on";
      rateNote.hidden = false;
      [oldEl, newEl, keyEl, ignEl].forEach((el) => el.addEventListener("input", () => { rateNote.hidden = true; }, {once:true}));
    }
    const outLines = box.querySelector("[data-out-lines]");
    const outTotal = box.querySelector("[data-out-total]");
    const outVerdict = box.querySelector("[data-out-verdict]");
    const outTbody = box.querySelector("[data-out-tbody]");
    let lastSummary = "";
    let lastDiffCsv = "";

    const dlCsv = box.querySelector("[data-download-csv]");
    const handoff = box.querySelector("[data-csv-handoff]");
    const duplicates = box.querySelector("[data-duplicate-handoff]");
    const removalExample = box.querySelector("[data-removed-example]");
    const actions = [dlCsv, box.querySelector("[data-download-png]"), box.querySelector("[data-copy-receipt]")];
    const html = (value) => String(value).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
    const limit = isKo ? "파일당 데이터 최대 1,000행" : "Limit of 1,000 data rows per file";

    class LiteRowLimit extends Error {}
    class DuplicateKey extends Error {}
    const parseCsv = (raw, key, label, mode = "compare") => {
      const checkOnly = mode !== "compare";
      const checkDuplicates = mode === "duplicates";
      const fail = (message) => { throw new Error(label + " · " + message); };
      const badQuote = () => fail(isKo ? "CSV 따옴표를 확인하세요." : "Check CSV quoting.");
      const text = raw.replace(/^\uFEFF/, "").replace(/\r\n?/g, "\n");
      const rows = [], keys = new Set();
      let headers, keyIndex, rowCount = 0;
      let fields = [], field = "", quoted = false, closed = false;

      // Only a newline outside quotes ends a record. Count data records, not physical lines.
      for (let i = 0; i <= text.length; i++) {
        const ch = text[i];
        if (quoted) {
          if (ch === undefined) badQuote();
          if (ch !== '"') field += ch;
          else if (text[i + 1] === '"') { field += '"'; i++; }
          else { quoted = false; closed = true; }
          continue;
        }
        if (ch === undefined && (!i || text[i - 1] === "\n")) break;
        if (ch !== "," && ch !== "\n" && ch !== undefined) {
          if (closed) badQuote();
          if (ch === '"') {
            if (field) badQuote();
            quoted = true;
          } else field += ch;
          continue;
        }
        fields.push(field);
        field = "";
        closed = false;
        if (ch === ",") continue;
        if (!headers) {
          headers = fields.map((h) => h.trim());
          if (headers.includes("") || new Set(headers).size !== headers.length)
            fail(isKo ? "빈 열 이름이나 중복된 열 이름이 있습니다." : "Blank or duplicate column name.");
          keyIndex = headers.indexOf(key);
          if (keyIndex < 0) fail(isKo ? "기준 키 열이 없습니다." : "Key column missing.");
          if (checkOnly && headers.length > (checkDuplicates ? 100 : 128)) return null;
        } else {
          rowCount++;
          if (!checkOnly && rowCount > 1000) throw new LiteRowLimit(label + " · " + limit);
          if (checkOnly && rowCount > 20_000) return null;
          if (checkDuplicates && (rowCount + 1) * headers.length > 500_000) return null;
          if (fields.length !== headers.length)
            fail(isKo ? "열 개수가 첫 행과 다릅니다." : "Column count differs from the header.");
          const id = fields[keyIndex].trim();
          if (!id) fail(isKo ? "빈 키 값이 있습니다." : "Blank key value.");
          if (!checkDuplicates && keys.has(id)) {
            throw new DuplicateKey(label + " · " + (isKo ? "중복된 키 값이 있습니다." : "Duplicate key value."));
          }
          keys.add(id);
          if (!checkOnly) {
            fields[keyIndex] = id;
            rows.push(Object.fromEntries(headers.map((h, j) => [h, fields[j]])));
          }
        }
        fields = [];
      }
      if (!headers) fail(isKo ? "첫 행에 열 이름을 입력하세요." : "Paste CSV with a header row.");
      return checkOnly ? headers : rows;
    };

    // Recheck only the affected file for a duplicate key and both on overflow.
    // Only the pre-rendered link is shown. No table values or key names leave this tab.
    const fitsPreview = (key, affected = null) => {
      const norm = value => value.trim().normalize("NFC").toLowerCase();
      const ignored = new Set([norm(key), ...ignEl.value.split(",").map(norm)]);
      let hasField = false;
      try {
        for (const raw of affected ? [affected.value] : [oldEl.value, newEl.value]) {
          if (raw.length > 5_000_000 || raw.includes("\0") || new Blob([raw]).size > 5_000_000) return false;
          const headers = parseCsv(raw, key, "", affected ? "duplicates" : "overflow");
          if (!headers || new Set(headers.map(norm)).size !== headers.length) return false;
          if (affected) return true;
          if (headers.some(h => !ignored.has(norm(h)))) hasField = true;
        }
        return hasField;
      } catch {
        return false;
      }
    };

    const render = () => {
      if (handoff) handoff.hidden = true;
      if (duplicates) duplicates.hidden = true;
      if (removalExample) removalExample.hidden = true;
      const key = keyEl.value.trim();
      let a, b;
      try {
        if (!key) throw new Error(isKo ? "기준 키 열 이름을 입력하세요." : "Enter a key column name.");
        a = parseCsv(oldEl.value, key, isKo ? "이전 CSV" : "Old CSV");
        b = parseCsv(newEl.value, key, isKo ? "새 CSV" : "New CSV");
      } catch (error) {
        lastSummary = lastDiffCsv = "";
        actions.forEach((btn) => { if (btn) btn.disabled = true; });
        outLines.innerHTML = outTbody.innerHTML = "";
        outTotal.textContent = "—";
        outVerdict.textContent = error.message;
        if (error instanceof DuplicateKey) {
          outVerdict.textContent += isKo
            ? " 창고나 옵션별로 나눈 행은 지우지 말고 각 행을 구별할 키 열을 선택하세요."
            : " Keep separate locations or variants and choose a key that uniquely identifies each row.";
          if (duplicates && fitsPreview(key, a ? newEl : oldEl)) duplicates.hidden = false;
        }
        if (handoff && error instanceof LiteRowLimit && fitsPreview(key)) handoff.hidden = false;
        return;
      }
      const ignore = new Set((ignEl.value || "").split(",").map((x) => x.trim()).filter(Boolean));

      const prev = new Map(a.map((r) => [r[key], r]));
      const changes = [];
      let adds = 0, edits = 0, removes = 0;

      b.forEach((row) => {
        const k = row[key];
        const before = prev.get(k);
        if (!before) {
          adds += 1;
          const tracked = Object.entries(row).filter(([col]) => col === key || !ignore.has(col));
          changes.push({ type: "ADD", key: k, col: "*", from: "", to: JSON.stringify(Object.fromEntries(tracked)) });
          return;
        }
        prev.delete(k);
        const cols = Array.from(new Set([...Object.keys(before), ...Object.keys(row)]));
        cols.forEach((col) => {
          if (col === key || ignore.has(col)) return;
          if ((before[col] ?? "") !== (row[col] ?? "")) {
            edits += 1;
            changes.push({ type: "EDIT", key: k, col, from: before[col] ?? "", to: row[col] ?? "" });
          }
        });
      });
      prev.forEach((_, k) => {
        removes += 1;
        changes.push({ type: "REMOVE", key: k, col: "*", from: "exists", to: "deleted" });
      });
      if (removalExample) removalExample.hidden = !removes;

      outLines.innerHTML = [
        [isKo ? "기준 키 열" : "Key column", html(key)],
        [isKo ? "파일당 최대 행 수" : "Row limit per file", "1,000"],
        [isKo ? "이전 / 새 행 수" : "Old / New rows", `${a.length} / ${b.length}`],
        [isKo ? "추가 (ADD)" : "Added (ADD)", `${adds}`],
        [isKo ? "변경 셀 (EDIT)" : "Edited cells (EDIT)", `${edits}`],
        [isKo ? "삭제 (REMOVE)" : "Removed (REMOVE)", `${removes}`],
      ].map(([k, v]) => `<li><span class="item-name">${k}</span><span class="dots"></span><span class="item-val">${v}</span></li>`).join("");

      outTotal.textContent = `${changes.length} ${isKo ? "건" : "changes"}`;
      outVerdict.textContent = changes.length
        ? (isKo ? `변경 ${changes.length}건 검출 · 엑셀 BOM CSV 내보내기 가능` : `${changes.length} diff(s) detected · Ready for Excel BOM export`)
        : (isKo ? "두 표의 실질 데이터가 동일합니다" : "Tables match on all tracked columns");

      outTbody.innerHTML = changes.slice(0, 40).map((c) => {
        const cls = c.type === "ADD" ? "tag-add" : (c.type === "REMOVE" ? "tag-remove" : "tag-edit");
        return `<tr><td class="${cls}">${c.type}</td><td>${html(c.key)}</td><td>${html(c.col)}</td><td>${html(c.from)}</td><td>${html(c.to)}</td></tr>`;
      }).join("") || `<tr><td colspan="5" style="color:var(--ink-3)">${isKo ? "차이 없음" : "No differences"}</td></tr>`;

      const esc = (s) => {
        const value = String(s ?? "");
        const prefix = /^(?:[\t\r\n]|\s*[=+@＝＋－＠-])/.test(value) ? "'" : "";
        return '"' + prefix + value.replace(/"/g, '""') + '"';
      };
      lastDiffCsv = "\uFEFFtype,key,column,before,after\r\n" + changes.map((c) => [c.type, c.key, c.col, c.from, c.to].map(esc).join(",")).join("\r\n") + "\r\n";
      lastSummary = `StackReceipt CSV Diff (${key}): ${adds} ADD, ${edits} EDIT, ${removes} REMOVE (0 bytes uploaded).`;
      actions.forEach((btn) => { if (btn) btn.disabled = false; });
    };

    if (dlCsv) {
      dlCsv.addEventListener("click", () => {
        if (lastDiffCsv) downloadBlob("stackreceipt-csv-diff-bom.csv", lastDiffCsv, "text/csv;charset=utf-8");
      });
    }
    [oldEl, newEl, keyEl, ignEl].forEach((el) => el.addEventListener("input", render));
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
    const bill = box.querySelector('[name="bill"]');
    const save = box.querySelector("[data-download-png]");
    const label = box.querySelector("[data-bill-label]");
    const copy = box.querySelector("[data-copy-receipt]");
    const editors = PRICING.shorts_editors;
    const local = editors.find(e => e.id === "long2short-studio");
    let lastSummary = "", amountKrw = null, edited = false;

    function loadExample() {
      const plan = editors.find(e => e.id === planSel.value);
      const yearly = plan.billing === "annual";
      amountKrw = (yearly ? plan.annual_usd : plan.monthly_usd) * KRW;
      edited = false;
      displayAmount();
    }
    function displayAmount() {
      const won = currSel.value === "KRW";
      bill.step = won ? "1" : "0.01";
      bill.value = amountKrw == null ? "" : (won ? Math.round(amountKrw) : (amountKrw / KRW).toFixed(2));
      render();
    }
    function render() {
      const plan = editors.find(e => e.id === planSel.value);
      const yearly = plan.billing === "annual";
      const months = Number(monthsEl.value);
      const charges = yearly ? Math.ceil(months / 12) : months;
      const won = currSel.value === "KRW";
      const money = units => won ? "₩" + units.toLocaleString("en-US") : "$" + (units / 100).toFixed(2);
      const studio = won ? local.one_time_krw : Math.round(local.one_time_krw * 100 / KRW);
      const cost = Math.round(bill.valueAsNumber * (won ? 1 : 100));
      const total = charges * cost;
      const period = yearly ? (isKo ? "연간 선결제" : "Annual upfront") : (isKo ? "월 결제" : "Monthly");
      label.textContent = period + " · " + currSel.value;
      box.querySelector('[data-val="months"]').textContent = months + (isKo ? "개월" : " mo");
      outLocal.textContent = money(studio);
      if (!bill.validity.valid || !Number.isSafeInteger(total) || total < 0) {
        outSaas.textContent = "—";
        outVerdict.textContent = isKo ? "유효한 청구액을 입력하세요" : "Enter a valid bill amount";
        outLines.replaceChildren();
        lastSummary = "";
        copy.disabled = save.disabled = true;
        return;
      }
      copy.disabled = save.disabled = false;
      const difference = total - studio;
      const next = cost ? Math.floor(studio / cost) * (yearly ? 12 : 1) + 1 : 0;
      const later = isKo ? "36개월 이후" : "After month 36";
      const threshold = !next ? (isKo ? "해당 없음" : "Never")
        : next > 36 ? later : (isKo ? next + "개월째" : "Month " + next);
      const rows = [
        [edited ? (isKo ? "입력한 청구액" : "Your bill") : (isKo ? "예시 청구액" : "Example bill"), money(cost)],
        [isKo ? "청구 횟수" : "Payments", String(charges)],
        [isKo ? "구독료가 편집기 가격을 넘는 시점" : "Subscription costs more from", threshold],
      ];
      outLines.replaceChildren(...rows.map(([title, value]) => {
        const li = document.createElement("li");
        for (const [className, text] of [["item-name",title],["dots",""],["item-val",value]]) {
          const span = document.createElement("span");
          span.className = className;
          span.textContent = text;
          li.append(span);
        }
        return li;
      }));
      outSaas.textContent = money(total);
      const cheaper = difference > 0 ? "Long2Short" : (isKo ? "기존 요금제" : "Your plan");
      outVerdict.textContent = difference === 0 ? (isKo ? "같은 금액" : "Same cost")
        : cheaper + (isKo ? " 쪽이 " : " costs ") + money(Math.abs(difference)) + (isKo ? " 저렴해요" : " less");
      const name = edited ? period : plan.name;
      lastSummary = [months + (isKo ? "개월" : " mo"), name + " " + charges + " × " + money(cost)
        + " = " + money(total), "Long2Short " + money(studio), outVerdict.textContent].join(" · ");
    }
    planSel.addEventListener("input", loadExample);
    bill.addEventListener("input", () => {
      edited = true;
      amountKrw = bill.validity.valid ? bill.valueAsNumber * (currSel.value === "KRW" ? 1 : KRW) : null;
      render();
    });
    currSel.addEventListener("input", displayAmount);
    monthsEl.addEventListener("input", render);
    loadExample();
    bindCopy(box, () => lastSummary);
  });

  // Calculator 8: Solo SaaS Infra & Database TCO
  document.querySelectorAll('[data-calc="saas-stack"]').forEach((box) => {
    const isKo = box.dataset.lang === "ko";
    const dbSel = box.querySelector('[name="db_id"]');
    const hostSel = box.querySelector('[name="host_id"]');
    const resendEl = box.querySelector('[name="resend_pro"]');
    const clerkEl = box.querySelector('[name="clerk_pro"]');
    const currSel = box.querySelector('[name="currency"]');
    const outLines = box.querySelector("[data-out-lines]");
    const outMonth = box.querySelector("[data-out-month]");
    const outYear = box.querySelector("[data-out-year]");
    const outVerdict = box.querySelector("[data-out-verdict]");
    let lastSummary = "";

    const render = () => {
      const dh = PRICING.databases_hosting || { databases: [], hosting: [] };
      const db = (dh.databases || []).find((x) => x.id === dbSel.value) || { name: "SQLite", monthly_usd: 0 };
      const host = (dh.hosting || []).find((x) => x.id === hostSel.value) || { name: "Cloudflare Pages", monthly_usd: 0 };
      const cur = currSel.value;
      const resendCost = resendEl.checked ? 20 : 0;
      const clerkCost = clerkEl.checked ? 25 : 0;
      const total = Number(db.monthly_usd || 0) + Number(host.monthly_usd || 0) + resendCost + clerkCost;
      const lines = [
        [db.name, fmt(db.monthly_usd || 0, cur) + (isKo ? "/월" : "/mo")],
        [host.name, fmt(host.monthly_usd || 0, cur) + (isKo ? "/월" : "/mo")],
        ["Resend Email", resendCost ? fmt(resendCost, cur) + (isKo ? "/월" : "/mo") : (isKo ? "$0 (무료 3천통)" : "$0 (Free 3k)")],
        ["Clerk Auth", clerkCost ? fmt(clerkCost, cur) + (isKo ? "/월" : "/mo") : (isKo ? "$0 (무료 1만 MAU)" : "$0 (Free 10k MAU)")],
      ];
      outLines.innerHTML = lines.map(([k, v]) => `<li><span class="item-name">${k}</span><span class="dots"></span><span class="item-val">${v}</span></li>`).join("");
      outMonth.textContent = fmt(total, cur) + (isKo ? "/월" : "/mo");
      outYear.textContent = fmt(total * 12, cur) + (isKo ? "/년" : "/yr");
      outVerdict.textContent = total <= 15
        ? (isKo ? "초경량 부트스트랩 통과" : "Lean Bootstrap Stack")
        : (total <= 45 ? (isKo ? "관리형 1인 SaaS 적정 구간" : "Balanced Managed Stack") : (isKo ? "초기 고정비 높음 — Neon/Hetzner 검토" : "High Burn — Audit Managed Seats"));
      lastSummary = `StackReceipt SaaS Infra: ${db.name} + ${host.name} = ${fmt(total, cur)}/mo (${fmt(total * 12, cur)}/yr).`;
    };
    [dbSel, hostSel, resendEl, clerkEl, currSel].forEach((el) => el.addEventListener("input", render));
    render();
    bindCopy(box, () => lastSummary);
  });

  // Calculator 9: n8n vs Make vs Zapier Operations Cost
  document.querySelectorAll('[data-calc="automation-roi"]').forEach((box) => {
    const isKo = box.dataset.lang === "ko";
    const runsEl = box.querySelector('[name="runs"]');
    const stepsEl = box.querySelector('[name="steps"]');
    const currSel = box.querySelector('[name="currency"]');
    const outLines = box.querySelector("[data-out-lines]");
    const outLow = box.querySelector("[data-out-low]");
    const outSave = box.querySelector("[data-out-save]");
    const outVerdict = box.querySelector("[data-out-verdict]");
    let lastSummary = "";

    const render = () => {
      const runs = Number(runsEl.value);
      const steps = Number(stepsEl.value);
      const cur = currSel.value;
      box.querySelector('[data-val="runs"]').textContent = runs.toLocaleString();
      box.querySelector('[data-val="steps"]').textContent = String(steps);

      const ops = runs * steps;
      const selfHost = 6.0;
      const n8nCloud = runs <= 2500 ? 24.0 : (runs <= 10000 ? 60.0 : 60.0 + Math.ceil((runs - 10000) / 10000) * 50.0);
      const makeCost = Math.max(10.59, Math.ceil(ops / 10000) * 10.59);
      const zapTasks = runs * Math.max(1, steps - 1);
      const zapCost = zapTasks <= 750 ? 29.99 : 29.99 + Math.ceil((zapTasks - 750) / 1000) * 24.5;

      const lines = [
        [isKo ? "월 총 스텝(오퍼레이션)" : "Total monthly step ops", `${ops.toLocaleString()} ops`],
        ["Self-Hosted n8n (Hetzner VPS)", fmt(selfHost, cur) + (isKo ? "/월" : "/mo")],
        ["n8n Cloud (execution-based)", fmt(n8nCloud, cur) + (isKo ? "/월" : "/mo")],
        ["Make.com Core ($10.59 / 10k ops)", fmt(makeCost, cur) + (isKo ? "/월" : "/mo")],
        ["Zapier Pro (task-based est.)", fmt(zapCost, cur) + (isKo ? "/월" : "/mo")],
      ];
      outLines.innerHTML = lines.map(([k, v]) => `<li><span class="item-name">${k}</span><span class="dots"></span><span class="item-val">${v}</span></li>`).join("");
      outLow.textContent = fmt(selfHost, cur) + (isKo ? "/월" : "/mo");
      outSave.textContent = fmt(Math.max(0, (zapCost - selfHost) * 12), cur) + (isKo ? "/년" : "/yr");
      outVerdict.textContent = ops >= 10000
        ? (isKo ? "셀프호스팅 n8n 압승 (월 $6 고정)" : "Self-Hosted n8n Wins ($6 Flat)")
        : (isKo ? "저볼륨은 Make Core($10.59)도 합리적" : "Low Volume: Make Core or n8n");
      lastSummary = `StackReceipt Automation (${runs} runs x ${steps} steps = ${ops} ops): Self-Host n8n ${fmt(selfHost, cur)} vs Make ${fmt(makeCost, cur)} vs Zapier ${fmt(zapCost, cur)}/mo.`;
    };
    [runsEl, stepsEl, currSel].forEach((el) => el.addEventListener("input", render));
    render();
    bindCopy(box, () => lastSummary);
  });

  // Calculator 10: Viral My Tech Stack Receipt PNG Generator & Overpay Auditor
  document.querySelectorAll('[data-calc="my-stack-receipt"]').forEach((box) => {
    const isKo = box.dataset.lang === "ko";
    const handleEl = box.querySelector('[name="handle"]');
    const customName = box.querySelector('[name="custom_name"]');
    const customPrice = box.querySelector('[name="custom_price"]');
    const currSel = box.querySelector('[name="currency"]');
    const checks = Array.from(box.querySelectorAll("[data-stack-item]"));
    const outHandle = box.querySelector("[data-out-handle]");
    const outLines = box.querySelector("[data-out-lines]");
    const outMonth = box.querySelector("[data-out-month]");
    const outYear = box.querySelector("[data-out-year]");
    const outVerdict = box.querySelector("[data-out-verdict]");
    const outTips = box.querySelector("[data-out-tips]");
    let lastSummary = "";

    const render = () => {
      const cur = currSel.value;
      const handle = (handleEl.value || "@solo-builder").trim().toUpperCase().slice(0, 22);
      outHandle.textContent = `STACK RECEIPT // ${handle}`;
      const picked = checks.filter((c) => c.checked).map((c) => ({
        name: c.dataset.stackItem,
        price: Number(c.dataset.stackPrice || 0),
        cat: c.dataset.stackCat,
      }));
      const cp = Number(customPrice.value || 0);
      if (cp > 0) {
        picked.push({ name: (customName.value || (isKo ? "사용자 추가 구독" : "Custom Tool")).trim(), price: cp, cat: "custom" });
      }
      const total = picked.reduce((acc, x) => acc + x.price, 0);
      outLines.innerHTML = picked.length
        ? picked.map((x) => `<li><span class="item-name">${x.name}</span><span class="dots"></span><span class="item-val">${fmt(x.price, cur)}/mo</span></li>`).join("")
        : `<li><span class="item-name">${isKo ? "선택된 구독 없음" : "No subscriptions selected"}</span><span class="dots"></span><span class="item-val">$0</span></li>`;
      outMonth.textContent = fmt(total, cur) + (isKo ? "/월" : "/mo");
      outYear.textContent = fmt(total * 12, cur) + (isKo ? "/년" : "/yr");

      const tips = [];
      const hasCreator = picked.some((x) => x.cat === "creator");
      const hasZapOrMake = picked.some((x) => x.name.includes("Zapier") || x.name.includes("Make") || x.name.includes("n8n Cloud"));
      const hasVercel = picked.some((x) => x.name.includes("Vercel Pro"));
      const aiCount = picked.filter((x) => x.cat === "ai").length;
      if (hasCreator) tips.push({ cls: "warn", msg: isKo ? "쇼츠 월 구독 감지 → Long2Short Studio(49,900원 1회) 전환 시 연 20~44만 원 절감" : "Shorts SaaS detected → ₩49,900 one-time local editor breaks even in <2 mo" });
      if (hasZapOrMake) tips.push({ cls: "warn", msg: isKo ? "자동화 구독 감지 → 월 $6 Hetzner VPS 셀프호스팅 n8n으로 스텝 과금 제거 가능" : "Workflow SaaS detected → Self-hosted n8n on $6 VPS removes step fees" });
      if (hasVercel) tips.push({ cls: "warn", msg: isKo ? "정적 사이트라면 Vercel Pro($20) → Cloudflare Pages($0·상업용 허용) 전환 검토" : "Static site? Cloudflare Pages ($0, commercial OK) replaces $20 Vercel Pro" });
      if (aiCount >= 3) tips.push({ cls: "bad", msg: isKo ? `AI 코딩 구독 ${aiCount}개 중복 — 핵심 1~2개 + 600토큰 인수인계로 정리 권장` : `${aiCount} overlapping AI plans — trim to 1-2 + 600-token handoffs` });

      outTips.innerHTML = tips.length
        ? tips.map((t) => `<li class="${t.cls}">${t.msg}</li>`).join("")
        : `<li>${isKo ? "불필요한 중복 구독이 없는 깔끔한 1인 스택입니다." : "Clean, lean solo-builder stack — no obvious subscription leaks."}</li>`;
      outVerdict.textContent = total <= 50
        ? (isKo ? "슬림 1인 스택 (월 $50 이하)" : "LEAN SOLO STACK")
        : (total <= 120 ? (isKo ? "중간 지출 — 중복 1개 점검" : "MODERATE BURN — AUDIT 1 TOOL") : (isKo ? "고지출 주의 — 연 절감 여지 큼" : "HIGH BURN — CUT OVERLAP"));
      lastSummary = `My 2026 StackReceipt (${handle}): ${picked.length} tools = ${fmt(total, cur)}/mo (${fmt(total * 12, cur)}/yr) — built at https://xdswwwj.github.io/stackreceipt/tools/my-stack-receipt/`;
    };
    [handleEl, customName, customPrice, currSel, ...checks].forEach((el) => el.addEventListener("input", render));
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

  // One-click Markdown snippet copy for live SVG badges
  document.querySelectorAll("[data-copy-snippet]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const txt = btn.getAttribute("data-copy-snippet") || "";
      const orig = btn.textContent;
      try { await navigator.clipboard.writeText(txt); } catch (_) {}
      btn.textContent = btn.dataset.copied || "Copied";
      setTimeout(() => { btn.textContent = orig; }, 1600);
    });
  });

  // Cookieless, bot-filtered real-time pageview & conversion click telemetry (hits.sh)
  (() => {
    try {
      if (navigator.webdriver || navigator.doNotTrack === "1") return;
      const host = location.hostname;
      if (host !== "xdswwwj.github.io") return;
      const p = location.pathname;
      if (p.includes("/stats/")) return;
      const ping = (key) => {
        const img = new Image();
        img.referrerPolicy = "no-referrer";
        img.src = `https://hits.sh/xdswwwj.github.io/stackreceipt/${key}.svg?t=${Date.now()}`;
      };
      ping("pv-all");
      ping(p.includes("/ko/") ? "pv-ko" : "pv-en");
      if (p.includes("/tools/")) ping("pv-tools");
      else if (p.includes("/compare/")) ping("pv-compare");
      else if (p.includes("/sponsor/")) ping("pv-sponsor");
      else if (p.includes("/toolkits/")) ping("pv-toolkits");
      else if (p.includes("/posts/")) ping("pv-posts");

      let usedCalc = false;
      document.addEventListener("input", (ev) => {
        if (!usedCalc && ev.target && ev.target.closest && ev.target.closest("[data-calc]")) {
          usedCalc = true;
          ping("ev-tool-use");
        }
      }, { passive: true });

      document.addEventListener("click", (ev) => {
        const a = ev.target && ev.target.closest ? ev.target.closest("a,button") : null;
        if (!a) return;
        const href = a.getAttribute("href") || "";
        if (href.includes("/go/buy-long2short/")) ping("ev-buy-long2short");
        else if (href.includes("/go/buy-next-session/")) ping("ev-buy-next-session");
        else if (href.includes("/go/")) ping("ev-go-outbound");
        else if (href.startsWith("mailto:")) ping("ev-sponsor-inquiry");
        else if (a.hasAttribute("data-download-png")) ping("ev-png-save");
      }, { passive: true });
    } catch (_) {}
  })();
})();
"""
