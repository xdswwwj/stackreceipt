"""Install, inspect, or uninstall the 3-tier macOS launchd autonomous schedule for StackReceipt.

Coordinated LaunchAgents:
1. com.stackreceipt.autoblog  — Daily 09:20 KST: primary bilingual publish (AI writer + cross-model critic + AI copywriter + 2-attempt fallback)
2. com.stackreceipt.catchup   — Daily 14:30 & 20:30 KST: zero-cost guard (--if-not-published-today); auto-publishes if laptop was asleep at 09:20
3. com.stackreceipt.operator  — Mon & Thu 11:00 KST: AI Chief Operator (diagnostics, AI topic curation, draft doctor, pricing audit, AI sponsor pitches, Gist/IndexNow/WebSub)
"""
from __future__ import annotations

import os
import plistlib
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
LAUNCH_AGENTS_DIR = Path.home() / "Library/LaunchAgents"
LOG_DIR = ROOT / "reports/logs"

AGENT_SPECS: list[dict[str, Any]] = [
    {
        "label": "com.stackreceipt.autoblog",
        "cmd": "scripts/autoblog.py --max-attempts 2",
        "schedule": [{"Hour": 9, "Minute": 20}],
        "log_prefix": "autoblog",
        "desc": "Daily 09:20 primary bilingual AI publish",
    },
    {
        "label": "com.stackreceipt.catchup",
        "cmd": "scripts/autoblog.py --if-not-published-today --max-attempts 2",
        "schedule": [
            {"Hour": 14, "Minute": 30},
            {"Hour": 20, "Minute": 30},
        ],
        "log_prefix": "catchup",
        "desc": "Daily 14:30 & 20:30 catch-up if 09:20 missed",
    },
    {
        "label": "com.stackreceipt.operator",
        "cmd": "scripts/ai_operator.py",
        "schedule": [
            {"Weekday": 1, "Hour": 11, "Minute": 0},
            {"Weekday": 4, "Hour": 11, "Minute": 0},
        ],
        "log_prefix": "operator",
        "desc": "Mon & Thu 11:00 AI Chief Operator & self-healing",
    },
]


def build_plists(root: Path = ROOT, uv_bin: str | None = None) -> dict[str, dict[str, Any]]:
    uv = uv_bin or shutil.which("uv") or "/opt/homebrew/bin/uv"
    log_dir = root / "reports/logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    plists: dict[str, dict[str, Any]] = {}
    for spec in AGENT_SPECS:
        label = spec["label"]
        prefix = spec["log_prefix"]
        plists[label] = {
            "Label": label,
            "ProgramArguments": [
                "/bin/zsh",
                "-lc",
                f'export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:$PATH"; cd "{root}" && exec "{uv}" run python {spec["cmd"]}',
            ],
            "WorkingDirectory": str(root),
            "StartCalendarInterval": spec["schedule"],
            "StandardOutPath": str(log_dir / f"{prefix}.out.log"),
            "StandardErrorPath": str(log_dir / f"{prefix}.err.log"),
            "ProcessType": "Background",
            "RunAtLoad": False,
        }
    return plists


def install() -> None:
    LAUNCH_AGENTS_DIR.mkdir(parents=True, exist_ok=True)
    plists = build_plists(ROOT)
    uid = os.getuid()
    for label, data in plists.items():
        plist_path = LAUNCH_AGENTS_DIR / f"{label}.plist"
        with plist_path.open("wb") as fh:
            plistlib.dump(data, fh)
        subprocess.run(["launchctl", "bootout", f"gui/{uid}/{label}"], capture_output=True, check=False)
        res = subprocess.run(["launchctl", "bootstrap", f"gui/{uid}", str(plist_path)], capture_output=True, text=True, check=False)
        if res.returncode != 0:
            raise RuntimeError(f"launchctl bootstrap failed for {label}: {res.stderr.strip()}")
        print(f"Installed & loaded {label} -> {plist_path}")


def status() -> None:
    uid = os.getuid()
    for spec in AGENT_SPECS:
        label = spec["label"]
        plist_path = LAUNCH_AGENTS_DIR / f"{label}.plist"
        res = subprocess.run(["launchctl", "print", f"gui/{uid}/{label}"], capture_output=True, text=True, check=False)
        print(f"[{label}] plist_exists={plist_path.is_file()} loaded={res.returncode == 0} ({spec['desc']})")
        if res.returncode == 0:
            for line in res.stdout.splitlines():
                if any(k in line for k in ("state =", "runs =", "last exit code", "path =")):
                    print(" ", line.strip())


def uninstall() -> None:
    uid = os.getuid()
    for spec in AGENT_SPECS:
        label = spec["label"]
        plist_path = LAUNCH_AGENTS_DIR / f"{label}.plist"
        subprocess.run(["launchctl", "bootout", f"gui/{uid}/{label}"], capture_output=True, check=False)
        if plist_path.exists():
            plist_path.unlink()
        print(f"Removed {label}")


def main() -> int:
    action = sys.argv[1] if len(sys.argv) > 1 else "status"
    if action == "install":
        install()
    elif action == "uninstall":
        uninstall()
    else:
        status()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
