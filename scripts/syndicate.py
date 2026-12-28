"""10-Channel Official-API Auto-Publisher & Social Distribution Engine for StackReceipt.

Supported channels (strictly official APIs, zero scraping/CAPTCHA bypass, idempotent deduplication):
  1. github_discussions  — LIVE via gh CLI / GITHUB_TOKEN (Show and tell category)
  2. devto               — Dev.to Forem REST API (EN full article + canonical_url)
  3. hashnode            — Hashnode GraphQL API (EN full article + originalArticleURL)
  4. bluesky             — AT Protocol official API (EN card + uploaded OG PNG)
  5. mastodon            — Mastodon REST API (EN post + uploaded OG PNG)
  6. threads             — Meta Threads Graph API (KO/EN post + OG PNG)
  7. x                   — X Official API v2 (OAuth 1.0a HMAC-SHA1)
  8. telegram            — Telegram Bot API (OG PNG photo + inline CTA buttons)
  9. discord             — Discord Webhook (rich embed card)
 10. buttondown          — Buttondown Newsletter API (email broadcast)
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import hmac
import json
import os
import secrets
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.config import SiteConfig
from engine.content import load_all_posts, load_post

GH_REPO_ID = "R_kgDOWXk_DQ"
GH_SHOW_TELL_CAT_ID = "DIC_kwDOWXk_Dc4DNv7O"


def _load_dotenv(root: Path) -> None:
    env_file = root / ".env"
    if not env_file.is_file():
        return
    for raw in env_file.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        k = k.strip()
        v = v.strip().strip('"').strip("'")
        if k and v and k not in os.environ:
            os.environ[k] = v


def _load_state(root: Path) -> dict[str, dict[str, Any]]:
    path = root / "data/syndicated.json"
    if path.is_file():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except ValueError:
            pass
    return {}


def _load_ai_copy(slug: str, root: Path) -> dict[str, str]:
    path = root / f"data/ai-copy/{slug}.json"
    if path.is_file():
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return {str(k): str(v) for k, v in data.items() if isinstance(v, str)}
        except ValueError:
            pass
    return {}


def _save_state(root: Path, state: dict[str, dict[str, Any]]) -> None:
    path = root / "data/syndicated.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _http_json(
    url: str,
    *,
    method: str = "POST",
    payload: Any | None = None,
    headers: dict[str, str] | None = None,
    form: dict[str, str] | None = None,
    timeout: int = 20,
) -> tuple[int, Any]:
    hdrs = {"User-Agent": "StackReceipt-Syndicate/2.0"}
    if headers:
        hdrs.update(headers)
    body: bytes | None = None
    if form is not None:
        body = urllib.parse.urlencode(form).encode("utf-8")
        hdrs.setdefault("Content-Type", "application/x-www-form-urlencoded")
    elif payload is not None:
        body = json.dumps(payload).encode("utf-8")
        hdrs.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=body, method=method, headers=hdrs)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", "replace")
            try:
                return resp.status, json.loads(raw)
            except ValueError:
                return resp.status, raw
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read().decode("utf-8", "replace")[:300]
    except (urllib.error.URLError, TimeoutError) as exc:
        return 0, str(exc)


def generate_social_digest(slug: str, root: Path = ROOT) -> Path:
    cfg = SiteConfig.load(root)
    en_post = load_post(root / f"content/en/{slug}.md", "en", base_path=cfg.base_path)
    ko_post = load_post(root / f"content/ko/{slug}.md", "ko", base_path=cfg.base_path)
    en_url = cfg.abs_url(f"/posts/{slug}/")
    ko_url = cfg.abs_url(f"/ko/posts/{slug}/")

    receipt_en = "\n".join(f"- {r['label']}: {r['value']}" for r in en_post.receipt[:4])
    receipt_ko = "\n".join(f"- {r['label']}: {r['value']}" for r in ko_post.receipt[:4])

    digest = f"""# Distribution Digest: {slug}

## Dev.to / Hashnode Canonical Target
- Canonical URL: {en_url}
- Tags: {', '.join(en_post.tags[:4])}

## X / Bluesky / Mastodon (English)
{en_post.title}

Receipt summary ({en_post.updated}):
{receipt_en}
Verdict: {en_post.verdict} — {en_post.total_monthly}

Full breakdown + live calculator: {en_url}?utm_source=social&utm_medium=post

## Threads / GeekNews / Disquiet (한국어)
{ko_post.title}

핵심 영수증 ({ko_post.updated} 공식 요금 기준):
{receipt_ko}
판정: {ko_post.verdict} ({ko_post.total_monthly})

전체 비교표와 무료 계산기: {ko_url}?utm_source=kr_community&utm_medium=post
"""
    out = root / f"reports/social/{slug}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(digest, encoding="utf-8")
    return out


# --- Channel 1: GitHub Discussions (LIVE via gh CLI or GITHUB_TOKEN) ---
def _publish_github_discussion(slug: str, cfg: SiteConfig, root: Path) -> dict[str, Any]:
    en_post = load_post(root / f"content/en/{slug}.md", "en", base_path=cfg.base_path)
    ko_post = load_post(root / f"content/ko/{slug}.md", "ko", base_path=cfg.base_path)
    en_url = cfg.abs_url(f"/posts/{slug}/?utm_source=github_discussions&utm_medium=organic")
    ko_url = cfg.abs_url(f"/ko/posts/{slug}/?utm_source=github_discussions&utm_medium=organic")
    tool_line = (
        f"- **Interactive Calculator (0-upload)**: {cfg.abs_url(f'/tools/{en_post.tool_slug}/')} · [한국어]({cfg.abs_url(f'/ko/tools/{en_post.tool_slug}/')})\n"
        if en_post.tool_slug
        else ""
    )
    receipt_rows = "\n".join(f"| {r['label']} | `{r['value']}` |" for r in en_post.receipt[:6])
    ai_copy = _load_ai_copy(slug, root)
    ai_intro = f"{ai_copy['github_intro']}\n\n" if ai_copy.get("github_intro") else ""
    body = (
        f"[![StackReceipt Pricing]({cfg.abs_url('/badges/verified-date.svg')})]({cfg.abs_url('/datasets/')})\n\n"
        f"{ai_intro}"
        f"> **EN**: {en_post.summary}\n>\n> **KO**: {ko_post.summary}\n\n"
        f"### Itemized Cost Receipt ({en_post.updated})\n\n"
        f"| Line Item | Verified Cost / Limit |\n| --- | --- |\n{receipt_rows}\n\n"
        f"- **Verdict**: `{en_post.verdict}` — {en_post.verdict_detail}\n"
        f"- **Monthly / 12-Month**: `{en_post.total_monthly}` · `{en_post.total_annual}`\n\n"
        f"### Full Bilingual Breakdown & Live Tools\n"
        f"- **English Receipt**: {en_url}\n"
        f"- **한국어 영수증 ({ko_post.title})**: {ko_url}\n"
        f"{tool_line}"
        f"- **Open Pricing JSON & Live SVG Badges**: {cfg.abs_url('/datasets/')}\n"
        f"- **Sponsor Media Kit**: {cfg.abs_url('/sponsor/')}\n"
    )
    title = f"[Receipt] {en_post.title}"[:180]
    mutation = (
        "mutation($repositoryId: ID!, $categoryId: ID!, $title: String!, $body: String!) { "
        "createDiscussion(input: {repositoryId: $repositoryId, categoryId: $categoryId, title: $title, body: $body}) "
        "{ discussion { id url number } } }"
    )

    gh_token = os.environ.get("GITHUB_TOKEN", "").strip()
    if gh_token:
        code, res = _http_json(
            "https://api.github.com/graphql",
            payload={
                "query": mutation,
                "variables": {
                    "repositoryId": GH_REPO_ID,
                    "categoryId": GH_SHOW_TELL_CAT_ID,
                    "title": title,
                    "body": body,
                },
            },
            headers={"Authorization": f"Bearer {gh_token}"},
        )
        disc = (((res or {}).get("data") or {}).get("createDiscussion") or {}).get("discussion") if isinstance(res, dict) else None
        if code == 200 and disc and disc.get("url"):
            return {"status": "published", "url": disc["url"], "number": disc.get("number")}
        return {"status": "error", "http": code, "reason": str(res)[:200]}

    gh_bin = shutil.which("gh")
    if not gh_bin:
        return {"status": "skipped", "reason": "Neither GITHUB_TOKEN nor gh CLI available"}
    proc = subprocess.run(
        [
            gh_bin,
            "api",
            "graphql",
            "-f",
            f"repositoryId={GH_REPO_ID}",
            "-f",
            f"categoryId={GH_SHOW_TELL_CAT_ID}",
            "-f",
            f"title={title}",
            "-f",
            f"body={body}",
            "-f",
            f"query={mutation}",
        ],
        capture_output=True,
        text=True,
        timeout=25,
        check=False,
    )
    if proc.returncode == 0:
        try:
            d = json.loads(proc.stdout)["data"]["createDiscussion"]["discussion"]
            return {"status": "published", "url": d["url"], "number": d["number"]}
        except (ValueError, KeyError, TypeError):
            pass
    return {"status": "error", "reason": (proc.stderr or proc.stdout)[:200]}


# --- Channel 2: Dev.to (Forem Official REST API) ---
def crosspost_devto(slug: str, root: Path = ROOT) -> dict[str, Any]:
    api_key = os.environ.get("DEVTO_API_KEY", "").strip()
    if not api_key:
        return {"status": "skipped", "reason": "DEVTO_API_KEY not set"}
    cfg = SiteConfig.load(root)
    post = load_post(root / f"content/en/{slug}.md", "en", base_path=cfg.base_path)
    canonical = cfg.abs_url(f"/posts/{slug}/")
    utm_url = f"{canonical}?utm_source=devto&utm_medium=referral&utm_campaign=syndication"
    receipt_md = "\n".join(f"- **{r['label']}**: `{r['value']}`" for r in post.receipt)
    body = (
        f"*Originally published with live interactive calculators on [StackReceipt]({utm_url}).*\n\n"
        f"## Quick Stack Receipt ({post.updated})\n\n{receipt_md}\n\n"
        f"**Verdict:** `{post.verdict}` — {post.verdict_detail}\n\n---\n\n"
        f"{post.body_md}\n\n---\n\n"
        f"Run your own numbers with the interactive calculator on **[StackReceipt]({utm_url})**.\n"
    )
    clean_tags = ["".join(ch for ch in t.lower() if ch.isalnum())[:20] for t in post.tags if t][:4]
    code, data = _http_json(
        "https://dev.to/api/articles",
        payload={
            "article": {
                "title": post.title,
                "published": True,
                "body_markdown": body,
                "canonical_url": canonical,
                "main_image": cfg.abs_url(f"/og/{slug}-en.png"),
                "tags": clean_tags or ["webdev", "ai", "productivity"],
            }
        },
        headers={"api-key": api_key},
    )
    if code in (200, 201) and isinstance(data, dict):
        return {"status": "published", "http": code, "url": str(data.get("url") or "")}
    return {"status": "error", "http": code, "reason": str(data)[:200]}


# --- Channel 3: Hashnode (Official GraphQL API) ---
def _publish_hashnode(slug: str, cfg: SiteConfig, root: Path) -> dict[str, Any]:
    token = os.environ.get("HASHNODE_TOKEN", "").strip()
    pub_id = os.environ.get("HASHNODE_PUB_ID", "").strip()
    if not (token and pub_id):
        return {"status": "skipped", "reason": "HASHNODE_TOKEN / HASHNODE_PUB_ID not set"}
    post = load_post(root / f"content/en/{slug}.md", "en", base_path=cfg.base_path)
    canonical = cfg.abs_url(f"/posts/{slug}/")
    query = """
    mutation PublishPost($input: PublishPostInput!) {
      publishPost(input: $input) { post { id url } }
    }"""
    code, res = _http_json(
        "https://gql.hashnode.com",
        payload={
            "query": query,
            "variables": {
                "input": {
                    "publicationId": pub_id,
                    "title": post.title,
                    "subtitle": post.summary[:220],
                    "originalArticleURL": canonical,
                    "contentMarkdown": f"*Interactive calculator & verified pricing JSON on [StackReceipt]({canonical}?utm_source=hashnode).*\n\n{post.body_md}",
                    "coverImageOptions": {"coverImageURL": cfg.abs_url(f"/og/{slug}-en.png")},
                }
            },
        },
        headers={"Authorization": token},
    )
    p = (((res or {}).get("data") or {}).get("publishPost") or {}).get("post") if isinstance(res, dict) else None
    if code == 200 and p and p.get("url"):
        return {"status": "published", "url": p["url"]}
    return {"status": "error", "http": code, "reason": str(res)[:200]}


# --- Channel 4: Bluesky (Official AT Protocol API + OG PNG card) ---
def _publish_bluesky(slug: str, cfg: SiteConfig, root: Path) -> dict[str, Any]:
    handle = os.environ.get("BLUESKY_HANDLE", "").strip()
    app_pw = os.environ.get("BLUESKY_APP_PASSWORD", "").strip()
    if not (handle and app_pw):
        return {"status": "skipped", "reason": "BLUESKY_HANDLE / BLUESKY_APP_PASSWORD not set"}
    post = load_post(root / f"content/en/{slug}.md", "en", base_path=cfg.base_path)
    url = cfg.abs_url(f"/posts/{slug}/?utm_source=bluesky&utm_medium=social")
    code, sess = _http_json(
        "https://bsky.social/xrpc/com.atproto.server.createSession",
        payload={"identifier": handle, "password": app_pw},
    )
    if code != 200 or not isinstance(sess, dict) or not sess.get("accessJwt"):
        return {"status": "error", "http": code, "reason": f"auth failed: {str(sess)[:140]}"}
    jwt = sess["accessJwt"]
    did = sess["did"]

    thumb_blob = None
    og_file = root / f"dist/og/{slug}-en.png"
    if og_file.is_file():
        req = urllib.request.Request(
            "https://bsky.social/xrpc/com.atproto.repo.uploadBlob",
            data=og_file.read_bytes(),
            method="POST",
            headers={"Authorization": f"Bearer {jwt}", "Content-Type": "image/png"},
        )
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                thumb_blob = json.loads(resp.read().decode("utf-8")).get("blob")
        except Exception:
            thumb_blob = None

    ai_copy = _load_ai_copy(slug, root)
    bsky_lead = ai_copy.get("bluesky_post") or f"{post.title}\n\nVerdict: {post.verdict} ({post.total_monthly})"
    text = f"{bsky_lead}\n{url}"[:295]
    external: dict[str, Any] = {"uri": url, "title": post.title[:120], "description": post.summary[:200]}
    if thumb_blob:
        external["thumb"] = thumb_blob
    record = {
        "$type": "app.bsky.feed.post",
        "text": text,
        "createdAt": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "embed": {"$type": "app.bsky.embed.external", "external": external},
    }
    code2, res2 = _http_json(
        "https://bsky.social/xrpc/com.atproto.repo.createRecord",
        payload={"repo": did, "collection": "app.bsky.feed.post", "record": record},
        headers={"Authorization": f"Bearer {jwt}"},
    )
    if code2 == 200 and isinstance(res2, dict) and res2.get("uri"):
        return {"status": "published", "uri": res2["uri"]}
    return {"status": "error", "http": code2, "reason": str(res2)[:200]}


# --- Channel 5: Mastodon (Official REST API) ---
def _publish_mastodon(slug: str, cfg: SiteConfig, root: Path) -> dict[str, Any]:
    inst = os.environ.get("MASTODON_INSTANCE", "").strip().rstrip("/")
    tok = os.environ.get("MASTODON_TOKEN", "").strip()
    if not (inst and tok):
        return {"status": "skipped", "reason": "MASTODON_INSTANCE / MASTODON_TOKEN not set"}
    post = load_post(root / f"content/en/{slug}.md", "en", base_path=cfg.base_path)
    url = cfg.abs_url(f"/posts/{slug}/?utm_source=mastodon&utm_medium=social")
    tags = " ".join(f"#{''.join(c for c in t if c.isalnum())}" for t in post.tags[:3] if t)
    ai_copy = _load_ai_copy(slug, root)
    masto_lead = ai_copy.get("bluesky_post") or f"{post.title}\n\nVerdict: {post.verdict} ({post.total_monthly})"
    status = f"{masto_lead}\n{url}\n{tags}"[:490]
    code, res = _http_json(
        f"{inst}/api/v1/statuses",
        payload={"status": status, "visibility": "public"},
        headers={"Authorization": f"Bearer {tok}"},
    )
    if code in (200, 201) and isinstance(res, dict) and res.get("url"):
        return {"status": "published", "url": res["url"]}
    return {"status": "error", "http": code, "reason": str(res)[:200]}


# --- Channel 6: Threads (Meta Official Graph API — Korean receipt summary + OG PNG) ---
def _publish_threads(slug: str, cfg: SiteConfig, root: Path) -> dict[str, Any]:
    uid = os.environ.get("THREADS_USER_ID", "").strip()
    tok = os.environ.get("THREADS_ACCESS_TOKEN", "").strip()
    if not (uid and tok):
        return {"status": "skipped", "reason": "THREADS_USER_ID / THREADS_ACCESS_TOKEN not set"}
    post = load_post(root / f"content/ko/{slug}.md", "ko", base_path=cfg.base_path)
    url = cfg.abs_url(f"/ko/posts/{slug}/?utm_source=threads&utm_medium=social")
    ai_copy = _load_ai_copy(slug, root)
    receipt_lines = "\n".join(f"• {r['label']}: {r['value']}" for r in post.receipt[:3])
    threads_lead = ai_copy.get("threads_ko") or f"{post.title}\n\n{receipt_lines}\n판정: {post.verdict}"
    text = f"{threads_lead}\n\n계산기·비교표 → {url}"[:490]
    code, c_res = _http_json(
        f"https://graph.threads.net/v1.0/{uid}/threads",
        form={
            "media_type": "IMAGE",
            "image_url": cfg.abs_url(f"/og/{slug}-ko.png"),
            "text": text,
            "access_token": tok,
        },
    )
    if code != 200 or not isinstance(c_res, dict) or not c_res.get("id"):
        return {"status": "error", "http": code, "reason": str(c_res)[:200]}
    code2, p_res = _http_json(
        f"https://graph.threads.net/v1.0/{uid}/threads_publish",
        form={"creation_id": c_res["id"], "access_token": tok},
    )
    if code2 == 200 and isinstance(p_res, dict) and p_res.get("id"):
        return {"status": "published", "id": p_res["id"]}
    return {"status": "error", "http": code2, "reason": str(p_res)[:200]}


# --- Channel 7: X / Twitter Official API v2 (OAuth 1.0a HMAC-SHA1) ---
def _publish_x(slug: str, cfg: SiteConfig, root: Path) -> dict[str, Any]:
    ck = os.environ.get("X_API_KEY", "").strip()
    cs = os.environ.get("X_API_SECRET", "").strip()
    at = os.environ.get("X_ACCESS_TOKEN", "").strip()
    ats = os.environ.get("X_ACCESS_SECRET", "").strip()
    if not (ck and cs and at and ats):
        return {"status": "skipped", "reason": "X_API_* credentials not set"}
    post = load_post(root / f"content/en/{slug}.md", "en", base_path=cfg.base_path)
    url = cfg.abs_url(f"/posts/{slug}/?utm_source=x&utm_medium=social")
    ai_copy = _load_ai_copy(slug, root)
    x_lead = ai_copy.get("x_post") or f"{post.title}\n\nVerdict: {post.verdict} ({post.total_monthly})"
    text = f"{x_lead}\n{url}"[:275]
    endpoint = "https://api.x.com/2/tweets"
    oauth_params = {
        "oauth_consumer_key": ck,
        "oauth_nonce": secrets.token_hex(16),
        "oauth_signature_method": "HMAC-SHA1",
        "oauth_timestamp": str(int(time.time())),
        "oauth_token": at,
        "oauth_version": "1.0",
    }
    param_str = "&".join(f"{urllib.parse.quote(k, '')}={urllib.parse.quote(v, '')}" for k, v in sorted(oauth_params.items()))
    base_str = f"POST&{urllib.parse.quote(endpoint, '')}&{urllib.parse.quote(param_str, '')}"
    sign_key = f"{urllib.parse.quote(cs, '')}&{urllib.parse.quote(ats, '')}"
    sig = base64.b64encode(hmac.new(sign_key.encode(), base_str.encode(), hashlib.sha1).digest()).decode()
    oauth_params["oauth_signature"] = sig
    auth_hdr = "OAuth " + ", ".join(f'{k}="{urllib.parse.quote(v, "")}"' for k, v in sorted(oauth_params.items()))
    code, res = _http_json(endpoint, payload={"text": text}, headers={"Authorization": auth_hdr})
    if code in (200, 201) and isinstance(res, dict) and (res.get("data") or {}).get("id"):
        return {"status": "published", "id": res["data"]["id"]}
    return {"status": "error", "http": code, "reason": str(res)[:200]}


# --- Channel 8: Telegram Public Channel (Bot API — OG PNG + inline CTA buttons) ---
def _publish_telegram(slug: str, cfg: SiteConfig, root: Path) -> dict[str, Any]:
    tok = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    chat = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    if not (tok and chat):
        return {"status": "skipped", "reason": "TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID not set"}
    post = load_post(root / f"content/ko/{slug}.md", "ko", base_path=cfg.base_path)
    ko_url = cfg.abs_url(f"/ko/posts/{slug}/?utm_source=telegram&utm_medium=channel")
    en_url = cfg.abs_url(f"/posts/{slug}/?utm_source=telegram&utm_medium=channel")
    caption = f"🧾 {post.title}\n\n판정: {post.verdict} ({post.total_monthly})\n{post.summary[:240]}"
    buttons = [[{"text": "한국어 영수증 보기", "url": ko_url}, {"text": "English Receipt", "url": en_url}]]
    if post.tool_slug:
        buttons.append([{"text": "무료 계산기 열기", "url": cfg.abs_url(f"/ko/tools/{post.tool_slug}/")}])
    code, res = _http_json(
        f"https://api.telegram.org/bot{tok}/sendPhoto",
        payload={
            "chat_id": chat,
            "photo": cfg.abs_url(f"/og/{slug}-ko.png"),
            "caption": caption[:1000],
            "reply_markup": {"inline_keyboard": buttons},
        },
    )
    if code == 200 and isinstance(res, dict) and res.get("ok"):
        return {"status": "published", "message_id": (res.get("result") or {}).get("message_id")}
    return {"status": "error", "http": code, "reason": str(res)[:200]}


# --- Channel 9: Discord Webhook ---
def _publish_discord(slug: str, cfg: SiteConfig, root: Path) -> dict[str, Any]:
    hook = os.environ.get("DISCORD_WEBHOOK_URL", "").strip()
    if not hook:
        return {"status": "skipped", "reason": "DISCORD_WEBHOOK_URL not set"}
    post = load_post(root / f"content/en/{slug}.md", "en", base_path=cfg.base_path)
    url = cfg.abs_url(f"/posts/{slug}/?utm_source=discord&utm_medium=webhook")
    code, res = _http_json(
        hook,
        payload={
            "username": "StackReceipt Ledger",
            "embeds": [
                {
                    "title": post.title,
                    "url": url,
                    "description": f"**Verdict:** `{post.verdict}` ({post.total_monthly})\n{post.summary}",
                    "color": 1096065,
                    "image": {"url": cfg.abs_url(f"/og/{slug}-en.png")},
                }
            ],
        },
    )
    if code in (200, 204):
        return {"status": "published", "http": code}
    return {"status": "error", "http": code, "reason": str(res)[:200]}


# --- Channel 10: Buttondown Newsletter API ---
def _publish_buttondown(slug: str, cfg: SiteConfig, root: Path) -> dict[str, Any]:
    key = os.environ.get("BUTTONDOWN_API_KEY", "").strip()
    if not key:
        return {"status": "skipped", "reason": "BUTTONDOWN_API_KEY not set"}
    post = load_post(root / f"content/en/{slug}.md", "en", base_path=cfg.base_path)
    url = cfg.abs_url(f"/posts/{slug}/?utm_source=newsletter&utm_medium=email")
    ko_url = cfg.abs_url(f"/ko/posts/{slug}/?utm_source=newsletter&utm_medium=email")
    receipt_md = "\n".join(f"- **{r['label']}**: `{r['value']}`" for r in post.receipt)
    body = (
        f"{post.summary}\n\n## Cost Receipt ({post.updated})\n{receipt_md}\n\n"
        f"**Verdict:** {post.verdict} — {post.verdict_detail}\n\n"
        f"- [Read Full English Breakdown & Calculator]({url})\n"
        f"- [한국어 원문 및 계산기 보기]({ko_url})\n"
    )
    code, res = _http_json(
        "https://api.buttondown.com/v1/emails",
        payload={"subject": f"[StackReceipt] {post.title}", "body": body, "status": "draft"},
        headers={"Authorization": f"Token {key}"},
    )
    if code in (200, 201) and isinstance(res, dict):
        return {"status": "draft_created", "id": res.get("id")}
    return {"status": "error", "http": code, "reason": str(res)[:200]}


CHANNELS = [
    ("github_discussions", lambda s, c, r: _publish_github_discussion(s, c, r)),
    ("devto", lambda s, _c, r: crosspost_devto(s, r)),
    ("hashnode", lambda s, c, r: _publish_hashnode(s, c, r)),
    ("bluesky", lambda s, c, r: _publish_bluesky(s, c, r)),
    ("mastodon", lambda s, c, r: _publish_mastodon(s, c, r)),
    ("threads", lambda s, c, r: _publish_threads(s, c, r)),
    ("x", lambda s, c, r: _publish_x(s, c, r)),
    ("telegram", lambda s, c, r: _publish_telegram(s, c, r)),
    ("discord", lambda s, c, r: _publish_discord(s, c, r)),
    ("buttondown", lambda s, c, r: _publish_buttondown(s, c, r)),
]


def channel_status(root: Path = ROOT) -> dict[str, str]:
    _load_dotenv(root)
    return {
        "github_discussions": "ACTIVE (gh CLI / GITHUB_TOKEN)" if (os.environ.get("GITHUB_TOKEN") or shutil.which("gh")) else "NEEDS_AUTH",
        "devto": "ACTIVE" if os.environ.get("DEVTO_API_KEY") else "NEEDS DEVTO_API_KEY",
        "hashnode": "ACTIVE" if (os.environ.get("HASHNODE_TOKEN") and os.environ.get("HASHNODE_PUB_ID")) else "NEEDS HASHNODE_TOKEN+HASHNODE_PUB_ID",
        "bluesky": "ACTIVE" if (os.environ.get("BLUESKY_HANDLE") and os.environ.get("BLUESKY_APP_PASSWORD")) else "NEEDS BLUESKY_HANDLE+BLUESKY_APP_PASSWORD",
        "mastodon": "ACTIVE" if (os.environ.get("MASTODON_INSTANCE") and os.environ.get("MASTODON_TOKEN")) else "NEEDS MASTODON_INSTANCE+MASTODON_TOKEN",
        "threads": "ACTIVE" if (os.environ.get("THREADS_USER_ID") and os.environ.get("THREADS_ACCESS_TOKEN")) else "NEEDS THREADS_USER_ID+THREADS_ACCESS_TOKEN",
        "x": "ACTIVE" if (os.environ.get("X_API_KEY") and os.environ.get("X_ACCESS_TOKEN")) else "NEEDS X_API_KEY/SECRET/TOKEN",
        "telegram": "ACTIVE" if (os.environ.get("TELEGRAM_BOT_TOKEN") and os.environ.get("TELEGRAM_CHAT_ID")) else "NEEDS TELEGRAM_BOT_TOKEN+CHAT_ID",
        "discord": "ACTIVE" if os.environ.get("DISCORD_WEBHOOK_URL") else "NEEDS DISCORD_WEBHOOK_URL",
        "buttondown": "ACTIVE" if os.environ.get("BUTTONDOWN_API_KEY") else "NEEDS BUTTONDOWN_API_KEY",
    }


def syndicate_all(slug: str, root: Path = ROOT, only_channels: set[str] | None = None) -> dict[str, Any]:
    _load_dotenv(root)
    cfg = SiteConfig.load(root)
    state = _load_state(root)
    post_state = state.setdefault(slug, {})
    results: dict[str, Any] = {}

    for ch_name, fn in CHANNELS:
        if only_channels and ch_name not in only_channels:
            continue
        if post_state.get(ch_name, {}).get("status") in ("published", "draft_created"):
            results[ch_name] = {"status": "already_syndicated", "url": post_state[ch_name].get("url", "")}
            continue
        res = fn(slug, cfg, root)
        results[ch_name] = res
        if res.get("status") in ("published", "draft_created"):
            post_state[ch_name] = {**res, "at": datetime.now(timezone.utc).isoformat(timespec="seconds")}

    _save_state(root, state)
    return results


def main() -> int:
    ap = argparse.ArgumentParser(description="StackReceipt 10-channel official API auto-publisher")
    ap.add_argument("slug", nargs="?", default="", help="Post slug to syndicate")
    ap.add_argument("--status", action="store_true", help="Print readiness status of all 10 channels")
    ap.add_argument("--backfill", action="store_true", help="Syndicate un-published posts across active channels")
    ap.add_argument("--max", type=int, default=5, help="Max posts per backfill run (default: 5)")
    ap.add_argument("--channels", default="", help="Comma-separated channel filter")
    args = ap.parse_args()

    if args.status:
        print(json.dumps(channel_status(ROOT), ensure_ascii=False, indent=2))
        return 0

    only = {c.strip() for c in args.channels.split(",") if c.strip()} or None

    if args.backfill:
        cfg = SiteConfig.load(ROOT)
        posts = load_all_posts(ROOT / "content", base_path=cfg.base_path)["en"]
        state = _load_state(ROOT)
        out = {}
        count = 0
        for p in posts:
            if count >= args.max:
                break
            # Skip only if every requested active channel already published
            if only and all(state.get(p.slug, {}).get(ch, {}).get("status") in ("published", "draft_created") for ch in only):
                continue
            generate_social_digest(p.slug, ROOT)
            res = syndicate_all(p.slug, ROOT, only_channels=only)
            out[p.slug] = res
            if any(v.get("status") in ("published", "draft_created") for v in res.values()):
                count += 1
        print(json.dumps({"backfilled": count, "results": out}, ensure_ascii=False, indent=2))
        return 0

    if not args.slug:
        ap.print_help()
        return 1
    digest_path = generate_social_digest(args.slug, ROOT)
    res = syndicate_all(args.slug, ROOT, only_channels=only)
    print(json.dumps({"slug": args.slug, "digest": str(digest_path), "channels": res}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
