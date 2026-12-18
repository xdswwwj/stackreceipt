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

WEBSUB_HUB = "https://pubsubhubbub.appspot.com/"


def ping_websub(root: Path = ROOT) -> dict[str, int | str]:
    cfg = SiteConfig.load(root)
    feeds = [cfg.abs_url("/rss.xml"), cfg.abs_url("/ko/rss.xml")]
    results: dict[str, int | str] = {}
    for feed_url in feeds:
        data = urllib.parse.urlencode({"hub.mode": "publish", "hub.url": feed_url}).encode("utf-8")
        req = urllib.request.Request(
            WEBSUB_HUB,
            data=data,
            method="POST",
            headers={"Content-Type": "application/x-www-form-urlencoded", "User-Agent": "StackReceipt-WebSub/1.0"},
        )
        try:
            with urllib.request.urlopen(req, timeout=12) as resp:
                results[feed_url] = resp.status
        except urllib.error.HTTPError as exc:
            results[feed_url] = f"HTTP {exc.code}"
        except (urllib.error.URLError, TimeoutError) as exc:
            results[feed_url] = f"ERR: {exc}"
    return results


def main() -> int:
    print(json.dumps(ping_websub(), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
