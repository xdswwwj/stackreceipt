---
title: "Prompt Caching Architecture Receipt: Cutting Autonomous Agent Token Spend by 60–85%"
slug: prompt-caching-architecture-agent-savings
pillar: ai-coding-economics
date: "2026-12-18"
updated: "2026-12-18"
summary: "Cache an 80,000-token prefix across 20 agent calls: model $348 down to $63.20 per month, with provider TTL rules and break-even math."
verdict: "CACHE THE STABLE PREFIX"
verdict_tone: save
verdict_detail: "At Sonnet 5.5 rates, one successful prefix reuse repays a 5-minute write premium; a 1-hour write requires two successful reuses."
total_monthly: "$63.20 – $75.20/mo"
total_annual: "$758.40 – $902.40/yr"
setup_time: "45 min"
tags: ["prompt-caching", "agent-architecture", "token-costs", "api-pricing"]
tool_slug: "llm-cost-calculator"
product_cta: "next-session"
receipt:
  - label: "Stable prefix, 5-minute cache"
    value: "$63.20/mo"
  - label: "Stable prefix, 1-hour cache"
    value: "$75.20/mo"
  - label: "5-minute cache, repeated expiry"
    value: "$236.00/mo"
  - label: "Uncached baseline"
    value: "$348.00/mo"
chart:
  title: "Same agent workload, different cache behavior"
  subtitle: "USD per month; 100 loops, 20 calls per loop, Sonnet 5.5"
  unit: "$"
  bars:
    - label: "Stable 5-minute cache"
      sub: "1 prefix write + 19 reads per loop"
      value: 63.2
      display: "$63.20/mo"
      tone: best
    - label: "Stable 1-hour cache"
      sub: "1 prefix write + 19 reads per loop"
      value: 75.2
      display: "$75.20/mo"
      tone: neutral
    - label: "Repeated expiry"
      sub: "10 prefix writes + 10 reads per loop"
      value: 236
      display: "$236.00/mo"
      tone: warn
    - label: "Uncached"
      sub: "20 full-price prefix reads per loop"
      value: 348
      display: "$348.00/mo"
      tone: high
faqs:
  - q: "How many reuses repay an Anthropic cache write?"
    a: "For Sonnet 5.5, a 5-minute write needs one successful reuse: 1.25 + 0.05 is below two uncached reads. A 1-hour write needs two reuses: 2 + 0.05 + 0.05 is below three uncached reads."
  - q: "Does an 80,000-token cached prefix guarantee 85% total savings?"
    a: "No. With 20 calls, a 2,000-token changing suffix and 1,000 output tokens per call, the modeled saving is 81.8%. Increasing output to 6,500 tokens lowers it to 62.2%."
  - q: "What does repeated expiry cost in this receipt?"
    a: "Ten 5-minute prefix writes and ten reads per loop cost $236.00 per month, versus $63.20 with one write and nineteen reads. Both assume 100 loops per month."
sources:
  - label: "Anthropic API pricing"
    url: "https://platform.claude.com/docs/en/about-claude/pricing"
    checked: "2026-12-18"
  - label: "Anthropic prompt caching"
    url: "https://platform.claude.com/docs/en/build-with-claude/prompt-caching"
    checked: "2026-12-18"
  - label: "OpenAI prompt caching"
    url: "https://developers.openai.com/api/docs/guides/prompt-caching"
    checked: "2026-12-18"
  - label: "OpenAI API pricing"
    url: "https://developers.openai.com/api/docs/pricing"
    checked: "2026-12-18"
  - label: "Google implicit context caching"
    url: "https://aistudio.google.com/docs/caching"
    checked: "2026-12-18"
  - label: "Google GenerateContent explicit caching"
    url: "https://aistudio.google.com/docs/caching?generate-content=true"
    checked: "2026-12-18"
  - label: "Google Gemini API pricing"
    url: "https://aistudio.google.com/docs/pricing"
    checked: "2026-12-18"
  - label: "DeepSeek context caching"
    url: "https://api-docs.deepseek.com/guides/kv_cache/"
    checked: "2026-12-18"
  - label: "DeepSeek API pricing"
    url: "https://api-docs.deepseek.com/quick_start/pricing/"
    checked: "2026-12-18"
  - label: "LobeHub official repository"
    url: "https://github.com/lobehub/lobehub"
    checked: "2026-12-18"
---

## The receipt: $348 becomes $63.20 when the prefix survives

Prompt caching can cut autonomous-agent token spend by **60–85% when repeated input dominates the bill**. The saving depends on prefix stability, cache eligibility, retention and output volume.

This receipt models **81.8% savings** with a stable cached prefix. Repeated expiry reduces the saving to **32.2%**, even though the agent performs the same amount of work.

Deploying an agent harness makes this distinction operational. [LobeHub supports self-hosting and agent workflows](https://github.com/lobehub/lobehub); the deployment decision should include an audit of the requests leaving the harness. Hosting software locally does not remove the cost of repeatedly sending context to a model API.

All amounts below are calculated scenarios, not measured deployment results. They use the supplied pricing baseline dated December 18, 2026, with Sonnet caching rates checked against official documentation.

## Define the workload before claiming savings

The comparison holds model, call count and token quantities constant:

- **100 independent loops per month**, each making **20 model calls**.
- **80,000 stable prefix tokens** per call, including reusable instructions, tool definitions and reference material.
- **2,000 changing input tokens** per call, containing the current task state and selected observations.
- **1,000 billable output tokens** per call.
- A cold cache at the beginning of each loop.

This is a bounded-context loop. Earlier outputs are summarized or selected into the changing suffix; they do not accumulate without limit. The model caches only the stable prefix.

Sonnet 5.5 costs **$2 per million ordinary input tokens**, **$0.10 per million cache-read tokens**, and **$10 per million output tokens**. Its cache-write rates are **$2.50 per million tokens for five minutes** and **$4 for one hour**. These match the official [Anthropic pricing documentation](https://platform.claude.com/docs/en/about-claude/pricing).

| Architecture | Prefix billing per loop | Cost per loop | Monthly cost | Annual cost | Saving |
|---|---|---:|---:|---:|---:|
| Stable five-minute cache | One write, nineteen reads | $0.632 | $63.20 | $758.40 | 81.8% |
| Stable one-hour cache | One write, nineteen reads | $0.752 | $75.20 | $902.40 | 78.4% |
| Repeated five-minute expiry | Ten writes, ten reads | $2.360 | $236.00 | $2,832.00 | 32.2% |
| Uncached baseline | Twenty ordinary input charges | $3.480 | $348.00 | $4,176.00 | 0.0% |

Annual figures assume the same workload each month. The frontmatter totals describe the two stable-cache options. Prices exclude taxes, infrastructure, paid tools and batch discounts.

The stable five-minute option comprises **$20.00 in prefix writes**, **$15.20 in prefix reads**, **$8.00 in changing input**, and **$20.00 in output** each month.

## Prefix ordering is an architecture constraint

Cache reuse requires an identical eligible prefix. Equivalent meaning does not establish a cache hit.

Use this application-level ordering:

```text
Stable tool definitions
Stable system or developer instructions
Versioned reference documents
Unchanged conversation history, if retained
----- stable-prefix boundary -----
Current task state
Fresh retrieval and tool observations
Current request
```

Freeze tool ordering, document ordering, whitespace and serialization within a prefix version. Put timestamps, changing repository status and fresh observations after the stable boundary. Preserve earlier messages when extending a conversation.

For Anthropic, the effective order is **`tools` → `system` → `messages`**. Put `cache_control` on the final stable block. Longer TTL boundaries must precede shorter ones: **one-hour content before five-minute content**. Sonnet 5.5 requires at least **512 cacheable tokens**; requests allow up to **four breakpoints**, with a **20-block lookback**. A moving history breakpoint needs additional care when many blocks are appended. See [Anthropic’s cache rules](https://platform.claude.com/docs/en/build-with-claude/prompt-caching).

Treat every prefix revision as a potential cold start. Compacting a transcript can still be economical, but compare the smaller future context against the resulting rewrite cost. The [session handoff protocol](/posts/ai-session-handoff-protocol-context-rot/) addresses the separate problem of preserving useful state between sessions.

## TTL windows differ by provider and model generation

A cache lifetime is not always a guaranteed period of physical cache residency. Some providers offer minimum billing eligibility; others document best-effort retention.

| Provider and scope | Activation and boundary | Retention window | Billing consequence |
|---|---|---|---|
| Anthropic Messages API | Opt in through `cache_control` | Five minutes by default; optional one hour; hits refresh the selected lifetime | Writes cost 1.25× or 2× ordinary input; read multiplier varies by model. [Documentation](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) |
| OpenAI GPT-5 baseline and other earlier models | Implicit caching; model-dependent boundaries | `in_memory`: typically 5–10 minutes inactive, up to one hour; supported `24h`: typically around 30 minutes, up to 24 hours | No additional cache-write charge; model-specific cached-input price. [Documentation](https://developers.openai.com/api/docs/guides/prompt-caching) |
| OpenAI GPT-5.6 and later | Implicit or explicit breakpoints; 1,024 visible-token minimum | Responses API minimum windows: default 30 minutes or optional 12 hours | Writes cost 1.25× or 2.5× ordinary input. [Documentation](https://developers.openai.com/api/docs/guides/prompt-caching) |
| Google implicit caching | Automatic prefix reuse on supported models | Best effort: up to 24 hours in RAM; Gemini 4 may also retain durable entries up to 12 hours from creation | No write surcharge or storage fee on the article date. [Documentation](https://aistudio.google.com/docs/caching) |
| Google explicit caching | Create a named cache and reference it; supported Gemini 3 and 2.5 models | Default one hour; configurable TTL or expiration | Reduced input charges plus storage billing; Gemini 4 does not support explicit caching. [Documentation](https://aistudio.google.com/docs/caching?generate-content=true) |
| DeepSeek | Automatic disk caching of persisted prefix units | Best effort; unused entries usually clear within hours to days | Hit and miss rates differ; no guaranteed retention window. [Documentation](https://api-docs.deepseek.com/guides/kv_cache/) |

OpenAI’s newer models also change boundary placement. Put an explicit breakpoint at the shared prefix when suffixes vary; an implicit boundary after the complete first request may not make the shorter common prefix reusable. On GPT-6.2 and later, reusable guidance belongs in an initial developer message: top-level `instructions` are appended and billed uncached. Check the [model-specific rules](https://developers.openai.com/api/docs/guides/prompt-caching) before migrating.

Google requires **4,096 input tokens** for implicit caching on Gemini 4 and Gemini 3. Gemini 4 also reprocesses a trailing **2,050-token window** when a follow-up adds fewer than that many tokens. Consequently, an unchanged history does not imply every historical token receives the cached rate. Google has announced a Gemini 4 change for **January 12, 2027**: **1.25× write pricing** with a default minimum **five-minute** discount window. That future policy is excluded from this receipt. See [Google’s caching documentation](https://aistudio.google.com/docs/caching).

DeepSeek requires a complete match to an already persisted prefix unit. With requests `A+B`, then `A+C`, the shared `A` may only become reusable after common-prefix detection; a subsequent `A+D` can then hit. Construction takes seconds, so simultaneous cold requests should not be budgeted as guaranteed hits. See [DeepSeek’s persistence rules](https://api-docs.deepseek.com/guides/kv_cache/).

## Break-even math for an agent loop

Let:

- `P` be stable prefix tokens.
- `D` be changing input tokens per call.
- `O` be billable output tokens per call.
- `N` be calls per loop.
- `I`, `R`, and `Q` be ordinary input, cached input and output prices per million tokens.
- `w` be the cache-write multiplier.

With one prefix write and successful reuse on every later call:

```text
C_uncached = N × ((P + D) × I + O × Q) / 1,000,000

C_cached = (
    P × w × I
    + (N - 1) × P × R
    + N × (D × I + O × Q)
) / 1,000,000

saving = 1 - C_cached / C_uncached
```

For `h` successful reuses after one write, define `r = R/I`. Caching beats ordinary prefix billing when:

```text
w + h × r < 1 + h

h > (w - 1) / (1 - r)
```

Sonnet 5.5 has `r = 0.05`. A five-minute write therefore needs **one successful reuse**. A one-hour write needs **two**. These thresholds concern token charges; they assume unchanged output and changing-input costs.

TTL selection follows the expected gaps. Frequent calls that remain inside the shorter window favor the cheaper write. Longer retention becomes useful when it prevents repeated cold writes. Budget gaps using observed queue and tool execution times.

Across many requests, let `f` be the fraction of prefix accesses that hit, with all misses charged as cache writes. Average prefix cost falls below uncached billing when:

```text
f > (w - 1) / (w - r)
```

That threshold is **20.8% for five-minute Sonnet caching** and **51.3% for one-hour caching**. Crossing it establishes positive savings; reaching the headline range requires substantially stronger reuse.

## Reproduce the receipt

Run this with Python. It makes no API calls.

```python
P, D, O = 80_000, 2_000, 1_000
N, loops = 20, 100
I, R, Q = 2.0, 0.10, 10.0

def cost(writes, reads, write_multiplier):
    assert writes + reads == N
    prefix = P * (writes * write_multiplier * I + reads * R)
    changing_and_output = N * (D * I + O * Q)
    return (prefix + changing_and_output) / 1_000_000

baseline = N * ((P + D) * I + O * Q) / 1_000_000
options = [
    ("Stable 5m", cost(1, 19, 1.25)),
    ("Stable 1h", cost(1, 19, 2.00)),
    ("Repeated expiry", cost(10, 10, 1.25)),
    ("Uncached", baseline),
]

for name, per_loop in options:
    monthly = per_loop * loops
    saving = 100 * (1 - per_loop / baseline)
    print(
        f"{name}: ${monthly:.2f}/mo; "
        f"${monthly * 12:.2f}/yr; saving {saving:.1f}%"
    )
```

For an append-only conversation with growing history, replace the fixed quantities with actual per-request usage:

```text
Total token cost =
Σ[(ordinary_input × I
   + cache_write_tokens × write_rate
   + cache_read_tokens × R
   + billable_output × Q) / 1,000,000]
+ applicable cache storage charges
```

Keep token categories mutually exclusive. Split writes by TTL when their prices differ.

## When the 60–85% claim holds

In the stable five-minute scenario, caching removes **$2.848 per loop** from the input bill. Output remains chargeable.

Holding everything else constant:

| Billable output per call | Uncached cost per loop | Cached cost per loop | Saving |
|---:|---:|---:|---:|
| 500 tokens | $3.380 | $0.532 | 84.3% |
| 1,000 tokens | $3.480 | $0.632 | 81.8% |
| 6,500 tokens | $4.580 | $1.732 | 62.2% |

The headline describes this input-heavy operating range. It is not a universal provider discount or a guaranteed result for output-heavy agents.

Allocate the frontmatter’s **45 minutes as a setup estimate** for separating the stable prefix, configuring eligible caching and adding billing telemetry. Record prefix version, model, inter-call gap, writes, reads, ordinary input and billable output. Reconcile calculated charges against provider usage records.

Use the [LLM API pricing receipt](/posts/llm-api-pricing-receipt-2026/) when changing models. For work that resumes after cache expiry, a compact [Next Session handoff](/go/buy-next-session/) can preserve decisions and pending actions while reducing the context that must be loaded again.
