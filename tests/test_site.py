"""Automated verification suite for StackReceipt build, SEO/GEO audit, security, and discovery scoring."""
from __future__ import annotations

from datetime import datetime, timezone
import json
import shutil
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.build import build_site
from engine.config import SiteConfig
from engine.templates import render_calculator_widget, render_product_cta_box
from scripts import ai_copywriter, ai_operator, autoblog, install_scheduler
from scripts.audit import audit_site
from scripts.discover import score_queue


class StackReceiptTests(unittest.TestCase):
    def test_full_build_and_audit_zero_errors(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "dist"
            stats = build_site(ROOT, out_dir=out)
            self.assertGreaterEqual(stats["en_posts"], 8)
            self.assertEqual(stats["en_posts"], stats["ko_posts"])
            self.assertEqual(stats["tools"], 10)
            self.assertEqual(stats["comparisons"], 48)
            errors, audit_stats = audit_site(ROOT, dist_dir=out)
            self.assertEqual(errors, [], f"Audit errors: {errors}")
            self.assertGreaterEqual(audit_stats["sitemap_urls"], 124)
            dates = {row.findtext("{*}loc"): row.findtext("{*}lastmod")
                     for row in ET.parse(out / "sitemap.xml").getroot()}
            cfg = SiteConfig.load(ROOT)
            for locale in ("en", "ko"):
                def modified(path):
                    return dates[cfg.abs_url(cfg.lang_path(locale, path))]
                for slug in ("csv-diff-lite", "srt-bilingual-checker"):
                    updated = json.loads((ROOT / f"tools/{slug}.json").read_text())["updated"]
                    self.assertEqual(modified(f"/tools/{slug}/"), updated)
                    self.assertGreaterEqual(modified("/tools/"), updated)
                self.assertEqual(modified("/toolkits/"), cfg.monetization["toolkits_updated"])
                self.assertEqual(modified("/posts/offline-browser-workflows-csv-srt-sku-privacy/"),
                                 cfg.monetization["products"]["offline-ops-kit"]["verified_at"])
                self.assertEqual(modified("/compare/"), cfg.pricing["verified_date"])
            # GEO, open dataset, live SVG badge, sponsor media kit, /stats/, Tool #10 & embed iframe artifacts must exist
            self.assertIn("StackReceipt", (out / "llms.txt").read_text(encoding="utf-8"))
            self.assertIn("Itemized Receipt", (out / "llms-full.txt").read_text(encoding="utf-8"))
            self.assertTrue((out / "pricing.json").is_file())
            self.assertTrue((out / "benchmarks.json").is_file())
            self.assertTrue((out / "badges/claude-sonnet-5-5.svg").is_file())
            self.assertTrue((out / "datasets/index.html").is_file())
            self.assertTrue((out / "ko/datasets/index.html").is_file())
            self.assertEqual((out / "model-rates.csv").read_text(), cfg.model_rates)
            self.assertEqual((out / "model-rates-2026-12-18.csv").read_text(), cfg.archived_rates)
            for lang in ("", "ko/"):
                datasets = (out / lang / "datasets/index.html").read_text()
                self.assertIn(f'/{lang}tools/csv-diff-lite/?example=api-rates#compare-rates', datasets)
                self.assertIn("model_checked_on", datasets)
                self.assertIn("model-rates-2026-12-18.csv", datasets)
                self.assertIn('text/csv', datasets)
                for row in cfg.pricing["llm_apis"]:
                    self.assertIn(row["source_url"], datasets)
            self.assertTrue((out / "stats/index.html").is_file())
            self.assertTrue((out / "ko/stats/index.html").is_file())
            self.assertTrue((out / "tools/my-stack-receipt/index.html").is_file())
            self.assertTrue((out / "embed/saas-stack-tco/index.html").is_file())
            self.assertIn('id="sr-pricing-data"', (out / "embed/saas-stack-tco/index.html").read_text(encoding="utf-8"))
            self.assertIn("SPONSOR MEDIA KIT", (out / "sponsor/index.html").read_text(encoding="utf-8"))
            self.assertIn('"@type": "Dataset"', (out / "datasets/index.html").read_text(encoding="utf-8"))
            self.assertTrue((out / "toolkits/index.html").is_file())
            self.assertTrue((out / "ko/toolkits/index.html").is_file())
            self.assertTrue((out / "go/buy-long2short/index.html").is_file())
            self.assertTrue((out / "go/buy-next-session/index.html").is_file())
            redirect = (out / "go/buy-sku-photo-desk/index.html").read_text()
            self.assertIn("https://9342836683147.gumroad.com/l/zzmcbi?", redirect)
            self.assertIn("utm_campaign=sku-photo-desk", redirect)
            for locale, query in (("", ""), ("ko", "?lang=ko")):
                guide = (out / locale / "posts/offline-browser-workflows-csv-srt-sku-privacy/index.html").read_text()
                catalog = (out / locale / "toolkits/index.html").read_text()
                self.assertIn(f'href="https://dev-do.dev/tools/row-keeper-cojxk/{query}#check"', catalog)
                self.assertIn('/go/buy-row-keeper/', catalog)
                self.assertEqual(guide.count('class="workflow-list"'), 1)
                self.assertIn("rename-product-images-from-excel/#views", guide)
                self.assertIn("merge-two-srt-files/#sync-test", guide)
                self.assertNotIn("StackReceipt Offline Toolkits (Next Session", guide)
                for entry in (guide, catalog):
                    self.assertIn(f'href="https://dev-do.dev/tools/sku-photo-desk/{query}#preview"', entry)
                    self.assertIn("19,900", entry)
                    for key in ("sku-photo-desk", "csv-change-desk", "bilingual-srt-desk"):
                        self.assertIn(f"/go/buy-{key}/", entry)
                self.assertIn('"price": "19900"', catalog)
            for lang, query in (("", ""), ("ko", "?lang=ko")):
                trial = f"https://dev-do.dev/tools/long2short-studio/{query}#try"
                for entry in ("tools/shorts-saas-tco", "tools/srt-bilingual-checker",
                              "embed/shorts-saas-tco", "embed/srt-bilingual-checker", "toolkits"):
                    html = (out / lang / entry / "index.html").read_text()
                    self.assertIn(f'href="{trial}"', html)
                    if entry != "embed/shorts-saas-tco":
                        self.assertIn(f'href="https://dev-do.dev/tools/bilingual-srt-desk/{query}#timing"', html)
                    if entry == "tools/shorts-saas-tco":
                        self.assertIn("500 MiB", html)
                        self.assertNotIn("sample still", html)
                    if entry in ("tools/shorts-saas-tco", "toolkits"):
                        self.assertIn("/go/buy-long2short/", html)
                        self.assertIn("49,900", html)
                        self.assertIn("한국어 편집기" if lang else "Korean editor", html)
                        self.assertNotIn("2개월이면 본전", html)
                        self.assertNotIn("Replaces $20", html)
                    if entry == "tools/srt-bilingual-checker":
                        suffix = "&amp;lang=ko" if lang else ""
                        self.assertIn(f'href="https://dev-do.dev/tools/bilingual-srt-desk/?sample=studio{suffix}#timing"', html)
                        self.assertIn('name="trim_overlap"', html)
                        self.assertIn('data-download-srt disabled', html)
                        self.assertNotIn("/go/buy-long2short/", html)
                        self.assertIn("/go/buy-bilingual-srt-desk/", html)
            for tool, slug, code, preview in (
                ("csv-diff-lite", "csv-change-desk", "gskcsc", "#preview"),
                ("srt-bilingual-checker", "bilingual-srt-desk", "tqbomf", "#timing"),
            ):
                redirect = (out / f"go/buy-{slug}/index.html").read_text()
                self.assertIn(f"https://9342836683147.gumroad.com/l/{code}?", redirect)
                self.assertIn("utm_source=stackreceipt", redirect)
                for locale in ("", "ko"):
                    page = (out / locale / f"tools/{tool}/index.html").read_text()
                    for html in (page, (out / locale / "toolkits/index.html").read_text()):
                        self.assertIn(f"/go/buy-{slug}/", html)
                        query = "?lang=ko" if locale == "ko" else ""
                        self.assertIn(f"https://dev-do.dev/tools/{slug}/{query}{preview}", html)
                        if slug == "csv-change-desk":
                            self.assertIn("20,000", html)
                            self.assertIn("125,000", html)
                        self.assertIn("4,990", html)
                    self.assertNotIn("OWN DIGITAL TOOLKIT · ₩12,000", page)
                    if tool == "csv-diff-lite":
                        photo_query = "?lang=ko" if locale == "ko" else ""
                        self.assertIn(f'href="https://dev-do.dev/tools/sku-photo-desk/{photo_query}#sheet"', page)
                        self.assertIn("00041.png", page)
                        self.assertNotIn("sku-photo-desk/#preview", page)
                        self.assertIn("data-download-csv", page)
                        self.assertIn("1,000", page)
                        self.assertIn("https://dev-do.dev/tools/guides/check-shopify-variant-images-by-sku/", page)
                        self.assertIn("https://dev-do.dev/tools/guides/rename-product-photos-by-sku/#delivery", page)
            self.assertTrue((out / "og/home-en.png").is_file())
            self.assertTrue((out / "og/home-ko.png").is_file())

    def test_workflow_prices_require_a_matching_live_destination(self) -> None:
        cfg = SiteConfig.load(ROOT)
        offers = cfg.monetization["products"]
        offers["sku-photo-desk"]["live"] = False
        offers["csv-change-desk"]["live_url"] = ""
        html = render_product_cta_box("offline-ops-kit", cfg, "en")
        self.assertNotIn("SKU Photo Desk", html)
        self.assertNotIn("CSV Change Desk", html)
        self.assertIn("Bilingual SRT Desk", html)
        self.assertIsNone(cfg.routed_product("sku-photo-desk"))
        self.assertIsNone(cfg.routed_product("csv-change-desk"))
        link = cfg.monetization["links"]["buy-bilingual-srt-desk"]
        link.update(active_affiliate=True, affiliate_url="https://example.org/wrong-destination")
        self.assertIsNone(cfg.routed_product("bilingual-srt-desk"))
        self.assertEqual(render_product_cta_box("bilingual-srt-desk", cfg, "ko"), "")
        self.assertNotIn("bilingual-srt-desk/", render_calculator_widget("srt-bilingual-checker", cfg, "ko"))
        link.update(active_affiliate=False)
        cfg.monetization["links"]["buy-bilingual-srt-desk"]["base_url"] = "https://example.org/stale"
        self.assertEqual(render_product_cta_box("offline-ops-kit", cfg, "en"), "")

    def test_cli_entry_point_runs_cleanly(self) -> None:
        from stackreceipt_cli.cli import main as cli_main
        from stackreceipt_cli.mcp_server import handle_rpc
        self.assertEqual(cli_main(["llm", "--calls", "100"]), 0)
        self.assertEqual(cli_main(["automation", "--runs", "2000", "--steps", "5"]), 0)
        self.assertEqual(cli_main(["saas"]), 0)
        init_res = handle_rpc({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
        self.assertEqual(init_res["result"]["serverInfo"]["name"], "stackreceipt-mcp")
        call_res = handle_rpc({"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "compare_automation_cost", "arguments": {"runs_per_month": 3000, "steps_per_run": 6}}})
        self.assertIn("Self-Hosted n8n", call_res["result"]["content"][0]["text"])

    def test_sandbox_audit_copies_data_and_passes(self) -> None:
        sample_en = (ROOT / "content/en/llm-api-pricing-receipt-2026.md").read_text(encoding="utf-8")
        sample_ko = (ROOT / "content/ko/llm-api-pricing-receipt-2026.md").read_text(encoding="utf-8")
        errs = autoblog._sandbox_audit(ROOT, "llm-api-pricing-receipt-2026", sample_en, sample_ko)
        self.assertEqual(errs, [], f"Sandbox audit failed: {errs}")

    def test_affiliate_router_and_nofollow(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "dist"
            build_site(ROOT, out_dir=out)
            go_html = (out / "go/hetzner-cloud/index.html").read_text(encoding="utf-8")
            self.assertIn("https://www.hetzner.com/cloud/", go_html)
            self.assertIn('name="robots" content="noindex,nofollow"', go_html)
            self.assertIn('rel="sponsored nofollow noopener"', go_html)

    def test_audit_blocks_cliche_and_secret_leak(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            stage = Path(td) / "stage"
            for sub in ("config", "content", "tools"):
                shutil.copytree(ROOT / sub, stage / sub)
            bad_post = stage / "content/en/llm-api-pricing-receipt-2026.md"
            bad_post.write_text(
                bad_post.read_text(encoding="utf-8") + "\n\nIn today's fast-paced world, secret sk-ant-1234567890abcdef leaked.\n",
                encoding="utf-8",
            )
            build_site(stage, out_dir=stage / "dist")
            errors, _ = audit_site(stage, dist_dir=stage / "dist")
            joined = "\n".join(errors)
            self.assertIn("Banned AI cliché", joined)
            self.assertIn("API key", joined)

    def test_discover_scores_underrepresented_pillars_and_signals(self) -> None:
        base_queue = score_queue(ROOT, signals=[])
        self.assertGreaterEqual(base_queue["pending_count"], 1)
        target = next(x for x in base_queue["items"] if x["status"] == "pending" and x.get("keywords"))
        kw = target["keywords"][0]
        fake_signals = [
            {"source": "hackernews", "title": f"Empirical {kw} pricing breakdown for solo builders", "points": 240, "comments": 95},
        ]
        queue = score_queue(ROOT, signals=fake_signals)
        matched = next(x for x in queue["items"] if x["slug"] == target["slug"])
        self.assertGreater(matched["score_breakdown"]["trend_match"], 0)
        self.assertTrue(matched["matched_signals"])

    def test_pricing_data_integrity(self) -> None:
        cfg = SiteConfig.load(ROOT)
        self.assertGreaterEqual(len(cfg.pricing["llm_apis"]), 10)
        for m in cfg.pricing["llm_apis"]:
            self.assertGreater(m["input_per_m"], 0)
            self.assertGreater(m["output_per_m"], m["input_per_m"])
            self.assertLessEqual(m["cached_input_per_m"], m["input_per_m"])
            self.assertTrue(m["source_url"].startswith("https://"))

    def test_replenish_queue_adds_valid_candidates_and_rejects_invalid(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            stage = Path(td) / "stage"
            for sub in ("config", "content", "tools"):
                shutil.copytree(ROOT / sub, stage / sub)
            (stage / "data").mkdir(parents=True, exist_ok=True)
            low_queue = {"pending_count": 1, "items": [{"slug": "existing-one", "status": "pending"}]}
            orig_call = autoblog.call_llm
            try:
                autoblog.call_llm = lambda *a, **k: (
                    json.dumps(
                        {
                            "candidates": [
                                {
                                    "slug": "fresh-vercel-r2-egress-receipt",
                                    "pillar": "solo-infra",
                                    "title_en": "Cloudflare R2 vs S3 Egress Receipt",
                                    "title_ko": "Cloudflare R2 vs S3 트래픽 영수증",
                                    "angle": "Zero-egress object storage math.",
                                    "keywords": ["r2", "s3"],
                                    "commercial_intent": 36,
                                    "tool_slug": "",
                                    "product_cta": "",
                                    "go_slugs": ["cloudflare-pages"],
                                },
                                {
                                    "slug": "bad-pillar-item",
                                    "pillar": "nonexistent-pillar",
                                    "title_en": "Bad",
                                    "title_ko": "나쁨",
                                    "angle": "x",
                                },
                            ]
                        }
                    ),
                    "mock",
                )
                updated = autoblog.replenish_queue_if_low(stage, low_queue, [], "auto")
            finally:
                autoblog.call_llm = orig_call
            slugs = {x["slug"] for x in updated["items"]}
            self.assertIn("fresh-vercel-r2-egress-receipt", slugs)
            self.assertNotIn("bad-pillar-item", slugs)

    def test_published_today_guard(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            stage = Path(td)
            (stage / "reports").mkdir(parents=True)
            (stage / "reports/growth-log.md").write_text(
                "# Log\n- **2026-12-27 00:25 UTC** · `published` · `old-post` · writer=`codex` critic=`agy` score=`9/10` — ok\n"
                "- **2026-12-28 01:31 UTC** · `held_draft` · `failed-post` · writer=`codex` critic=`agy` score=`6/10` — fail\n",
                encoding="utf-8",
            )
            dec28_utc = datetime(2026, 12, 28, 5, 0, tzinfo=timezone.utc)
            self.assertFalse(autoblog._published_today(stage, now_local=dec28_utc))
            with (stage / "reports/growth-log.md").open("a", encoding="utf-8") as fh:
                fh.write("- **2026-12-28 02:10 UTC** · `published` · `today-post` · writer=`codex` critic=`agy` score=`9/10` — ok\n")
            self.assertTrue(autoblog._published_today(stage, now_local=dec28_utc))

    def test_ai_operator_topic_merge_and_draft_healing(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            stage = Path(td) / "stage"
            for sub in ("config", "content", "tools"):
                shutil.copytree(ROOT / sub, stage / sub)
            (stage / "data").mkdir(parents=True, exist_ok=True)
            cfg = SiteConfig.load(stage)
            queue = {
                "items": [
                    {
                        "slug": "stuck-payment-receipt",
                        "pillar": "solo-infra",
                        "title_en": "Stuck Payment Receipt",
                        "title_ko": "결제 수수료 영수증",
                        "angle": "Old vague angle",
                        "keywords": ["paddle"],
                        "commercial_intent": 36,
                        "status": "pending",
                    }
                ]
            }
            added = ai_operator._merge_ai_topics(
                stage,
                queue,
                [
                    {
                        "slug": "sentry-vs-posthog-vs-axiom-observability-receipt",
                        "pillar": "solo-infra",
                        "title_en": "Sentry vs PostHog vs Axiom Cost Receipt",
                        "title_ko": "Sentry vs PostHog vs Axiom 관측 비용 영수증",
                        "angle": "Compare free-tier caps and paid event pricing at 100k-5M events/mo.",
                        "keywords": ["sentry", "posthog", "axiom"],
                        "commercial_intent": 39,
                        "tool_slug": "saas-stack-tco",
                        "product_cta": "next-session",
                        "go_slugs": ["hetzner-cloud"],
                    },
                    {
                        "slug": "invalid-pillar-topic",
                        "pillar": "bogus",
                        "title_en": "Bad",
                        "title_ko": "나쁨",
                        "angle": "Invalid",
                    },
                ],
                [],
                cfg,
            )
            self.assertEqual(added, ["sentry-vs-posthog-vs-axiom-observability-receipt"])

            # Verify AI self-healing draft doctor updates failed topic angle & decrements penalty
            (stage / "data/failed-topics.json").write_text(json.dumps({"stuck-payment-receipt": {"count": 2}}), encoding="utf-8")
            (stage / "drafts/rejected-stuck-payment-receipt").mkdir(parents=True, exist_ok=True)
            (stage / "drafts/rejected-stuck-payment-receipt/audit-notes.json").write_text(json.dumps({"issues": ["Missing official fee source"]}), encoding="utf-8")
            orig_call = autoblog.call_llm
            try:
                autoblog.call_llm = lambda *a, **k: (
                    json.dumps({"repaired_angle": "Compare exact official MoR transaction fees (5%+$0.50 vs 4%+$0.40) at $1k, $10k, $50k GMV.", "reset_penalty": True, "note": "Scoped to official fee math"}),
                    "mock",
                )
                healed = ai_operator._heal_failed_topics(stage, queue, "agy")
            finally:
                autoblog.call_llm = orig_call
            self.assertEqual(healed, ["stuck-payment-receipt"])
            fails_after = json.loads((stage / "data/failed-topics.json").read_text(encoding="utf-8"))
            self.assertEqual(fails_after["stuck-payment-receipt"]["count"], 1)
            self.assertTrue(fails_after["stuck-payment-receipt"].get("healed_at"))

    def test_ai_copywriter_and_scheduler_specs(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            stage = Path(td) / "stage"
            for sub in ("config", "content", "tools"):
                shutil.copytree(ROOT / sub, stage / sub)
            res = ai_copywriter.generate_ai_copy("llm-api-pricing-receipt-2026", stage, offline=True)
            self.assertEqual(res["ai_backend"], "template_fallback")
            self.assertTrue((stage / "data/ai-copy/llm-api-pricing-receipt-2026.json").is_file())
            self.assertTrue((stage / "reports/social/llm-api-pricing-receipt-2026.md").is_file())

            plists = install_scheduler.build_plists(stage, uv_bin="/opt/homebrew/bin/uv")
            self.assertEqual(
                set(plists.keys()),
                {"com.stackreceipt.autoblog", "com.stackreceipt.catchup", "com.stackreceipt.operator"},
            )
            self.assertIn("--if-not-published-today", " ".join(plists["com.stackreceipt.catchup"]["ProgramArguments"]))
            self.assertIn("scripts/ai_operator.py", " ".join(plists["com.stackreceipt.operator"]["ProgramArguments"]))


if __name__ == "__main__":
    unittest.main()
