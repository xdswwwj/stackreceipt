"""Automated verification suite for StackReceipt build, SEO/GEO audit, security, and discovery scoring."""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.build import build_site
from engine.config import SiteConfig
from scripts.audit import audit_site
from scripts.discover import score_queue


class StackReceiptTests(unittest.TestCase):
    def test_full_build_and_audit_zero_errors(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "dist"
            stats = build_site(ROOT, out_dir=out)
            self.assertGreaterEqual(stats["en_posts"], 5)
            self.assertEqual(stats["en_posts"], stats["ko_posts"])
            self.assertEqual(stats["tools"], 3)
            errors, audit_stats = audit_site(ROOT, dist_dir=out)
            self.assertEqual(errors, [], f"Audit errors: {errors}")
            self.assertGreaterEqual(audit_stats["sitemap_urls"], 38)
            # GEO artifacts must exist and contain content
            self.assertIn("StackReceipt", (out / "llms.txt").read_text(encoding="utf-8"))
            self.assertIn("Itemized Receipt", (out / "llms-full.txt").read_text(encoding="utf-8"))
            self.assertTrue((out / "og/home-en.png").is_file())
            self.assertTrue((out / "og/home-ko.png").is_file())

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
        fake_signals = [
            {"source": "hackernews", "title": "Self-hosted n8n workflow automation vs Make.com pricing breakdown", "points": 240, "comments": 95},
            {"source": "devto:ai", "title": "Prompt caching cuts Anthropic token costs in half", "points": 120, "comments": 30},
        ]
        queue = score_queue(ROOT, signals=fake_signals)
        self.assertGreater(queue["pending_count"], 5)
        pending = [x for x in queue["items"] if x["status"] == "pending"]
        # n8n topic should match signal and score near top
        n8n_item = next(x for x in pending if x["slug"] == "n8n-self-hosted-vs-make-vs-zapier-cost-receipt")
        self.assertGreater(n8n_item["score_breakdown"]["trend_match"], 0)
        self.assertTrue(n8n_item["matched_signals"])

    def test_pricing_data_integrity(self) -> None:
        cfg = SiteConfig.load(ROOT)
        self.assertGreaterEqual(len(cfg.pricing["llm_apis"]), 10)
        for m in cfg.pricing["llm_apis"]:
            self.assertGreater(m["input_per_m"], 0)
            self.assertGreater(m["output_per_m"], m["input_per_m"])
            self.assertLessEqual(m["cached_input_per_m"], m["input_per_m"])
            self.assertTrue(m["source_url"].startswith("https://"))


if __name__ == "__main__":
    unittest.main()
