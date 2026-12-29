"""Verify the sample calculator and the route to the Korean-language editor."""
from pathlib import Path
import shutil
import subprocess
import unittest

from engine.config import SiteConfig
from engine.templates import render_calculator_widget, render_product_cta_box


class PromptHandoff(unittest.TestCase):
    def test_demo_only_with_verified_listing(self):
        cfg = SiteConfig.load(Path(__file__).resolve().parents[1])
        for slug in ("prompt-token-estimator", "coding-stack-receipt"):
            for lang in ("ko", "en"):
                body = render_calculator_widget(slug, cfg, lang)
                suffix = "lang=ko&amp;" if lang == "ko" else ""
                self.assertIn(f'https://dev-do.dev/tools/next-session/?{suffix}via=blog#tour-video', body)
                self.assertIn("편집기" if lang == "ko" else "Korean-only", body)
                self.assertNotIn("/go/buy-next-session/", body)
        product = render_product_cta_box("next-session", cfg, "en")
        self.assertIn("Korean only", product)
        self.assertIn("₩12,000", product)
        self.assertIn("/go/buy-next-session/", product)
        cfg.monetization["links"]["buy-next-session"]["base_url"] = "https://example.org/"
        for slug in ("prompt-token-estimator", "coding-stack-receipt"):
            self.assertNotIn("#tour-video", render_calculator_widget(slug, cfg, "en"))
        self.assertEqual(render_product_cta_box("next-session", cfg, "ko"), "")

    @unittest.skipUnless(shutil.which("node"), "requires Node.js")
    def test_estimates_and_downloads(self):
        subprocess.run(["node", str(Path(__file__).with_name("prompt_handoff.mjs"))],
                       check=True, timeout=15)
