# StackReceipt (스택영수증) — Brand Strategy & Autonomous Monetization Blueprint

## 1. Core Brand Concept (Single Razor-Sharp Positioning)
- **Brand**: **StackReceipt** (`스택영수증`)
- **One-Line Promise**: *Real cost breakdowns, reproducible benchmarks, and zero-fluff workflows for AI coding tools, local automation, and solo-builder stacks.*
- **Signature Format**: Every article opens with an **Itemized Stack Receipt** (monthly cost, 12-month TCO, setup time, official source date, clear `BUY / HYBRID / SKIP` verdict) and pairs narrative analysis with **live interactive client-side calculators** and **inline SVG cost comparison charts**.
- **Languages**: Bilingual **English (primary global high-RPM market at `/`) + Korean (localized mirror at `/ko/`)** linked via canonical `hreflang` tags.

## 2. Why This Concept Beats Generic Blogs in 2026–2027
1. **Immune to AI-Overview Click Collapse**: Google AI Overviews answer generic definitions ("What is prompt caching?"), not nuanced multi-variable buying math with interactive sliders and reproducible TCO receipts.
2. **Engineered for Both SEO & GEO (Generative Engine Optimization)**:
   - `/llms.txt` and `/llms-full.txt` expose clean, structured citation data for ChatGPT, Perplexity, Claude, and Gemini search crawlers.
   - Structured JSON-LD (`TechArticle`, `FAQPage`, `SoftwareApplication`, `BreadcrumbList`) on every route.
   - Every pricing figure cites a verified HTTP 200 official vendor documentation URL.
3. **Zero Human Bottlenecks**: No CAPTCHAs, no manual Naver clicks, no phone-verified social logins required to publish and grow.

## 3. Four Topical Authority Pillars
1. **AI Coding Economics (`/pillar/ai-coding-economics/`)**: LLM API token pricing, prompt caching math, multi-model routing, subscription vs. API break-even.
2. **Local & Home-Lab Automation (`/pillar/local-automation/`)**: 24/7 Mac mini M4 servers, watt-level power receipts, Cloudflare Tunnels, Tailscale, self-hosted vs. cloud VPS.
3. **Solo-Builder Infra (`/pillar/solo-infra/`)**: Static hosting limits & commercial terms (GitHub Pages vs. Cloudflare Pages vs. Vercel), low-cost databases, zero-ops CI/CD.
4. **Offline Micro-Workflows (`/pillar/offline-workflows/`)**: Privacy-first zero-upload browser tools (CSV diff, SKU photo renaming, bilingual SRT sync, AI session handoffs) that naturally bridge into first-party digital products.

## 4. Four-Layer Monetization Architecture
| Layer | Channel | Mechanism | Activation Effort |
|---|---|---|---|
| **1. High-Ticket SaaS & Cloud Affiliates** | Hetzner, DigitalOcean, n8n, Railway, Tailscale, Hardware (Amazon/Coupang) | Centralized `config/monetization.json` -> `/go/<slug>/` redirect router with `rel="sponsored nofollow"` + FTC/공정위 disclosure | Paste partner URL in 1 JSON field -> all posts monetize instantly |
| **2. First-Party Digital Products (100% Margin)** | Offline Ops Tool Suite (CSV/SKU/SRT) + Next Session AI Handoff Kit | Contextual product cards embedded inside matching workflow receipts; auto-toggles live checkout once verified live | Flip `live: true` + `live_url` in `monetization.json` |
| **3. High-RPM Display & Dev Ads** | Google AdSense (`pub-8996311293186336`) + EthicalAds / Carbon Ads | Non-intrusive ad slots, `ads.txt`, full Privacy/About/Methodology/Disclosure pages built Day 1 | Attach custom root domain & flip `adsense.enabled: true` |
| **4. B2B Benchmark Sponsorships** | Dev tool & AI startups | Dedicated `/sponsor/` media kit + RSS/JSON Feed sponsor slot | Direct email (`dev-do@naver.com`) |

## 5. Autonomous Growth Loop (24/7 Hands-Off)
1. **Cloud Signal Discovery** (`.github/workflows/cloud-signals.yml` daily + local `scripts/discover.py`): Scans public Hacker News, Dev.to, and official vendor changelogs -> scores rising commercial-intent topics -> updates `data/queue.json`.
2. **Autonomous Bilingual Publishing** (`scripts/autoblog.py` via macOS `launchd`): Pulls latest queue -> researches live official pricing/docs -> generates paired EN + KO articles with Receipt frontmatter, SVG chart data, FAQs, and verified URLs -> runs deterministic `audit.py` + cross-model adversarial critic (fail-closed) -> builds static site -> runs unit tests -> commits & pushes -> triggers GitHub Pages deploy -> pings IndexNow (Bing/Naver/Yandex) -> cross-posts canonical copy to Dev.to when `DEVTO_API_KEY` is configured -> appends metrics to `reports/growth-log.md`.
