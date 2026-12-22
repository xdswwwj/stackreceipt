---
title: "Railway vs Render vs Hetzner + Coolify: 12-Month Solo SaaS Hosting Receipt"
slug: railway-vs-render-vs-hetzner-coolify-receipt
pillar: solo-infra
date: "2026-12-22"
updated: "2026-12-22"
summary: "Compare Railway's $5/$20 floors, Render's $7/$25 instances, and a ~$6 Hetzner VPS across one app and four services, with annual cost math."
verdict: "Consolidate to save"
verdict_tone: save
verdict_detail: "At 0.25 GB RAM and 0.10 average vCPU per service, the modeled $6 VPS becomes cheaper than Railway Hobby at two services, before operating costs."
total_monthly: "$5 – $100/mo"
total_annual: "$60 – $1,200/yr"
setup_time: "60 min"
tags: ["solo-saas", "hosting-costs", "paas", "self-hosting"]
tool_slug: "saas-stack-tco"
product_cta: "next-session"
receipt:
  - label: "Railway Hobby: one app / four services"
    value: "$5 / $18/mo"
  - label: "Railway Pro: one app / four services"
    value: "$20 / $20/mo"
  - label: "Render Starter: one app / four services"
    value: "$7 / $28/mo"
  - label: "Render Standard: one app / four services"
    value: "$25 / $100/mo"
  - label: "Hetzner + self-hosted Coolify: either workload"
    value: "~$6/mo"
chart:
  title: "Four-service monthly hosting receipt"
  subtitle: "Compute model; each service averages 0.25 GB RAM and 0.10 vCPU; excludes operating labor and extras"
  unit: "$"
  bars:
    - label: "Hetzner + Coolify"
      sub: "One shared 2-vCPU / 4-GB VPS; approximate budget"
      value: 6
      display: "~$6/mo"
      tone: best
    - label: "Railway Hobby"
      sub: "Aggregate metered compute above $5 floor"
      value: 18
      display: "$18/mo"
      tone: neutral
    - label: "Railway Pro"
      sub: "$18 compute absorbed by $20 floor"
      value: 20
      display: "$20/mo"
      tone: neutral
    - label: "Render Starter"
      sub: "Four instances, each 0.5 CPU / 512 MB"
      value: 28
      display: "$28/mo"
      tone: warn
    - label: "Render Standard"
      sub: "Four instances, each 1 CPU / 2 GB"
      value: 100
      display: "$100/mo"
      tone: high
faqs:
  - q: "Does Railway Hobby cost $5 plus the $18 four-service compute bill?"
    a: "No. Its $5 subscription includes $5 of usage. The modeled total is $18/month, or $216 across 12 identical modeled months."
  - q: "Do four Render Starter services share a single $7 instance fee?"
    a: "No. Four separately provisioned Starter instances cost 4 × $7 = $28/month, or $336/year, on the $0 Hobby workspace before extras."
  - q: "How much extra VPS maintenance erases its advantage over Railway Hobby?"
    a: "For four modeled services, $18 minus $6 leaves $12/month. At an assumed $30/hour, 24 additional maintenance minutes per month consume that saving, before setup and other extras."
sources:
  - label: "Railway pricing"
    url: "https://railway.com/pricing"
    checked: "2026-12-22"
  - label: "Railway resource pricing and plans"
    url: "https://docs.railway.com/pricing/plans"
    checked: "2026-12-22"
  - label: "Railway billing and included usage"
    url: "https://docs.railway.com/pricing/understanding-your-bill"
    checked: "2026-12-22"
  - label: "Render pricing"
    url: "https://render.com/pricing"
    checked: "2026-12-22"
  - label: "Render compute specifications and legacy plan names"
    url: "https://render.com/articles/set-up-self-hosted-github-actions-runners-on-render"
    checked: "2026-12-22"
  - label: "Hetzner Cloud"
    url: "https://www.hetzner.com/cloud/"
    checked: "2026-12-22"
  - label: "Coolify pricing"
    url: "https://coolify.io/pricing"
    checked: "2026-12-22"
  - label: "Coolify installation and hardware requirements"
    url: "https://coolify.io/docs/start-with-self-hosted"
    checked: "2026-12-22"
---

## The receipt: $60 for one small app, ~$72 for a consolidated server

For the workload defined here, Railway Hobby costs **$5/month for one app** and **$18/month for four services**. Render Starter costs **$7/month per instance**, taking four services to **$28/month**. A Hetzner VPS budgeted at approximately **$6/month** stays near **$72/year** while those services fit on the same machine.

That makes Railway Hobby the cheapest modeled entry point and Hetzner the cheapest consolidated infrastructure. The VPS advantage depends on available capacity and the operator’s time.

This is a reproducible hosting estimate, not a measured deployment or an invoice. Annual totals mean **12 identical modeled months**, with no annual discount or promotional credit.

## Define the workload before comparing prices

The comparison uses these explicit assumptions:

- Each service runs continuously and averages **0.25 GB of RAM** and **0.10 vCPU**.
- Each service’s peak memory stays below Render Starter’s **512 MB** limit, and its CPU demand fits Starter’s **0.5 CPU** allocation.
- The larger workload contains **four equally sized services**, totaling **1 GB average RAM** and **0.40 average vCPU**.
- Each Render service receives its own instance. All Railway services share one workspace subscription. All VPS containers share one server.
- Databases, persistent application storage, backup storage, network charges, domain charges, paid workspace upgrades, and operating labor are outside the headline totals.

The four-service workload therefore contains four times the modeled application consumption. It is not a claim that splitting an unchanged application automatically quadruples its resource use.

For Railway, the arithmetic uses the official monthly equivalents of **$10/GB RAM** and **$20/vCPU**. Actual invoices follow measured usage and billing duration; these are normalized monthly estimates. [Railway resource pricing](https://docs.railway.com/pricing/plans)

For Hetzner, **$6/month is the supplied editorial budget assumption** for a shared **2-vCPU / 4-GB** VPS, carried forward from the December 18 pricing baseline. It is not an exact checkout quote. Region, currency, tax treatment, and address options must be checked when ordering. [Hetzner Cloud](https://www.hetzner.com/cloud/)

## One app versus four services

| Hosting option | Billing basis | One app/month | One app/year | Four services/month | Four services/year |
|---|---|---:|---:|---:|---:|
| Railway Hobby | $5 minimum, including $5 usage | $5 | $60 | $18 | $216 |
| Railway Pro | $20 minimum, including $20 usage | $20 | $240 | $20 | $240 |
| Render Starter | $7 per 0.5-CPU / 512-MB instance | $7 | $84 | $28 | $336 |
| Render Standard | $25 per 1-CPU / 2-GB instance | $25 | $300 | $100 | $1,200 |
| Hetzner + self-hosted Coolify | One shared 2-vCPU / 4-GB server | ~$6 | ~$72 | ~$6 | ~$72 |

Railway’s subscription counts toward usage; adding the full subscription to the full resource bill would double-count its included allowance. [Railway billing](https://docs.railway.com/pricing/understanding-your-bill)

Render totals assume the **$0 Hobby workspace**, with compute charged separately. Starter and Standard identify the familiar sizes; Render also documents their compute identifiers as `0.5c-512mb` and `1c-2g`. [Render pricing](https://render.com/pricing), [Render compute specifications](https://render.com/articles/set-up-self-hosted-github-actions-runners-on-render)

Standard buys more capacity than this workload requires. Its row shows the consequence of selecting that size for every service, rather than an equivalent-capacity benchmark.

## Railway: calculate consumption, then apply the plan floor

For one modeled service:

```text
RAM:       0.25 GB × $10/GB-month   = $2.50/month
CPU:       0.10 vCPU × $20/vCPU-month = $2.00/month
Resources: $2.50 + $2.00           = $4.50/month

Hobby total = max($5, aggregate resource usage)
Pro total   = max($20, aggregate resource usage)
```

Four services consume **4 × $4.50 = $18/month**. Hobby bills that amount; Pro remains at its **$20** minimum. These are workspace totals, not minimum charges multiplied by service count. [Railway pricing](https://railway.com/pricing), [Railway billing](https://docs.railway.com/pricing/understanding-your-bill)

Use this runnable Python calculation to reproduce the table:

```python
from decimal import Decimal as D

per_service = D("0.25") * D("10") + D("0.10") * D("20")

for services in (1, 4):
    usage = services * per_service
    monthly = {
        "Railway Hobby": max(D("5"), usage),
        "Railway Pro": max(D("20"), usage),
        "Render Starter": services * D("7"),
        "Render Standard": services * D("25"),
        "Hetzner + Coolify (budget)": D("6"),
    }
    print(f"\n{services} service(s)")
    for name, amount in monthly.items():
        print(f"{name}: ${amount:.2f}/mo; ${amount * 12:.2f}/yr")
```

The threshold changes with memory and CPU. If average memory doubles to **0.50 GB** while CPU remains **0.10 vCPU**, resource cost becomes **$7 per service-month**. Four services then cost **$28/month** on either Railway paid plan, matching four Render Starter instances in compute cost.

That comparison only remains operationally valid if the workload’s memory peaks still fit Starter.

## Render: service count creates a fixed allocation bill

Render charges for the selected instance capacity. Underusing an instance does not reduce its monthly compute price. Separating an API, worker, webhook handler, and scheduler into individual Starter instances therefore creates four compute charges. [Render compute specifications](https://render.com/articles/set-up-self-hosted-github-actions-runners-on-render)

At the baseline consumption, Railway Hobby saves **$10/month**, or **$120/year**, against four Starter instances. Render provides a predictable compute allocation in exchange: the application can use its purchased capacity without the compute charge following every increase in utilization.

If the same aggregate workload is merely reorganized into more Railway services, the resource formula stays the same unless process overhead or actual consumption grows. On Render, separately provisioning those services changes the instance bill directly.

## Hetzner + Coolify: shared capacity has an operating cost

Self-hosted Coolify has **no software subscription fee**. Its hosted control-plane product is a separate purchase and is excluded here. [Coolify pricing](https://coolify.io/pricing)

The VPS’s full RAM capacity is not an application allowance. Linux, Docker, Coolify, its supporting services, and the reverse proxy also need resources. Coolify lists a minimum of **2 CPU cores, 2 GB RAM, and 10 GB disk**, and warns that builds on the hosting server can exhaust resources. Those minimum specifications are not a measured overhead figure. [Coolify installation requirements](https://coolify.io/docs/start-with-self-hosted)

As a conservative planning exercise, reserve **2 GB** of the modeled **4 GB** for the host, platform, and contingency. The four applications average **1 GB**, leaving **1 GB** unassigned. This allocation needs validation under peak traffic, deployments, and restarts.

Build images elsewhere where practical, and include that build system’s cost in a broader budget. Monitor disk space as well as RAM: retained images and logs can exhaust a small server independently of application memory.

All containers also share the host’s failure domain. A server outage can stop every service. Coolify simplifies deployment management; the operator still owns host updates, recovery procedures, and backup verification.

## The break-even threshold includes your time

At the baseline, Railway Hobby rises from **$5** for one service to **$9** for two. The approximately **$6** VPS becomes cheaper at two services on infrastructure cost alone.

For four services, the VPS saves:

| Compared with | Monthly infrastructure saving | Annual infrastructure saving |
|---|---:|---:|
| Railway Hobby | $12 | $144 |
| Railway Pro | $14 | $168 |
| Render Starter | $22 | $264 |
| Render Standard | $94 | $1,128 |

Use **incremental operating effort** when valuing those savings. At an assumed **$30/hour**, the **$12/month** saving against Railway Hobby buys only **24 additional maintenance minutes per month**.

The frontmatter’s **60-minute setup time** is a planning allowance, not a deployment benchmark. Valuing it at that same rate adds **$30** upfront, reducing the first-year **$144** infrastructure advantage to **$114** before recurring maintenance and other extras.

For a broader budget, keep database spending separate using the [solo SaaS database receipt](/posts/supabase-vs-neon-vs-turso-solo-saas-receipt/).

## Choose around the workload you can operate

Choose Railway Hobby for a small service when measured resource use stays near its minimum. Choose Railway Pro when its workspace capabilities justify the higher commitment.

Choose Render when predictable instance allocations and its deployment workflow justify the per-service bill. Size each service from memory peaks and CPU requirements.

Choose Hetzner + self-hosted Coolify when several modest services fit comfortably together and you can maintain their shared host. Its infrastructure advantage is clear; its total-cost advantage depends on operational effort.

Before migrating, record peak memory, average CPU, storage growth, and recovery requirements. Carry those measurements into your [next infrastructure review session](/go/buy-next-session/).
