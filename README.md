# StackReceipt (스택영수증)

**Live Site:** https://xdswwwj.github.io/stackreceipt/ (EN) · https://xdswwwj.github.io/stackreceipt/ko/ (KO)

> Real cost breakdowns, reproducible benchmarks, and zero-fluff workflows for AI coding tools, local automation, and solo-builder stacks.

## What Makes StackReceipt Different
- **Itemized Cost Receipts First**: Every post opens with verified monthly costs, 12-month TCO, setup time, official source links, and a clear verdict (`BUY / SELF-HOST / HYBRID / SKIP`).
- **Interactive Client-Side Calculators**: Zero-backend browser calculators backed by `config/pricing-2026.json` (LLM API + prompt caching, Mac mini M4 vs Cloud VPS break-even, AI Coding Subscription stack auditor).
- **Bilingual EN + KO (`hreflang`)**: Global English high-RPM primary edition paired with localized Korean coverage.
- **Built for SEO & GEO**: Auto-generates `/llms.txt`, `/llms-full.txt`, JSON-LD (`TechArticle`, `FAQPage`, `SoftwareApplication`, `BreadcrumbList`), RSS 2.0, JSON Feed, `sitemap.xml`, `ads.txt`, and 1200×630 OG PNGs.
- **Fail-Closed Autonomous Growth Engine**: Daily cloud trend scanner (`scripts/discover.py`) + scheduled local bilingual writer & cross-model critic (`scripts/autoblog.py`) + strict pre-publish validator (`scripts/audit.py`).

## Quick Local Commands
```bash
uv run python -m engine.build                   # Build static site into dist/
uv run python scripts/audit.py                  # Run SEO/GEO/Schema/Link/Security audit
uv run python -m unittest discover -s tests -v  # Run full test suite
uv run python scripts/discover.py               # Scan public HN/Dev.to signals & score backlog
uv run python scripts/autoblog.py --dry-run     # Preview next scheduled bilingual topic
```

## Monetization Architecture
See [STRATEGY.md](STRATEGY.md) and `config/monetization.json` for centralized `/go/<slug>/` affiliate routing, first-party digital toolkit CTAs, display ad readiness (`ads.txt` + full Privacy/Disclosure/Methodology pages), and sponsor kit details.
