"""Automatically sync live Gumroad digital product listings from local/Mac mini release state into monetization.json."""
from __future__ import annotations

import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent


def _read_macmini_watch_state() -> dict[str, Any]:
    """Read verified public Gumroad status from Mac mini relay watch.py (read-only)."""
    try:
        proc = subprocess.run(
            [
                "ssh",
                "-o",
                "ConnectTimeout=4",
                "-o",
                "BatchMode=yes",
                "dohyun@macmini",
                "cd ~/jarvis/workspace/side/relay/release && /usr/bin/python3 -B watch.py status-all",
            ],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            return json.loads(proc.stdout.strip())
    except (OSError, subprocess.TimeoutExpired, ValueError):
        pass
    return {}


def sync_products(root: Path = ROOT) -> dict[str, Any]:
    mon_path = root / "config/monetization.json"
    mon = json.loads(mon_path.read_text(encoding="utf-8"))
    watch = _read_macmini_watch_state()
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    updated: list[str] = []

    for prod_key, prod in mon.get("products", {}).items():
        gid = prod.get("gumroad_id", "").strip()
        if not gid or gid not in watch:
            continue
        rec = watch[gid]
        if rec.get("done") and rec.get("last_result") == "published" and str(rec.get("listing_url", "")).startswith("https://"):
            base_url = rec["listing_url"].rstrip("/")
            utm_url = f"{base_url}?utm_source=stackreceipt&utm_medium=blog&utm_campaign={prod_key}"
            if not prod.get("live") or prod.get("live_url") != utm_url:
                prod["live"] = True
                prod["live_url"] = utm_url
                prod["verified_at"] = today
                updated.append(prod_key)
            go_slug = prod.get("go_slug")
            if go_slug and go_slug in mon.get("links", {}):
                if mon["links"][go_slug].get("base_url") != utm_url:
                    mon["links"][go_slug]["base_url"] = utm_url

    if updated:
        mon_path.write_text(json.dumps(mon, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    live_count = sum(1 for p in mon.get("products", {}).values() if p.get("live") and p.get("live_url"))
    return {"checked_watch_keys": sorted(watch.keys()), "updated": updated, "live_products": live_count}


def main() -> int:
    print(json.dumps(sync_products(), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
