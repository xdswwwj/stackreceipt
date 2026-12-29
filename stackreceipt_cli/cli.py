"""Installable StackReceipt CLI (`uvx --from git+https://github.com/xdswwwj/stackreceipt stackreceipt ...`).

Zero extra runtime dependencies beyond Python stdlib. Computes exact verified Dec 2026 receipts
for LLM APIs, Solo SaaS DB/Hosting stacks, Workflow Automation (n8n/Make/Zapier), plus offline
bilingual SRT QA/Auto-Fix and Key-Indexed CSV Diff with Excel UTF-8 BOM export.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import re
import urllib.request
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

LIVE_PRICING_URL = "https://xdswwwj.github.io/stackreceipt/pricing.json"

BUNDLED_MODELS = [
    {"name": "Claude Haiku 5.5", "input_per_m": 0.10, "cached_input_per_m": 0.01, "output_per_m": 0.50},
    {"name": "Claude Sonnet 5.5", "input_per_m": 2.00, "cached_input_per_m": 0.10, "output_per_m": 10.00},
    {"name": "Claude Opus 5.5", "input_per_m": 4.00, "cached_input_per_m": 0.20, "output_per_m": 20.00},
    {"name": "Gemini 3.1 Flash-Lite", "input_per_m": 0.25, "cached_input_per_m": 0.025, "output_per_m": 1.50},
    {"name": "Gemini 3.8 Flash", "input_per_m": 0.75, "cached_input_per_m": 0.075, "output_per_m": 3.75},
    {"name": "Gemini 4 Hydrogen", "input_per_m": 1.50, "cached_input_per_m": 0.15, "output_per_m": 7.50},
    {"name": "Gemini 4 Carbon", "input_per_m": 4.00, "cached_input_per_m": 0.20, "output_per_m": 20.00},
    {"name": "GPT-5 (Baseline)", "input_per_m": 1.25, "cached_input_per_m": 0.125, "output_per_m": 10.00},
    {"name": "GPT-5 Pro", "input_per_m": 2.50, "cached_input_per_m": 0.25, "output_per_m": 15.00},
    {"name": "DeepSeek V4.1 Flash (Peak)", "input_per_m": 0.30, "cached_input_per_m": 0.006, "output_per_m": 1.20},
    {"name": "DeepSeek V4.1 Flash (Off-Peak)", "input_per_m": 0.15, "cached_input_per_m": 0.003, "output_per_m": 0.60},
    {"name": "DeepSeek V4 Pro (Peak)", "input_per_m": 1.32, "cached_input_per_m": 0.132, "output_per_m": 3.96},
]

SRT_RE = re.compile(r"(\d{2}):(\d{2}):(\d{2})[,.](\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2})[,.](\d{3})")


def _cmd_llm(args: argparse.Namespace) -> int:
    models = BUNDLED_MODELS
    src = "2026-12-18 (bundled)"
    if args.live:
        try:
            req = urllib.request.Request(LIVE_PRICING_URL, headers={"User-Agent": "StackReceipt-CLI/2.1"})
            with urllib.request.urlopen(req, timeout=8) as r:
                data = json.loads(r.read().decode("utf-8"))
            models = data["llm_apis"]
            src = f"{data.get('verified_date', 'live')} (live)"
        except Exception:
            pass
    cache = Decimal(str(max(0.0, min(1.0, args.cache))))
    million = Decimal("1000000")
    m_in = (Decimal(args.calls) * Decimal(30) * Decimal(args.in_tokens)) / million
    m_out = (Decimal(args.calls) * Decimal(30) * Decimal(args.out_tokens)) / million
    rows = []
    for m in models:
        c = (
            m_in * (Decimal("1") - cache) * Decimal(str(m["input_per_m"]))
            + m_in * cache * Decimal(str(m["cached_input_per_m"]))
            + m_out * Decimal(str(m["output_per_m"]))
        )
        if args.batch:
            c *= Decimal("0.5")
        c = c.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        rows.append((c, m["name"], c * 12))
    rows.sort(key=lambda r: r[0])
    print(f"StackReceipt LLM Receipt · {src} · {args.calls}/day · {args.in_tokens}in/{args.out_tokens}out · cache={int(cache*100)}%")
    print("-" * 64)
    for mo, name, yr in rows:
        print(f"{name:34s} ${mo:>9,.2f}/mo  ${yr:>10,.2f}/yr")
    print("-" * 64)
    print("Web calculator & PNG receipt: https://xdswwwj.github.io/stackreceipt/tools/llm-cost-calculator/")
    return 0


def _cmd_automation(args: argparse.Namespace) -> int:
    ops = args.runs * args.steps
    n8n_cloud = 24.0 if args.runs <= 2500 else (60.0 if args.runs <= 10000 else 60.0 + math.ceil((args.runs - 10000) / 10000) * 50.0)
    make_cost = max(10.59, math.ceil(ops / 10000) * 10.59)
    zap_tasks = args.runs * max(1, args.steps - 1)
    zap_cost = 29.99 if zap_tasks <= 750 else 29.99 + math.ceil((zap_tasks - 750) / 1000) * 24.5
    rows = sorted(
        [
            ("Self-Hosted n8n (Hetzner 4GB VPS)", 6.0),
            ("Make.com Core ($10.59/10k ops)", make_cost),
            ("n8n Cloud (execution-based)", n8n_cloud),
            ("Zapier Pro (task-based est.)", zap_cost),
        ],
        key=lambda x: x[1],
    )
    print(f"StackReceipt Automation Receipt · {args.runs:,} runs/mo x {args.steps} steps = {ops:,} ops/mo")
    print("-" * 64)
    for name, mo in rows:
        print(f"{name:36s} ${mo:>9,.2f}/mo  ${mo*12:>10,.2f}/yr")
    print("-" * 64)
    print("Interactive calculator: https://xdswwwj.github.io/stackreceipt/tools/automation-roi-calculator/")
    return 0


def _cmd_saas(_args: argparse.Namespace) -> int:
    presets = [
        ("Bootstrap Edge + VPS", "SQLite ($0) + Cloudflare ($0) + Hetzner CX ($6)", 6.0),
        ("Edge DB + Container PaaS", "Turso Dev ($9) + Railway Hobby ($5)", 14.0),
        ("Serverless PG Lean", "Neon Launch (~$12) + Railway Hobby ($5)", 17.0),
        ("All-In Managed Core", "Supabase Pro ($25) + Cloudflare Pages ($0)", 25.0),
        ("Full Commercial Pro", "Supabase ($25) + Vercel Pro ($20) + Resend ($20) + Clerk ($25)", 90.0),
    ]
    print("StackReceipt Solo SaaS Infra Receipts (Verified Dec 2026)")
    print("-" * 88)
    for name, detail, mo in presets:
        print(f"{name:26s} ${mo:>7,.2f}/mo  ${mo*12:>8,.2f}/yr  {detail}")
    print("-" * 88)
    print("Interactive calculator: https://xdswwwj.github.io/stackreceipt/tools/saas-stack-tco/")
    return 0


def _cmd_csv(args: argparse.Namespace) -> int:
    ignore = {c.strip() for c in args.ignore.split(",") if c.strip()}
    def load(p: Path) -> tuple[list[str], dict[str, dict[str, str]]]:
        with p.open("r", encoding="utf-8-sig", newline="") as fh:
            r = csv.DictReader(fh)
            hdrs = list(r.fieldnames or [])
            return hdrs, {str(row[args.key]).strip(): row for row in r if row.get(args.key) is not None}
    h1, old = load(Path(args.old_csv))
    h2, new = load(Path(args.new_csv))
    cols = [c for c in dict.fromkeys(h1 + h2) if c != args.key and c not in ignore]
    changes = []
    for k, row in new.items():
        if k not in old:
            tracked = {col: value for col, value in row.items() if col == args.key or col not in ignore}
            changes.append(("ADD", k, "*", "", str(tracked)))
            continue
        for c in cols:
            a, b = str(old[k].get(c, "")).strip(), str(row.get(c, "")).strip()
            if a != b:
                changes.append(("EDIT", k, c, a, b))
    for k in old:
        if k not in new:
            changes.append(("REMOVE", k, "*", "exists", "deleted"))
    print(f"CSV Key-Diff ({args.key}): {len(changes)} change(s)")
    for row in changes[:25]:
        print(" ", "\t".join(row))
    if args.output:
        with Path(args.output).open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.writer(fh, lineterminator="\r\n")
            w.writerow(["type", "key", "column", "before", "after"])
            w.writerows(changes)
        print(f"Exported UTF-8 BOM CSV -> {args.output}")
    return 0


def _cmd_srt(args: argparse.Namespace) -> int:
    def to_ms(h: str, m: str, s: str, ms: str) -> int:
        return ((int(h) * 3600) + (int(m) * 60) + int(s)) * 1000 + int(ms)
    def fmt_ms(ms: int) -> str:
        ms = max(0, ms)
        h, rem = divmod(ms, 3_600_000)
        m, rem = divmod(rem, 60_000)
        s, millis = divmod(rem, 1000)
        return f"{h:02d}:{m:02d}:{s:02d},{millis:03d}"

    raw = Path(args.input).read_text(encoding="utf-8-sig")
    blocks = re.split(r"\r?\n\s*\r?\n", raw.strip())
    overlaps = flash = 0
    prev_end = 0
    fixed = []
    for blk in blocks:
        lines = blk.splitlines()
        if len(lines) < 2:
            continue
        ti = 1 if SRT_RE.search(lines[1]) else 0
        m = SRT_RE.search(lines[ti])
        if not m:
            continue
        s = max(0, to_ms(*m.groups()[:4]) + args.shift_ms)
        e = max(s + 1, to_ms(*m.groups()[4:]) + args.shift_ms)
        if fixed and s < prev_end:
            overlaps += 1
        if (e - s) < 400:
            flash += 1
        fs = max(s, prev_end + 10) if fixed and s < prev_end else s
        fe = max(e, fs + 400)
        fixed.append((len(fixed) + 1, fs, fe, lines[ti + 1 :]))
        prev_end = fe
    print(f"SRT QA ({args.input}): cues={len(fixed)} overlaps={overlaps} flash(<400ms)={flash}")
    if args.output:
        body = "\n\n".join(f"{i}\n{fmt_ms(s)} --> {fmt_ms(e)}\n" + "\n".join(txt) for i, s, e, txt in fixed) + "\n"
        Path(args.output).write_text(body, encoding="utf-8-sig")
        print(f"Exported fixed UTF-8 BOM SRT -> {args.output}")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="stackreceipt", description="Verified 2026 AI, Cloud DB, Automation & Offline Ops CLI")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_llm = sub.add_parser("llm", help="Compare 12 verified Dec 2026 LLM API bills")
    p_llm.add_argument("--calls", type=int, default=150)
    p_llm.add_argument("--in-tokens", type=int, default=6000)
    p_llm.add_argument("--out-tokens", type=int, default=900)
    p_llm.add_argument("--cache", type=float, default=0.70)
    p_llm.add_argument("--batch", action="store_true")
    p_llm.add_argument("--live", action="store_true")
    p_llm.set_defaults(func=_cmd_llm)

    p_auto = sub.add_parser("automation", help="Compare n8n vs Make.com vs Zapier monthly costs")
    p_auto.add_argument("--runs", type=int, default=3000)
    p_auto.add_argument("--steps", type=int, default=6)
    p_auto.set_defaults(func=_cmd_automation)

    p_saas = sub.add_parser("saas", help="Compare Solo SaaS DB & Hosting stack presets")
    p_saas.set_defaults(func=_cmd_saas)

    p_csv = sub.add_parser("csv", help="Offline key-indexed CSV diff with Excel UTF-8 BOM export")
    p_csv.add_argument("old_csv")
    p_csv.add_argument("new_csv")
    p_csv.add_argument("--key", required=True)
    p_csv.add_argument("--ignore", default="")
    p_csv.add_argument("-o", "--output", default="")
    p_csv.set_defaults(func=_cmd_csv)

    p_srt = sub.add_parser("srt", help="Offline bilingual SRT QA & Auto-Fix (UTF-8 BOM)")
    p_srt.add_argument("input")
    p_srt.add_argument("--shift-ms", type=int, default=0)
    p_srt.add_argument("-o", "--output", default="")
    p_srt.set_defaults(func=_cmd_srt)

    args = ap.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
