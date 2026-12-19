---
title: "Supabase Pro vs Neon Launch vs Turso Cost Receipt: 12-Month Solo SaaS Database Bills"
slug: supabase-vs-neon-vs-turso-solo-saas-receipt
pillar: solo-infra
date: "2026-12-19"
updated: "2026-12-19"
summary: "Compare Supabase at $300/year, Neon at $36.60–$547.20, Turso at $0–$59.88, and SQLite budgets across three explicit SaaS traffic tiers."
verdict: "Meter idle time first"
verdict_tone: save
verdict_detail: "At 4 GB database storage and 1 GB-month of retained history, Neon reaches Supabase's $25 monthly base at about 221 CU-hours."
total_monthly: "$0 – $45.60/mo"
total_annual: "$0 – $547.20/yr"
setup_time: "60 min"
tags: ["supabase", "neon", "turso", "database-costs"]
tool_slug: "saas-stack-tco"
product_cta: "next-session"
receipt:
  - label: "Steady tier: Supabase Pro, one Micro"
    value: "$25/mo"
  - label: "Steady tier: Neon compute, data, history"
    value: "$12.20/mo"
  - label: "Steady tier: Turso Developer, annual equivalent"
    value: "$4.99/mo"
  - label: "Steady tier: SQLite, existing host plus backup reserve"
    value: "$1/mo"
  - label: "Steady tier: SQLite, new host plus backup reserve"
    value: "$7/mo"
chart:
  title: "Steady-tier monthly database budget"
  subtitle: "USD; Turso requires annual billing; SQLite includes a modeled backup reserve"
  unit: "$"
  bars:
    - label: "SQLite, existing host"
      sub: "Backup reserve; host already paid"
      value: 1
      display: "$1/mo"
      tone: best
    - label: "Turso Developer"
      sub: "Annual billing equivalent"
      value: 4.99
      display: "$4.99/mo"
      tone: best
    - label: "Neon Launch"
      sub: "100 CU-hours plus data and history"
      value: 12.2
      display: "$12.20/mo"
      tone: neutral
    - label: "Supabase Pro"
      sub: "One Micro; bundled Auth and Storage"
      value: 25
      display: "$25/mo"
      tone: warn
faqs:
  - q: "When does Neon Launch cost as much as Supabase Pro?"
    a: "With 4 GB of database storage and 1 GB-month of retained history, the crossover is 220.75 CU-hours per month, approximately 221. This compares database charges against one Supabase Micro project."
  - q: "Does the steady workload fit Turso Free?"
    a: "No. Its 12 million monthly rows written exceed Free's 10 million allowance. Developer includes 25 million rows written and is advertised at $4.99 per month billed yearly, modeled here as $59.88 annually."
  - q: "Is SQLite plus Litestream actually free?"
    a: "The modeled database software charge is $0. This receipt adds a $1 monthly backup reserve, producing $12 annually on an existing host or $84 annually with a separate $6 monthly host budget; labor is additional."
sources:
  - label: "Supabase Pricing"
    url: "https://supabase.com/pricing"
    checked: "2026-12-19"
  - label: "Supabase Compute Usage"
    url: "https://supabase.com/docs/guides/platform/manage-your-usage/compute"
    checked: "2026-12-19"
  - label: "Neon Pricing"
    url: "https://neon.com/pricing"
    checked: "2026-12-19"
  - label: "Neon Plans and Metering"
    url: "https://neon.com/docs/introduction/plans"
    checked: "2026-12-19"
  - label: "Turso Pricing"
    url: "https://turso.tech/pricing"
    checked: "2026-12-19"
  - label: "Litestream Tips and Caveats"
    url: "https://litestream.io/tips/"
    checked: "2026-12-19"
  - label: "SQLite Appropriate Uses"
    url: "https://www.sqlite.org/whentouse.html"
    checked: "2026-12-19"
---

## The receipt: idle time determines the Postgres bill

For the steady workload below, the annual database budget is **$300 for Supabase Pro, $146.40 for Neon Launch, and $59.88 for Turso Developer**. SQLite with Litestream budgets **$12 on an existing host or $84 with a new host allocation**.

These are reproducible pricing scenarios, not customer invoices or throughput benchmarks. Each annual figure holds its monthly workload constant for twelve months. Taxes, application hosting outside the SQLite host allocation, email delivery, payment processing, and engineering labor are excluded.

Supabase buys a backend bundle. Neon meters Postgres compute and storage. Turso meters a different database architecture. SQLite transfers operating responsibility to the founder. The cheapest row is useful only when its architecture fits.

## What the official pricing pages actually say

Supabase Pro starts at **$25/month**. Its **$10 monthly compute credit** covers one Micro instance; adding that instance's compute charge again would double-count it. Pro includes **100,000 monthly active users**, **8 GB database disk**, **100 GB file storage**, and **250 GB uncached egress**. These are separate allowances, not one interchangeable storage pool. [Supabase pricing](https://supabase.com/pricing)

Neon Launch has **no monthly minimum**. Database compute costs **$0.106/CU-hour**, and database storage costs **$0.35/GB-month**. Retained restore history is an additional **$0.20/GB-month**. Launch includes **500 GB monthly public egress per project**. Suspending compute stops compute consumption; stored data remains billable. [Neon pricing](https://neon.com/pricing), [metering documentation](https://neon.com/docs/introduction/plans)

Turso's current page advertises Developer at **$4.99/month billed yearly**. This article therefore uses **$59.88 annually**, calculated from that advertised equivalent, rather than treating the supplied $9 planning baseline as a verified current subscription. Free includes **5 GB storage, 500 million monthly rows read, and 10 million rows written**. Developer includes **9 GB, 2.5 billion reads, and 25 million writes**. [Turso pricing](https://turso.tech/pricing)

There is another material update: Neon now lists managed authentication as included. Automatically adding an external authentication subscription to every Neon comparison would overstate its required cost. [Neon backend pricing](https://neon.com/pricing)

## Three explicit traffic tiers

These profiles represent an intermittent launch, an established dashboard, and a busier reporting product. They are assumptions for budgeting. User counts do not mechanically determine compute consumption.

| Monthly workload input | Intermittent launch | Steady SaaS | Busy reporting SaaS |
|---|---:|---:|---:|
| Monthly active users | 100 | 1,000 | 10,000 |
| Billable database storage | 1 GB | 4 GB | 8 GB |
| Neon compute consumption | 25 CU-hours | 100 CU-hours | 400 CU-hours |
| Neon retained history | 0.25 GB-month | 1 GB-month | 2 GB-month |
| Turso billable rows read | 2 million | 30 million | 300 million |
| Turso billable rows written | 100,000 | 12 million | 20 million |
| Database response egress | 10 GB | 50 GB | 200 GB |
| Turso embedded-replica sync | 0 GB | 0 GB | 0 GB |

Writes primarily update existing records, so write counts do not imply equivalent database growth. Turso uses remote queries here; embedded-replica synchronization would introduce a separate allowance to track.

The model uses one production database and no preview branches, additional replicas, file uploads, or hosted function usage. Neon history volumes are independent assumptions: row counts alone cannot predict retained WAL bytes.

For Supabase, each profile assumes one Micro remains sufficient and billable disk stays within its included allowance. The busy profile sits at that storage boundary. Neither traffic volume nor a matching memory figure proves equivalent performance across providers. Benchmark representative queries, connection pressure, and write bursts before accepting that sizing.

## The twelve-month comparison

Each cell shows **monthly cost / annual cost**.

| Database arrangement | Intermittent launch | Steady SaaS | Busy reporting SaaS |
|---|---:|---:|---:|
| Supabase Pro, one Micro | $25 / $300 | $25 / $300 | $25 / $300 |
| Neon Launch, including modeled history | $3.05 / $36.60 | $12.20 / $146.40 | $45.60 / $547.20 |
| Turso, cheapest qualifying modeled plan | $0 / $0 | $4.99 / $59.88 | $4.99 / $59.88 |
| SQLite + Litestream, existing host | $1 / $12 | $1 / $12 | $1 / $12 |
| SQLite + Litestream, new host allocation | $7 / $84 | $7 / $84 | $7 / $84 |

Turso's paid cells are monthly equivalents of annual billing. The steady profile exceeds Free's write allowance; the busy profile also exceeds Free's storage allowance.

SQLite includes a **$1/month backup reserve**, not a quoted backup service tariff. The new-host version adds a **$6/month planning allocation** from the supplied infrastructure baseline. Both are budgets conditional on sufficient capacity. Replace them with actual regional hosting, backup storage, request, and restore-transfer charges before purchase.

The **$0 software fee** does not establish a storage or bandwidth entitlement. SQLite inherits available disk, network capacity, and failure domains from its host.

## Reproduce the metered bill

Run this with Python to reproduce Neon totals and the steady-tier crossover:

```python
from decimal import Decimal as D

# name, monthly CU-hours, database GB-months, history GB-months
tiers = [
    ("Intermittent", D("25"), D("1"), D("0.25")),
    ("Steady", D("100"), D("4"), D("1")),
    ("Busy", D("400"), D("8"), D("2")),
]

for name, compute, storage, history in tiers:
    monthly = (
        compute * D("0.106")
        + storage * D("0.35")
        + history * D("0.20")
    )
    print(f"{name}: ${monthly:.2f}/mo; ${monthly * 12:.2f}/yr")

fixed_storage = D("4") * D("0.35") + D("1") * D("0.20")
crossover = (D("25") - fixed_storage) / D("0.106")
print(f"Supabase base crossover: {crossover:.2f} CU-hours/mo")
```

At the steady tier, Neon leaves **$12.80/month** between its database bill and Supabase's base. Additional backend services or operational savings must justify that difference.

The crossover is approximately **221 CU-hours/month**, holding storage and history constant. It is a billing threshold, not evidence that Supabase Micro can process the same workload. A compute upgrade changes Supabase's side of the equation; additional Neon endpoints change Neon's. Supabase credits apply against aggregate compute charges rather than making every project free. [Supabase compute billing](https://supabase.com/docs/guides/platform/manage-your-usage/compute)

## Bundled services and recovery change the decision

Supabase is attractive when its authentication, file storage, and backend integration replace services the product actually needs. An unused allowance creates no financial saving. Conversely, database-only comparisons understate its value for an upload-heavy authenticated application.

Neon benefits from long idle periods. Frequent polling, scheduled jobs, and persistent background activity can keep compute running. Measure billed compute across every endpoint rather than estimating it from request counts. [Neon compute metering](https://neon.com/docs/introduction/plans)

Turso's low modeled bill fits these storage and row allowances. It does not establish compatibility with an application dependent on PostgreSQL extensions, types, or database behavior. Validate migrations and query semantics before pricing a switch.

SQLite fits a colocated application with manageable write contention. SQLite permits one writer at a time per database file; applications needing simultaneous writes that cannot queue may need a client/server engine. Avoid sharing the database file directly across application servers through a network filesystem. [SQLite architecture guidance](https://www.sqlite.org/whentouse.html)

Litestream provides asynchronous recovery replication. It does not, by itself, supply an automatically promoted application server. Recent unreplicated transactions can be lost after a catastrophic failure, and restore duration depends on the retained backup chain. Test restoration into a replacement host before treating backups as operationally complete. [Litestream caveats](https://litestream.io/tips/)

Labor can erase small infrastructure savings. Against Supabase, existing-host SQLite saves **$24/month** in this model. At an assumed **$50/hour** value for engineering time, **28.8 minutes** of additional monthly work consumes that saving.

## Can an agent use the database safely?

Database health and agent readiness are separate requirements. A reachable database still needs narrowly scoped credentials, tenant isolation, query limits, and a recoverable change process.

Route agent actions through explicit application operations where possible. Give reporting tasks read access to approved data. Require review for schema changes and destructive actions. Expire temporary environments and credentials when their task ends.

Agent experiments also belong in the receipt. For Neon, branch compute and changed storage can increase usage even when no extra branch fee applies. For SQLite, a separate database copy needs its own backup destination and lifecycle. Include those resources before declaring an agent workflow inexpensive.

## Choose from the workload you can measure

Choose **Supabase Pro** when its integrated backend reduces enough implementation and maintenance work to justify the base subscription. Choose **Neon Launch** when PostgreSQL compatibility matters and measured compute benefits from idle periods. Choose **Turso** when the application fits its database semantics and usage allowances. Choose **SQLite with Litestream** when a single-host design and tested recovery process fit the product.

The frontmatter's **60-minute setup figure is a planning allowance for this cost worksheet**, not a production deployment claim. Use that session to record actual compute, storage, history, rows, and recovery requirements. Then replace assumptions with observed billing metrics.

For the surrounding host allocation, see the [Mac mini versus cloud VPS receipt](/posts/mac-mini-m4-vs-cloud-vps-ai-agents/). Use [Next Session](/go/buy-next-session/) to turn the selected architecture into a concrete deployment and restore checklist.
