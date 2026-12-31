---
title: "SQLite (Litestream) vs Managed Postgres vs Turso for Solo Micro-SaaS: 12-Month Database Receipt"
slug: sqlite-vs-postgres-vs-turso-solo-saas-cost
pillar: solo-infra
date: "2026-12-31"
updated: "2026-12-31"
summary: "Compare SQLite, Turso, Neon, and Supabase at $0–$25/month: a 12-month database receipt covering storage, connections, and backup egress."
verdict: "SQLITE IF COLOCATED"
verdict_tone: hybrid
verdict_detail: "SQLite beats Turso Developer economically when its additional hosting, backup charges, and operator time total less than $5.99/month and serialized writes meet latency requirements."
total_monthly: "$0 – $25/mo"
total_annual: "$0 – $300/yr"
setup_time: "90 min"
tags: ["sqlite", "postgres", "turso", "database-cost"]
tool_slug: ""
product_cta: ""
receipt:
  - label: "SQLite + Litestream on existing host"
    value: "$0/mo incremental; $0/yr"
  - label: "Turso Developer, monthly billing"
    value: "$5.99/mo; $71.88/yr"
  - label: "Neon Launch, modeled usage"
    value: "$12.55/mo; $150.60/yr"
  - label: "Supabase Pro, one Micro project"
    value: "$25/mo; $300/yr"
  - label: "SQLite backup destination: R2 Standard"
    value: "$0/mo within unused free allowances"
chart:
  title: "12-month database cash cost"
  subtitle: "USD; constant modeled usage, existing application host, before tax"
  unit: "$"
  bars:
    - label: "SQLite + Litestream"
      sub: "Existing host; R2 within free allowances"
      value: 0
      display: "$0/yr"
      tone: best
    - label: "Turso Developer"
      sub: "12 monthly payments of $5.99"
      value: 71.88
      display: "$71.88/yr"
      tone: neutral
    - label: "Neon Launch"
      sub: "100 CU-hours plus data and history"
      value: 150.60
      display: "$150.60/yr"
      tone: warn
    - label: "Supabase Pro"
      sub: "One Micro project; included allowances"
      value: 300
      display: "$300/yr"
      tone: high
faqs:
  - q: "Does SQLite stop being viable at 50,000 monthly active users?"
    a: "MAU alone cannot establish capacity. SQLite WAL permits 1 writer per database at a time; measure overlapping writes, transaction duration, and lock waits before choosing."
  - q: "Is Neon Launch a fixed $12 monthly subscription?"
    a: "No. This receipt uses 100 CU-hours at $0.106, 5 GB-months of data at $0.35, and 1 GB-month of recovery history at $0.20: $12.55/month."
  - q: "What does downloading a 5 GB SQLite backup from R2 cost?"
    a: "Direct R2 internet egress costs $0. Standard retrieval adds no processing fee; request charges remain $0 only while the account stays within its free operation allowances."
sources:
  - label: "SQLite WAL concurrency documentation"
    url: "https://www.sqlite.org/wal.html"
    checked: "2026-12-31"
  - label: "Litestream architecture"
    url: "https://litestream.io/how-it-works/"
    checked: "2026-12-31"
  - label: "Litestream restore command"
    url: "https://litestream.io/reference/restore/"
    checked: "2026-12-31"
  - label: "Cloudflare R2 pricing"
    url: "https://developers.cloudflare.com/r2/pricing/"
    checked: "2026-12-31"
  - label: "Neon pricing"
    url: "https://neon.com/pricing"
    checked: "2026-12-31"
  - label: "Neon usage calculations"
    url: "https://neon.com/docs/introduction/usage-calculations"
    checked: "2026-12-31"
  - label: "Neon connection pooling"
    url: "https://neon.com/docs/connect/connection-pooling"
    checked: "2026-12-31"
  - label: "Turso monthly pricing"
    url: "https://turso.tech/pricing?frequency=monthly"
    checked: "2026-12-31"
  - label: "Turso TypeScript client reference"
    url: "https://docs.turso.tech/sdk/ts/reference"
    checked: "2026-12-31"
  - label: "Turso billing and query optimization"
    url: "https://turso.tech/blog/tips-for-maximizing-your-turso-billing-allowances-48a0fca163e9"
    checked: "2026-12-31"
  - label: "Supabase pricing and connection limits"
    url: "https://supabase.com/pricing"
    checked: "2026-12-31"
---

## The receipt: $0 to $300 over 12 months

SQLite with Litestream has the lowest incremental cash cost when the application already runs on a suitable persistent host. Turso Developer buys managed SQLite-compatible hosting for $71.88 across 12 monthly payments. The modeled Neon Launch database costs $150.60, while Supabase Pro starts at $300 for the year.

Those prices buy different operating models and recovery features. SQLite requires ownership of the host, replication process, monitoring, and recovery procedure. Managed services move part of that work into the subscription.

For a solo SaaS below 50,000 monthly active users, choose around write contention, deployment topology, and recovery requirements. MAU does not determine database size, query efficiency, or simultaneous connections.

## What this model includes

This is a steady-state planning receipt, not a benchmark or a promise that each configuration can serve the same peak traffic.

The application has **40,000 MAU**, with these explicit monthly assumptions:

| Input | Modeled quantity |
|---|---:|
| Live database storage | 5 GB-months of billable data or disk usage |
| Turso metered rows read | 400 million |
| Turso metered rows written | 5 million |
| Turso embedded-replica sync traffic | 7 GB |
| Public database transfer where metered | 10 GB, including backup exports |
| Neon compute | 100 CU-hours |
| Neon retained recovery history | 1 GB-month |

Metered reads and writes include applicable database work; they are not counts of HTTP requests. Compute consumption must be measured independently.

For SQLite, assume the existing host has sufficient persistent disk, memory, and CPU without an upgrade. Its R2 backup destination consumes **8 GB-months**, **500,000 Class A operations**, and **500,000 Class B operations** monthly, including recovery drills. These are budget conditions to verify after replication runs, not quantities inferred from the live database size.

The comparison excludes common application hosting, taxes, currency conversion, labor, and migration work. The **90-minute setup allowance** is an editorial planning budget for initial configuration and a recovery check, not a measured installation time.

## Compare monthly billing and storage

| Option | Monthly cash cost | 12-month cash cost | Storage treatment | Main billing exposure |
|---|---:|---:|---|---|
| SQLite + Litestream | $0 incremental | $0 | Uses existing persistent disk | Host upgrades, backup storage, requests |
| Turso Developer | $5.99 | $71.88 | 9 GB included | Reads, writes, storage, sync overages |
| Neon Launch | $12.55 modeled | $150.60 | $0.35/GB-month | Active compute, recovery history, transfer |
| Supabase Pro | $25 | $300 | 8 GB disk included | Larger compute, disk and transfer overages |

Turso’s verified monthly Developer price replaces the supplied baseline’s approximate $9 planning figure. Its allowances include **2.5 billion rows read**, **25 million rows written**, and **10 GB of sync traffic** monthly. The modeled workload stays inside them. Unlimited databases does not mean unlimited storage or throughput. [Turso monthly pricing](https://turso.tech/pricing?frequency=monthly).

Supabase’s price assumes one Micro project: the organization’s **$10 monthly compute credit** offsets that project’s **$10 compute charge**. Additional projects or larger instances change the bill. Its included **250 GB egress** covers this model’s transfer requirement. [Supabase pricing](https://supabase.com/pricing).

Neon’s roughly $12 baseline estimate is neither a subscription price nor a compute guarantee. The calculation below includes separately billed recovery history. Its Launch allowance includes **500 GB of public transfer per project**; excess public transfer costs **$0.09/GB**. [Neon usage calculations](https://neon.com/docs/introduction/usage-calculations).

## Reproduce the annual totals

Run this with Python. It uses decimal arithmetic and assumes the modeled quantities repeat across all monthly invoices:

```bash
python3 - <<'PY'
from decimal import Decimal as D

neon = (
    D("100") * D("0.106")   # CU-hours
    + D("5") * D("0.35")   # database GB-months
    + D("1") * D("0.20")   # recovery-history GB-months
)

monthly = {
    "SQLite + Litestream": D("0"),
    "Turso Developer": D("5.99"),
    "Neon Launch": neon,
    "Supabase Pro": D("25"),
}

for name, cost in monthly.items():
    print(f"{name}: ${cost:.2f}/month, ${cost * 12:.2f}/year")
PY
```

For Neon, the result is **$10.60 compute + $1.75 database storage + $0.20 recovery history = $12.55/month**. Extra branches, snapshots, and other backend services are outside this configuration. Scale-to-zero saves compute only when the workload actually becomes idle. [Neon pricing](https://neon.com/pricing), [usage calculations](https://neon.com/docs/introduction/usage-calculations).

## Connection limits are different kinds of constraints

| Option | Relevant limit or control | Practical implication |
|---|---|---|
| SQLite in WAL mode | 1 writer per database at a time | Keep write transactions short; measure lock waits |
| Neon at 0.25 CU | 112 configured direct connections; fewer available to the application | Use pooling and leave operational headroom |
| Neon pooled endpoint | Up to 10,000 client connections | Clients still share a smaller backend transaction pool |
| Supabase Micro | 60 direct connections; 200 pooler connections | Budget connections across application instances |
| Turso with `@libsql/client` | Default client concurrency of 20 requests | A client setting, not a platform capacity guarantee |

SQLite WAL allows readers alongside a writer, but concurrent writers serialize. Long transactions can therefore create latency even when monthly traffic looks modest. WAL also requires participating processes to share the same host; mounting the database across application servers is unsuitable. [SQLite WAL documentation](https://www.sqlite.org/wal.html).

Neon’s pooled connection count measures accepted clients, not simultaneous query execution. Supabase’s connection ceilings likewise do not establish throughput. [Neon connection pooling](https://neon.com/docs/connect/connection-pooling), [Supabase compute limits](https://supabase.com/pricing).

For Turso, distinguish the selected engine and SDK. The client concurrency setting is not evidence of unlimited server concurrency. Load-test the actual cloud database and transaction pattern. [Turso client reference](https://docs.turso.tech/sdk/ts/reference).

## Backup egress is only part of recovery cost

R2 Standard includes **10 GB-months of storage**, **1 million Class A operations**, and **10 million Class B operations** monthly. The SQLite backup assumptions fit only if those account allowances are otherwise unused. Direct internet egress is free, and Standard storage has no retrieval-processing charge. Connected services can still charge separately. [Cloudflare R2 pricing](https://developers.cloudflare.com/r2/pricing/).

A small database does not automatically produce a small backup bill. Snapshots, retained change files, compaction, and request frequency determine actual usage. Monitor the destination independently of the live database.

Cloudflare has announced a Standard storage rate increase to **$0.0185/GB-month** for new subscriptions from **January 1, 2027**. That does not change this receipt’s within-allowance backup cost. [R2 pricing notice](https://developers.cloudflare.com/r2/pricing/).

Recovery features also differ. Supabase Pro includes daily backups retained for **7 days**; Turso Developer lists **10 days** of point-in-time restore. Neon’s recovery history is metered separately. These are not equivalent retention policies. [Supabase pricing](https://supabase.com/pricing), [Turso pricing](https://turso.tech/pricing?frequency=monthly), [Neon billing](https://neon.com/docs/introduction/usage-calculations).

Litestream continuously copies changes, but recovery depends on available snapshots and a replayable change sequence. Test an actual restore, database integrity, and an application-level freshness marker. A successful upload or nonempty backup object cannot establish recoverability. [Litestream architecture](https://litestream.io/how-it-works/), [restore reference](https://litestream.io/reference/restore/).

## Choose the operating model you can sustain

Choose **SQLite + Litestream** when a persistent application host already exists, serialized writes meet latency requirements, and recovery drills are routine. Its economic advantage over Turso Developer disappears once additional infrastructure and operator time exceed **$5.99/month**.

Choose **Turso Developer** when remote SQLite-compatible access and managed recovery justify the subscription. Inspect query plans: a query returning few rows can scan many rows and consume the read allowance faster than expected. [Turso billing optimization](https://turso.tech/blog/tips-for-maximizing-your-turso-billing-allowances-48a0fca163e9).

Choose **Neon Launch** when PostgreSQL compatibility and intermittent compute fit the application. Replace assumed CU-hours with measured consumption before committing to the annual budget.

Choose **Supabase Pro** when its combined database, authentication, and storage services replace work or subscriptions you otherwise need. The database-only chart does not assign savings to those additional services.

If SQLite requires a new host, price that host before treating the database as free. The [Railway, Render, and Hetzner hosting receipt](/posts/railway-vs-render-vs-hetzner-coolify-receipt/) provides the next comparison.
