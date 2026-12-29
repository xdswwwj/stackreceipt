"""Configuration loader and URL helpers for StackReceipt."""
from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from .rate_history import ARCHIVE, current_rates

ROOT = Path(__file__).resolve().parent.parent
CONFIG_DIR = ROOT / "config"
CONTENT_DIR = ROOT / "content"
TOOLS_DIR = ROOT / "tools"
DATA_DIR = ROOT / "data"
REPORTS_DIR = ROOT / "reports"
DIST_DIR = ROOT / "dist"


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


@dataclass(frozen=True)
class SiteConfig:
    site: dict[str, Any]
    monetization: dict[str, Any]
    pricing: dict[str, Any]
    sponsors: dict[str, Any]
    site_url: str
    base_path: str
    archived_rates: str
    model_rates: str

    @classmethod
    def load(cls, root: Path = ROOT) -> "SiteConfig":
        cfg_dir = root / "config"
        site = _load_json(cfg_dir / "site.json")
        monetization = _load_json(cfg_dir / "monetization.json")
        pricing = _load_json(cfg_dir / "pricing-2026.json")
        archived_rates = (cfg_dir / ARCHIVE).read_text(encoding="utf-8")
        sponsors_path = cfg_dir / "sponsors.json"
        sponsors = _load_json(sponsors_path) if sponsors_path.is_file() else {}
        site_url = os.environ.get("SITE_URL", site["site_url"]).rstrip("/")
        base_path = os.environ.get("BASE_PATH", site.get("base_path", "")).rstrip("/")
        if base_path and not base_path.startswith("/"):
            base_path = "/" + base_path
        return cls(
            site=site,
            monetization=monetization,
            pricing=pricing,
            sponsors=sponsors,
            site_url=site_url,
            base_path=base_path,
            archived_rates=archived_rates,
            model_rates=current_rates(pricing, archived_rates),
        )

    def href(self, path: str) -> str:
        """Return site-relative href honoring BASE_PATH (e.g. /stackreceipt/posts/foo/)."""
        if path.startswith(("http://", "https://", "mailto:", "#")):
            return path
        clean = "/" + path.lstrip("/")
        if not self.base_path:
            return clean
        if clean == "/":
            return f"{self.base_path}/"
        return f"{self.base_path}{clean}"

    def abs_url(self, path: str) -> str:
        """Return absolute canonical URL (e.g. https://xdswwwj.github.io/stackreceipt/posts/foo/)."""
        clean = "/" + path.lstrip("/")
        if clean == "/":
            return f"{self.site_url}/"
        return f"{self.site_url}{clean}"

    def lang_prefix(self, lang: str) -> str:
        return "" if lang == "en" else f"/{lang}"

    def lang_path(self, lang: str, sub_path: str) -> str:
        """Map logical path like '/posts/slug/' to '/posts/slug/' (en) or '/ko/posts/slug/' (ko)."""
        clean = "/" + sub_path.lstrip("/")
        prefix = self.lang_prefix(lang)
        if clean == "/":
            return f"{prefix}/" if prefix else "/"
        return f"{prefix}{clean}"

    def pillars_by_slug(self) -> dict[str, dict[str, Any]]:
        return {p["slug"]: p for p in self.site["pillars"]}

    def resolve_outbound(self, slug: str) -> tuple[str, dict[str, Any]]:
        entry = self.monetization["links"][slug]
        target = entry["affiliate_url"].strip() if (entry.get("active_affiliate") and entry.get("affiliate_url", "").strip()) else entry["base_url"]
        return target, entry

    def routed_product(self, key: str) -> dict[str, Any] | None:
        """Only advertise an offer if its public redirect matches its verified listing."""
        product = self.monetization.get("products", {}).get(key, {})
        slug = product.get("go_slug")
        if not product.get("live") or not product.get("live_url") or slug not in self.monetization["links"]:
            return None
        target, link = self.resolve_outbound(slug)
        if link.get("category") != "first-party-product" or target != product["live_url"]:
            return None
        return product
