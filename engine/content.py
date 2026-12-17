"""Markdown + YAML frontmatter content parser with sanitization and structured extraction."""
from __future__ import annotations

import html
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import markdown
import yaml

MD_EXTENSIONS = ["fenced_code", "tables", "toc", "sane_lists", "attr_list"]
MD_CONFIG = {"toc": {"permalink": False}}

_DANGER_TAGS = "script|style|iframe|object|embed|form|link|meta|base"
_DANGER_RE = [
    re.compile(rf"<({_DANGER_TAGS})\b[^>]*>[\s\S]*?</\1\s*>", re.I),
    re.compile(rf"</?({_DANGER_TAGS})\b[^>]*>", re.I),
]
_TAG_RE = re.compile(r"<[a-zA-Z][^>]*>")
_ON_ATTR_RE = re.compile(r"""([\s/"'])on\w+\s*=\s*("[^"]*"|'[^']*'|[^\s>]+)""", re.I)
_URL_ATTR_RE = re.compile(r"""\b(href|src|action|formaction|xlink:href)\s*=\s*("[^"]*"|'[^']*'|[^\s>]+)""", re.I)
_BAD_SCHEME_RE = re.compile(r"^(javascript|vbscript|data):", re.I)
_H2_RE = re.compile(r'<h2\s+id="([^"]+)"[^>]*>(.*?)</h2>', re.S)
_GO_LINK_RE = re.compile(r'href="/go/([a-z0-9-]+)/?"')


def _safe_url(match: re.Match[str]) -> str:
    raw = match.group(2).strip("\"'")
    plain = re.sub(r"[\x00-\x20]+", "", html.unescape(html.unescape(raw)))
    return f'{match.group(1)}="#"' if _BAD_SCHEME_RE.match(plain) else match.group(0)


def render_markdown(raw_md: str, base_path: str = "") -> tuple[str, list[tuple[str, str]]]:
    """Render sanitized Markdown to HTML and extract H2 table of contents."""
    rendered = markdown.markdown(raw_md, extensions=MD_EXTENSIONS, extension_configs=MD_CONFIG)
    for pat in _DANGER_RE:
        rendered = pat.sub("", rendered)
    rendered = _TAG_RE.sub(lambda m: _URL_ATTR_RE.sub(_safe_url, _ON_ATTR_RE.sub(r"\1", m.group(0))), rendered)
    if base_path:
        # Prefix root-relative internal paths like /go/..., /tools/..., /posts/..., /ko/...
        rendered = re.sub(
            r'href="/(?!/)([^"]*)"',
            lambda m: f'href="{base_path}/{m.group(1)}"' if not m.group(1).startswith(base_path.lstrip("/") + "/") else m.group(0),
            rendered,
        )
    # Add rel="sponsored nofollow noopener" on /go/ links
    rendered = re.sub(
        r'(<a\b[^>]*href="[^"]*/go/[a-z0-9-]+/?"[^>]*)(>)',
        lambda m: m.group(0) if "rel=" in m.group(1) else f'{m.group(1)} rel="sponsored nofollow noopener" target="_blank"{m.group(2)}',
        rendered,
    )
    toc = [(hid, re.sub(r"<[^>]+>", "", title).strip()) for hid, title in _H2_RE.findall(rendered)]
    return rendered, toc


def estimate_reading_minutes(text: str, lang: str) -> int:
    plain = re.sub(r"```[\s\S]*?```", "", text)
    plain = re.sub(r"[#*`>\[\]()|_-]", " ", plain)
    if lang == "ko":
        chars = len(re.sub(r"\s+", "", plain))
        return max(1, round(chars / 500))
    words = len(plain.split())
    return max(1, round(words / 220))


@dataclass
class Post:
    slug: str
    lang: str
    title: str
    summary: str
    pillar: str
    date: str
    updated: str
    verdict: str
    verdict_tone: str  # save | hybrid | skip
    verdict_detail: str
    total_monthly: str
    total_annual: str
    setup_time: str
    tags: list[str]
    receipt: list[dict[str, str]]
    chart: dict[str, Any] | None
    faqs: list[dict[str, str]]
    sources: list[dict[str, str]]
    tool_slug: str
    product_cta: str
    body_md: str
    body_html: str = ""
    toc: list[tuple[str, str]] = field(default_factory=list)
    reading_minutes: int = 5
    source_path: Path | None = None

    @property
    def word_or_char_count(self) -> int:
        plain = re.sub(r"```[\s\S]*?```", "", self.body_md)
        if self.lang == "ko":
            return len(re.sub(r"\s+", "", plain))
        return len(plain.split())


def parse_frontmatter(raw: str) -> tuple[dict[str, Any], str]:
    text = raw.lstrip("\ufeff")
    if not text.startswith("---\n"):
        raise ValueError("Missing YAML frontmatter delimiter '---'")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError("Unclosed YAML frontmatter")
    meta = yaml.safe_load(text[4:end]) or {}
    body = text[end + 5 :].strip()
    if not isinstance(meta, dict):
        raise ValueError("Frontmatter must be a YAML mapping")
    return meta, body


def load_post(path: Path, lang: str, base_path: str = "") -> Post:
    meta, body = parse_frontmatter(path.read_text(encoding="utf-8"))
    slug = str(meta.get("slug") or path.stem).strip()
    body_html, toc = render_markdown(body, base_path=base_path)
    return Post(
        slug=slug,
        lang=lang,
        title=str(meta["title"]).strip(),
        summary=str(meta["summary"]).strip(),
        pillar=str(meta["pillar"]).strip(),
        date=str(meta["date"]).strip(),
        updated=str(meta.get("updated") or meta["date"]).strip(),
        verdict=str(meta["verdict"]).strip(),
        verdict_tone=str(meta.get("verdict_tone", "save")).strip(),
        verdict_detail=str(meta.get("verdict_detail", "")).strip(),
        total_monthly=str(meta.get("total_monthly", "")).strip(),
        total_annual=str(meta.get("total_annual", "")).strip(),
        setup_time=str(meta.get("setup_time", "")).strip(),
        tags=[str(t).strip() for t in (meta.get("tags") or []) if str(t).strip()],
        receipt=list(meta.get("receipt") or []),
        chart=meta.get("chart"),
        faqs=list(meta.get("faqs") or []),
        sources=list(meta.get("sources") or []),
        tool_slug=str(meta.get("tool_slug") or "").strip(),
        product_cta=str(meta.get("product_cta") or "").strip(),
        body_md=body,
        body_html=body_html,
        toc=toc,
        reading_minutes=estimate_reading_minutes(body, lang),
        source_path=path,
    )


def load_all_posts(content_dir: Path, base_path: str = "") -> dict[str, list[Post]]:
    result: dict[str, list[Post]] = {"en": [], "ko": []}
    for lang in ("en", "ko"):
        lang_dir = content_dir / lang
        if not lang_dir.is_dir():
            continue
        posts = [load_post(p, lang, base_path=base_path) for p in sorted(lang_dir.glob("*.md"))]
        posts.sort(key=lambda x: (x.date, x.slug), reverse=True)
        result[lang] = posts
    return result
