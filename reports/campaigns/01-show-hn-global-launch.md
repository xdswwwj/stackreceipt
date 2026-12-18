# Campaign 1: Show HN / Global Developer Communities (Value-First, Zero Hype)

## Suggested Title (Show HN)
Show HN: StackReceipt – Verified Dec 2026 AI API, Mac mini vs. VPS, and Shorts SaaS TCO calculators

## Body (Concise, factual, transparent)
Built a static, zero-backend set of client-side cost calculators and reproducible Python benchmarks comparing real bills across AI coding stacks and self-hosted hardware:

- Live calculators & offline utilities (100% browser-side, zero uploads, 1-click Receipt PNG export, open pricing JSON):
  - LLM API + prompt caching calculator (12 models: Claude 5.5, Gemini 4, GPT-5, DeepSeek V4): https://xdswwwj.github.io/stackreceipt/tools/llm-cost-calculator/
  - Mac mini M4 ($599, 4.1W idle / 10W load) vs Hetzner & DigitalOcean 24-month TCO: https://xdswwwj.github.io/stackreceipt/tools/selfhost-vs-vps/
  - Offline bilingual SRT timing & <400ms flash-cue QA + 1-click Auto-Fix `.srt` download: https://xdswwwj.github.io/stackreceipt/tools/srt-bilingual-checker/
  - Offline CSV Key-Diff Lite (row-order independent, ignores volatile fields, Excel BOM `.csv` export): https://xdswwwj.github.io/stackreceipt/tools/csv-diff-lite/
  - Prompt token & context-rot estimator + free `.md` handoff template download: https://xdswwwj.github.io/stackreceipt/tools/prompt-token-estimator/
- 12 head-to-head buyer comparisons generated from the same verified JSON: https://xdswwwj.github.io/stackreceipt/compare/
- Open JSON pricing table & benchmark scripts: https://github.com/xdswwwj/stackreceipt
  - `benchmarks/run_benchmarks.py` reproduces 25k-row CSV key-diff (9.61 ms on Apple Silicon), 2k-cue SRT shift/QA (2.70 ms), and exact Decimal prompt handoff savings (87.2% input reduction).

Happy to fix any pricing drift or add providers if anyone spots outdated tiers.
