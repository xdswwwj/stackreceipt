---
title: "Self-Hosted n8n vs n8n Cloud vs Make.com: 50,000 Monthly Operations Cost Receipt"
slug: n8n-self-hosted-vs-make-vs-zapier-cost-receipt
pillar: local-automation
date: "2026-12-18"
updated: "2026-12-18"
summary: "Compare 50,000 monthly operations: $6 VPS, $18.37 amortized Mac mini, $60 n8n Cloud, and a $52.95 Make budget, with billing-unit caveats."
verdict: "SELF-HOST WITH UPKEEP"
verdict_tone: save
verdict_detail: "A $6 VPS crosses the linear Make budget at 5,666 standard operations per month before upkeep; actual subscription tiers are discrete."
total_monthly: "$1.73 – $60.00/mo"
total_annual: "$20.76 – $720.00/yr"
setup_time: "60–120 min"
tags: ["n8n", "make", "self-hosting", "automation-cost"]
tool_slug: "selfhost-vs-vps"
product_cta: ""
receipt:
  - label: "Existing Mac mini: modeled electricity only"
    value: "$1.73/mo"
  - label: "Hetzner VPS: editorial infrastructure allowance"
    value: "$6.00/mo"
  - label: "Purchased Mac mini: depreciation plus electricity"
    value: "$18.37/mo"
  - label: "Make Core: linear baseline estimate, not a tier quote"
    value: "$52.95/mo"
  - label: "n8n Cloud Pro: editorial USD baseline"
    value: "$60.00/mo"
chart:
  title: "Modeled monthly cost for equivalent workflow work"
  subtitle: "10,000 runs × 5 standard module operations; excludes upkeep, tax, backup services, and external APIs"
  unit: "$"
  bars:
    - label: "Existing Mac mini"
      sub: "Electricity only; hardware already owned"
      value: 1.73
      display: "$1.73/mo"
      tone: best
    - label: "Hetzner VPS"
      sub: "Community Edition; infrastructure allowance"
      value: 6
      display: "$6.00/mo"
      tone: best
    - label: "Purchased Mac mini"
      sub: "Hardware over 36 months plus electricity"
      value: 18.37
      display: "$18.37/mo"
      tone: neutral
    - label: "Make Core model"
      sub: "50,000 standard credits; linear estimate"
      value: 52.95
      display: "$52.95/mo"
      tone: warn
    - label: "n8n Cloud Pro model"
      sub: "10,000 executions; editorial USD baseline"
      value: 60
      display: "$60.00/mo"
      tone: high
faqs:
  - q: "Does 50,000 Make operations require 50,000 n8n executions?"
    a: "No. This workload uses 10,000 workflow runs with 5 standard billable Make module operations per run, producing 50,000 Make credits versus 10,000 n8n executions."
  - q: "How much maintenance can the $6 VPS absorb before losing its modeled savings?"
    a: "At this workload, it has $46.95 per month of headroom against the $52.95 Make estimate and $54.00 against the $60.00 n8n Cloud baseline, before other infrastructure costs."
  - q: "Should I buy a $599 Mac mini to replace the $6 VPS?"
    a: "Not for this workload's hosting savings alone. The Mac costs $18.37 per month over 36 months including modeled electricity, versus the $6.00 VPS allowance."
sources:
  - label: "n8n official pricing"
    url: "https://n8n.io/pricing/"
    checked: "2026-12-18"
  - label: "Make official pricing"
    url: "https://www.make.com/pricing"
    checked: "2026-12-18"
  - label: "Make credit consumption documentation"
    url: "https://help.make.com/how-features-use-credits"
    checked: "2026-12-18"
  - label: "Hetzner Cloud official product and pricing page"
    url: "https://www.hetzner.com/cloud/"
    checked: "2026-12-18"
  - label: "Apple Mac mini technical specifications"
    url: "https://www.apple.com/mac-mini/specs/"
    checked: "2026-12-18"
  - label: "n8n official Docker installation documentation"
    url: "https://docs.n8n.io/hosting/installation/docker/"
    checked: "2026-12-18"
  - label: "n8n Community License FAQ"
    url: "https://github.com/n8n-io/n8n-docs/blob/main/docs/n8n-community-license/license-faq.md"
    checked: "2026-12-18"
  - label: "Zapier official task accounting"
    url: "https://help.zapier.com/hc/en-us/articles/8496196837261-How-is-task-usage-measured-in-Zapier"
    checked: "2026-12-18"
---

## The receipt starts with equivalent work

For the workload defined here, self-hosted n8n has the lowest modeled infrastructure expense. An existing Mac mini needs a **$1.73 monthly electricity allowance**; a dedicated Hetzner VPS receives a **$6.00 monthly allowance**. Buying a Mac mini specifically for this job raises its modeled monthly cost to **$18.37**.

The comparison requires a precise denominator: **10,000 workflow runs per month, each performing five standard billable Make module operations**. That produces **50,000 Make operations**, represented here as **50,000 standard credits**, versus **10,000 n8n workflow executions**.

n8n prices its hosted service by workflow execution, regardless of the number of steps. Make generally charges standard modules by operation, with exceptions for particular modules and features. These billing units are not interchangeable. See [n8n’s pricing](https://n8n.io/pricing/) and [Make’s credit documentation](https://help.make.com/how-features-use-credits).

## Price verification: distinguish assumptions from checkout quotes

All dollar totals below use StackReceipt’s editorial modeling baseline dated December 18, 2026:

- Hetzner infrastructure allowance: **$6.00 per month**.
- n8n Cloud Pro allowance: **$60.00 per month** for **10,000 executions**.
- Make Core calculation rate: **$10.59 per 10,000 standard operations**.
- Mac mini purchase assumption: **$599**, allocated over **36 months**.

**These are modeling inputs, not verified current checkout offers.** Live verification exposed differences: the retrieved n8n page displayed Pro at **€50 per month billed annually**, while Make displayed Core at **$12 per month** with **10,000 credits** selected. The Make baseline therefore does not match that displayed offer. [n8n pricing](https://n8n.io/pricing/), [Make pricing](https://www.make.com/pricing).

The **$52.95 Make figure is a linear extrapolation** of the editorial rate. It is not a verified price for a purchasable package containing **50,000 credits**. Actual package pricing, billing commitment, currency, and tax can change the comparison.

Likewise, the **$6.00 VPS figure is an infrastructure budget**, not a checkout quote for a particular region, address configuration, or backup selection. Hetzner’s page requires location and currency choices; its retrieved text did not establish that exact package price. [Hetzner Cloud](https://www.hetzner.com/cloud/).

## Monthly comparison for 50,000 standard operations

The workload assumes a single data bundle follows a straight path through each run. It excludes additional runs, retries, branching, and downstream multiplication of bundles.

| Deployment | Billing or cost basis | Modeled monthly cost | Annualized cost |
|---|---|---:|---:|
| Existing Mac mini running Docker | Electricity only; existing hardware treated as sunk cost | $1.73 | $20.76 |
| n8n Community Edition on Hetzner | Infrastructure allowance; no execution charge modeled | $6.00 | $72.00 |
| Purchased Mac mini running Docker | Hardware allocated over 36 months plus electricity | $18.37 | $220.44 |
| Make Core model | 50,000 ÷ 10,000 × $10.59; linear estimate | $52.95 | $635.40 |
| n8n Cloud Pro model | Editorial allowance for 10,000 executions | $60.00 | $720.00 |

These rows are alternatives, so they must not be added together. Annual figures multiply the rounded monthly budget by **12**; they do not represent annual subscription discounts.

The Mac model assumes **12 W average wall power**, **720 powered hours per month**, and electricity at **$0.20/kWh**. These are declared scenario assumptions, not measured consumption or a Korean electricity tariff. Apple’s specifications provide hardware context; actual wall consumption depends on the workload and attached equipment. [Apple specifications](https://www.apple.com/mac-mini/specs/).

For an already-running shared machine, incremental electricity could differ substantially. For a new purchase, the monthly allocation also conceals the immediate **$599 cash outlay**.

## Recalculate the receipt

This runnable Python command reproduces the table and the theoretical Make crossover. It requires no third-party packages.

```bash
python3 - <<'PY'
from decimal import Decimal as D
from math import ceil

runs = 10_000
operations_per_run = 5
operations = runs * operations_per_run

make_rate = D("10.59") / D(10_000)
vps = D("6.00")
cloud = D("60.00")

power_raw = D(12) / D(1000) * D(720) * D("0.20")
money = lambda value: value.quantize(D("0.01"))

costs = {
    "Existing Mac mini": money(power_raw),
    "Hetzner VPS allowance": vps,
    "Purchased Mac mini": money(D(599) / D(36) + power_raw),
    "Make linear estimate": money(D(operations) * make_rate),
    "n8n Cloud baseline": cloud,
}

print(f"{runs:,} runs; {operations:,} standard operations")
for name, monthly in costs.items():
    print(f"{name}: ${monthly}/mo; ${money(monthly * 12)}/yr")

print("VPS / Make linear crossover:", ceil(vps / make_rate), "ops")
PY
```

The code models cost. It does not establish throughput, memory requirements, or service availability.

## Break-even volume includes an operator

Against the linear Make model, the infrastructure-only crossover is:

```text
Make modeled monthly cost = operations × ($10.59 / 10,000)

Crossover operations
= ceil($6.00 / ($10.59 / 10,000))
= 5,666 operations/month

With monthly upkeep:
Crossover operations
= ceil(($6.00 + upkeep cost) / ($10.59 / 10,000))
```

This is a mathematical intersection, not a subscription switching threshold. Real plans have minimum prices, included allowances, and discrete tiers.

At **50,000 operations**, the VPS saves **$46.95 per month** against the Make estimate and **$54.00** against the n8n Cloud baseline. Those amounts are the available budget for extra administration and infrastructure before the modeled savings disappear.

For example, **0.5 hours of monthly upkeep at $30/hour** adds **$15.00**, making the VPS total **$21.00 per month**. Its theoretical Make crossover then rises to **19,831 operations per month**.

Buying the Mac does not beat the VPS on this cost model: **$18.37 exceeds $6.00**. Hardware ownership becomes more attractive when the machine also provides useful local services. Evaluate that shared allocation separately using the [Mac mini versus cloud VPS receipt](/posts/mac-mini-m4-vs-cloud-vps-ai-agents/).

## Architecture changes the bill

In Make, an action processing multiple bundles can execute repeatedly. Consequently, a visually small scenario can consume substantially more credits than its module count suggests. AI features can use dynamic credits, and Make Code has separate consumption rules. The simple standard-operation model above excludes those cases. [Make credit consumption](https://help.make.com/how-features-use-credits).

For n8n Cloud, this scenario uses the entire modeled **10,000-execution allowance**. Additional billable executions require a fresh tier calculation. More nodes inside an execution do not, by themselves, multiply the execution count. [n8n pricing](https://n8n.io/pricing/).

For self-hosting, avoiding an execution charge does not create unlimited compute. Execution duration, concurrent work, retained execution data, database writes, and payload size determine resource demand. The VPS allowance is not a capacity guarantee.

Docker also leaves operational ownership with the user. Persist application data and encryption material, verify backups through restoration, manage updates, and configure authenticated HTTPS access for external webhooks. A Mac additionally depends on home connectivity, power, and sleep settings. n8n’s documentation explicitly identifies server administration and security knowledge as self-hosting prerequisites. [n8n Docker documentation](https://docs.n8n.io/hosting/installation/docker/).

The **60–120 minute setup allowance** is a planning estimate for a technically experienced operator with Docker available. It excludes workflow development, migration, and production recovery testing. Docker runtime licensing, paid backups, external API calls, taxes, and maintenance labor are outside the main receipt.

## Where Zapier belongs

The equivalent Classic Zap must be counted separately. A trigger followed by four successful standard app actions consumes **four tasks per run**, producing **40,000 tasks** across **10,000 runs**. Trigger steps do not consume tasks. [Zapier task accounting](https://help.zapier.com/hc/en-us/articles/8496196837261-How-is-task-usage-measured-in-Zapier).

That makes a price comparison based on **50,000 Zapier tasks** a different workload. This receipt therefore excludes a Zapier dollar bar rather than projecting a small-plan overage rate into an unverified large-volume quote.

Choose self-hosting when an accountable operator can maintain it within the savings budget. Choose managed execution when its operating burden would exceed that budget. Before purchasing, replace the editorial SaaS assumptions with checkout quotes for the required billing term and volume; the formulas remain usable when those inputs change.
