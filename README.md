# StackReceipt (스택영수증)

**Live Publication:** [English](https://xdswwwj.github.io/stackreceipt/) · [한국어](https://xdswwwj.github.io/stackreceipt/ko/) · [Interactive Calculators](https://xdswwwj.github.io/stackreceipt/tools/) · [Offline Toolkits](https://xdswwwj.github.io/stackreceipt/toolkits/)

> Real cost breakdowns, reproducible benchmarks, and zero-upload client-side calculators for AI coding tools, local automation, and solo-builder stacks.

## Free Client-Side Calculators (0 Bytes Uploaded)
| Calculator | What It Computes | Live Link |
| --- | --- | --- |
| **LLM API & Prompt Cache Calculator** | Exact monthly/annual spend across 12 verified Dec 2026 models (Claude 5.5, Gemini 4, GPT-5, DeepSeek V4) + 50% Batch discount | [EN](https://xdswwwj.github.io/stackreceipt/tools/llm-cost-calculator/) · [KO](https://xdswwwj.github.io/stackreceipt/ko/tools/llm-cost-calculator/) |
| **Mac mini M4 vs Cloud VPS TCO** | Upfront $599 + wall-plug electricity (W × kWh) vs Hetzner & DigitalOcean monthly break-even | [EN](https://xdswwwj.github.io/stackreceipt/tools/selfhost-vs-vps/) · [KO](https://xdswwwj.github.io/stackreceipt/ko/tools/selfhost-vs-vps/) |
| **AI Coding Subscription Auditor** | Spot overlapping spend across Claude Pro/Max, ChatGPT Plus/Pro, Cursor, and Windsurf | [EN](https://xdswwwj.github.io/stackreceipt/tools/coding-stack-receipt/) · [KO](https://xdswwwj.github.io/stackreceipt/ko/tools/coding-stack-receipt/) |
| **Prompt Token & Context-Rot Estimator** | Paste EN/KO prompts to estimate token cost across 12 models + multi-turn bloat | [EN](https://xdswwwj.github.io/stackreceipt/tools/prompt-token-estimator/) · [KO](https://xdswwwj.github.io/stackreceipt/ko/tools/prompt-token-estimator/) |
| **Offline Bilingual SRT Checker** | Audit `.srt` overlaps, `<400ms` flash cues, mobile line lengths, and ms drift 100% locally | [EN](https://xdswwwj.github.io/stackreceipt/tools/srt-bilingual-checker/) · [KO](https://xdswwwj.github.io/stackreceipt/ko/tools/srt-bilingual-checker/) |
| **Shorts SaaS vs One-Time TCO** | OpusClip Pro / CapCut Pro / Vrew 12-month cost vs one-time local editor break-even | [EN](https://xdswwwj.github.io/stackreceipt/tools/shorts-saas-tco/) · [KO](https://xdswwwj.github.io/stackreceipt/ko/tools/shorts-saas-tco/) |

## Reproducible Local Benchmarks (`benchmarks/run_benchmarks.py`)
Run `uv run python benchmarks/run_benchmarks.py` to reproduce our measured local results (`data/benchmarks.json`):
- **25,000-row key-indexed CSV diff**: `9.61 ms` (`2.6M rows/sec`, Apple Silicon Python 3.12)
- **2,000-cue bilingual SRT parse + ms shift + QA**: `2.70 ms` (0 bytes network egress)
- **Structured 600-token AI handoff vs 14,000-token raw transcript repaste**: `87.2%` input cost reduction on Claude Sonnet 5.5 (`Decimal` exact math)

## Live One-Time Offline Toolkits (No Subscriptions)
- **[Long2Short Studio (Windows + Mac)](https://9342836683147.gumroad.com/l/hxrywc?utm_source=github&utm_medium=readme&utm_campaign=long2short-studio)** — Offline bilingual Korean-English subtitle Shorts editor (`₩49,900` once · breaks even in <2 months vs OpusClip/CapCut Pro)
- **[Next Session — AI Conversation Handoff Kit](https://9342836683147.gumroad.com/l/ikglow?utm_source=github&utm_medium=readme&utm_campaign=next-session)** — Offline Korean editor + 3 handoff templates + 3 examples + printable 1-minute Quick Card PDF (`₩12,000` once)

## Open Machine-Readable Feeds (GEO / AI Search)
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
uv run python scripts/autoblog.py               # Autonomous bilingual publish cycle
```
