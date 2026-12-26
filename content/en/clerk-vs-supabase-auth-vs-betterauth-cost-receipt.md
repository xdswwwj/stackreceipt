---
title: "Clerk vs Supabase Auth vs Better Auth: 10k to 50k MAU SaaS Authentication Receipt"
slug: clerk-vs-supabase-auth-vs-betterauth-cost-receipt
pillar: solo-infra
date: "2026-12-26"
updated: "2026-12-26"
summary: "At 10k–50k users, Clerk Hobby costs $0, Clerk Pro and Supabase Pro cost $25/month, and Better Auth has $0 license fees. Compare the limits."
verdict: "NO 10K CLIFF"
verdict_tone: hybrid
verdict_detail: "Through 50,000 billable users, Clerk Pro and Supabase Pro tie at $25/month; Better Auth saves money only when its incremental operating cost stays below $25/month."
total_monthly: "$0 – $25/mo"
total_annual: "$0 – $300/yr"
setup_time: "30 min"
tags: ["authentication", "clerk", "supabase", "better-auth"]
tool_slug: "saas-stack-tco"
product_cta: "next-session"
receipt:
  - label: "Clerk Hobby: through 50,000 MRU per app"
    value: "$0/mo"
  - label: "Clerk Pro: through 50,000 MRU, monthly billing"
    value: "$25/mo"
  - label: "Supabase Pro: 100,000 MAU included, baseline project"
    value: "$25/mo"
  - label: "Better Auth: self-hosted library license only"
    value: "$0/mo"
chart:
  title: "Monthly receipt at 50,000 billable users"
  subtitle: "USD; Clerk uses MRU, Supabase uses MAU; Better Auth excludes infrastructure and labor."
  unit: "$"
  bars:
    - label: "Clerk Hobby"
      sub: "50,000 MRU; free-plan features"
      value: 0
      display: "$0/mo"
      tone: best
    - label: "Clerk Pro"
      sub: "50,000 MRU; monthly billing"
      value: 25
      display: "$25/mo"
      tone: neutral
    - label: "Supabase Pro"
      sub: "50,000 MAU; baseline project"
      value: 25
      display: "$25/mo"
      tone: neutral
    - label: "Better Auth"
      sub: "Library license; operating costs excluded"
      value: 0
      display: "$0/mo"
      tone: warn
faqs:
  - q: "Does crossing 10,000 active users trigger a Clerk upgrade?"
    a: "No under current published plans. Hobby includes 50,000 monthly retained users per application. Pro costs $25/month on monthly billing when paid features are needed."
  - q: "What happens at 50,001 billable users?"
    a: "Clerk Pro costs $25.02/month before add-ons, assuming 50,001 MRU and standard billing after any grace period. Supabase Pro remains $25/month at 50,001 MAU under the baseline project assumptions."
  - q: "When is Better Auth cheaper than a $25 managed plan?"
    a: "Its library license costs $0. It is cheaper on total incremental cost only when added hosting, database, delivery, backups, monitoring, and valued maintenance time together cost less than $25/month."
sources:
  - label: "Clerk official pricing"
    url: "https://clerk.com/pricing"
    checked: "2026-12-26"
  - label: "Clerk pricing explained"
    url: "https://clerk.com/articles/clerk-pricing-explained"
    checked: "2026-12-26"
  - label: "Clerk pricing change announcement"
    url: "https://clerk.com/changelog/2026-02-05-new-plans-more-value"
    checked: "2026-12-26"
  - label: "Supabase official pricing"
    url: "https://supabase.com/pricing"
    checked: "2026-12-26"
  - label: "Supabase MAU metering and overage"
    url: "https://supabase.com/docs/guides/platform/manage-your-usage/monthly-active-users"
    checked: "2026-12-26"
  - label: "Better Auth official repository and license"
    url: "https://github.com/better-auth/better-auth"
    checked: "2026-12-26"
  - label: "Better Auth installation and database configuration"
    url: "https://better-auth.com/docs/installation"
    checked: "2026-12-26"
---

## The receipt starts with a pricing correction

**Clerk no longer has the proposed 10,000-user free-tier cliff.** Its official announcement raised the included allowance from 10,000 to 50,000 monthly retained users per application on February 5, 2026. The supplied December pricing baseline therefore contains an outdated Clerk allowance. This receipt uses the official plans checked on December 26, 2026. [Clerk pricing announcement](https://clerk.com/changelog/2026-02-05-new-plans-more-value)

Across the requested range, Clerk Hobby costs $0, Clerk Pro costs $25 per month on monthly billing, and Supabase Pro starts at $25 per month. Better Auth charges no library license fee, but its deployment has operating costs. Clerk’s own pricing explanation confirms the managed-plan totals at both 10,000 and 50,000 billable users. [Clerk pricing explained](https://clerk.com/articles/clerk-pricing-explained)

The proposed calculation, `$25 + (50,000 − 10,000) × $0.02 = $825/month`, is mathematically correct for that hypothetical allowance. **It is not a current Clerk quote.** Publishing it as the December receipt would overstate the modeled Clerk Pro bill by $800 per month.

## Define the meter before comparing costs

Clerk measures **monthly retained users**, abbreviated MRU. A user qualifies when they return in the month at least 24 hours after signing up. Supabase counts distinct users who sign in or refresh a token during the billing cycle, counting each user once. These meters can produce different counts for the same audience. [Clerk metering definition](https://clerk.com/pricing), [Supabase MAU definition](https://supabase.com/docs/guides/platform/manage-your-usage/monthly-active-users)

For a reproducible comparison, the table below assumes the same numeric count on each vendor’s applicable meter. It does not assert that application analytics MAU automatically equals Clerk MRU.

The receipt also assumes:

- A single Clerk application or a single Supabase organization with a baseline Micro project.
- Monthly subscriptions, with annual totals calculated by repeating the monthly bill throughout the year.
- Ordinary consumer authentication, excluding enterprise connections, organization add-ons, SMS, taxes, and other usage charges.
- Better Auth’s open-source library, with infrastructure and maintenance priced separately.

The frontmatter’s 30-minute setup allocation is an editorial planning allowance for completing this pricing worksheet. It is not an installation benchmark or a production-readiness estimate.

## The concrete comparison: 10k through 50k users

| Option | Billing basis | 10,000 users | 10,001 users | 25,000 users | 50,000 users | Annualized at 50,000 |
|---|---|---:|---:|---:|---:|---:|
| Clerk Hobby | MRU per application | $0 | $0 | $0 | $0 | $0 |
| Clerk Pro | MRU; monthly subscription | $25 | $25 | $25 | $25 | $300 |
| Supabase Pro | MAU; baseline project | $25 | $25 | $25 | $25 | $300 |
| Better Auth | Library license only | $0 | $0 | $0 | $0 | $0 |

Managed-plan figures follow [Clerk’s published comparison](https://clerk.com/articles/clerk-pricing-explained) and [Supabase pricing](https://supabase.com/pricing). Better Auth is MIT-licensed open-source software. Its zero-dollar row represents the library charge. [Better Auth repository](https://github.com/better-auth/better-auth)

Supabase’s baseline deserves particular attention. Its Pro subscription includes $10 per month in compute credits, sufficient for a Micro instance. The modeled invoice is therefore `$25 subscription + $10 compute − $10 credit = $25`. Additional projects, larger compute, and other usage can increase the bill. [Supabase compute pricing](https://supabase.com/pricing)

If the application already pays for that Supabase organization and remains within its allowances, adding native Supabase Auth can have **$0 incremental subscription cost**. The table still records the full $25 platform baseline, preventing an existing subscription from disappearing from the stack receipt.

## Locate the actual cliff

For Clerk, the relevant volume boundary is now 50,000 MRU. At 50,001 MRU, the modeled Pro bill becomes:

```text
$25 base + (50,001 − 50,000) × $0.02 = $25.02/month
```

An application already using Pro sees only the overage increment. An application moving from Hobby also takes on the subscription charge. Clerk documents an upgrade requirement above the free allowance and a grace period; the formula describes the standard recurring bill afterward. Feature requirements can cause an earlier upgrade: Hobby excludes MFA and custom session lifetimes. [Clerk plans and upgrade rules](https://clerk.com/pricing)

Supabase Pro includes 100,000 ordinary MAU. Its authentication overage starts above that allowance at $0.00325 per additional MAU, so 50,001 MAU remains within the modeled $25 baseline. Enterprise SSO and other separately metered features require their own calculation. [Supabase usage pricing](https://supabase.com/docs/guides/platform/manage-your-usage/monthly-active-users)

## Recalculate the receipt with Python

This runnable worksheet models Clerk’s first overage band and Supabase’s ordinary MAU allowance. It deliberately stops before Clerk’s later volume bands.

```python
from decimal import Decimal as D

def clerk_pro(mru):
    if not 0 <= mru <= 100_000:
        raise ValueError("Model covers Clerk's first overage band only.")
    return D("25") + D(max(0, mru - 50_000)) * D("0.02")

def supabase_pro(mau):
    if mau < 0:
        raise ValueError("MAU cannot be negative.")
    return D("25") + D(max(0, mau - 100_000)) * D("0.00325")

print("Users | Clerk Pro | Supabase Pro | Better Auth license")
for users in (10_000, 10_001, 25_000, 50_000, 50_001):
    print(
        f"{users:,} | "
        f"${clerk_pro(users):.2f} | "
        f"${supabase_pro(users):.2f} | $0.00"
    )
```

This calculates a defined invoice slice. It does not estimate traffic capacity from user count. Login frequency, session refresh behavior, database workload, and delivery channels remain separate inputs.

## Better Auth’s $0 needs an operating-cost ledger

Better Auth runs within your application architecture. Its installation guide covers server configuration, secrets, database adapters, and schema management. A conventional persistent SaaS deployment therefore needs an application runtime and database capacity. [Better Auth installation](https://better-auth.com/docs/installation)

For budgeting, use:

```text
Better Auth monthly incremental cost =
  added application hosting
  + added database capacity
  + authentication email and SMS
  + backups and monitoring
  + maintenance hours × internal hourly value
```

Existing infrastructure can make the added cash expense small. It does not establish that unused capacity will absorb production traffic indefinitely. Measure authentication request latency, database contention, and recovery behavior before treating that capacity as available.

The break-even against either $25 managed baseline is straightforward: Better Auth’s total incremental monthly cost must remain below $25. Against an existing Supabase subscription with unused Auth allowance, there may be no incremental subscription expense to eliminate.

Self-hosting also assigns patching, deployment rollback, abuse controls, recovery testing, and incident response to the application operator. Those responsibilities belong in the decision even when the hosting invoice remains unchanged.

## Choose by the stack you already need

**Choose Clerk** when its managed identity workflow and user interface reduce implementation work enough to justify the required plan. Check paid-feature requirements before assuming Hobby will cover production.

**Choose Supabase Auth** when the application already benefits from Supabase’s database platform. Its bundled allowance makes authentication economical within the modeled range. Supabase also publishes a Free plan with 50,000 MAU, although its other resource limits and inactivity policy require a separate deployment decision. [Supabase plan limits](https://supabase.com/pricing)

**Choose Better Auth** when owning the authentication runtime and data model is an explicit architectural requirement, and the team can operate it within the cost threshold.

For the database side of the same decision, use the [Supabase, Neon, and Turso receipt](/posts/supabase-vs-neon-vs-turso-solo-saas-receipt/). Record the selected plan, billable-user definition, operating-cost assumptions, and migration trigger in [Next Session](/go/buy-next-session/) before implementation begins.
