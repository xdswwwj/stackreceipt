"""Install or inspect persistent macOS launchd schedules for StackReceipt autonomous publishing."""
from __future__ import annotations

import os
import plistlib
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LABEL = "com.stackreceipt.autoblog"
PLIST_PATH = Path.home() / "Library/LaunchAgents" / f"{LABEL}.plist"
LOG_DIR = ROOT / "reports/logs"


def build_plist() -> dict:
    uv_bin = shutil.which("uv") or "/opt/homebrew/bin/uv"
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    # Run Tue (2), Thu (4), Sat (6) at 09:20 local time (3 paired EN+KO receipts/week = 6 posts/week)
    return {
        "Label": LABEL,
        "ProgramArguments": [
            "/bin/zsh",
            "-lc",
            f'export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:$PATH"; cd "{ROOT}" && exec "{uv_bin}" run python scripts/autoblog.py',
        ],
        "WorkingDirectory": str(ROOT),
        "StartCalendarInterval": [
            {"Weekday": 2, "Hour": 9, "Minute": 20},
            {"Weekday": 4, "Hour": 9, "Minute": 20},
            {"Weekday": 6, "Hour": 9, "Minute": 20},
        ],
        "StandardOutPath": str(LOG_DIR / "autoblog.out.log"),
        "StandardErrorPath": str(LOG_DIR / "autoblog.err.log"),
        "ProcessType": "Background",
        "RunAtLoad": False,
    }


def install() -> None:
    PLIST_PATH.parent.mkdir(parents=True, exist_ok=True)
    data = build_plist()
    with PLIST_PATH.open("wb") as fh:
        plistlib.dump(data, fh)
    uid = os.getuid()
    subprocess.run(["launchctl", "bootout", f"gui/{uid}/{LABEL}"], capture_output=True, check=False)
    res = subprocess.run(["launchctl", "bootstrap", f"gui/{uid}", str(PLIST_PATH)], capture_output=True, text=True, check=False)
    if res.returncode != 0:
        raise RuntimeError(f"launchctl bootstrap failed: {res.stderr.strip()}")
    print(f"Installed & loaded {LABEL} -> {PLIST_PATH}")


def status() -> None:
    uid = os.getuid()
    res = subprocess.run(["launchctl", "print", f"gui/{uid}/{LABEL}"], capture_output=True, text=True, check=False)
    print(f"plist_exists={PLIST_PATH.is_file()} loaded={res.returncode == 0}")
    if res.returncode == 0:
        for line in res.stdout.splitlines()[:12]:
            print(" ", line)


def uninstall() -> None:
    uid = os.getuid()
    subprocess.run(["launchctl", "bootout", f"gui/{uid}/{LABEL}"], capture_output=True, check=False)
    if PLIST_PATH.exists():
        PLIST_PATH.unlink()
    print(f"Removed {LABEL}")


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
