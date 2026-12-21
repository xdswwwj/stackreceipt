---
title: "Firecrawl vs Apify vs Self-Hosted Playwright: AI Agent & RAG Web Scraping Cost Receipt"
slug: firecrawl-vs-apify-ai-rag-scraping-receipt
pillar: ai-coding-economics
date: "2026-12-21"
updated: "2026-12-21"
summary: "Compare Firecrawl $19/$99, Apify's updated $19/$199 plans, and $18 VPS Playwright at 5,000 pages, with proxy and retry break-even math."
verdict: "BUY BACK MAINTENANCE"
verdict_tone: hybrid
verdict_detail: "At 5,000 usable pages, a $6 VPS beats Firecrawl Hobby only while proxy spend plus maintenance stays below $13 per month."
total_monthly: "$18 – $199/mo"
total_annual: "$216 – $2,388/yr"
setup_time: "60 min planning allowance"
tags: ["web-scraping", "rag", "firecrawl", "apify"]
tool_slug: "llm-cost-calculator"
product_cta: "next-session"
receipt:
  - label: "VPS Playwright: $6 server + $12 assumed proxy"
    value: "$18/mo"
  - label: "Firecrawl Hobby: 5,000 basic scrape credits"
    value: "$19/mo"
  - label: "Apify Starter: $19 minimum; $20 modeled usage"
    value: "$20/mo"
  - label: "Firecrawl Standard: 100,000 basic scrape credits"
    value: "$99/mo"
  - label: "Apify Scale: $199 minimum; $17.65 modeled usage"
    value: "$199/mo"
chart:
  title: "Monthly extraction cost for 5,000 usable pages"
  subtitle: "Modeled monthly billing; excludes labor, tax, storage, extra transfer, and downstream AI"
  unit: "$"
  bars:
    - label: "VPS Playwright"
      sub: "$6 server; assumed $12 proxy"
      value: 18
      display: "$18/mo"
      tone: best
    - label: "Firecrawl Hobby"
      sub: "5,000 basic scrape credits"
      value: 19
      display: "$19/mo"
      tone: best
    - label: "Apify Starter"
      sub: "$20 compute and proxy usage"
      value: 20
      display: "$20/mo"
      tone: neutral
    - label: "Firecrawl Standard"
      sub: "5,000 of 100,000 credits used"
      value: 99
      display: "$99/mo"
      tone: warn
    - label: "Apify Scale"
      sub: "$17.65 usage within $199 minimum"
      value: 199
      display: "$199/mo"
      tone: high
faqs:
  - q: "Is Apify Starter still $29 per month?"
    a: "The supplied December 18 baseline lists $29, but the official pricing page checked December 21 lists $19 with $19 in usage. This receipt uses the verified $19 minimum; modeled compute and proxy usage raises Starter to $20."
  - q: "When does VPS Playwright beat Firecrawl Hobby?"
    a: "At 5,000 usable pages, the $6 server leaves $13 for proxies and maintenance before reaching Hobby's $19 monthly price. With 1.5 GB of proxy traffic and no labor charge, the proxy rate must stay below approximately $8.67/GB."
  - q: "Does Firecrawl Standard cost $0.99 per 1,000 extracted pages?"
    a: "Only at full utilization of 100,000 credits with one credit per usable page. At this receipt's 5,000-page workload, its $99 monthly bill equals $19.80 per 1,000 usable pages."
sources:
  - label: "Firecrawl official pricing"
    url: "https://www.firecrawl.dev/pricing"
    checked: "2026-12-21"
  - label: "Firecrawl Scrape documentation"
    url: "https://docs.firecrawl.dev/features/scrape"
    checked: "2026-12-21"
  - label: "Apify official pricing"
    url: "https://apify.com/pricing"
    checked: "2026-12-21"
  - label: "Apify Actor usage and resources"
    url: "https://docs.apify.com/actors/running/usage-and-resources"
    checked: "2026-12-21"
  - label: "Playwright network documentation"
    url: "https://playwright.dev/docs/network"
    checked: "2026-12-21"
  - label: "Hetzner Cloud infrastructure reference"
    url: "https://www.hetzner.com/cloud/"
    checked: "2026-12-21"
---

## The receipt: self-hosting saves $1 before maintenance

For **5,000 usable pages per month**, the modeled extraction bill is **$18 for VPS Playwright, $19 for Firecrawl Hobby, and $20 for Apify Starter**. Firecrawl Standard and Apify Scale cost substantially more at this workload because their monthly commitments are underused.

These are scenario calculations, not measured performance results. The decisive variables are accepted output, browser runtime, proxy bytes, retries, and maintenance.

A pricing correction matters before comparing anything: the supplied December 18 baseline lists Apify Starter at **$29**. The [official Apify pricing page](https://apify.com/pricing) checked December 21 lists **$19**, while Scale remains **$199**. This receipt uses the live minimum. An existing account with different contractual terms needs its own calculation.

## Define a usable page before dividing the bill

The denominator is a page that passes extraction checks and can enter the RAG ingestion pipeline. A successful HTTP response containing a challenge screen, navigation shell, or empty article does not qualify.

The common workload assumes:

- **5,000 accepted pages**, each producing cleaned article text or Markdown.
- **1.2 attempts per accepted page** for Playwright and Apify: **6,000 attempts**.
- **0.25 MB of billable proxy traffic per attempt**, using decimal units: **1.5 GB** total.
- An Apify worker allocated **4 GB for 10 hours**, including retries: **40 compute units**.
- A **$6 monthly VPS budget**, taken from the supplied infrastructure baseline.
- An independent VPS proxy quote assumed at **$8/GB**.

The VPS proxy rate is a sensitivity input, not a verified offer or an entitlement to use Apify’s proxy service externally. The server budget also needs a checkout check for region, currency, networking, and tax; the [Hetzner Cloud page](https://www.hetzner.com/cloud/) does not establish a universal $6 configuration.

For Firecrawl, assume every accepted page requires one basic scrape credit, with no duplicate billable successes or charged error pages. No-result scrapes are uncharged, but some returned error pages consume credits. Its [official pricing rules](https://www.firecrawl.dev/pricing) therefore make content validation relevant to both quality and cost.

All figures exclude labor, tax, storage, additional platform transfer, paid Actor charges, embeddings, vector databases, and downstream model inference. The setup allowance is a planning estimate, not a deployment benchmark.

## Compare monthly spend and cost per 1,000 pages

| Option | Monthly commitment | Modeled resource calculation | Modeled monthly bill | Per 1,000 usable pages |
|---|---:|---|---:|---:|
| VPS Playwright | $6 server | $6 + 1.5 GB × assumed $8/GB | **$18** | **$3.60** |
| Firecrawl Hobby | $19 | 5,000 basic scrape credits included | **$19** | **$3.80** |
| Apify Starter | $19 prepaid usage | 40 CU × $0.20 + 1.5 GB × $8 | **$20** | **$4.00** |
| Firecrawl Standard | $99 | 5,000 of 100,000 credits used | **$99** | **$19.80** |
| Apify Scale | $199 prepaid usage | 40 CU × $0.16 + 1.5 GB × $7.50 | **$199** | **$39.80** |

Apify’s modeled resource usage is **$20 on Starter** and **$17.65 on Scale**. Included usage offsets those charges; adding the subscription again would double-count the allowance. Scale still requires its **$199 minimum**. The calculation assumes a custom Actor without an additional Store fee; actual Actor pricing can introduce other charges. See [Apify’s pricing and billing components](https://apify.com/pricing).

The annual range of **$216–$2,388** means twelve identical months under these assumptions. It does not apply annual subscription discounts.

## Credit capacity and page economics are different

Firecrawl Hobby’s full-allocation rate is:

```text
$19 / 5,000 credits × 1,000 = $3.80 per 1,000 credits
```

Standard’s corresponding rate is:

```text
$99 / 100,000 credits × 1,000 = $0.99 per 1,000 credits
```

That lower rate requires utilization. Buying Standard for the modeled workload still costs **$19.80 per 1,000 usable pages**.

Also distinguish Markdown extraction from model-based structured extraction. Firecrawl’s [Scrape documentation](https://docs.firecrawl.dev/features/scrape) lists **four additional credits per page for JSON mode**. Basic scraping plus JSON therefore requires **five credits per page**: **5,000 pages consume 25,000 credits**. The Hobby comparison above no longer covers that workload.

Keep extraction formats consistent across providers. Comparing managed JSON generation against raw browser text hides part of the processing bill.

## Calculate the proxy and maintenance break-even

For the fixed workload:

```text
VPS monthly cost = $6 + 1.5 × proxy_price_per_GB + maintenance_cost

VPS beats Firecrawl Hobby when:
1.5 × proxy_price_per_GB + maintenance_cost < $13
```

With maintenance priced at zero, the proxy threshold is approximately **$8.67/GB**. At the assumed **$8/GB**, proxy spend reaches **$12**, leaving only **$1** of monthly savings.

At an illustrative labor rate of **$60/hour**, **one minute of maintenance per month** consumes that saving. This is why an inexpensive VPS can be an expensive operating choice.

Run this calculator locally with Python:

```python
pages = 5_000
attempts_per_page = 1.2
mb_per_attempt = 0.25
proxy_gb = pages * attempts_per_page * mb_per_attempt / 1_000
compute_units = 4 * 10  # allocated GB multiplied by elapsed hours

costs = {
    "VPS Playwright": 6 + proxy_gb * 8,
    "Firecrawl Hobby": 19,
    "Apify Starter": max(19, compute_units * 0.20 + proxy_gb * 8),
    "Firecrawl Standard": 99,
    "Apify Scale": max(199, compute_units * 0.16 + proxy_gb * 7.50),
}

for name, monthly in costs.items():
    per_thousand = monthly / pages * 1_000
    print(f"{name}: ${monthly:.2f}/mo; ${per_thousand:.2f}/1,000 pages")

threshold = (19 - 6) / proxy_gb
print(f"VPS proxy break-even, excluding labor: ${threshold:.2f}/GB")
```

This is an accounting model. It does not establish that the VPS can complete the workload or that any provider will successfully extract every target.

## Anti-bot friction changes the denominator

Proxy access does not guarantee usable content. Challenges, throttling, incomplete rendering, and repeated navigation can increase traffic and runtime while producing no accepted documents.

Holding bytes per attempt constant, increasing attempts per accepted page from **1.2 to 2.0** raises monthly proxy traffic from **1.5 GB to 2.5 GB**. At the assumed VPS rate, its bill rises to **$26** before labor. The original Apify runtime estimate would also need remeasurement.

Measure allocated memory and total elapsed runtime together. Apify defines compute units through memory allocation over time; lowering memory can extend runtime and erase the expected saving. Its [resource documentation](https://docs.apify.com/actors/running/usage-and-resources) explains that relationship.

Playwright supports network monitoring and request interception, which can help measure traffic and remove unnecessary resources. Validate that content remains complete after changes; the [network documentation](https://playwright.dev/docs/network) describes those controls.

A pilot should record accepted documents, attempts, billable bytes, runtime, and extraction failures. Stop repeated failures and review access requirements before increasing spend.

## Choose according to the operating burden

Choose **Firecrawl Hobby** when basic Markdown ingestion fits its allowance and predictable integration matters. Its modeled premium over self-hosting is only **$1 per month**.

Choose **Apify Starter** when custom Actor logic and managed execution justify its resource-based bill. Upgrade to Scale when measured usage or required platform limits support the commitment.

Choose **VPS Playwright** when the browser infrastructure already exists, target pages are stable, and maintenance is inexpensive. Its strongest case depends on actual proxy consumption and operating effort.

For agent-driven crawls, apply URL scope, retry ceilings, and spending limits before scheduling recurring ingestion. The [agent guardrails receipt](/posts/mcp-server-agent-guardrails-runaway-cost-receipt/) covers that control layer.

Keep a reproducible handover of workload assumptions, accepted-page counts, and billing exports. If the workflow spans coding sessions, [Next Session](/go/buy-next-session/) is the optional handover CTA; the purchasing decision should follow the measured receipt.
