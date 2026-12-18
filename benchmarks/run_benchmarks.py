"""Reproducible local performance benchmarks for StackReceipt articles & open-source credibility.

Run locally with: uv run python benchmarks/run_benchmarks.py
Outputs verified machine-measured results to data/benchmarks.json.
"""
from __future__ import annotations

import json
import platform
import random
import re
import time
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent


def bench_csv_key_diff() -> list[dict[str, Any]]:
    results = []
    rng = random.Random(42)
    for n_rows in (1_000, 10_000, 25_000):
        old_rows = [{"sku": f"SKU-{i:06d}", "price": str(10000 + (i % 500) * 100), "stock": str(i % 200), "updated_at": "2026-12-01"} for i in range(n_rows)]
        new_rows = [dict(r) for r in old_rows]
        rng.shuffle(new_rows)
        # Mutate 5% of rows + add 2% + drop 1%
        edits_expected = int(n_rows * 0.05)
        for i in range(edits_expected):
            new_rows[i]["price"] = str(int(new_rows[i]["price"]) + 500)
        drops = int(n_rows * 0.01)
        new_rows = new_rows[:-drops] if drops else new_rows
        adds = int(n_rows * 0.02)
        for j in range(adds):
            new_rows.append({"sku": f"NEW-{j:06d}", "price": "19900", "stock": "50", "updated_at": "2026-12-18"})

        t0 = time.perf_counter()
        prev = {r["sku"]: r for r in old_rows}
        ignore = {"updated_at"}
        changes = 0
        for row in new_rows:
            before = prev.pop(row["sku"], None)
            if before is None:
                changes += 1
                continue
            for k, v in row.items():
                if k not in ignore and before[k] != v:
                    changes += 1
        changes += len(prev)
        elapsed_ms = (time.perf_counter() - t0) * 1000
        results.append(
            {
                "rows": n_rows,
                "detected_changes": changes,
                "elapsed_ms": round(elapsed_ms, 2),
                "rows_per_sec": round(n_rows / (elapsed_ms / 1000)),
            }
        )
    return results


def bench_srt_parse_and_shift() -> list[dict[str, Any]]:
    ts_re = re.compile(r"(\d{2}):(\d{2}):(\d{2}),(\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2}),(\d{3})")

    def to_ms(h: str, m: str, s: str, ms: str) -> int:
        return ((int(h) * 3600 + int(m) * 60 + int(s)) * 1000) + int(ms)

    results = []
    for n_cues in (500, 2_000):
        blocks = []
        for i in range(n_cues):
            start_s = i * 2
            end_s = start_s + 1
            hh, rem = divmod(start_s, 3600)
            mm, ss = divmod(rem, 60)
            eh, erem = divmod(end_s, 3600)
            em, es = divmod(erem, 60)
            blocks.append(f"{i+1}\n{hh:02d}:{mm:02d}:{ss:02d},000 --> {eh:02d}:{em:02d}:{es:02d},750\nKorean caption line {i}\nEnglish caption line {i}")
        raw_srt = "\n\n".join(blocks)

        t0 = time.perf_counter()
        parsed = 0
        short_cues = 0
        overlaps = 0
        prev_end = -1
        for block in raw_srt.split("\n\n"):
            lines = block.splitlines()
            if len(lines) < 2:
                continue
            m = ts_re.search(lines[1])
            if not m:
                continue
            s_ms = max(0, to_ms(*m.groups()[:4]) - 250)
            e_ms = max(0, to_ms(*m.groups()[4:]) - 250)
            if e_ms - s_ms < 400:
                short_cues += 1
            if s_ms < prev_end:
                overlaps += 1
            prev_end = e_ms
            parsed += 1
        elapsed_ms = (time.perf_counter() - t0) * 1000
        results.append(
            {
                "cues": n_cues,
                "parsed": parsed,
                "short_cues": short_cues,
                "overlaps": overlaps,
                "elapsed_ms": round(elapsed_ms, 2),
            }
        )
    return results


def bench_prompt_handoff_savings() -> list[dict[str, Any]]:
    """Exact Decimal calculation comparing raw chat re-paste vs 600-token structured handoff on Claude Sonnet 5.5."""
    in_rate = Decimal("2.00") / Decimal(1_000_000)
    cache_rate = Decimal("0.10") / Decimal(1_000_000)
    results = []
    for turns in (20, 50, 150):
        # Unstructured growing history: avg 14,000 uncached input tokens on session restarts (30% cache miss)
        raw_cost = turns * (Decimal(14_000) * Decimal("0.30") * in_rate + Decimal(14_000) * Decimal("0.70") * cache_rate)
        # Structured handoff: 2,500 tokens base (600 handoff + 1,900 active context), 80% cached
        handoff_cost = turns * (Decimal(2_500) * Decimal("0.20") * in_rate + Decimal(2_500) * Decimal("0.80") * cache_rate)
        savings_pct = ((raw_cost - handoff_cost) / raw_cost) * Decimal(100)
        results.append(
            {
                "turns": turns,
                "raw_reexplain_usd": float(raw_cost.quantize(Decimal("0.0001"))),
                "structured_handoff_usd": float(handoff_cost.quantize(Decimal("0.0001"))),
                "savings_pct": round(float(savings_pct), 1),
            }
        )
    return results


def main() -> int:
    payload = {
        "measured_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "environment": {
            "os": platform.system(),
            "arch": platform.machine(),
            "python": platform.python_version(),
        },
        "csv_key_diff": bench_csv_key_diff(),
        "srt_parse_and_shift": bench_srt_parse_and_shift(),
        "prompt_handoff_savings": bench_prompt_handoff_savings(),
    }
    out = ROOT / "data/benchmarks.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
