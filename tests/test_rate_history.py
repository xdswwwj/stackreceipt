from copy import deepcopy
import csv
import hashlib
from io import StringIO
from unittest import TestCase

from engine.config import SiteConfig
from engine.rate_history import BASELINE, current_rates


class RateHistory(TestCase):
    def setUp(self):
        self.cfg = SiteConfig.load()
        self.pricing = deepcopy(self.cfg.pricing)
        self.archive = self.cfg.archived_rates

    def test_archived_revision_is_stable_and_has_no_invented_dates(self):
        self.assertEqual(hashlib.sha256(self.archive.encode()).hexdigest(),
                         "b5f38f1291432c6a955c05a48adcfd59e666f248c8f28f0aeeab06753c51a409")
        rows = list(csv.DictReader(StringIO(self.archive)))
        self.assertEqual(len({r["id"] for r in rows}), 12)
        self.assertTrue(all(not r["model_checked_on"] for r in rows))

    def test_one_check_only_changes_one_row(self):
        old = self.pricing["verified_date"]
        before = current_rates(self.pricing, self.archive)
        target = self.pricing["llm_apis"][0]
        target["input_per_m"] += 1
        target.pop("model_checked_on", None)
        with self.assertRaisesRegex(ValueError, "model_checked_on"):
            current_rates(self.pricing, self.archive)
        target["model_checked_on"] = "2026-12-29"
        self.pricing["llm_apis"].reverse()
        after = current_rates(self.pricing, self.archive)
        diff = [b for a, b in zip(before.splitlines(), after.splitlines(), strict=True) if a != b]
        self.assertEqual(len(diff), 1)
        self.assertTrue(diff[0].startswith(target["id"] + ","))
        self.assertTrue(diff[0].endswith(",2026-12-29"))
        self.assertEqual(self.pricing["verified_date"], old)

    def test_invalid_rows_do_not_ship(self):
        for k, v in (("id", self.pricing["llm_apis"][1]["id"]), ("model_checked_on", "not-a-date"),
                     ("input_per_m", -1), ("name", "=1+1"), ("source_url", "file:///foo")):
            bad = deepcopy(self.pricing)
            bad["llm_apis"][0][k] = v
            with self.subTest(k=k), self.assertRaises(ValueError):
                current_rates(bad, self.archive)
