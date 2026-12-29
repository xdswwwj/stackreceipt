# StackReceipt (스택영수증)

[![StackReceipt Pricing](https://xdswwwj.github.io/stackreceipt/badges/verified-date.svg)](https://xdswwwj.github.io/stackreceipt/datasets/)
[![Claude Sonnet 5.5](https://xdswwwj.github.io/stackreceipt/badges/claude-sonnet-5-5.svg)](https://xdswwwj.github.io/stackreceipt/tools/llm-cost-calculator/)
[![Gemini 3.8 Flash](https://xdswwwj.github.io/stackreceipt/badges/gemini-3-8-flash.svg)](https://xdswwwj.github.io/stackreceipt/compare/claude-sonnet-vs-gemini-flash/)
[![GPT-5 API](https://xdswwwj.github.io/stackreceipt/badges/gpt-5.svg)](https://xdswwwj.github.io/stackreceipt/compare/gpt5-vs-claude-sonnet/)
[![DeepSeek V4.1 Flash](https://xdswwwj.github.io/stackreceipt/badges/deepseek-v4-flash.svg)](https://xdswwwj.github.io/stackreceipt/compare/claude-haiku-vs-deepseek-flash/)
[![Mac mini M4 vs 16GB VPS](https://xdswwwj.github.io/stackreceipt/badges/mac-mini-m4-tco.svg)](https://xdswwwj.github.io/stackreceipt/tools/selfhost-vs-vps/)
[![Local Shorts vs OpusClip](https://xdswwwj.github.io/stackreceipt/badges/long2short-breakeven.svg)](https://xdswwwj.github.io/stackreceipt/compare/opusclip-vs-capcut-pro/)

**Live Publication:** [English](https://xdswwwj.github.io/stackreceipt/) · [한국어](https://xdswwwj.github.io/stackreceipt/ko/) · [10 Offline Calculators](https://xdswwwj.github.io/stackreceipt/tools/) · [48 VS Comparisons](https://xdswwwj.github.io/stackreceipt/compare/) · [Open Dataset & Badges](https://xdswwwj.github.io/stackreceipt/datasets/) · [Live Open Stats](https://xdswwwj.github.io/stackreceipt/stats/) · [Sponsor Media Kit](https://xdswwwj.github.io/stackreceipt/sponsor/) · [Offline Toolkits](https://xdswwwj.github.io/stackreceipt/toolkits/) · [Discussions](https://github.com/xdswwwj/stackreceipt/discussions)

> Sponsor-ready verified cost breakdowns, installable `uvx` CLI, reproducible benchmarks, 48 head-to-head buyer comparisons, live SVG pricing badges, embeddable calculator iframes, and 10 zero-upload calculators (including the viral **My Tech Stack Receipt PNG Generator**).

## Run Directly From Your Terminal (`uvx` Zero-Setup CLI & MCP Server)
```bash
# CLI calculators & offline utilities
uvx --from git+https://github.com/xdswwwj/stackreceipt stackreceipt llm --calls 150 --cache 0.70
uvx --from git+https://github.com/xdswwwj/stackreceipt stackreceipt automation --runs 3000 --steps 6
uvx --from git+https://github.com/xdswwwj/stackreceipt stackreceipt saas
uvx --from git+https://github.com/xdswwwj/stackreceipt stackreceipt srt input.srt -o fixed-bom.srt
uvx --from git+https://github.com/xdswwwj/stackreceipt stackreceipt csv old.csv new.csv --key sku -o diff-bom.csv

# Model Context Protocol (MCP) stdio server for Claude Desktop / Cursor / Codex
uvx --from git+https://github.com/xdswwwj/stackreceipt stackreceipt-mcp
```
Or download the zero-internet single-file offline HTML bundle from **[GitHub Releases](https://github.com/xdswwwj/stackreceipt/releases/latest)**.

### Catch a product photo swap before importing a catalog

Save the [reference CSV](https://dev-do.dev/tools/csv-change-desk/images-before.csv) and [draft CSV](https://dev-do.dev/tools/csv-change-desk/images-after.csv) in the same directory. Each file contains three fictional mug variants. Run this command there.

```bash
uvx --from git+https://github.com/xdswwwj/stackreceipt stackreceipt csv images-before.csv images-after.csv --key "Variant SKU" -o photo-changes.csv
```

Expect two edits. The red and blue image URLs switched places for `00041` and `00042`. The sage mug moved to a different row, but its URL stayed the same. Keep SKUs as text and use one nonblank, unique SKU per row. This compares URL strings without fetching images.

You can also [run the sample in your browser](https://dev-do.dev/tools/guides/check-shopify-variant-images-by-sku/) or [download a client photo list and four worked examples](https://dev-do.dev/tools/guides/rename-product-photos-by-sku/#delivery). We maintain these free examples at dev-do tools.

## Free Client-Side Calculators & Offline Utilities (0 Bytes Uploaded)
| Calculator / Utility | What It Computes / Exports | Live Link |
| --- | --- | --- |
| **My Tech Stack Receipt PNG Generator** | Check off your AI, Cloud DB, Hosting, Automation & Shorts plans to export a 1080px thermal receipt PNG + overpay audit | [EN](https://xdswwwj.github.io/stackreceipt/tools/my-stack-receipt/) · [KO](https://xdswwwj.github.io/stackreceipt/ko/tools/my-stack-receipt/) |
| **LLM API & Prompt Cache Calculator** | Exact monthly/annual spend across 12 verified Dec 2026 models (Claude 5.5, Gemini 4, GPT-5, DeepSeek V4) + 50% Batch discount + Receipt PNG | [EN](https://xdswwwj.github.io/stackreceipt/tools/llm-cost-calculator/) · [KO](https://xdswwwj.github.io/stackreceipt/ko/tools/llm-cost-calculator/) |
| **Mac mini M4 vs Cloud VPS TCO** | Upfront $599 + wall-plug electricity (W × kWh) vs Hetzner & DigitalOcean monthly break-even + Receipt PNG | [EN](https://xdswwwj.github.io/stackreceipt/tools/selfhost-vs-vps/) · [KO](https://xdswwwj.github.io/stackreceipt/ko/tools/selfhost-vs-vps/) |
| **AI Coding Subscription Auditor** | Spot overlapping spend across Claude Pro/Max, ChatGPT Plus/Pro, Cursor, and Windsurf + Receipt PNG | [EN](https://xdswwwj.github.io/stackreceipt/tools/coding-stack-receipt/) · [KO](https://xdswwwj.github.io/stackreceipt/ko/tools/coding-stack-receipt/) |
| **Prompt and handoff comparison** | Compare a full chat with a short handoff using 12 sample API input rates. Download a blank Markdown template or save your own note locally. | [EN](https://xdswwwj.github.io/stackreceipt/tools/prompt-token-estimator/) · [KO](https://xdswwwj.github.io/stackreceipt/ko/tools/prompt-token-estimator/) |
| **Offline SRT timing check** | Review one track, trim overlaps when selected, and save UTF-8 BOM subtitles on your device | [EN](https://xdswwwj.github.io/stackreceipt/tools/srt-bilingual-checker/) · [KO](https://xdswwwj.github.io/stackreceipt/ko/tools/srt-bilingual-checker/) |
| **Shorts SaaS vs One-Time TCO** | OpusClip Pro / CapCut Pro / Vrew 12-month cost vs one-time local editor break-even + Receipt PNG | [EN](https://xdswwwj.github.io/stackreceipt/tools/shorts-saas-tco/) · [KO](https://xdswwwj.github.io/stackreceipt/ko/tools/shorts-saas-tco/) |
| **Offline CSV Key-Diff Lite** | Row-order-independent key-column diff ignoring volatile fields + Excel UTF-8 BOM `.csv` export (0 bytes uploaded) | [EN](https://xdswwwj.github.io/stackreceipt/tools/csv-diff-lite/) · [KO](https://xdswwwj.github.io/stackreceipt/ko/tools/csv-diff-lite/) |
| **Solo SaaS Infra & Database TCO** | Combine Supabase, Neon, Turso, SQLite, Cloudflare, Hetzner, Railway, Render, Vercel, Resend, Clerk + iframe embed | [EN](https://xdswwwj.github.io/stackreceipt/tools/saas-stack-tco/) · [KO](https://xdswwwj.github.io/stackreceipt/ko/tools/saas-stack-tco/) |
| **n8n vs Make vs Zapier ROI Calculator** | Execution-based vs step-based workflow ops billing across Self-Hosted n8n ($6), n8n Cloud, Make, and Zapier | [EN](https://xdswwwj.github.io/stackreceipt/tools/automation-roi-calculator/) · [KO](https://xdswwwj.github.io/stackreceipt/ko/tools/automation-roi-calculator/) |

## 48 Programmatic Head-to-Head Comparisons (EN + KO)
High-intent buyer receipt pages computed directly from `config/pricing-2026.json`:
- [All 24 EN Comparisons](https://xdswwwj.github.io/stackreceipt/compare/) · [한국어 비교 영수증 24종](https://xdswwwj.github.io/stackreceipt/ko/compare/)
- Highlights: [Supabase vs Neon vs Turso](https://xdswwwj.github.io/stackreceipt/compare/supabase-vs-neon-vs-turso/) · [Railway vs Render vs Hetzner](https://xdswwwj.github.io/stackreceipt/compare/railway-vs-render-vs-hetzner/) · [n8n vs Make vs Zapier](https://xdswwwj.github.io/stackreceipt/compare/n8n-vs-make-vs-zapier/) · [Firecrawl vs Apify](https://xdswwwj.github.io/stackreceipt/compare/firecrawl-vs-apify-vs-brightdata/) · [OpenRouter vs Helicone](https://xdswwwj.github.io/stackreceipt/compare/openrouter-vs-direct-api-vs-helicone/) · [UGREEN NAS vs Synology vs Mac mini](https://xdswwwj.github.io/stackreceipt/compare/ugreen-nas-vs-synology-vs-mac-mini/) · [Vrew vs CapCut Pro](https://xdswwwj.github.io/stackreceipt/ko/compare/vrew-vs-capcut-pro/)

## Reproducible Local Benchmarks (`benchmarks/run_benchmarks.py`)
Run `uv run python benchmarks/run_benchmarks.py` to reproduce our measured local results (`data/benchmarks.json`):
- **25,000-row key-indexed CSV diff**: `9.61 ms` (`2.6M rows/sec`, Apple Silicon Python 3.12)
- **2,000-cue bilingual SRT parse + ms shift + QA**: `2.70 ms` (0 bytes network egress)
- **Structured 600-token AI handoff vs 14,000-token raw transcript repaste**: `87.2%` input cost reduction on Claude Sonnet 5.5 (`Decimal` exact math)

## Try a workflow before buying

We make the five offline tools below. The examples are free. Each paid app is a separate one-time download for Windows or Mac.

| Try it in your browser | What the paid download adds | Price |
| --- | --- | --- |
| [Compare two stock counts for 4,225 parts](https://dev-do.dev/tools/csv-change-desk/#parts) and see which item went to zero and which one disappeared. | CSV Change Desk exports the complete list of changed cells from your files. | [₩4,990](https://9342836683147.gumroad.com/l/gskcsc?utm_source=github&utm_medium=readme&utm_campaign=csv-change-desk) |
| [Rename the first product photo and download the SKU map](https://dev-do.dev/tools/sku-photo-desk/#preview). | SKU Photo Desk saves the renamed copies and a record of the original filenames in one ZIP. | [₩19,900](https://9342836683147.gumroad.com/l/zzmcbi?utm_source=github&utm_medium=readme&utm_campaign=sku-photo-desk) |
| [Compare your two SRT files](https://dev-do.dev/tools/bilingual-srt-desk/#timing) and download unmatched timecodes. | Bilingual SRT Desk saves the full bilingual SRT and a side-by-side review CSV. | [₩4,990](https://9342836683147.gumroad.com/l/tqbomf?utm_source=github&utm_medium=readme&utm_campaign=bilingual-srt-desk) |
| [Save a silent two-second cut from your MP4](https://dev-do.dev/tools/long2short-studio/#try). | Long2Short Studio edits your local clips with English and Korean captions. The editor and guide are in Korean. | [₩49,900](https://9342836683147.gumroad.com/l/hxrywc?utm_source=github&utm_medium=readme&utm_campaign=long2short-studio) |
| [Watch a project handoff](https://dev-do.dev/tools/next-session/#tour-video). | Next Session includes a Korean editor, three templates, three examples and a printable card. | [₩12,000](https://9342836683147.gumroad.com/l/ikglow?utm_source=github&utm_medium=readme&utm_campaign=next-session) |

The site monitor checks the destination embedded in each local redirect against the listing and price on dev-do.dev. It does not follow the link to Gumroad. Historical campaign clicks can include automated checks.

## Standalone Zero-Dependency Developer Gists (6 Public CLIs & Templates)
- **[`stackreceipt-llm-cost-2026.py`](https://gist.github.com/xdswwwj/7b1e5b144576502017faea2abba903a3)** — CLI calculator for 12 verified Dec 2026 LLM models + prompt caching + 50% Batch discount (`--live` pulls `/pricing.json`)
- **[`stackreceipt-n8n-vs-make-zapier.py`](https://gist.github.com/xdswwwj/01aba57de2e977867983d0a64442b0f0)** — CLI comparing Self-Hosted n8n ($6 VPS), n8n Cloud, Make.com, and Zapier across `--runs` x `--steps`
- **[`stackreceipt-saas-stack-tco.py`](https://gist.github.com/xdswwwj/5a6de07d3c5727f0e5d9e4e502c0b6eb)** — CLI printing 6 Solo SaaS Database + Hosting TCO tiers (Supabase, Neon, Turso, Railway, Render, Hetzner, Vercel)
- **[`stackreceipt-csv-key-diff.py`](https://gist.github.com/xdswwwj/6abe08e587cac365cee29885274f042d)** — Offline key-indexed CSV diff CLI with Excel UTF-8 BOM `.csv` export
- **[`stackreceipt-srt-qa-autofix.py`](https://gist.github.com/xdswwwj/f60f5ea56256f4dfa1ad9f95eceddb58)** — Offline bilingual `.srt` overlap / `<400ms` flash-cue QA & auto-fixer exporting UTF-8 BOM
- **[`stackreceipt-ai-handoff-template.md`](https://gist.github.com/xdswwwj/78b7dab8f57a63c046c0e990c9f27ebc)** — Copy-paste 600-token 4-section AI coding session handoff protocol (87.2% lower input spend)

## Sponsorships & Media Kit
Interested in sponsoring a calculator slot, reproducible benchmark receipt, or hardware review? View our transparent [EN Media Kit](https://xdswwwj.github.io/stackreceipt/sponsor/) or [한국어 협찬 미디어킷](https://xdswwwj.github.io/stackreceipt/ko/sponsor/).

## Open Machine-Readable Feeds & Live SVG Badges (GEO / AI Search)
- [Compare archived and current model rates by ID](https://xdswwwj.github.io/stackreceipt/tools/csv-diff-lite/?example=api-rates#compare-rates) · [What the two dates mean](RATE_HISTORY.md) · [Download the model CSV](https://xdswwwj.github.io/stackreceipt/model-rates.csv)
- [Open Dataset & Live Embeddable SVG Badges Hub](https://xdswwwj.github.io/stackreceipt/datasets/) · [한국어 데이터셋 & 배지](https://xdswwwj.github.io/stackreceipt/ko/datasets/)
- [Open Pricing JSON](https://xdswwwj.github.io/stackreceipt/pricing.json) · [Measured Benchmarks JSON](https://xdswwwj.github.io/stackreceipt/benchmarks.json)
- [`/llms.txt`](https://xdswwwj.github.io/stackreceipt/llms.txt) · [`/llms-full.txt`](https://xdswwwj.github.io/stackreceipt/llms-full.txt) · [RSS (EN)](https://xdswwwj.github.io/stackreceipt/rss.xml) · [RSS (KO)](https://xdswwwj.github.io/stackreceipt/ko/rss.xml) · [JSON Feed](https://xdswwwj.github.io/stackreceipt/feed.json)

## Local Development & Autonomous Growth Commands
```bash
uv run python -m engine.build                   # Build static site into dist/
uv run python scripts/audit.py                  # Fail-closed SEO/GEO/Schema/Link/Security audit
uv run python -m unittest discover -s tests -v  # Run full test suite
uv run python benchmarks/run_benchmarks.py      # Reproduce local benchmark dataset
uv run python scripts/growth_monitor.py         # Run telemetry, live URL audit & pillar weights
uv run python scripts/discover.py               # Scan HN/Dev.to signals & score backlog
uv run python scripts/syndicate.py --status     # Check 10-channel auto-publisher readiness
uv run python scripts/sponsor_pipeline.py       # Refresh 22-brand sponsor & affiliate tracker
uv run python scripts/autoblog.py --max-attempts 2         # Daily AI writer + cross-model critic + AI copywriter + publish
uv run python scripts/ai_operator.py                       # Autonomous AI Chief Operator (diagnostics, topic curation, draft healing, pricing audit, pitches)
uv run python scripts/ai_copywriter.py --pitches           # Generate bespoke AI distribution copy & sponsor pitches
uv run python scripts/install_scheduler.py status          # Check all 3 macOS LaunchAgents (autoblog, catchup, operator)
```
