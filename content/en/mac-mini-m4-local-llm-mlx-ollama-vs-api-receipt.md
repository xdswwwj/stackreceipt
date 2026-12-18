---
title: "Running Local LLMs (MLX / Ollama) on a 16 GB Mac mini M4 vs Economy Cloud APIs: Calculated Costs & Illustrative Queue Behavior"
slug: mac-mini-m4-local-llm-mlx-ollama-vs-api-receipt
pillar: local-automation
date: "2026-12-17"
updated: "2026-12-18"
summary: "A 16 GB Mac mini M4 costs $18.37/month amortized versus $3.00 for Haiku at 10,000 extraction jobs. See memory limits and queue math."
verdict: "Privacy local, API value"
verdict_tone: hybrid
verdict_detail: "Under the stated rounded budget, local ownership beats Haiku above 61,234 jobs/month at 2,000 input and 200 output tokens each, provided local capacity and quality suffice."
total_monthly: "$3.00 – $18.37/mo"
total_annual: "$36.00 – $220.44/yr"
setup_time: "45 min"
tags: ["mac-mini-m4", "local-llm", "mlx", "ollama"]
tool_slug: "selfhost-vs-vps"
product_cta: "next-session"
receipt:
  - label: "Mac hardware allocation: $599 over 36 months"
    value: "$16.64/mo"
  - label: "Electricity: assumed 12 W, 720 hours, $0.20/kWh"
    value: "$1.73/mo"
  - label: "Local ownership total"
    value: "$18.37/mo"
  - label: "Haiku 5.5: 10,000 extraction jobs"
    value: "$3.00/mo"
  - label: "DeepSeek V4.1 Flash off-peak: same workload"
    value: "$4.20/mo"
  - label: "DeepSeek V4.1 Flash peak: same workload"
    value: "$8.40/mo"
chart:
  title: "Monthly cost for 10,000 extraction jobs"
  subtitle: "2,000 input + 200 output tokens/job; local includes amortization and assumed electricity"
  unit: "$"
  bars:
    - label: "Claude Haiku 5.5"
      sub: "Standard uncached text pricing"
      value: 3
      display: "$3.00/mo"
      tone: best
    - label: "DeepSeek Flash off-peak"
      sub: "All requests at off-peak rates"
      value: 4.2
      display: "$4.20/mo"
      tone: neutral
    - label: "DeepSeek Flash peak"
      sub: "All requests at peak rates"
      value: 8.4
      display: "$8.40/mo"
      tone: warn
    - label: "Mac mini M4 local"
      sub: "$599 over 36 months plus electricity"
      value: 18.37
      display: "$18.37/mo"
      tone: high
faqs:
  - q: "Does buying a Mac mini save money at 10,000 extraction jobs per month?"
    a: "Under this budget, local ownership costs $18.37/month versus $3.00 for Haiku. The rounded ownership break-even is 61,234 jobs/month, subject to local throughput and equivalent task quality."
  - q: "What happens when five requests reach four occupied local inference slots?"
    a: "With queue capacity available, the fifth waits. In an illustrative fixed-service model with four slots and 20 seconds per request, it starts after 20 seconds and finishes after 40 seconds; these are assumptions, not M4 measurements."
  - q: "What if the 16 GB Mac mini is already owned?"
    a: "If its purchase cost is sunk and the full assumed electricity budget is charged to inference, incremental cost is $1.73/month. At 10,000 jobs, that saves $1.27 against the $3.00 Haiku bill before maintenance and labor."
sources:
  - label: "Anthropic official model pricing"
    url: "https://platform.claude.com/docs/en/about-claude/pricing"
    checked: "2026-12-18"
  - label: "DeepSeek official models and pricing"
    url: "https://api-docs.deepseek.com/quick_start/pricing/"
    checked: "2026-12-18"
  - label: "Apple Mac mini M4 launch pricing"
    url: "https://www.apple.com/newsroom/2024/10/apples-new-mac-mini-is-more-mighty-more-mini-and-built-for-apple-intelligence/"
    checked: "2026-12-18"
  - label: "Apple Mac mini 2024 technical specifications"
    url: "https://support.apple.com/en-us/121555"
    checked: "2026-12-18"
  - label: "MLX LM official repository"
    url: "https://github.com/ml-explore/mlx-lm"
    checked: "2026-12-18"
  - label: "Ollama local FAQ and concurrency configuration"
    url: "https://docs.ollama.com/faq"
    checked: "2026-12-18"
  - label: "Ollama generation API and timing fields"
    url: "https://docs.ollama.com/api/generate"
    checked: "2026-12-18"
---

## The receipt: local privacy has value; cheap tokens change the purchase decision

A 16 GB Mac mini M4 can be a useful private extraction appliance. Buying one solely to replace economy API calls is harder to justify.

For the workload below, local ownership costs **$18.37 per month**, including hardware allocation and assumed electricity. Claude Haiku costs **$3.00**. DeepSeek Flash costs **$4.20 off-peak** or **$8.40 at peak rates**.

These are calculated budgets, not hardware benchmark results. They establish the financial hurdle; they do not establish equivalent accuracy or response time.

Pricing was checked on **2026-12-18**, matching the supplied pricing baseline. The hardware calculation uses the M4’s historical **$599 US launch price**, documented by [Apple’s launch announcement](https://www.apple.com/newsroom/2024/10/apples-new-mac-mini-is-more-mighty-more-mini-and-built-for-apple-intelligence/). Substitute an actual purchase quote before making a buying decision.

## Define the workload before comparing bills

The comparison assumes **10,000 successful text extraction jobs per month**, each consuming:

- **2,000 input tokens**, including instructions and extracted document text.
- **200 output tokens**, containing structured fields.
- No paid tools, cache discounts, batch discounts, retries, or additional reasoning tokens.

That produces **20 million input tokens and 2 million output tokens monthly**. Equal token counts are an accounting normalization: different tokenizers can produce different bills for identical documents.

Haiku’s applicable standard rates are **$0.10 per million input tokens** and **$0.50 per million output tokens**. This workload stays below its documented long-prompt pricing boundary. [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing).

DeepSeek Flash charges **$0.15 input / $0.60 output** per million tokens off-peak, versus **$0.30 / $1.20** at peak. Its off-peak schedule is provider-defined; the rows below represent workloads entirely billed in the specified window. [DeepSeek pricing](https://api-docs.deepseek.com/quick_start/pricing/).

| Option | Monthly cost | Annualized cost | Main constraint |
|---|---:|---:|---|
| Claude Haiku 5.5 | $3.00 | $36.00 | External processing; account limits |
| DeepSeek V4.1 Flash, off-peak | $4.20 | $50.40 | External processing; scheduling |
| DeepSeek V4.1 Flash, peak | $8.40 | $100.80 | External processing; account limits |
| Mac mini M4, MLX or Ollama | $18.37 | $220.44 | Shared memory, throughput, maintenance |

The API rows cover text inference after OCR. They exclude image-token charges and paid OCR services. The local row likewise excludes any separately purchased OCR software.

## What the local ownership number includes

The local budget spreads **$599 across 36 months**, with no resale credit. It assumes **12 W average wall power for 720 hours per month**, billed at **$0.20/kWh**.

The power figure is a scenario assumption from the supplied baseline, not a measured MLX or Ollama result. Actual consumption depends on utilization, model, peripherals, and sleep behavior.

Each monthly component is rounded to cents before summing. Annualized figures multiply those displayed monthly budgets by twelve.

```python
from decimal import Decimal, ROUND_HALF_UP

def cents(value):
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

jobs = Decimal(10_000)
input_m = jobs * 2_000 / 1_000_000
output_m = jobs * 200 / 1_000_000

hardware = cents(Decimal(599) / 36)
electricity = cents(Decimal(12) / 1_000 * 720 * Decimal("0.20"))
local = hardware + electricity

options = {
    "Haiku": input_m * Decimal("0.10") + output_m * Decimal("0.50"),
    "DeepSeek off-peak": input_m * Decimal("0.15") + output_m * Decimal("0.60"),
    "DeepSeek peak": input_m * Decimal("0.30") + output_m * Decimal("1.20"),
    "Local ownership": local,
}

for name, monthly in options.items():
    print(f"{name}: ${monthly:.2f}/month, ${monthly * 12:.2f}/year")

per_job = options["Haiku"] / jobs
threshold = int(local // per_job) + 1
print(f"Local becomes cheaper than Haiku at {threshold:,} jobs/month")
```

Hardware allocation is **$16.64/month** and electricity is **$1.73/month**. The **$220.44 annualized ownership figure is not first-year cash spending**: purchasing the machine and paying the rounded electricity budget requires **$619.76 during the first year**.

Taxes, accessories, repairs, financing, and operator time are excluded. The **45-minute setup field is a planning allowance**, excluding downloads and task evaluation.

## Break-even depends on ownership, utilization, and accepted results

The rounded ownership budget becomes cheaper than Haiku at **61,234 jobs per month** under this exact token mix.

That threshold assumes the local model can finish the workload within the same electricity budget and deliver acceptable results. Neither condition follows from having enough RAM.

If the Mac is already owned and its purchase cost is sunk, charging the full assumed electricity budget to inference gives **$1.73/month**. At the reference workload, the saving against Haiku is **$1.27/month** before maintenance or labor. If the machine would already be running, measure the incremental electricity attributable to inference.

Evaluate **cost per accepted extraction**. A lower token bill loses its advantage when missing fields, incorrect totals, retries, or manual correction consume the savings.

For the broader purchasing decision, see the [Mac mini versus cloud VPS receipt](/posts/mac-mini-m4-vs-cloud-vps-ai-agents/).

## What actually fits in 16 GB

Apple specifies **16 GB unified memory**, **256 GB storage**, and **120 GB/s memory bandwidth** for the base M4 configuration. Unified memory serves the operating system, applications, and inference workload together. [Apple’s model-specific specifications](https://support.apple.com/en-us/121555).

Raw quantized weight storage follows:

```text
weight_bytes ≈ parameter_count × bits_per_weight / 8
```

At **4 bits**, an **8-billion-parameter** model has approximately **4 GB** of raw weights in decimal units. A **32-billion-parameter** model already requires approximately **16 GB** before quantization metadata, runtime buffers, activations, or attention caches.

Consequently, fitting a model file is insufficient evidence that it can serve long prompts or concurrent users. Short-context models around **3–8 billion parameters** are sensible starting candidates for evaluation, rather than a guarantee of accuracy or capacity.

For conventional attention, KV-cache memory grows with sequence length and concurrent sequences. Weight quantization alone does not remove that growth.

## MLX versus Ollama: compare the actual execution path

MLX LM exposes Python and command-line generation, quantization, batching examples, and cache controls for Apple silicon. It suits workflows that need direct control over inference and preprocessing. [Official MLX LM repository](https://github.com/ml-explore/mlx-lm).

Ollama provides model management and an HTTP serving interface. Its current documentation also discusses an MLX backend, so “MLX versus Ollama” is not necessarily a comparison between mutually exclusive execution engines. [Ollama documentation](https://docs.ollama.com/faq).

A defensible speed comparison records the model revision, quantization, backend, prompt length, output length, cache state, and concurrency. No measured M4 tokens-per-second result is claimed here.

Measure:

- Time to first token and full completion time.
- Prompt-processing and generation throughput separately.
- Cold loading versus warm execution.
- Tail latency during bursts.
- Accepted extractions per unit of wall time.

Ollama’s generation API returns token counts and timing fields. Decode throughput can be calculated as `eval_count / eval_duration × 1e9`, because the duration is reported in nanoseconds. That excludes other contributors to user-visible latency. [Generation API reference](https://docs.ollama.com/api/generate).

Economy APIs win this receipt on acquisition cost and modest-volume billing. A speed winner requires workload-specific measurements.

## What happens when five requests hit a four-slot local server?

Assume a resident model has **four usable inference slots**. With queue capacity available, the fifth request waits for admission. Ollama documents configurable parallelism and queues; overload beyond queue capacity produces an HTTP **503** response. Four slots are an explicit scenario, not a universal default. [Ollama concurrency documentation](https://docs.ollama.com/faq).

Consider an illustrative fixed-service model:

| Request group | Starts after arrival | Completes after arrival |
|---|---:|---:|
| First four requests | 0 seconds | 20 seconds |
| Fifth request | 20 seconds | 40 seconds |

This assumes each admitted request takes **20 seconds**, including under concurrency. It is queue arithmetic, not a Mac mini benchmark.

Under those assumptions, saturated capacity is:

```text
4 requests / 20 seconds = 0.2 requests/second = 12 requests/minute
```

Real concurrent requests share compute and memory bandwidth. Increasing parallelism can lengthen service time and increase cache memory. A larger queue absorbs bursts; it does not increase processing capacity.

Keep client deadlines, bounded retries, and admission limits aligned. Otherwise, timed-out clients can retry while their original requests still consume capacity.

## Where local extraction earns its place

Local inference is compelling when document contents must remain on the device. A zero-egress workflow requires a local OCR engine, local model files, local validation, and controlled storage. A text-only LLM does not perform image OCR merely because it runs locally.

Download dependencies beforehand, verify offline operation, and prevent document contents from reaching cloud fallbacks, remote logs, or synced folders. Validate extracted fields against schemas and arithmetic rules before accepting them.

For that workflow, privacy and offline availability can justify ownership even when API tokens are cheaper. The [offline browser workflow guide](/posts/offline-browser-workflows-csv-srt-sku-privacy/) covers adjacent document-handling patterns.

Use economy APIs for permitted external processing and low-volume overflow. Keep restricted documents local. Buy the Mac when its privacy, availability, or other computing work justifies the purchase; use the **61,234-job monthly threshold** as a conditional budget test, then verify throughput and extraction quality before committing.
