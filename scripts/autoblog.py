"""Autonomous bilingual publishing engine for StackReceipt.

Pipeline (fail-closed):
1. Acquire lock & optionally pull latest main + run public trend discovery (discover.py)
2. Pick highest-scoring pending topic (balancing topical pillars)
3. Research live official sources & draft paired EN + KO Markdown with Receipt frontmatter
4. Stage in temporary sandbox -> build -> run deterministic audit.py -> run adversarial cross-model critic
5. Auto-revise up to MAX_ROUNDS if any deterministic or critic issue is found
6. Only on 100% PASS: write to content/, rebuild dist/, run tests, commit & push, ping IndexNow, syndicate, log metrics
"""
from __future__ import annotations

import argparse
import fcntl
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.build import build_site
from engine.config import SiteConfig
from engine.content import load_all_posts, parse_frontmatter
from scripts.audit import audit_site
from scripts.discover import collect_public_signals, score_queue
from scripts.growth_monitor import run_growth_monitor
from scripts.indexnow import submit_urls
from scripts.marketing_kit import generate_campaigns
from scripts.sponsor_pipeline import build_sponsor_pipeline
from scripts.sync_products import sync_products
from scripts.syndicate import generate_social_digest, syndicate_all
from scripts.websub import ping_websub

PASS_SCORE = 8
MAX_ROUNDS = 2
CLI_TIMEOUT = 420

ENV_PATH = f"{Path.home() / '.local/bin'}:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:" + os.environ.get("PATH", "")


def _clean_env() -> dict[str, str]:
    env = dict(os.environ)
    env["PATH"] = ENV_PATH
    return env


def _which(cmd: str) -> str | None:
    return shutil.which(cmd, path=ENV_PATH)


def _extract_json(raw: str) -> dict[str, Any]:
    text = raw.strip()
    m = re.search(r"```(?:json)?\s*(\{[\s\S]*?\})\s*```", text)
    if m:
        text = m.group(1)
    else:
        start = text.find("{")
        end = text.rfind("}")
        if start >= 0 and end > start:
            text = text[start : end + 1]
    return json.loads(text)


def _extract_markdown_doc(raw: str) -> str:
    text = raw.strip()
    m = re.search(r"```(?:markdown|md)?\s*(---\n[\s\S]*?)\s*```", text)
    if m:
        return m.group(1).strip() + "\n"
    idx = text.find("---\n")
    if idx >= 0:
        return text[idx:].strip() + "\n"
    raise ValueError("Model output did not contain YAML frontmatter starting with '---'")


def call_llm(prompt: str, *, backend: str, allow_web: bool = False, cwd: Path | None = None, avoid: str = "") -> tuple[str, str]:
    """Invoke local authenticated CLI (claude -> codex -> agy) at $0 marginal API cost."""
    base_order = {
        "claude": ["claude", "agy", "codex"],
        "codex": ["codex", "agy", "claude"],
        "agy": ["agy", "claude", "codex"],
        "auto": ["claude", "codex", "agy"],
    }.get(backend, ["claude", "codex", "agy"])
    order = [b for b in base_order if b != avoid] + ([avoid] if avoid and avoid in base_order else [])

    errors: list[str] = []
    work_dir = cwd or Path(tempfile.gettempdir())
    env = _clean_env()

    for engine_name in order:
        binary = _which(engine_name)
        if not binary:
            errors.append(f"{engine_name}: binary not found")
            continue
        try:
            if engine_name == "claude":
                cmd = [binary, "-p", "--output-format", "text"]
                if allow_web:
                    cmd += ["--tools", "WebSearch,WebFetch"]
                else:
                    cmd += ["--tools", ""]
                proc = subprocess.run(
                    cmd,
                    input=prompt,
                    text=True,
                    capture_output=True,
                    cwd=str(work_dir),
                    env=env,
                    timeout=CLI_TIMEOUT,
                    check=False,
                )
            elif engine_name == "codex":
                out_file = work_dir / "codex_last.txt"
                cmd = [binary, "exec", "--skip-git-repo-check", "-o", str(out_file), "-"]
                proc = subprocess.run(
                    cmd,
                    input=prompt,
                    text=True,
                    capture_output=True,
                    cwd=str(work_dir),
                    env=env,
                    timeout=CLI_TIMEOUT,
                    check=False,
                )
                if proc.returncode == 0 and out_file.is_file():
                    ans = out_file.read_text(encoding="utf-8").strip()
                    if ans:
                        return ans, "codex"
            else:  # agy
                cmd = [
                    binary,
                    "--disable-slash-commands",
                    "--output-format",
                    "text",
                    "--effort",
                    "medium",
                    "--print-timeout",
                    f"{CLI_TIMEOUT}s",
                    f"--print={prompt}",
                ]
                proc = subprocess.run(
                    cmd,
                    text=True,
                    capture_output=True,
                    cwd=str(work_dir),
                    env=env,
                    timeout=CLI_TIMEOUT + 30,
                    check=False,
                )

            if proc.returncode == 0 and proc.stdout.strip():
                return proc.stdout.strip(), engine_name
            errors.append(f"{engine_name}: rc={proc.returncode} err={(proc.stderr or proc.stdout)[:180]}")
        except (OSError, subprocess.TimeoutExpired) as exc:
            errors.append(f"{engine_name}: {exc}")

    raise RuntimeError("All LLM backends failed: " + " | ".join(errors))


def _writer_prompt(topic: dict[str, Any], cfg: SiteConfig, existing_slugs: list[str], today: str, lang: str, en_reference: str = "") -> str:
    pricing_json = json.dumps(cfg.pricing, ensure_ascii=False, indent=2)
    go_links = ", ".join(f"/go/{k}/" for k in cfg.monetization.get("links", {}))
    internal_posts = ", ".join(f"/{'ko/' if lang == 'ko' else ''}posts/{s}/" for s in existing_slugs[:8])
    signals_note = "\n".join(f"- {s}" for s in (topic.get("matched_signals") or [])) or "- Evergreen high-intent topic"

    lang_rules = (
        "Write in natural, crisp, expert Korean (한국어). Do not sound like stiff translationese. Minimum 1,400 non-space Korean characters."
        if lang == "ko"
        else "Write in crisp, direct, high-authority technical English. Minimum 650 words."
    )
    en_block = (
        f"\n## English Companion Version (keep exact numbers, pricing, chart values, slug, pillar, tool_slug, product_cta, and verified HTTPS source URLs synchronized!)\n{en_reference}\n"
        if (lang == "ko" and en_reference)
        else ""
    )

    return f"""You are the Lead Technical Researcher for StackReceipt (스택영수증).
Write ONE publication-ready Markdown article with YAML frontmatter. Output ONLY the Markdown document starting with `---` (no prose before or after).

## Target Topic
- Slug: {topic['slug']}
- Pillar: {topic['pillar']}
- Title target: {topic['title_ko'] if lang == 'ko' else topic['title_en']}
- Editorial angle: {topic['angle']}
- Recommended tool_slug (leave "" if none fits): {topic.get('tool_slug', '')}
- Recommended product_cta (leave "" if none fits): {topic.get('product_cta', '')}
- Date & Updated: {today}
- Live public trend signals:
{signals_note}

## Hard Rules (Fail-Closed Audit Gate)
1. {lang_rules}
2. ZERO fabricated personal stories ("last week I tested...", "in my startup..."). Base all claims on verifiable formulas, architecture constraints, and official pricing docs.
3. ZERO banned AI clichés ("in today's fast-paced world", "delve into", "game-changer", "unlock the full potential", "결론적으로 말씀드리면", "혁신적인 패러다임").
4. ZERO private/employer names, secrets, or internal IPs.
5. Every number must be internally consistent across `receipt`, `chart.bars`, comparison tables, and prose.
6. `sources`: at least 2 real official HTTPS URLs (prefer URLs from the verified pricing baseline or official docs you verified).
7. `receipt`: 4–6 concise itemized cost/limit lines. `chart`: 3–5 numeric bars comparing options (`tone` in `best|warn|high|neutral`). `faqs`: 3 specific Q&As.
8. Only link internal URLs that actually exist: {internal_posts} and outbound affiliate routes: {go_links}.
9. Do NOT use `# H1` in the body (start sections with `## H2`). Include a concrete comparison table and at least one runnable code/command/formula block.

## Verified Pricing Baseline (config/pricing-2026.json)
{pricing_json}
{en_block}

## Exact Required YAML Frontmatter Schema
---
title: "..."
slug: {topic['slug']}
pillar: {topic['pillar']}
date: "{today}"
updated: "{today}"
summary: "One crisp 120-160 char meta description with concrete numbers."
verdict: "SHORT STAMP (<= 24 chars)"
verdict_tone: save # one of: save, hybrid, skip
verdict_detail: "One-sentence break-even threshold."
total_monthly: "$XX – $YY/mo"
total_annual: "$XXX – $YYY/yr"
setup_time: "XX min"
tags: ["tag1", "tag2", "tag3", "tag4"]
tool_slug: "{topic.get('tool_slug', '')}"
product_cta: "{topic.get('product_cta', '')}"
receipt:
  - label: "Item 1"
    value: "$X/mo"
  - label: "Item 2"
    value: "$Y/mo"
  - label: "Item 3"
    value: "$Z/mo"
chart:
  title: "Clear chart title"
  subtitle: "Unit and baseline explanation"
  unit: "$"
  bars:
    - label: "Option A"
      sub: "Short spec"
      value: 10
      display: "$10/mo"
      tone: best
    - label: "Option B"
      sub: "Short spec"
      value: 50
      display: "$50/mo"
      tone: warn
    - label: "Option C"
      sub: "Short spec"
      value: 120
      display: "$120/mo"
      tone: high
faqs:
  - q: "Specific decision question 1?"
    a: "Direct quantitative answer."
  - q: "Specific decision question 2?"
    a: "Direct quantitative answer."
  - q: "Specific decision question 3?"
    a: "Direct quantitative answer."
sources:
  - label: "Official Doc Name"
    url: "https://..."
    checked: "{today}"
  - label: "Official Doc Name 2"
    url: "https://..."
    checked: "{today}"
---
(Body Markdown starting with ## ...)
"""


def _critic_prompt(en_md: str, ko_md: str, pricing_json: str) -> str:
    return f"""You are a ruthless technical editor auditing a bilingual (EN + KO) StackReceipt article pair before publication.
Evaluate BOTH drafts strictly against:
1. Mathematical & pricing consistency with the official baseline below (check receipt lines, chart values, tables, prose, and EN↔KO numeric parity).
2. Zero fabricated personal anecdotes or unverifiable claims.
3. Valid official HTTPS source URLs (no made-up URLs).
4. High information density, clear decision criteria, runnable/reproducible value, zero AI slop clichés.
5. Zero privacy/employer/secret leaks.

## Verified Pricing Baseline
{pricing_json}

## English Draft
{en_md}

## Korean Draft
{ko_md}

Respond with ONE valid JSON object only:
{{"score": 1-10, "passed": true|false, "factual_issues": [], "math_issues": [], "must_fix_en": [], "must_fix_ko": [], "summary": "one line"}}
Rule: Set "passed": true ONLY if score >= 8 AND factual_issues is empty AND math_issues is empty.
"""


def _revise_prompt(doc_md: str, feedback: list[str], lang: str) -> str:
    bullets = "\n".join(f"- {f}" for f in feedback)
    return f"""Revise the following {'Korean' if lang == 'ko' else 'English'} StackReceipt Markdown article to fix EVERY issue listed below.
Keep all valid frontmatter keys intact and output ONLY the full revised Markdown document starting with `---`.

## Issues That Must Be Fixed
{bullets}

## Current Draft
{doc_md}
"""


def _sandbox_audit(root: Path, slug: str, en_md: str, ko_md: str) -> list[str]:
    with tempfile.TemporaryDirectory(prefix="sr-stage-") as td:
        stage = Path(td) / "site"
        for sub in ("config", "content", "tools", "data"):
            if (root / sub).is_dir():
                shutil.copytree(root / sub, stage / sub)
        (stage / f"content/en/{slug}.md").write_text(en_md, encoding="utf-8")
        (stage / f"content/ko/{slug}.md").write_text(ko_md, encoding="utf-8")
        try:
            # Quick parse check first
            parse_frontmatter(en_md)
            parse_frontmatter(ko_md)
            build_site(root=stage, out_dir=stage / "dist")
            errors, _ = audit_site(root=stage, dist_dir=stage / "dist")
            return errors
        except Exception as exc:
            return [f"Staging build/parse exception: {exc}"]


def _replenish_prompt(signals: list[dict[str, Any]], published_slugs: list[str], pillars: list[dict[str, Any]], go_slugs: list[str], tool_slugs: list[str] | None = None, product_slugs: list[str] | None = None) -> str:
    sig_lines = "\n".join(f"- [{s['source']} · {s['points']}pts] {s['title']}" for s in signals[:20]) or "- Focus on AI coding tools, self-hosting, static infra, offline browser utilities"
    pillar_list = ", ".join(p["slug"] for p in pillars)
    tools_str = ", ".join(f'"{t}"' for t in (tool_slugs or ["llm-cost-calculator", "selfhost-vs-vps", "coding-stack-receipt"]))
    prods_str = ", ".join(f'"{p}"' for p in (product_slugs or ["next-session", "long2short-studio"]))
    return f"""Propose 5 brand-new, high-commercial-intent blog topic candidates for StackReceipt (EN + KO cost-receipt blog).
Must NOT duplicate any existing slug: {', '.join(published_slugs)}
Allowed pillars: {pillar_list}
Available /go/ affiliate slugs: {', '.join(go_slugs)}
Allowed tool_slug values: "", {tools_str}
Allowed product_cta values: "", {prods_str}

Recent public developer signals:
{sig_lines}

Return ONE JSON object only:
{{"candidates": [{{"slug": "lowercase-kebab-slug", "pillar": "...", "title_en": "...", "title_ko": "...", "angle": "1 sentence quantitative angle", "keywords": ["k1","k2","k3"], "commercial_intent": 30-40, "tool_slug": "", "product_cta": "", "go_slugs": []}}]}}
"""


def replenish_queue_if_low(root: Path, queue: dict[str, Any], signals: list[dict[str, Any]], backend: str, *, min_pending: int = 6) -> dict[str, Any]:
    """Automatically generate fresh high-intent topics from live signals whenever pending backlog < min_pending."""
    if queue.get("pending_count", 0) >= min_pending:
        return queue
    cfg = SiteConfig.load(root)
    existing = {x["slug"] for x in queue.get("items", [])}
    valid_pillars = set(cfg.pillars_by_slug())
    tool_slugs = sorted(p.stem for p in (root / "tools").glob("*.json"))
    valid_tools = {"", *tool_slugs}
    product_slugs = sorted(cfg.monetization.get("products", {}).keys())
    valid_products = {"", *product_slugs}
    go_slugs = list(cfg.monetization.get("links", {}).keys())

    prompt = _replenish_prompt(signals, sorted(existing), cfg.site["pillars"], go_slugs, tool_slugs=tool_slugs, product_slugs=product_slugs)
    try:
        raw, _ = call_llm(prompt, backend=backend, allow_web=False)
        parsed = _extract_json(raw)
    except Exception:
        return queue

    added = 0
    for cand in parsed.get("candidates") or []:
        if not isinstance(cand, dict):
            continue
        slug = re.sub(r"[^a-z0-9-]+", "-", str(cand.get("slug") or "").lower()).strip("-")[:64]
        pillar = str(cand.get("pillar") or "").strip()
        if not slug or slug in existing or pillar not in valid_pillars:
            continue
        title_en = str(cand.get("title_en") or "").strip()
        title_ko = str(cand.get("title_ko") or "").strip()
        angle = str(cand.get("angle") or "").strip()
        if not (title_en and title_ko and angle):
            continue
        tool_slug = str(cand.get("tool_slug") or "").strip()
        product_cta = str(cand.get("product_cta") or "").strip()
        queue["items"].append(
            {
                "slug": slug,
                "pillar": pillar,
                "title_en": title_en,
                "title_ko": title_ko,
                "angle": angle,
                "keywords": [str(k).strip() for k in (cand.get("keywords") or [])[:5] if str(k).strip()],
                "commercial_intent": max(25, min(40, int(cand.get("commercial_intent") or 32))),
                "tool_slug": tool_slug if tool_slug in valid_tools else "",
                "product_cta": product_cta if product_cta in valid_products else "",
                "go_slugs": [g for g in (cand.get("go_slugs") or []) if g in go_slugs],
                "status": "pending",
            }
        )
        existing.add(slug)
        added += 1

    if added:
        (root / "data/queue.json").write_text(json.dumps(queue, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        queue = score_queue(root, signals=signals)
        (root / "data/queue.json").write_text(json.dumps(queue, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return queue


def _update_reports(root: Path, slug: str, status: str, note: str, writer: str, critic: str, score: int) -> None:
    cfg = SiteConfig.load(root)
    posts_by_lang = load_all_posts(root / "content", base_path=cfg.base_path)
    now = datetime.now(timezone.utc)
    reports_dir = root / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)

    log_file = reports_dir / "growth-log.md"
    if not log_file.is_file():
        log_file.write_text("# StackReceipt Autonomous Growth Log\n\n", encoding="utf-8")
    entry = f"- **{now.strftime('%Y-%m-%d %H:%M UTC')}** · `{status}` · `{slug}` · writer=`{writer}` critic=`{critic}` score=`{score}/10` — {note}\n"
    with log_file.open("a", encoding="utf-8") as fh:
        fh.write(entry)

    pillar_counts = {p["slug"]: sum(1 for x in posts_by_lang["en"] if x.pillar == p["slug"]) for p in cfg.site["pillars"]}
    metrics = {
        "updated_at": now.isoformat(timespec="seconds"),
        "en_posts": len(posts_by_lang["en"]),
        "ko_posts": len(posts_by_lang["ko"]),
        "pillar_counts": pillar_counts,
        "last_run": {"slug": slug, "status": status, "writer": writer, "critic": critic, "score": score, "note": note},
    }
    (reports_dir / "metrics.json").write_text(json.dumps(metrics, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    pub_file = root / "data/published.json"
    pub_data = {"posts": []}
    if pub_file.is_file():
        try:
            pub_data = json.loads(pub_file.read_text(encoding="utf-8"))
        except ValueError:
            pass
    known = {x["slug"] for x in pub_data.get("posts", [])}
    for p in posts_by_lang["en"]:
        if p.slug not in known:
            pub_data["posts"].append({"slug": p.slug, "pillar": p.pillar, "date": p.date, "url_en": cfg.abs_url(f"/posts/{p.slug}/"), "url_ko": cfg.abs_url(f"/ko/posts/{p.slug}/")})
    pub_file.write_text(json.dumps(pub_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _git_sync_and_push(root: Path, slug: str, do_push: bool) -> dict[str, Any]:
    env = _clean_env()
    if not (root / ".git").exists():
        return {"git": "not_a_repo"}
    res: dict[str, Any] = {}
    subprocess.run(["git", "-C", str(root), "add", "content/", "data/", "reports/"], env=env, capture_output=True, text=True)
    status = subprocess.run(["git", "-C", str(root), "status", "--porcelain"], env=env, capture_output=True, text=True)
    if not status.stdout.strip():
        return {"git": "nothing_to_commit"}
    msg = f"publish(receipt): add bilingual {slug}"
    commit = subprocess.run(["git", "-C", str(root), "commit", "-m", msg], env=env, capture_output=True, text=True)
    res["commit_rc"] = commit.returncode
    if commit.returncode == 0 and do_push:
        for attempt in range(2):
            push = subprocess.run(["git", "-C", str(root), "push", "origin", "main"], env=env, capture_output=True, text=True)
            res["push_rc"] = push.returncode
            if push.returncode == 0:
                res.pop("push_err", None)
                break
            res["push_err"] = push.stderr.strip()[:240]
            if attempt == 0:
                # Concurrent cloud-signals.yml commit may have landed; rebase keeping our published state
                subprocess.run(["git", "-C", str(root), "fetch", "origin", "main"], env=env, capture_output=True, text=True)
                rb = subprocess.run(["git", "-C", str(root), "rebase", "-X", "theirs", "origin/main"], env=env, capture_output=True, text=True)
                if rb.returncode != 0:
                    subprocess.run(["git", "-C", str(root), "rebase", "--abort"], env=env, capture_output=True, text=True)
                    break
    return res


def _published_today(root: Path, now_local: datetime | None = None) -> bool:
    """Return True if reports/growth-log.md already contains a published entry for today's local date."""
    log_file = root / "reports/growth-log.md"
    if not log_file.is_file():
        return False
    ref = now_local or datetime.now().astimezone()
    local_tz = ref.tzinfo
    target_date = ref.date()
    pattern = re.compile(r"\*\*(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2})\s+UTC\*\*\s*·\s*`published`")
    for line in log_file.read_text(encoding="utf-8").splitlines():
        m = pattern.search(line)
        if not m:
            continue
        try:
            dt_utc = datetime.strptime(m.group(1), "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)
            if dt_utc.astimezone(local_tz).date() == target_date:
                return True
        except ValueError:
            continue
    return False


def run_cycle(args: argparse.Namespace) -> int:
    root = ROOT
    lock_path = root / "reports/.autoblog.lock"
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    lock_fh = lock_path.open("w")
    try:
        fcntl.flock(lock_fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        print(json.dumps({"status": "locked", "reason": "Another autoblog run is active"}))
        return 0

    try:
        if getattr(args, "if_not_published_today", False) and _published_today(root):
            print(json.dumps({"status": "already_published_today"}))
            return 0

        env = _clean_env()
        if not args.skip_pull and (root / ".git").exists():
            dirty = subprocess.run(["git", "-C", str(root), "status", "--porcelain"], env=env, capture_output=True, text=True)
            if not dirty.stdout.strip():
                subprocess.run(["git", "-C", str(root), "pull", "--rebase", "origin", "main"], env=env, capture_output=True, text=True)

        # Re-check after git pull in case another host/action published today
        if getattr(args, "if_not_published_today", False) and _published_today(root):
            print(json.dumps({"status": "already_published_today"}))
            return 0

        # 0. Sync live first-party Gumroad products & update self-learning growth weights
        if not args.offline:
            sync_products(root)
            run_growth_monitor(root, check_live=False)

        # 1. Refresh public signals and scored topic queue
        signals = [] if args.offline else collect_public_signals()
        (root / "data").mkdir(parents=True, exist_ok=True)
        (root / "data/signals.json").write_text(
            json.dumps({"updated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "count": len(signals), "signals": signals}, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        queue = score_queue(root, signals=signals)
        (root / "data/queue.json").write_text(json.dumps(queue, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        if not args.dry_run and queue.get("pending_count", 0) < 6:
            queue = replenish_queue_if_low(root, queue, signals, args.backend, min_pending=6)

        # 2. Pick topic (with automatic fallback up to --max-attempts if Topic #1 fails quality gate)
        max_attempts = 1 if (args.topic_slug or args.dry_run) else max(1, int(getattr(args, "max_attempts", 2)))
        attempted_slugs: set[str] = set()
        cfg = SiteConfig.load(root)
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

        for attempt in range(1, max_attempts + 1):
            pending = [item for item in queue["items"] if item["status"] == "pending" and item["slug"] not in attempted_slugs]
            if args.topic_slug:
                topic = next((item for item in pending if item["slug"] == args.topic_slug), None)
            else:
                topic = pending[0] if pending else None

            if not topic:
                print(json.dumps({"status": "idle", "reason": "No pending topics in queue"}))
                return 0

            if args.dry_run:
                print(json.dumps({"status": "dry_run", "selected_topic": topic["slug"], "score": topic["score"], "pillar": topic["pillar"], "signals_count": len(signals)}, ensure_ascii=False))
                return 0

            existing_slugs = [p.slug for p in load_all_posts(root / "content", base_path=cfg.base_path)["en"]]
            slug = topic["slug"]
            attempted_slugs.add(slug)

            # 3. Draft EN then paired KO in clean temp working dir
            with tempfile.TemporaryDirectory(prefix="sr-llm-") as llm_dir:
                wdir = Path(llm_dir)
                en_raw, writer_en = call_llm(_writer_prompt(topic, cfg, existing_slugs, today, "en"), backend=args.backend, allow_web=not args.offline, cwd=wdir)
                en_md = _extract_markdown_doc(en_raw)

                ko_raw, writer_ko = call_llm(_writer_prompt(topic, cfg, existing_slugs, today, "ko", en_reference=en_md), backend=args.backend, allow_web=False, cwd=wdir)
                ko_md = _extract_markdown_doc(ko_raw)

                critic_backend = "agy" if writer_en == "codex" else ("codex" if writer_en == "claude" else "codex")
                pricing_str = json.dumps(cfg.pricing, ensure_ascii=False, indent=2)

                passed_all = False
                last_score = 0
                last_critic_name = critic_backend
                last_issues: list[str] = []

                for rnd in range(1, MAX_ROUNDS + 2):
                    audit_errors = _sandbox_audit(root, slug, en_md, ko_md)
                    critic_raw, last_critic_name = call_llm(_critic_prompt(en_md, ko_md, pricing_str), backend=critic_backend, allow_web=False, cwd=wdir, avoid=writer_en)
                    try:
                        review = _extract_json(critic_raw)
                    except ValueError:
                        review = {"score": 0, "passed": False, "factual_issues": ["Critic returned invalid JSON"], "math_issues": [], "must_fix_en": [], "must_fix_ko": []}

                    last_score = int(review.get("score") or 0)
                    factual = list(review.get("factual_issues") or [])
                    math_err = list(review.get("math_issues") or [])
                    en_fixes = [e for e in audit_errors if f"ko/{slug}" not in e] + factual + math_err + list(review.get("must_fix_en") or [])
                    ko_fixes = [e for e in audit_errors if f"en/{slug}" not in e] + factual + math_err + list(review.get("must_fix_ko") or [])
                    last_issues = audit_errors + factual + math_err + list(review.get("must_fix_en") or []) + list(review.get("must_fix_ko") or [])

                    if not audit_errors and bool(review.get("passed")) and last_score >= PASS_SCORE and not factual and not math_err:
                        passed_all = True
                        break
                    if rnd > MAX_ROUNDS:
                        break

                    if en_fixes:
                        en_rev, _ = call_llm(_revise_prompt(en_md, en_fixes, "en"), backend=writer_en, allow_web=False, cwd=wdir)
                        en_md = _extract_markdown_doc(en_rev)
                    if ko_fixes:
                        ko_rev, _ = call_llm(_revise_prompt(ko_md, ko_fixes, "ko"), backend=writer_ko, allow_web=False, cwd=wdir)
                        ko_md = _extract_markdown_doc(ko_rev)

            if not passed_all:
                rej_dir = root / f"drafts/rejected-{slug}"
                rej_dir.mkdir(parents=True, exist_ok=True)
                (rej_dir / f"{slug}.en.md").write_text(en_md, encoding="utf-8")
                (rej_dir / f"{slug}.ko.md").write_text(ko_md, encoding="utf-8")
                (rej_dir / "audit-notes.json").write_text(json.dumps({"score": last_score, "issues": last_issues}, ensure_ascii=False, indent=2), encoding="utf-8")
                # Penalize failed topic so it rotates to the back of the queue instead of blocking future runs
                fail_file = root / "data/failed-topics.json"
                fails: dict[str, Any] = {}
                if fail_file.is_file():
                    try:
                        fails = json.loads(fail_file.read_text(encoding="utf-8"))
                    except ValueError:
                        fails = {}
                prev_cnt = int((fails.get(slug) or {}).get("count", 0))
                fails[slug] = {"count": prev_cnt + 1, "last_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "last_score": last_score}
                fail_file.write_text(json.dumps(fails, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                queue = score_queue(root, signals=signals)
                (root / "data/queue.json").write_text(json.dumps(queue, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                _update_reports(root, slug, "held_draft", f"Failed quality gate ({len(last_issues)} issues; rotated back; attempt {attempt}/{max_attempts})", writer_en, last_critic_name, last_score)
                if attempt < max_attempts:
                    continue
                print(json.dumps({"status": "held_draft", "slug": slug, "score": last_score, "attempts": attempt, "issues": last_issues[:6]}, ensure_ascii=False))
                return 0

            # 4. Promote to content/, rebuild, audit, AI copywriting, push, indexnow, syndicate
            (root / f"content/en/{slug}.md").write_text(en_md, encoding="utf-8")
            (root / f"content/ko/{slug}.md").write_text(ko_md, encoding="utf-8")
            build_stats = build_site(root)
            final_errors, audit_stats = audit_site(root)
            if final_errors:
                raise RuntimeError(f"Post-promotion audit failed unexpectedly: {final_errors[:5]}")

            # Refresh queue status -> published
            updated_queue = score_queue(root, signals=signals)
            (root / "data/queue.json").write_text(json.dumps(updated_queue, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

            # Invoke AI copywriter for bespoke non-template distribution copy (falls back cleanly if offline)
            from scripts.ai_copywriter import generate_ai_copy

            ai_copy_info = generate_ai_copy(slug, root, backend=last_critic_name, offline=args.offline)
            digest_path = root / f"reports/social/{slug}.md"
            if not digest_path.is_file():
                digest_path = generate_social_digest(slug, root)
            generate_campaigns(root)
            build_sponsor_pipeline(root)
            run_growth_monitor(root, check_live=False)
            _update_reports(root, slug, "published", f"Published EN+KO ({build_stats['sitemap_urls']} total sitemap URLs)", writer_en, last_critic_name, last_score)

            syndicate_info: dict[str, Any] = {}
            indexnow_info: dict[str, Any] = {}
            if not args.offline and not args.skip_push:
                syndicate_info = syndicate_all(slug, root)
            git_info = _git_sync_and_push(root, slug, do_push=not args.skip_push)
            if not args.offline and not args.skip_push:
                indexnow_info = submit_urls([cfg.abs_url(f"/posts/{slug}/"), cfg.abs_url(f"/ko/posts/{slug}/")], root)
                ping_websub(root)

            print(
                json.dumps(
                    {
                        "status": "published",
                        "slug": slug,
                        "attempt": attempt,
                        "score": last_score,
                        "writer": writer_en,
                        "critic": last_critic_name,
                        "copywriter": ai_copy_info.get("ai_backend", "template_fallback"),
                        "build": build_stats,
                        "audit": audit_stats,
                        "digest": str(digest_path),
                        "git": git_info,
                        "indexnow": indexnow_info,
                        "syndicate": syndicate_info,
                    },
                    ensure_ascii=False,
                )
            )
            return 0
        return 0
    finally:
        fcntl.flock(lock_fh.fileno(), fcntl.LOCK_UN)
        lock_fh.close()


def main() -> int:
    parser = argparse.ArgumentParser(description="StackReceipt autonomous bilingual blog engine")
    parser.add_argument("--dry-run", action="store_true", help="Refresh signals/queue and print next topic without calling LLMs")
    parser.add_argument("--offline", action="store_true", help="Skip external HTTP calls (signals/IndexNow/Dev.to)")
    parser.add_argument("--skip-pull", action="store_true", help="Do not git pull before run")
    parser.add_argument("--skip-push", action="store_true", help="Do not git push after commit")
    parser.add_argument("--topic-slug", default="", help="Force a specific pending topic slug")
    parser.add_argument("--if-not-published-today", action="store_true", help="Exit immediately if a post was already published today (local date)")
    parser.add_argument("--max-attempts", type=int, default=2, help="Auto-fallback topic attempts if top topic fails quality gate (default: 2)")
    parser.add_argument("--backend", default="auto", choices=["auto", "claude", "codex", "agy"], help="Preferred writer CLI")
    return run_cycle(parser.parse_args())


if __name__ == "__main__":
    raise SystemExit(main())
