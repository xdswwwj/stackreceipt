"""Zero-dependency stdio MCP (Model Context Protocol) server for StackReceipt verified 2026 pricing.

Run via:
  uvx --from git+https://github.com/xdswwwj/stackreceipt stackreceipt-mcp
"""
from __future__ import annotations

import json
import math
import sys
from decimal import Decimal, ROUND_HALF_UP
from typing import Any

from .cli import BUNDLED_MODELS

SERVER_INFO = {"name": "stackreceipt-mcp", "version": "2.2.0"}
PROTOCOL_VERSION = "2024-11-05"

TOOLS = [
    {
        "name": "estimate_llm_api_cost",
        "description": "Compare verified Dec 2026 monthly/annual LLM API costs across 12 models (Claude 5.5, Gemini 4, GPT-5, DeepSeek V4) with prompt caching and optional 50% Batch discount.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "calls_per_day": {"type": "integer", "default": 150},
                "input_tokens": {"type": "integer", "default": 6000},
                "output_tokens": {"type": "integer", "default": 900},
                "cache_hit_ratio": {"type": "number", "default": 0.70, "minimum": 0, "maximum": 1},
                "batch": {"type": "boolean", "default": False},
            },
        },
    },
    {
        "name": "compare_automation_cost",
        "description": "Compare monthly/annual workflow automation costs across Self-Hosted n8n ($6 VPS), n8n Cloud, Make.com Core, and Zapier Pro by monthly runs and steps per workflow.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "runs_per_month": {"type": "integer", "default": 3000},
                "steps_per_run": {"type": "integer", "default": 6},
            },
        },
    },
    {
        "name": "estimate_solo_saas_stack",
        "description": "Calculate monthly and 12-month infrastructure cost for a solo SaaS combining Database (sqlite/turso/neon/supabase), Hosting (cloudflare/railway/hetzner/render/vercel), and optional Resend/Clerk Pro.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "database": {"type": "string", "enum": ["sqlite", "turso", "neon", "supabase"], "default": "neon"},
                "hosting": {"type": "string", "enum": ["cloudflare", "railway", "hetzner", "render", "vercel"], "default": "railway"},
                "resend_pro": {"type": "boolean", "default": False},
                "clerk_pro": {"type": "boolean", "default": False},
            },
        },
    },
    {
        "name": "get_verified_pricing_2026",
        "description": "Return the verified Dec 2026 StackReceipt LLM API pricing baseline table with official source URLs.",
        "inputSchema": {"type": "object", "properties": {}},
    },
]


def handle_tool_call(name: str, args: dict[str, Any]) -> dict[str, Any]:
    if name == "estimate_llm_api_cost":
        calls = int(args.get("calls_per_day", 150))
        in_tok = int(args.get("input_tokens", 6000))
        out_tok = int(args.get("output_tokens", 900))
        cache = Decimal(str(max(0.0, min(1.0, float(args.get("cache_hit_ratio", 0.70))))))
        batch = bool(args.get("batch", False))
        million = Decimal("1000000")
        m_in = (Decimal(calls) * Decimal(30) * Decimal(in_tok)) / million
        m_out = (Decimal(calls) * Decimal(30) * Decimal(out_tok)) / million
        rows = []
        for m in BUNDLED_MODELS:
            cost = (
                m_in * (Decimal("1") - cache) * Decimal(str(m["input_per_m"]))
                + m_in * cache * Decimal(str(m["cached_input_per_m"]))
                + m_out * Decimal(str(m["output_per_m"]))
            )
            if batch:
                cost *= Decimal("0.5")
            cost = cost.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            rows.append({"model": m["name"], "monthly_usd": float(cost), "annual_usd": float(cost * 12)})
        rows.sort(key=lambda r: r["monthly_usd"])
        return {
            "verified_date": "2026-12-18",
            "workload": {"calls_per_day": calls, "input_tokens": in_tok, "output_tokens": out_tok, "cache_hit_ratio": float(cache), "batch": batch},
            "results": rows,
            "interactive_calculator": "https://xdswwwj.github.io/stackreceipt/tools/llm-cost-calculator/",
        }

    if name == "compare_automation_cost":
        runs = int(args.get("runs_per_month", 3000))
        steps = int(args.get("steps_per_run", 6))
        ops = runs * steps
        n8n_cloud = 24.0 if runs <= 2500 else (60.0 if runs <= 10000 else 60.0 + math.ceil((runs - 10000) / 10000) * 50.0)
        make_core = round(max(10.59, math.ceil(ops / 10000) * 10.59), 2)
        zap_tasks = runs * max(1, steps - 1)
        zap_pro = round(29.99 if zap_tasks <= 750 else 29.99 + math.ceil((zap_tasks - 750) / 1000) * 24.5, 2)
        return {
            "runs_per_month": runs,
            "steps_per_run": steps,
            "total_monthly_ops": ops,
            "options": [
                {"platform": "Self-Hosted n8n (Hetzner 4GB VPS)", "monthly_usd": 6.0, "annual_usd": 72.0},
                {"platform": "Make.com Core", "monthly_usd": make_core, "annual_usd": round(make_core * 12, 2)},
                {"platform": "n8n Cloud", "monthly_usd": n8n_cloud, "annual_usd": round(n8n_cloud * 12, 2)},
                {"platform": "Zapier Pro (est.)", "monthly_usd": zap_pro, "annual_usd": round(zap_pro * 12, 2)},
            ],
            "interactive_calculator": "https://xdswwwj.github.io/stackreceipt/tools/automation-roi-calculator/",
        }

    if name == "estimate_solo_saas_stack":
        db_map = {"sqlite": 0.0, "turso": 9.0, "neon": 12.0, "supabase": 25.0}
        host_map = {"cloudflare": 0.0, "railway": 5.0, "hetzner": 6.0, "render": 7.0, "vercel": 20.0}
        db = str(args.get("database", "neon"))
        host = str(args.get("hosting", "railway"))
        resend = 20.0 if args.get("resend_pro") else 0.0
        clerk = 25.0 if args.get("clerk_pro") else 0.0
        total = db_map.get(db, 0.0) + host_map.get(host, 0.0) + resend + clerk
        return {
            "database": db,
            "hosting": host,
            "monthly_usd": total,
            "annual_usd": round(total * 12, 2),
            "interactive_calculator": "https://xdswwwj.github.io/stackreceipt/tools/saas-stack-tco/",
        }

    if name == "get_verified_pricing_2026":
        return {
            "verified_date": "2026-12-18",
            "live_json": "https://xdswwwj.github.io/stackreceipt/pricing.json",
            "datasets_hub": "https://xdswwwj.github.io/stackreceipt/datasets/",
            "models": BUNDLED_MODELS,
        }

    raise ValueError(f"Unknown tool: {name}")


def handle_rpc(msg: dict[str, Any]) -> dict[str, Any] | None:
    req_id = msg.get("id")
    method = msg.get("method", "")
    params = msg.get("params") or {}

    if method == "notifications/initialized":
        return None
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {}},
                "serverInfo": SERVER_INFO,
            },
        }
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}
    if method == "tools/call":
        try:
            payload = handle_tool_call(str(params.get("name", "")), params.get("arguments") or {})
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"content": [{"type": "text", "text": json.dumps(payload, ensure_ascii=False, indent=2)}]},
            }
        except Exception as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"isError": True, "content": [{"type": "text", "text": str(exc)}]},
            }
    if req_id is None:
        return None
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}


def main() -> int:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except ValueError:
            continue
        resp = handle_rpc(req)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
