"""Notify Google/Feedly WebSub (PubSubHubbub) hub in real time whenever StackReceipt RSS feeds update."""
from __future__ import annotations

import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.config import SiteConfig

WEBSUB_HUBS = [
    ("google-websub", "https://pubsubhubbub.appspot.com/"),
    ("superfeedr-websub", "https://pubsubhubbub.superfeedr.com/"),
]


def ping_websub(root: Path = ROOT) -> dict[str, dict[str, int | str]]:
    cfg = SiteConfig.load(root)
    feeds = [cfg.abs_url("/rss.xml"), cfg.abs_url("/ko/rss.xml")]
    results: dict[str, dict[str, int | str]] = {}
    for hub_name, hub_url in WEBSUB_HUBS:
        hub_res: dict[str, int | str] = {}
        for feed_url in feeds:
            data = urllib.parse.urlencode({"hub.mode": "publish", "hub.url": feed_url}).encode("utf-8")
            req = urllib.request.Request(
                hub_url,
                data=data,
                method="POST",
                headers={"Content-Type": "application/x-www-form-urlencoded", "User-Agent": "StackReceipt-WebSub/2.0"},
            )
            try:
                with urllib.request.urlopen(req, timeout=12) as resp:
                    hub_res[feed_url] = resp.status
            except urllib.error.HTTPError as exc:
                hub_res[feed_url] = f"HTTP {exc.code}"
            except (urllib.error.URLError, TimeoutError) as exc:
                hub_res[feed_url] = f"ERR: {exc}"
        results[hub_name] = hub_res
    return results


def main() -> int:
    print(json.dumps(ping_websub(), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
