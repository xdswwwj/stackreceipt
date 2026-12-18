"""Keep public StackReceipt developer GitHub Gists synced with config/pricing-2026.json."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.config import SiteConfig

LLM_COST_GIST_ID = "7b1e5b144576502017faea2abba903a3"


def render_llm_cli(cfg: SiteConfig) -> str:
    verified = cfg.pricing["verified_date"]
    models_lit = json.dumps(
        [
            {
                "name": m["name"],
                "input_per_m": m["input_per_m"],
                "cached_input_per_m": m["cached_input_per_m"],
                "output_per_m": m["output_per_m"],
            }
            for m in cfg.pricing["llm_apis"]
        ],
        indent=4,
    )
    return f'''#!/usr/bin/env python3
"""StackReceipt — Verified {verified} LLM API & Prompt-Caching Cost Estimator (0 dependencies).

Interactive calculator & Receipt PNG: {cfg.abs_url("/tools/llm-cost-calculator/")}
Open pricing JSON & live SVG badges:  {cfg.abs_url("/datasets/")}
"""
from __future__ import annotations

import argparse
import json
import urllib.request
from decimal import Decimal, ROUND_HALF_UP

LIVE_PRICING_URL = "{cfg.abs_url("/pricing.json")}"
BUNDLED_DATE = "{verified}"
BUNDLED_MODELS = {models_lit}


def load_models(use_live: bool) -> tuple[list[dict], str]:
    if not use_live:
        return BUNDLED_MODELS, f"{{BUNDLED_DATE}} (bundled)"
    try:
        req = urllib.request.Request(LIVE_PRICING_URL, headers={{"User-Agent": "StackReceipt-CLI/1.0"}})
        with urllib.request.urlopen(req, timeout=8) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
        return payload["llm_apis"], f"{{payload.get('verified_date', 'live')}} (live)"
    except Exception:
        return BUNDLED_MODELS, f"{{BUNDLED_DATE}} (offline fallback)"


def monthly_cost(model: dict, calls_day: int, in_tok: int, out_tok: int, cache_hit: Decimal, batch: bool) -> Decimal:
    million = Decimal("1000000")
    m_in = (Decimal(calls_day) * Decimal(30) * Decimal(in_tok)) / million
    m_out = (Decimal(calls_day) * Decimal(30) * Decimal(out_tok)) / million
    total = (
        m_in * (Decimal("1") - cache_hit) * Decimal(str(model["input_per_m"]))
        + m_in * cache_hit * Decimal(str(model["cached_input_per_m"]))
        + m_out * Decimal(str(model["output_per_m"]))
    )
    if batch:
        total *= Decimal("0.5")
    return total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def main() -> int:
    ap = argparse.ArgumentParser(description="Compute monthly/annual LLM API bills with prompt caching.")
    ap.add_argument("--calls-per-day", type=int, default=150)
    ap.add_argument("--in-tokens", type=int, default=6000)
    ap.add_argument("--out-tokens", type=int, default=900)
    ap.add_argument("--cache-hit", type=float, default=0.70)
    ap.add_argument("--batch", action="store_true")
    ap.add_argument("--live", action="store_true")
    args = ap.parse_args()

    cache_hit = Decimal(str(max(0.0, min(1.0, args.cache_hit))))
    models, label = load_models(args.live)
    rows = []
    for m in models:
        mo = monthly_cost(m, args.calls_per_day, args.in_tokens, args.out_tokens, cache_hit, args.batch)
        no_cache = monthly_cost(m, args.calls_per_day, args.in_tokens, args.out_tokens, Decimal("0"), args.batch)
        pct = ((no_cache - mo) / no_cache * Decimal("100")).quantize(Decimal("0.1")) if no_cache > 0 else Decimal("0.0")
        rows.append((mo, m["name"], mo * 12, pct))
    rows.sort(key=lambda r: r[0])

    print(f"StackReceipt LLM API Receipt · Rates: {{label}}")
    print(f"Workload: {{args.calls_per_day}} calls/day · {{args.in_tokens:,}} in / {{args.out_tokens:,}} out · cache={{int(cache_hit*100)}}% · batch={{args.batch}}")
    print("-" * 74)
    print(f"{{'Model':32s}} {{'Monthly':>11s}} {{'Annual':>12s}} {{'Cache Saved':>13s}}")
    print("-" * 74)
    for mo, name, yr, pct in rows:
        print(f"{{name:32s}} ${{mo:>10,.2f}} ${{yr:>11,.2f}} {{pct:>11.1f}}%")
    print("-" * 74)
    print("Interactive calculator & Receipt PNG: {cfg.abs_url('/tools/llm-cost-calculator/')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
'''


def sync_gists(root: Path = ROOT, dry_run: bool = False) -> dict[str, str]:
    cfg = SiteConfig.load(root)
    src = render_llm_cli(cfg)
    if dry_run:
        return {"llm_cost_gist": "dry_run", "bytes": str(len(src))}
    with tempfile.TemporaryDirectory() as td:
        fp = Path(td) / "stackreceipt-llm-cost-2026.py"
        fp.write_text(src, encoding="utf-8")
        proc = subprocess.run(
            ["gh", "gist", "edit", LLM_COST_GIST_ID, "-a", str(fp)],
            capture_output=True,
            text=True,
            timeout=20,
            check=False,
        )
        return {
            "llm_cost_gist": f"https://gist.github.com/xdswwwj/{LLM_COST_GIST_ID}",
            "rc": str(proc.returncode),
            "msg": (proc.stdout or proc.stderr).strip()[:160],
        }


def main() -> int:
    dry = "--dry-run" in sys.argv
    print(json.dumps(sync_gists(ROOT, dry_run=dry), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
