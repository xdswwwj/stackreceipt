"""Strict fail-closed SEO, GEO, HTML, Schema, Anti-Slop, and Privacy/Secret auditor for StackReceipt."""
from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.config import SiteConfig
from engine.content import load_all_posts

BANNED_CLICHES = [
    "in today's fast-paced world",
    "in the ever-evolving landscape",
    "delve into",
    "game-changer",
    "unlock the full potential",
    "결론적으로 말씀드리면",
    "다양한 측면에서 매우 중요합니다",
    "혁신적인 패러다임",
]

PRIVACY_SECRET_PATTERNS = [
    (re.compile(r"\b(sk-ant-[A-Za-z0-9_-]{12,}|sk-proj-[A-Za-z0-9_-]{12,}|ghp_[A-Za-z0-9]{20,}|gho_[A-Za-z0-9]{20,})\b"), "Potential API key or GitHub token leak"),
    (re.compile(r"\b(우리웍스|포장보스|uriworks|packbos)\b", re.I), "Internal employer/company name must never appear"),
    (re.compile(r"\b100\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"), "Private Tailscale IP address leak"),
]


class PageInspector(HTMLParser):
    def __init__(self, source: str) -> None:
        super().__init__(convert_charrefs=True)
        self.hrefs: list[str] = []
        self.canonical = ""
        self.title = ""
        self.description = ""
        self.robots = ""
        self.hreflangs: dict[str, str] = {}
        self.ld_scripts: list[str] = []
        self.inline_event_attrs: list[str] = []
        self._in_title = False
        self._has_title = False
        self._ld_buf: list[str] | None = None
        self.feed(source)
        self.close()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        for k in attr_map:
            if k.startswith("on"):
                self.inline_event_attrs.append(f"<{tag} {k}=...>")
        href = attr_map.get("href", "")
        if href.startswith("/") and not href.startswith("//"):
            self.hrefs.append(href)
        if tag == "link":
            rels = attr_map.get("rel", "").lower().split()
            if "canonical" in rels:
                self.canonical = href.strip()
            if "alternate" in rels and attr_map.get("hreflang"):
                self.hreflangs[attr_map["hreflang"].lower()] = href.strip()
        if tag == "title" and not self._has_title:
            self._has_title = True
            self._in_title = True
        if tag == "meta":
            name = attr_map.get("name", "").lower()
            if name == "description":
                self.description = attr_map.get("content", "").strip()
            elif name == "robots":
                self.robots = attr_map.get("content", "").lower()
        if tag == "script" and attr_map.get("type", "").lower() == "application/ld+json":
            self._ld_buf = []

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data
        if self._ld_buf is not None:
            self._ld_buf.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False
        if tag == "script" and self._ld_buf is not None:
            self.ld_scripts.append("".join(self._ld_buf))
            self._ld_buf = None


def _resolve_internal(dist: Path, href: str, base_path: str) -> Path | None:
    clean = re.split(r"[?#]", href, maxsplit=1)[0]
    if base_path and clean.startswith(base_path):
        clean = clean[len(base_path):] or "/"
    rel = clean.lstrip("/")
    if not rel:
        candidate = dist / "index.html"
        return candidate if candidate.is_file() else None
    p = (dist / rel).resolve()
    if not p.is_relative_to(dist.resolve()):
        return None
    if p.is_file():
        return p
    if p.is_dir() and (p / "index.html").is_file():
        return p / "index.html"
    if not p.suffix and p.with_suffix(".html").is_file():
        return p.with_suffix(".html")
    return None


def audit_site(root: Path = ROOT, dist_dir: Path | None = None) -> tuple[list[str], dict[str, int]]:
    cfg = SiteConfig.load(root)
    dist = (dist_dir or (root / "dist")).resolve()
    errors: list[str] = []

    if not dist.is_dir():
        return [f"dist directory missing: {dist}"], {}

    # 1. Required infrastructure files
    required_files = ["index.html", "ko/index.html", "sitemap.xml", "robots.txt", "llms.txt", "llms-full.txt", "rss.xml", "ko/rss.xml", "feed.json", "ads.txt", "404.html", "assets/styles.css", "assets/app.js"]
    for rf in required_files:
        if not (dist / rf).is_file():
            errors.append(f"Missing required build artifact: {rf}")

    # 2. Content quality & bilingual parity checks
    posts_by_lang = load_all_posts(root / "content", base_path=cfg.base_path)
    en_slugs = {p.slug for p in posts_by_lang["en"]}
    ko_slugs = {p.slug for p in posts_by_lang["ko"]}
    if en_slugs != ko_slugs:
        missing_ko = sorted(en_slugs - ko_slugs)
        missing_en = sorted(ko_slugs - en_slugs)
        if missing_ko:
            errors.append(f"Bilingual mismatch — EN posts missing KO counterpart: {missing_ko}")
        if missing_en:
            errors.append(f"Bilingual mismatch — KO posts missing EN counterpart: {missing_en}")

    valid_pillars = set(cfg.pillars_by_slug())
    for lang, posts in posts_by_lang.items():
        for p in posts:
            tag = f"{lang}/{p.slug}"
            if p.pillar not in valid_pillars:
                errors.append(f"[{tag}] Invalid pillar: {p.pillar}")
            if len(p.receipt) < 3:
                errors.append(f"[{tag}] Receipt must have at least 3 itemized lines (found {len(p.receipt)})")
            if len(p.sources) < 2:
                errors.append(f"[{tag}] Must cite at least 2 verified official sources (found {len(p.sources)})")
            for src in p.sources:
                if not str(src.get("url", "")).startswith("https://"):
                    errors.append(f"[{tag}] Source URL must be HTTPS: {src}")
            if len(p.faqs) < 2:
                errors.append(f"[{tag}] Must include at least 2 FAQs for FAQPage schema (found {len(p.faqs)})")
            min_len = 350 if lang == "en" else 900
            if p.word_or_char_count < min_len:
                errors.append(f"[{tag}] Content too thin ({p.word_or_char_count} < {min_len})")
            full_text = f"{p.title}\n{p.summary}\n{p.body_md}"
            lower_text = full_text.lower()
            for cliché in BANNED_CLICHES:
                if cliché.lower() in lower_text:
                    errors.append(f"[{tag}] Banned AI cliché detected: {cliché!r}")
            for pat, reason in PRIVACY_SECRET_PATTERNS:
                if pat.search(full_text):
                    errors.append(f"[{tag}] {reason}")

    # 3. HTML inspection: links, canonicals, sitemap, JSON-LD, hreflang, titles/descriptions
    html_files = sorted(dist.rglob("*.html"))
    pages: dict[Path, PageInspector] = {}
    for hf in html_files:
        raw = hf.read_text(encoding="utf-8")
        pages[hf] = PageInspector(raw)

    sitemap_locs: set[str] = set()
    try:
        tree = ET.parse(dist / "sitemap.xml")
        sitemap_locs = {(n.text or "").strip() for n in tree.iter() if n.tag.rsplit("}", 1)[-1] == "loc"}
    except Exception as exc:
        errors.append(f"Invalid sitemap.xml: {exc}")

    indexable_canonicals: set[str] = set()
    titles: dict[str, list[str]] = {}
    descs: dict[str, list[str]] = {}

    for hf, page in pages.items():
        rel = str(hf.relative_to(dist))
        is_noindex = "noindex" in page.robots or rel == "404.html" or rel.startswith("go/")

        if page.inline_event_attrs:
            errors.append(f"[{rel}] Inline event handler attributes found: {page.inline_event_attrs[:3]}")

        for href in dict.fromkeys(page.hrefs):
            if _resolve_internal(dist, href, cfg.base_path) is None:
                errors.append(f"[{rel}] Broken internal link: {href}")

        if is_noindex:
            continue

        if not page.title.strip():
            errors.append(f"[{rel}] Missing <title>")
        else:
            titles.setdefault(page.title.strip(), []).append(rel)

        if not page.description.strip():
            errors.append(f"[{rel}] Missing meta description")
        else:
            descs.setdefault(page.description.strip(), []).append(rel)

        if not page.canonical:
            errors.append(f"[{rel}] Missing canonical link")
        else:
            indexable_canonicals.add(page.canonical)
            if page.canonical not in sitemap_locs:
                errors.append(f"[{rel}] Canonical missing from sitemap.xml: {page.canonical}")

        if "en" not in page.hreflangs or "ko" not in page.hreflangs:
            errors.append(f"[{rel}] Missing bilingual hreflang (en/ko) links")

        if rel.startswith(("posts/", "ko/posts/", "tools/", "ko/tools/")) and rel not in ("posts/index.html", "ko/posts/index.html", "tools/index.html", "ko/tools/index.html"):
            if not page.ld_scripts:
                errors.append(f"[{rel}] Missing JSON-LD structured data")
        for ld in page.ld_scripts:
            try:
                parsed = json.loads(ld)
                if "@context" not in parsed or "@type" not in parsed:
                    errors.append(f"[{rel}] JSON-LD missing @context or @type")
            except ValueError as exc:
                errors.append(f"[{rel}] Invalid JSON-LD: {exc}")

    for loc in sorted(sitemap_locs - indexable_canonicals):
        errors.append(f"sitemap.xml URL has no matching indexable HTML canonical: {loc}")
    for tval, rels in titles.items():
        if len(rels) > 1:
            errors.append(f"Duplicate <title> across {rels}: {tval}")
    for dval, rels in descs.items():
        if len(rels) > 1:
            errors.append(f"Duplicate meta description across {rels}: {dval[:60]}")

    # 4. Validate JSON feed
    try:
        jf = json.loads((dist / "feed.json").read_text(encoding="utf-8"))
        if not jf.get("items"):
            errors.append("feed.json contains zero items")
    except Exception as exc:
        errors.append(f"Invalid feed.json: {exc}")

    stats = {
        "html_pages": len(html_files),
        "indexable_pages": len(indexable_canonicals),
        "sitemap_urls": len(sitemap_locs),
        "en_posts": len(posts_by_lang["en"]),
        "ko_posts": len(posts_by_lang["ko"]),
        "errors": len(errors),
    }
    return errors, stats


def main() -> int:
    errors, stats = audit_site()
    if errors:
        for err in errors:
            print(f"FAIL: {err}")
        print(f"Audit FAILED with {len(errors)} issue(s). Stats: {json.dumps(stats)}")
        return 1
    print(f"AUDIT OK: {json.dumps(stats)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
