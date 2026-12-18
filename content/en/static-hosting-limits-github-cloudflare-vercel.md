---
title: "Static Hosting Limits Receipt (Dec 2026): GitHub Pages vs Cloudflare Pages vs Vercel"
slug: static-hosting-limits-github-cloudflare-vercel
pillar: solo-infra
date: "2026-12-18"
updated: "2026-12-18"
summary: "Exact bandwidth caps, commercial-use clauses, and hidden overage math across GitHub Pages, Cloudflare Pages, and Vercel Hobby/Pro before you launch a monetized blog or micro-tool."
verdict: "CLOUDFLARE FOR COMMERCIAL"
verdict_tone: save
verdict_detail: "Cloudflare Pages gives $0 unlimited static bandwidth with commercial use explicitly allowed; use GitHub Pages for open-source docs and skip Vercel Hobby for commercial projects."
total_monthly: "$0 – $20/mo"
total_annual: "$0 – $240+/yr"
setup_time: "15 min"
tags: ["cloudflare-pages", "github-pages", "vercel", "static-hosting", "solo-infra"]
tool_slug: coding-stack-receipt
product_cta: next-session
receipt:
  - label: "Cloudflare Pages Free (Static Assets)"
    value: "$0/mo · Unlimited bandwidth"
  - label: "Cloudflare Pages Commercial Use"
    value: "Explicitly Allowed"
  - label: "GitHub Pages Free (Public Repo)"
    value: "$0/mo · 100 GB soft limit"
  - label: "Vercel Hobby"
    value: "$0/mo · Non-commercial ONLY"
  - label: "Vercel Pro (1 seat, 1 TB included)"
    value: "$20/mo ($0.15/GB overage)"
chart:
  title: "Annual Hosting Cost at 1.5 TB/Month Static Traffic (Commercial Site)"
  subtitle: "Cloudflare Free ($0) vs Vercel Pro ($20 base + 500 GB overage @ $0.15/GB = $95/mo)"
  unit: "$"
  bars:
    - label: "Cloudflare Pages (Free)"
      sub: "Unlimited static bandwidth · commercial OK"
      value: 0
      display: "$0/yr"
      tone: best
    - label: "Cloudflare Workers Paid + Pages"
      sub: "$5/mo base if heavy dynamic Functions used"
      value: 60
      display: "$60/yr"
      tone: best
    - label: "Vercel Pro (Under 1 TB/mo)"
      sub: "$20/seat/mo base plan"
      value: 240
      display: "$240/yr"
      tone: warn
    - label: "Vercel Pro (At 1.5 TB/mo)"
      sub: "$20 base + 500 GB overage ($75/mo)"
      value: 1140
      display: "$1,140/yr"
      tone: high
faqs:
  - q: "Can I legally run a monetized blog or SaaS landing page on Vercel Hobby?"
    a: "No. Vercel's Hobby plan is strictly restricted to non-commercial personal projects. Running ads, affiliate monetization, or paid product landing pages requires upgrading to Vercel Pro ($20/seat/month)."
  - q: "Does Cloudflare Pages really have unlimited bandwidth on the $0 Free plan?"
    a: "Yes for static assets (HTML, CSS, JS, images, fonts). Limits still apply to build volume (500 builds/month), file count (20,000 files/deployment), max single file size (25 MiB), and dynamic Pages Functions (100,000 requests/day)."
  - q: "What happens if a GitHub Pages site exceeds 100 GB of monthly bandwidth?"
    a: "GitHub Pages enforces a soft 100 GB/month limit and a 1 GB hard site-size cap. Exceeding 100 GB does not trigger surprise credit-card bills; instead, GitHub may rate-limit traffic (HTTP 429) or send an advisory email asking you to migrate."
sources:
  - label: "Cloudflare Pages Official Limits & Pricing"
    url: "https://developers.cloudflare.com/pages/platform/limits/"
    checked: "2026-12-18"
  - label: "GitHub Pages Official Usage Limits"
    url: "https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits"
    checked: "2026-12-18"
  - label: "Vercel Official Pricing"
    url: "https://vercel.com/pricing"
    checked: "2026-12-18"
---

## Why Free Tier Terms Break Solo Sites Right When Traffic Hits

Every solo builder starts on a free static host—and many hit a painful surprise the first week an article trends on Hacker News, Reddit, or Discover. The surprise is rarely CPU; it is **commercial-use clauses** and **metered bandwidth overages**.

Before you wire up a custom domain, check the exact contractual limits side by side.

## Official Limits Comparison (Verified Dec 2026)

| Metric | Cloudflare Pages (Free) | GitHub Pages (Free Public) | Vercel Hobby | Vercel Pro |
| --- | --- | --- | --- | --- |
| **Monthly Price** | **$0** | **$0** | **$0** | **$20 / seat** |
| **Commercial Use** | **Allowed** | Restricted (no online business) | **Not Allowed** | **Allowed** |
| **Static Bandwidth** | **Unlimited** | 100 GB/mo (soft limit) | 100 GB/mo | 1 TB/mo (+~$0.15/GB) |
| **Max Site / Deploy Size** | 20,000 files (25 MiB/file) | 1 GB hard limit | Platform limits | Platform limits |
| **Monthly Builds** | 500 builds | 10 builds/hr soft limit | Standard limits | Higher concurrency |
| **Serverless Functions** | 100k req/day (Workers free) | None (static only) | Included (non-commercial) | Metered w/ $20 credit |
| **Official Docs** | [Cloudflare Pages](/go/cloudflare-pages/) | [GitHub Docs](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) | [Vercel Pricing](/go/vercel/) | [Vercel Pricing](/go/vercel/) |

## The Viral Traffic Receipt: 1.5 TB in One Month

Suppose your blog or interactive calculator site hits 500,000 pageviews in a breakout month with an average 3 MB payload (unoptimized images or heavy JS bundles) = **1.5 TB of outbound transfer**:

- **Cloudflare Pages Free**: **$0.00** (static bandwidth is unmetered; keep page payloads under 100 KB anyway for Core Web Vitals).
- **GitHub Pages Free**: Crosses the **100 GB soft cap** by 15x—risking HTTP 429 throttling and a migration notice.
- **Vercel Pro**: First 1 TB included in the $20 base fee; remaining 500 GB billed around **$0.15/GB = +$75/mo** -> **$95/mo ($1,140/yr annualized)**.

## Keep Your Static Build Portable (Zero Lock-In Architecture)

The smartest pattern for an autonomous content site or micro-tool hub is **static-first portability**:

1. **Output plain HTML/CSS/JS to `dist/`** with zero proprietary framework adapters or server-side runtime assumptions.
2. **Ship `_headers` and `404.html`** so Cloudflare Pages and GitHub Pages both serve clean security headers and custom error pages automatically.
3. **Parameterize `SITE_URL` and `BASE_PATH`**: Start publishing immediately via GitHub Actions on GitHub Pages while your repository and CI pipeline stabilize, then point your custom domain (`yourdomain.com`) to **Cloudflare Pages** when you enable AdSense or commercial scale—zero code rewrite required.

## Pre-Launch Checklist for Monetized Static Sites

- **Audit single-file asset weights**: Keep OG PNGs under 150 KB and inline SVG diagrams under 15 KB so even 1M visits stay under 100 GB transfer.
- **Verify `ads.txt` and `/privacy/` at root**: Google AdSense evaluates your **root domain**, not a third-party `*.github.io` or `*.pages.dev` subdomain.
- **Add `robots.txt` + `sitemap.xml` + `llms.txt`**: Make sure both traditional search crawlers and AI answer engines discover every canonical page cleanly.
