"""Submit newly published or updated StackReceipt URLs to IndexNow (Bing, Naver, Yandex)."""
from __future__ import annotations

import json
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.config import SiteConfig

ENDPOINTS = [
    ("indexnow-global", "https://api.indexnow.org/indexnow"),
    ("bing-indexnow", "https://www.bing.com/indexnow"),
    ("naver-indexnow", "https://searchadvisor.naver.com/indexnow"),
    ("yandex-indexnow", "https://yandex.com/indexnow"),
    ("seznam-indexnow", "https://search.seznam.cz/indexnow"),
]


def submit_urls(urls: list[str], root: Path = ROOT) -> dict[str, int | str]:
    cfg = SiteConfig.load(root)
    key = cfg.site.get("indexnow_key", "").strip()
    if not key or not urls:
        return {"skipped": "missing key or urls"}
    parsed = urllib.parse.urlsplit(cfg.site_url)
    payload = json.dumps(
        {
            "host": parsed.netloc,
            "key": key,
            "keyLocation": cfg.abs_url(f"/{key}.txt"),
            "urlList": urls[:10000],
        }
    ).encode("utf-8")

    results: dict[str, int | str] = {}
    for name, endpoint in ENDPOINTS:
        req = urllib.request.Request(
            endpoint,
            data=payload,
            method="POST",
            headers={"Content-Type": "application/json; charset=utf-8"},
        )
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                results[name] = resp.status
        except urllib.error.HTTPError as exc:
            results[name] = f"HTTP {exc.code}"
        except (urllib.error.URLError, TimeoutError) as exc:
            results[name] = f"ERR: {exc}"
    return results


def main() -> int:
    urls = [u for u in sys.argv[1:] if u.startswith("https://")]
    if not urls:
        sm = ROOT / "dist/sitemap.xml"
        if sm.is_file():
            tree = ET.parse(sm)
            urls = [(n.text or "").strip() for n in tree.iter() if n.tag.rsplit("}", 1)[-1] == "loc" and n.text]
    res = submit_urls(urls)
    print(json.dumps({"submitted_count": len(urls), "results": res}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
