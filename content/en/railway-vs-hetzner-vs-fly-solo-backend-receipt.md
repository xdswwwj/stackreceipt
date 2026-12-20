---
title: "Railway vs Hetzner Cloud vs DigitalOcean for Solo FastAPI & Background Workers: 12-Month Receipt"
slug: railway-vs-hetzner-vs-fly-solo-backend-receipt
pillar: solo-infra
date: "2026-12-20"
updated: "2026-12-20"
summary: "Compare 1, 4, and 8 GB FastAPI stacks: Railway at $20–$82.50/mo, DigitalOcean at $6–$48/mo, and Hetzner’s $6 planning baseline."
verdict: "PAY FOR SAVED TIME"
verdict_tone: hybrid
verdict_detail: "At the 4 GB comparison point, Railway offsets its $36.50 monthly premium over the Hetzner baseline if it saves more than 36.5 minutes at $60/hour."
total_monthly: "$6 – $82.50/mo"
total_annual: "$72 – $990/yr"
setup_time: "60 min"
tags: ["fastapi", "background-workers", "vps", "infrastructure-cost"]
tool_slug: "selfhost-vs-vps"
product_cta: ""
receipt:
  - label: "Hetzner 4 GB supplied planning baseline"
    value: "$6/mo · $72/yr"
  - label: "DigitalOcean Basic 4 GiB"
    value: "$24/mo · $288/yr"
  - label: "Railway Pro: 4 GB usage scenario"
    value: "$42.50/mo · $510/yr"
  - label: "DigitalOcean Basic 8 GiB"
    value: "$48/mo · $576/yr"
  - label: "Railway Pro: 8 GB usage scenario"
    value: "$82.50/mo · $990/yr"
chart:
  title: "4 GB comparison: monthly infrastructure subtotal"
  subtitle: "Hetzner supplied baseline; DigitalOcean capacity; Railway modeled consumption. Excludes tax, backups, and databases."
  unit: "$"
  bars:
    - label: "Hetzner Cloud"
      sub: "4 GB · supplied planning baseline"
      value: 6
      display: "$6/mo"
      tone: best
    - label: "DigitalOcean"
      sub: "4 GiB · Basic Regular"
      value: 24
      display: "$24/mo"
      tone: neutral
    - label: "Railway Pro"
      sub: "4 GB average RAM · 0.10 average vCPU"
      value: 42.5
      display: "$42.50/mo"
      tone: warn
faqs:
  - q: "Does Railway Pro add $20 on top of the $42.50 usage estimate?"
    a: "No. The $20 minimum includes $20 of usage. Modeled usage of $42.50 produces a $42.50 monthly subtotal, or $510 across 12 identical modeled months."
  - q: "Does powering off a DigitalOcean Basic Droplet stop billing?"
    a: "No. The reserved Droplet remains billable until destroyed. A retained 4 GiB Basic Regular Droplet reaches its $24 monthly cap even when powered off."
  - q: "How much maintenance time justifies Railway at the 4 GB comparison point?"
    a: "Against the $6 Hetzner planning baseline, Railway costs $36.50 more per month. At an assumed $60/hour, saving more than 36.5 minutes monthly offsets that premium."
sources:
  - label: "Railway Pricing Plans"
    url: "https://docs.railway.com/pricing/plans"
    checked: "2026-12-20"
  - label: "Railway Understanding Your Bill"
    url: "https://docs.railway.com/pricing/understanding-your-bill"
    checked: "2026-12-20"
  - label: "DigitalOcean Droplet Pricing"
    url: "https://www.digitalocean.com/pricing/droplets"
    checked: "2026-12-20"
  - label: "DigitalOcean Droplet Billing Documentation"
    url: "https://docs.digitalocean.com/products/droplets/details/pricing/"
    checked: "2026-12-20"
  - label: "DigitalOcean Product Catalog Public Preview"
    url: "https://docs.digitalocean.com/reference/api/reference/product-catalog-public-preview/"
    checked: "2026-12-20"
  - label: "Hetzner Cost-Optimized Cloud"
    url: "https://www.hetzner.com/cloud/cost-optimized/"
    checked: "2026-12-20"
  - label: "Hetzner Cloud Billing FAQ"
    url: "https://docs.hetzner.com/cloud/billing/faq/"
    checked: "2026-12-20"
  - label: "FastAPI Deployment Concepts"
    url: "https://fastapi.tiangolo.com/deployment/concepts/"
    checked: "2026-12-20"
---

## The decision is memory cost versus operating time

For a solo FastAPI application with background workers, Railway buys deployment convenience. A VPS buys a reserved resource envelope with a predictable compute subtotal.

At the **4 GB comparison point**, this model produces **$510 annually on Railway Pro**, **$288 on DigitalOcean Basic**, and **$72 using the supplied Hetzner planning baseline**. These are infrastructure projections, not measured invoices or equivalent performance benchmarks.

Railway is defensible when its deployment workflow saves enough engineering time. A VPS becomes compelling when memory stays resident, the workload fits comfortably, and maintaining Linux is already routine.

The receipt covers **12 identical modeled months** at the listed rates. It does not claim a historical operating trial or guarantee future prices.

## Define the footprint before comparing prices

The workload consists of a FastAPI web process and a separate background worker. Database and durable queue infrastructure are outside this receipt and must be budgeted separately.

The scenarios use these explicit assumptions:

- Railway holds **1, 4, or 8 GB of average aggregate billable memory** across the application services.
- Railway consumes **0.10 average vCPU** and sends **10 GB of billable outbound traffic monthly** in every scenario.
- Railway uses Pro, with its **$20 monthly minimum**.
- DigitalOcean uses bundled **Basic Regular** Droplets.
- No paid persistent application volume, backup service, load balancer, or additional public IP charge is included.

CPU consumption is an input, not a prediction. A worker performing continuous media conversion or intensive computation requires a different model.

The memory comparison also has an important boundary: **Railway consumption and VPS capacity are different quantities**. A VPS must accommodate its operating system, container runtime, application peaks, and deployment overlap. An application consuming the entire advertised memory allocation needs a larger server.

DigitalOcean labels its allocations in GiB; Railway publishes GB-based billing. The table preserves those labels and compares purchasing decisions rather than claiming byte-for-byte equivalence.

## The 12-month comparison

Railway publishes container rates of **$10 per GB-month**, **$20 per vCPU-month**, and **$0.05 per GB of egress**. This receipt uses those published monthly equivalents; actual metered totals depend on consumption and billing duration. [Railway pricing plans](https://docs.railway.com/pricing/plans).

| Memory comparison point | Railway Pro: modeled monthly / annual | DigitalOcean Basic Regular: monthly / annual | Hetzner Cloud: planning monthly / annual |
|---|---:|---:|---:|
| 1 GB / 1 GiB | $20 / $240 | $6 / $72 | $6 / $72 using the supplied 4 GB baseline |
| 4 GB / 4 GiB | $42.50 / $510 | $24 / $288 | $6 / $72 using the supplied 4 GB baseline |
| 8 GB / 8 GiB | $82.50 / $990 | $48 / $576 | Current 8 GB quote required |

DigitalOcean’s listed bundled prices support the figures above. Its Basic plans use shared CPU resources, so these prices do not establish sustained worker throughput. [DigitalOcean Droplet pricing](https://www.digitalocean.com/pricing/droplets).

**Hetzner’s $6 is the supplied editorial planning baseline, not a newly verified checkout quote.** The official page identifies the CX23 with 4 GB and CX33 with 8 GB, but the retrieved page did not expose usable prices and showed availability restrictions. An exact current CX33 annual receipt therefore remains unquoted. Confirm region, availability, currency, and networking charges before purchasing. [Hetzner cost-optimized cloud](https://www.hetzner.com/cloud/cost-optimized/).

The headline range includes only numeric scenarios in the table. It excludes the unquoted Hetzner configuration.

## Reproduce the Railway arithmetic

Railway’s included usage prevents double-counting the subscription. The modeled subtotal is:

```text
monthly = max(plan minimum,
              average RAM × RAM rate
              + average vCPU × CPU rate
              + billable egress × egress rate)
```

The following Python command runs without dependencies:

```bash
python3 - <<'PY'
from decimal import Decimal as D

plan_minimum = D("20")
average_vcpu = D("0.10")
egress_gb = D("10")

for ram_gb in (1, 4, 8):
    usage = D(ram_gb) * D("10")
    usage += average_vcpu * D("20")
    usage += egress_gb * D("0.05")
    monthly = max(plan_minimum, usage)
    print(
        f"{ram_gb} GB: "
        f"${monthly:.2f}/mo | ${monthly * 12:.2f}/yr"
    )
PY
```

The minimum matters most in the smallest scenario. Idle processes still retain memory, and separately deployed staging services add consumption. Inspect aggregate usage across the project. [Railway billing explanation](https://docs.railway.com/pricing/understanding-your-bill).

## Use DigitalOcean’s new pricing API as a cross-check

DigitalOcean’s Product Catalog is in **public preview**. Its endpoints require no authentication. Search by the exact size slug, then inspect the returned SKU, currency, billing unit, and monthly cap. [DigitalOcean Product Catalog documentation](https://docs.digitalocean.com/reference/api/reference/product-catalog-public-preview/).

```bash
curl --fail --silent --show-error --get \
  'https://api.digitalocean.com/v2/catalog/product-groups/droplets/skus' \
  --data-urlencode 'filter=size_slug=s-2vcpu-4gb'
```

For an existing Droplet, compare its size slug and region with the catalog result and control-panel configuration. Follow the SKU through `/v2/catalog/products?sku=...` for its detailed price record.

Catalog agreement confirms the advertised compute price. A complete receipt must also reconcile the invoice’s storage, networking, backup, and other charges. No account-level Droplet or invoice inspection was performed for this article.

Keep the product family explicit: DigitalOcean documents monthly caps for bundled CPU Droplets, while v5 configurations have no monthly usage cap. Powering off a retained Droplet does not end billing. [DigitalOcean billing documentation](https://docs.digitalocean.com/products/droplets/details/pricing/).

## Background workers change the operating decision

Separate the web and worker processes so job failures, memory limits, and deployments can be controlled independently. Durable work also needs durable job state: acknowledgment after successful completion, retries, idempotent handlers, and recovery after interruption.

Memory must be evaluated across those processes. Increasing web-worker count can multiply application memory because processes generally maintain separate memory spaces. Measure before adding concurrency. [FastAPI deployment concepts](https://fastapi.tiangolo.com/deployment/concepts/).

For a small VPS, cap worker concurrency and test peak memory while the API serves requests. Include image pulls, application startup, and replacement-process overlap. A deployment that fits only after the old process exits has little room for uninterrupted replacement.

On Railway, configure web and worker start commands separately and check each service’s consumption. A worker polling a queue may stay active even while the public API receives no requests. Price the resident workload accordingly.

On a VPS, the operator owns host updates, firewall configuration, TLS termination, process supervision, monitoring, and recovery. Hetzner also bills Primary IPs separately; its compute baseline should not be mistaken for a complete public-service invoice. [Hetzner billing FAQ](https://docs.hetzner.com/cloud/billing/faq/).

## Put a price on the maintenance difference

At the 4 GB comparison point, Railway’s premium is **$36.50 monthly over the Hetzner baseline**, or **$438 annually**.

With an explicitly assumed labor value of **$60/hour**, the monthly break-even is:

```text
$36.50 ÷ $60/hour × 60 minutes/hour = 36.5 minutes
```

This threshold concerns *additional* VPS operating time. Application debugging and database design remain necessary on either platform.

Against DigitalOcean, Railway’s premium is **$18.50 monthly**, or **$222 annually**, at that same comparison point. The corresponding labor threshold is **18.5 minutes monthly** under the same assumption.

The frontmatter’s **60 min setup time** is a planning allowance for pricing review and deployment preparation, not a measured deployment benchmark. Production readiness depends on the application and recovery requirements.

Choose Railway when saved deployment and host-management time exceeds its premium. Choose a VPS when measured resource needs fit with headroom and the operating workload is acceptable. For Hetzner, obtain the current quote before turning the planning baseline into a purchase decision.

Treat backups and restoration as separate budget items from the outset. For managed database costs, pair this receipt with the [solo SaaS database comparison](/posts/supabase-vs-neon-vs-turso-solo-saas-receipt/).
