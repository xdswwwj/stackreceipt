---
title: "LLM API Pricing Receipt (Dec 2026): Claude 5.5 vs Gemini 4 vs GPT-5 vs DeepSeek V4"
slug: llm-api-pricing-receipt-2026
pillar: ai-coding-economics
date: "2026-12-18"
updated: "2026-12-18"
summary: "Itemized per-million-token math across Anthropic, Google, OpenAI, and DeepSeek—plus how prompt caching and hybrid routing cut autonomous agent bills by over 65%."
verdict: "ROUTE + CACHE"
verdict_tone: save
verdict_detail: "Use economy models (Claude Haiku 5.5 / DeepSeek V4.1 Flash) for triage and keep 70%+ cached prefixes before invoking frontier models."
total_monthly: "$12.69 – $149.40/mo"
total_annual: "$152 – $1,793/yr"
setup_time: "20 min"
tags: ["llm-pricing", "claude", "gemini", "openai", "deepseek", "prompt-caching"]
tool_slug: llm-cost-calculator
product_cta: next-session
receipt:
  - label: "Workload Baseline"
    value: "150 calls/day · 6k in / 900 out"
  - label: "DeepSeek V4.1 Flash (Off-Peak, 70% cache)"
    value: "$3.70/mo"
  - label: "Claude Haiku 5.5 (70% cache)"
    value: "$3.02/mo"
  - label: "Gemini 3.8 Flash (70% cache)"
    value: "$22.68/mo"
  - label: "Claude Sonnet 5.5 (70% cache)"
    value: "$58.59/mo"
  - label: "Claude Sonnet 5.5 (0% cache)"
    value: "$94.50/mo"
  - label: "Claude Opus 5.5 / Gemini 4 Carbon (70% cache)"
    value: "$117.18/mo"
chart:
  title: "Monthly API Bill at 150 Calls/Day (6,000 Input / 900 Output, 70% Cache Hit)"
  subtitle: "27M input tokens + 4.05M output tokens per 30-day month · Verified Dec 2026 official rates"
  unit: "$"
  bars:
    - label: "Claude Haiku 5.5"
      sub: "$0.10 in / $0.01 cache / $0.50 out"
      value: 3.02
      display: "$3.02/mo"
      tone: best
    - label: "DeepSeek V4.1 Flash (Off-Peak)"
      sub: "$0.15 in / $0.003 cache / $0.60 out"
      value: 3.70
      display: "$3.70/mo"
      tone: best
    - label: "Gemini 3.8 Flash"
      sub: "$0.75 in / $0.075 cache / $3.75 out"
      value: 22.68
      display: "$22.68/mo"
      tone: best
    - label: "Claude Sonnet 5.5 (70% cache)"
      sub: "$2.00 in / $0.10 cache / $10.00 out"
      value: 58.59
      display: "$58.59/mo"
      tone: warn
    - label: "Claude Sonnet 5.5 (No cache)"
      sub: "Unoptimized prefix penalty (+$35.91)"
      value: 94.50
      display: "$94.50/mo"
      tone: high
    - label: "Opus 5.5 / Gemini 4 Carbon"
      sub: "$4.00 in / $0.20 cache / $20.00 out"
      value: 117.18
      display: "$117.18/mo"
      tone: high
faqs:
  - q: "Why does prompt caching save more than switching from Sonnet to a cheaper uncached model?"
    a: "In multi-turn coding and agent loops, 80%–90% of tokens are input context (system instructions, tool schemas, file excerpts). Caching drops Claude Sonnet 5.5 input from $2.00/M to $0.10/M (95% cheaper on cached reads), turning a $94.50/mo bill into $58.59/mo without reducing reasoning quality."
  - q: "When does Batch API 50% discounting make sense?"
    a: "Batch API works best for asynchronous jobs that tolerate up to 24-hour completion—such as overnight documentation audits, translation queues, dataset tagging, or nightly evaluation harnesses. Interactive coding and live user chat cannot wait for batch windows."
  - q: "At what monthly spend should a solo developer choose a fixed subscription over API billing?"
    a: "If your interactive coding workload exceeds $20/mo in direct API spend on frontier models, a $20/mo Claude Pro or ChatGPT Plus subscription—or $100/mo Max/Pro for daily heavy use—usually delivers significantly higher token-per-dollar value than raw pay-as-you-go API calls."
sources:
  - label: "Anthropic Claude API Official Pricing"
    url: "https://platform.claude.com/docs/en/about-claude/pricing"
    checked: "2026-12-18"
  - label: "Google Gemini API Official Pricing"
    url: "https://aistudio.google.com/docs/pricing"
    checked: "2026-12-18"
  - label: "OpenAI API Official Pricing"
    url: "https://openai.com/api/pricing/"
    checked: "2026-12-18"
  - label: "DeepSeek API Official Pricing"
    url: "https://api-docs.deepseek.com/quick_start/pricing/"
    checked: "2026-12-18"
---

## The Problem With Headline Per-Token Tables

Headline API pricing tables almost always mislead builders because they show **uncached 1M-token list prices** in isolation. Real autonomous agents, coding workflows, and retrieval pipelines do not have a 1:1 input-to-output ratio. They send **5,000 to 20,000 input tokens** of system instructions, tool schemas, and repository state to generate **400 to 1,200 output tokens**.

Because output tokens cost **4x to 8x more** than input tokens—and cached input reads drop by **90% to 98%**—two developers running the exact same model at the exact same daily request count can end up with invoices that differ by more than 3x.

## Verified Official Rate Sheet (December 2026)

All rates below are in USD per 1 million tokens from official provider documentation (verified `2026-12-18`).

| Provider & Model | Tier | Standard Input | Cached Input | Output | Batch Discount | Official Pricing |
| --- | --- | --- | --- | --- | --- | --- |
| **Claude Haiku 5.5** | Economy | $0.10 | $0.01 | $0.50 | 50% | [Anthropic Docs](/go/claude-pricing/) |
| **Claude Sonnet 5.5** | Balanced | $2.00 | $0.10 | $10.00 | 50% | [Anthropic Docs](/go/claude-pricing/) |
| **Claude Opus 5.5** | Frontier | $4.00 | $0.20 | $20.00 | 50% | [Anthropic Docs](/go/claude-pricing/) |
| **Gemini 3.1 Flash-Lite** | Economy | $0.25 | $0.025 | $1.50 | 50% | [Google AI Studio](/go/gemini-pricing/) |
| **Gemini 3.8 Flash** | Balanced | $0.75 | $0.075 | $3.75 | 50% | [Google AI Studio](/go/gemini-pricing/) |
| **Gemini 4 Hydrogen** | Balanced | $1.50 | $0.15 | $7.50 | 50% | [Google AI Studio](/go/gemini-pricing/) |
| **Gemini 4 Carbon** | Frontier | $4.00 | $0.20 | $20.00 | 50% | [Google AI Studio](/go/gemini-pricing/) |
| **GPT-5 (Baseline)** | Balanced | $1.25 | $0.125 | $10.00 | 50% | [OpenAI Pricing](/go/openai-pricing/) |
| **GPT-5 Pro** | Frontier | $2.50 | $0.25 | $15.00 | 50% | [OpenAI Pricing](/go/openai-pricing/) |
| **DeepSeek V4.1 Flash (Peak)** | Economy | $0.30 | $0.006 | $1.20 | 50% | [DeepSeek Docs](/go/deepseek-pricing/) |
| **DeepSeek V4.1 Flash (Off-Peak)** | Economy | $0.15 | $0.003 | $0.60 | Off-Peak 50% | [DeepSeek Docs](/go/deepseek-pricing/) |
| **DeepSeek V4 Pro (Peak)** | Balanced | $1.32 | $0.044 | $3.96 | 50% | [DeepSeek Docs](/go/deepseek-pricing/) |

## Exact Monthly Math: Solo Agent Baseline

Take a realistic solo-builder agent workload: **150 requests per day** (4,500 calls/month), averaging **6,000 input tokens** (27.0M input tokens/month) and **900 output tokens** (4.05M output tokens/month).

With a **70% prompt cache hit rate** (8.1M uncached input tokens + 18.9M cached input tokens):

- **Claude Haiku 5.5**: `(8.1 × $0.10) + (18.9 × $0.01) + (4.05 × $0.50)` = `$0.81 + $0.19 + $2.03` = **$3.02/mo**
- **DeepSeek V4.1 Flash (Off-Peak)**: `(8.1 × $0.15) + (18.9 × $0.003) + (4.05 × $0.60)` = `$1.22 + $0.06 + $2.43` = **$3.70/mo**
- **Gemini 3.8 Flash**: `(8.1 × $0.75) + (18.9 × $0.075) + (4.05 × $3.75)` = `$6.08 + $1.42 + $15.19` = **$22.68/mo**
- **Claude Sonnet 5.5 (70% cache)**: `(8.1 × $2.00) + (18.9 × $0.10) + (4.05 × $10.00)` = `$16.20 + $1.89 + $40.50` = **$58.59/mo**
- **Claude Sonnet 5.5 (0% cache)**: `(27.0 × $2.00) + (4.05 × $10.00)` = `$54.00 + $40.50` = **$94.50/mo**
- **Claude Opus 5.5 / Gemini 4 Carbon (70% cache)**: `(8.1 × $4.00) + (18.9 × $0.20) + (4.05 × $20.00)` = `$32.40 + $3.78 + $81.00` = **$117.18/mo**

Notice two non-obvious conclusions from those exact numbers:

1. **Output tokens dominate once caching works.** On Claude Sonnet 5.5 at 70% cache hit, output tokens account for **$40.50 of the $58.59 bill (69%)**. Trimming verbose chain-of-thought or unnecessary markdown boilerplate saves more than obsessing over input length.
2. **Broken cache prefixes are an invisible tax.** Inserting a dynamic timestamp (`Current time: 14:23:09`) at line 1 of your system prompt invalidates the entire prefix cache on every turn—silently raising a Sonnet 5.5 agent bill by **+$35.91/month (+61%)**.

## How Hybrid Routing Cuts Agent Costs by 70%+

Instead of sending all 150 daily calls to one frontier model, split traffic by task complexity:

```python
# Minimal deterministic router pattern (zero framework overhead)
def select_model(task_kind: str) -> str:
    if task_kind in {"classify", "extract_json", "lint_check", "summarize_diff"}:
        return "claude-haiku-5-5"      # $0.10 / $0.50 per M
    if task_kind in {"draft_article", "refactor_module", "write_tests"}:
        return "claude-sonnet-5-5"     # $2.00 / $10.00 per M
    return "claude-opus-5-5"           # Escalate only on architecture/final audit
```

If **70% of calls** run on Claude Haiku 5.5 ($2.11), **25%** on Sonnet 5.5 ($14.65), and **5%** on Opus 5.5 ($5.86), the blended monthly receipt drops from **$117.18/mo** (all-Opus) or **$58.59/mo** (all-Sonnet) down to **$22.62/mo**—while still reserving frontier reasoning for high-stakes decisions.

## Four Production Cost Traps to Audit Before Deploying

1. **Dynamic timestamps inside system prompts**: Move volatile dates, session IDs, and user state to the *end* of the prompt or inside the latest user message so the static prefix stays cacheable.
2. **Unbounded retry loops on malformed JSON**: A broken parser retrying a frontier model 5 times per cron run silently multiplies output spend by 5x. Cap retries at 1 and downgrade repair steps to an economy model.
3. **Ignoring off-peak / batch windows for scheduled jobs**: Nightly summarization, taxonomy tagging, and translation pipelines gain an instant 50% discount on Batch APIs or DeepSeek off-peak windows with zero accuracy trade-off.
4. **Paying raw API rates for interactive desktop coding**: Interactive developer coding typically burns 20M–80M tokens/month. Compare your interactive usage against fixed coding plans in our [AI Coding Subscriptions Cost Receipt](/posts/ai-coding-subscriptions-cost-breakdown/).

## Plug In Your Own Numbers

Use the live calculator below to model your exact daily request volume, input/output token profile, cache hit rate, and currency (USD or KRW).
