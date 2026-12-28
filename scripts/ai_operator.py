"""Autonomous AI Chief Operator & Self-Healing Strategist for StackReceipt.

Scheduled via macOS LaunchAgent (Mon & Thu 11:00 KST) or run manually:
  uv run python scripts/ai_operator.py

Automatically invokes local AI CLIs (agy / codex at $0 marginal API cost) wherever
judgment, diagnosis, research, or creative optimization is needed:
1. Diagnostics: checks GitHub Actions deploy health, live URL HTTP 200 status,
   queue depth, failed topics, pricing age, and live traffic telemetry.
2. AI Strategist & Queue Curator: passes real telemetry + live HN/Dev.to signals to AI
   to diagnose operational health, catch pricing drift, and merge 2-3 new validated
   sponsor-aligned blog topics into data/queue.json.
3. AI Self-Healing Draft Doctor: inspects data/failed-topics.json + drafts/rejected-*/audit-notes.json
   and invokes AI to fix broken/ambiguous topic angles in data/queue.json so previously
   blocked topics can recover cleanly.
4. AI Pricing Drift Auditor: automatically checks pricing freshness (auto-runs when
   pricing_age_days >= 14 or --check-pricing) and logs vendor price-change alerts.
5. AI Sponsor Pitch Refresher: calls scripts/ai_copywriter.py to refresh top-3 receipt-backed
   B2B sponsor outreach pitches in reports/ai-sponsor-pitches.md.
6. Maintenance: syncs public Gists, refreshes sponsor pipeline & campaigns, backfills
   un-syndicated posts, pings all 5 IndexNow engines + 2 WebSub hubs, logs every AI decision
   to reports/ai-operator-log.md, and commits/pushes cleanly.
"""
from __future__ import annotations

import argparse
import fcntl
import json
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.config import SiteConfig
from engine.content import load_all_posts
from scripts import autoblog
from scripts.ai_copywriter import generate_ai_copy, generate_ai_sponsor_pitches
from scripts.discover import collect_public_signals, score_queue
from scripts.growth_monitor import run_growth_monitor
from scripts.indexnow import submit_urls
from scripts.marketing_kit import generate_campaigns
from scripts.sponsor_pipeline import build_sponsor_pipeline
from scripts.sync_gists import sync_gists
from scripts.syndicate import syndicate_all
from scripts.websub import ping_websub


def _recent_ci_status(repo: str) -> list[dict[str, Any]]:
    try:
        proc = subprocess.run(
            ["gh", "run", "list", "--repo", repo, "--workflow", "deploy.yml", "--limit", "5", "--json", "databaseId,conclusion,status,displayTitle,createdAt"],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            return json.loads(proc.stdout)
    except (OSError, subprocess.TimeoutExpired, ValueError):
        pass
    return []


def _strategist_prompt(
    telemetry: dict[str, Any],
    ci_runs: list[dict[str, Any]],
    queue: dict[str, Any],
    signals: list[dict[str, Any]],
    cfg: SiteConfig,
) -> str:
    pillars = ", ".join(p["slug"] for p in cfg.site["pillars"])
    valid_tools = ", ".join(sorted(p.stem for p in (ROOT / "tools").glob("*.json")))
    go_slugs = ", ".join(sorted(cfg.monetization.get("links", {}).keys()))
    existing_slugs = sorted({x["slug"] for x in queue.get("items", [])})
    sig_lines = "\n".join(f"- [{s['source']} · {s['points']}pts] {s['title']}" for s in signals[:18]) or "- None"
    ci_summary = "\n".join(f"- {r.get('createdAt','')[:10]} {r.get('conclusion') or r.get('status')}: {r.get('displayTitle','')}" for r in ci_runs[:5]) or "- Unavailable"

    return f"""You are the autonomous Chief Growth & Operations Strategist for StackReceipt (bilingual EN+KO cost-receipt, interactive TCO calculator & sponsor-focused developer publication).

Review the real live operational state below and decide concrete next moves.

## Live Telemetry
{json.dumps(telemetry, ensure_ascii=False, indent=2)}

## Recent CI Deploy Runs
{ci_summary}

## Queue Summary
- Pending topics: {queue.get('pending_count', 0)}
- Published topics: {queue.get('published_count', 0)}
- Pillar counts: {json.dumps(queue.get('pillar_counts', {}), ensure_ascii=False)}
- Existing slugs (DO NOT duplicate any of these): {', '.join(existing_slugs)}

## Fresh Public Tech Signals (HN / Dev.to)
{sig_lines}

## Constraints
- Allowed pillars: {pillars}
- Allowed tool_slug: {valid_tools}
- Allowed product_cta: next-session, long2short-studio
- Allowed go_slugs: {go_slugs}
- Every proposed topic MUST target a real high-budget B2B sponsor or recurring-affiliate vendor (Cloud DBs, PaaS, AI DevTools/Gateways, Workflow Automation, Dev Hardware, Creator SaaS) and rely on verifiable official pricing.
- NEVER fabricate traffic or revenue numbers.

Respond with ONE valid JSON object ONLY:
{{
  "health_verdict": "healthy" | "needs_attention",
  "summary_ko": "2-3 sentences concise Korean operational diagnosis & strategy update",
  "summary_en": "2 sentences concise English diagnosis",
  "pricing_alerts": ["optional alert strings if pricing_age_days >= 14 or HN signals show a vendor price change"],
  "new_topics": [
    {{
      "slug": "kebab-case-unique-slug",
      "pillar": "one-of-allowed-pillars",
      "title_en": "Specific Cost Receipt Title",
      "title_ko": "구체적인 한국어 비용 영수증 제목",
      "angle": "Exact verifiable comparison angle",
      "keywords": ["kw1", "kw2", "kw3", "kw4"],
      "commercial_intent": 38,
      "tool_slug": "matching-tool-slug",
      "product_cta": "next-session",
      "go_slugs": ["valid-slug-1", "valid-slug-2"]
    }}
  ]
}}
Propose 2 to 3 brand-new high-commercial-intent topics in `new_topics`."""


def _merge_ai_topics(root: Path, queue: dict[str, Any], candidates: list[dict[str, Any]], signals: list[dict[str, Any]], cfg: SiteConfig) -> list[str]:
    existing = {x["slug"] for x in queue.get("items", [])}
    valid_pillars = {p["slug"] for p in cfg.site["pillars"]}
    valid_tools = {p.stem for p in (root / "tools").glob("*.json")}
    valid_products = set(cfg.monetization.get("products", {}).keys())
    valid_go = set(cfg.monetization.get("links", {}).keys())

    added_slugs: list[str] = []
    for cand in candidates[:4]:
        if not isinstance(cand, dict):
            continue
        slug = re.sub(r"[^a-z0-9-]+", "-", str(cand.get("slug") or "").lower()).strip("-")[:68]
        pillar = str(cand.get("pillar") or "").strip()
        title_en = str(cand.get("title_en") or "").strip()
        title_ko = str(cand.get("title_ko") or "").strip()
        angle = str(cand.get("angle") or "").strip()
        if not slug or slug in existing or pillar not in valid_pillars or not (title_en and title_ko and angle):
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
                "commercial_intent": max(28, min(43, int(cand.get("commercial_intent") or 36))),
                "tool_slug": tool_slug if tool_slug in valid_tools else "",
                "product_cta": product_cta if product_cta in valid_products else "next-session",
                "go_slugs": [g for g in (cand.get("go_slugs") or []) if g in valid_go],
                "status": "pending",
            }
        )
        existing.add(slug)
        added_slugs.append(slug)

    if added_slugs:
        (root / "data/queue.json").write_text(json.dumps(queue, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        rescored = score_queue(root, signals=signals)
        (root / "data/queue.json").write_text(json.dumps(rescored, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return added_slugs


def _heal_failed_topics(root: Path, queue: dict[str, Any], backend: str) -> list[str]:
    """AI Self-Healing Draft Doctor: inspects rejected drafts & repairs broken topic angles in queue.json."""
    fail_file = root / "data/failed-topics.json"
    if not fail_file.is_file():
        return []
    try:
        fails = json.loads(fail_file.read_text(encoding="utf-8"))
    except ValueError:
        return []
    if not isinstance(fails, dict) or not fails:
        return []

    healed: list[str] = []
    queue_by_slug = {item["slug"]: item for item in queue.get("items", [])}
    changed = False

    for slug, meta in list(fails.items()):
        item = queue_by_slug.get(slug)
        if not item or item.get("status") != "pending":
            continue
        if meta.get("healed_at"):
            continue  # already repaired once; wait for next attempt result
        notes_file = root / f"drafts/rejected-{slug}/audit-notes.json"
        issues: list[str] = []
        if notes_file.is_file():
            try:
                issues = list(json.loads(notes_file.read_text(encoding="utf-8")).get("issues") or [])
            except ValueError:
                issues = []

        prompt = f"""A StackReceipt bilingual topic failed our automated quality/fact-check gate.
Diagnose the root cause and rewrite ONLY the topic's `angle` (1-2 crisp sentences with concrete, verifiable official pricing guardrails so the writer AI avoids the exact issues below).

- Slug: {slug}
- Current Title EN: {item.get('title_en')}
- Current Angle: {item.get('angle')}
- Gate Failure Issues:
{json.dumps(issues[:8], ensure_ascii=False, indent=2)}

Respond with ONE valid JSON object ONLY:
{{"repaired_angle": "1-2 sentences concrete angle with explicit guardrail", "reset_penalty": true|false, "note": "short root cause"}}"""
        with tempfile.TemporaryDirectory(prefix="sr-heal-") as td:
            try:
                raw, _ = autoblog.call_llm(prompt, backend=backend, allow_web=False, cwd=Path(td))
                fix = autoblog._extract_json(raw)
                new_angle = str(fix.get("repaired_angle") or "").strip()
                if new_angle and len(new_angle) >= 24:
                    item["angle"] = new_angle
                    meta["healed_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
                    meta["heal_note"] = str(fix.get("note") or "")[:160]
                    if fix.get("reset_penalty"):
                        meta["count"] = max(0, int(meta.get("count", 1)) - 1)
                    healed.append(slug)
                    changed = True
            except Exception:
                continue

    if changed:
        fail_file.write_text(json.dumps(fails, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (root / "data/queue.json").write_text(json.dumps(queue, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return healed


def _audit_pricing_drift(cfg: SiteConfig, signals: list[dict[str, Any]], backend: str) -> list[str]:
    """AI Pricing Drift Auditor: checks stale vendor prices or HN/Dev.to pricing change signals."""
    sig_lines = "\n".join(f"- [{s['source']}] {s['title']}" for s in signals[:25]) or "- None"
    p = cfg.pricing
    db_host = p.get("databases_hosting") or {}
    prompt = f"""You are a Pricing Verification Auditor for StackReceipt.
Review `config/pricing-2026.json` (verified_date: {p.get('verified_date')}) against the latest public developer signals below.
Identify up to 5 specific vendor pricing entries that should be re-verified or refreshed based on staleness or market news.

## Current Pricing Baseline Summary
- Verified date: {p.get('verified_date')}
- LLM APIs ({len(p.get('llm_apis', []))}): {', '.join(m['name'] for m in p.get('llm_apis', []))}
- Coding Subscriptions ({len(p.get('subscriptions', []))}): {', '.join(x['name'] for x in p.get('subscriptions', []))}
- VPS & Infra ({len((p.get('infra') or {}).get('vps_presets', []))}): {', '.join(v['name'] for v in (p.get('infra') or {}).get('vps_presets', []))}
- Databases ({len(db_host.get('databases', []))}): {', '.join(x['name'] for x in db_host.get('databases', []))}
- Hosting & Addons: {', '.join(x['name'] for x in (db_host.get('hosting', []) + db_host.get('addons', [])))}
- Automation SaaS: {', '.join(x['name'] for x in p.get('automation_saas', []))}
- AI DevTools & Hardware: {', '.join(x['name'] for x in (p.get('ai_devtools', []) + p.get('dev_hardware', [])))}

## Latest Signals
{sig_lines}

Respond with ONE valid JSON object ONLY:
{{"alerts": ["Vendor X: concrete reason to verify price"], "stale_risk": "low" | "medium" | "high"}}"""
    with tempfile.TemporaryDirectory(prefix="sr-price-") as td:
        try:
            raw, _ = autoblog.call_llm(prompt, backend=backend, allow_web=False, cwd=Path(td))
            parsed = autoblog._extract_json(raw)
            return [str(a).strip() for a in (parsed.get("alerts") or [])[:5] if str(a).strip()]
        except Exception:
            return []


def _append_operator_log(
    root: Path,
    *,
    verdict: str,
    summary_ko: str,
    added_slugs: list[str],
    healed_slugs: list[str],
    pricing_alerts: list[str],
    telemetry: dict[str, Any],
    ai_backend: str,
    ci_ok: bool,
) -> Path:
    log_path = root / "reports/ai-operator-log.md"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    if not log_path.is_file():
        log_path.write_text("# StackReceipt Autonomous AI Operator Log\n\n", encoding="utf-8")
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    c = telemetry["content"]
    h = telemetry["health"]
    added_str = ", ".join(f"`{s}`" for s in added_slugs) if added_slugs else "none"
    healed_str = ", ".join(f"`{s}`" for s in healed_slugs) if healed_slugs else "none"
    alerts_str = "; ".join(pricing_alerts) if pricing_alerts else "none"
    entry = (
        f"## {now} · `{verdict.upper()}` (AI: `{ai_backend}`)\n"
        f"- **Inventory**: {c['total_articles']} articles · {c['comparisons']} VS · {c['tools']} tools · live URLs {h['checked_urls']} checked (`{len(h['broken_urls'])}` broken) · CI latest=`{'OK' if ci_ok else 'CHECK'}`\n"
        f"- **AI Diagnosis**: {summary_ko}\n"
        f"- **New Topics Added**: {added_str}\n"
        f"- **Healed Failed Topics**: {healed_str}\n"
        f"- **Pricing Alerts**: {alerts_str}\n\n"
    )
    with log_path.open("a", encoding="utf-8") as fh:
        fh.write(entry)
    return log_path


def run_operator(args: argparse.Namespace) -> int:
    root = ROOT
    lock_path = root / "reports/.operator.lock"
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    lock_fh = lock_path.open("w", encoding="utf-8")
    try:
        fcntl.flock(lock_fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        print(json.dumps({"status": "skipped", "reason": "Another ai_operator run is active"}))
        return 0

    try:
        env = autoblog._clean_env()
        if not args.offline and (root / ".git").exists():
            dirty = subprocess.run(["git", "-C", str(root), "status", "--porcelain"], env=env, capture_output=True, text=True)
            if not dirty.stdout.strip():
                subprocess.run(["git", "-C", str(root), "pull", "--rebase", "origin", "main"], env=env, capture_output=True, text=True)

        cfg = SiteConfig.load(root)
        ci_runs = [] if args.offline else _recent_ci_status(cfg.site["brand"]["github_repo"])
        ci_ok = all((r.get("conclusion") in (None, "success")) for r in ci_runs[:2]) if ci_runs else True

        telemetry = run_growth_monitor(root, check_live=not args.offline)
        signals = [] if args.offline else collect_public_signals()
        (root / "data/signals.json").write_text(
            json.dumps({"updated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "count": len(signals), "signals": signals}, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        queue = score_queue(root, signals=signals)
        (root / "data/queue.json").write_text(json.dumps(queue, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        ai_backend = "none"
        verdict = "healthy" if (ci_ok and not telemetry["health"]["broken_urls"]) else "needs_attention"
        summary_ko = "정기 헬스체크 및 시그널 갱신을 완료했습니다."
        pricing_alerts: list[str] = []
        added_slugs: list[str] = []
        healed_slugs: list[str] = []
        pitches_path = ""

        if not args.skip_ai:
            # 1) AI Strategist & Queue Curator
            prompt = _strategist_prompt(telemetry, ci_runs, queue, signals, cfg)
            with tempfile.TemporaryDirectory(prefix="sr-op-") as td:
                try:
                    raw, ai_backend = autoblog.call_llm(prompt, backend=args.backend, allow_web=False, cwd=Path(td))
                    decision = autoblog._extract_json(raw)
                    verdict = str(decision.get("health_verdict") or verdict)
                    summary_ko = str(decision.get("summary_ko") or summary_ko)
                    pricing_alerts = [str(x) for x in (decision.get("pricing_alerts") or []) if str(x).strip()]
                    if queue.get("pending_count", 0) < 14:
                        added_slugs = _merge_ai_topics(root, queue, list(decision.get("new_topics") or []), signals, cfg)
                except Exception as exc:
                    summary_ko = f"AI 전략 호출 예외로 결정론적 점검만 수행: {str(exc)[:140]}"

            # 2) AI Self-Healing Draft Doctor (repairs stuck failed topics)
            latest_queue = json.loads((root / "data/queue.json").read_text(encoding="utf-8"))
            healed_slugs = _heal_failed_topics(root, latest_queue, args.backend)
            if healed_slugs:
                rescored = score_queue(root, signals=signals)
                (root / "data/queue.json").write_text(json.dumps(rescored, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

            # 3) AI Pricing Drift Auditor (auto-triggers when pricing age >= 14 days or --check-pricing)
            pricing_age = int((telemetry.get("health") or {}).get("pricing_age_days") or 0)
            if args.check_pricing or pricing_age >= 14:
                extra_alerts = _audit_pricing_drift(cfg, signals, args.backend)
                for a in extra_alerts:
                    if a not in pricing_alerts:
                        pricing_alerts.append(a)

            # 4) AI Sponsor Pitch Refresher + latest post AI copy backfill
            pitches_path = str(generate_ai_sponsor_pitches(root, backend=args.backend, offline=args.offline))
            posts_en = load_all_posts(root / "content", base_path=cfg.base_path)["en"]
            if posts_en and not (root / f"data/ai-copy/{posts_en[0].slug}.json").is_file():
                generate_ai_copy(posts_en[0].slug, root, backend=args.backend, offline=args.offline)

        # 5) Deterministic Maintenance: sponsor pipeline, campaigns, Gists, syndication backfill, IndexNow & WebSub
        build_sponsor_pipeline(root)
        generate_campaigns(root)
        gist_res: dict[str, str] = {}
        indexnow_res: dict[str, Any] = {}
        websub_res: dict[str, Any] = {}
        backfilled = 0

        if not args.offline:
            gist_res = sync_gists(root)
            posts_en = load_all_posts(root / "content", base_path=cfg.base_path)["en"]
            for p in posts_en[:3]:
                res = syndicate_all(p.slug, root)
                if any(v.get("status") in ("published", "draft_created") for v in res.values()):
                    backfilled += 1
            sm = root / "dist/sitemap.xml"
            if sm.is_file():
                tree = ET.parse(sm)
                urls = [(n.text or "").strip() for n in tree.iter() if n.tag.rsplit("}", 1)[-1] == "loc" and n.text]
                if urls:
                    indexnow_res = submit_urls(urls, root)
            websub_res = ping_websub(root)

        log_path = _append_operator_log(
            root,
            verdict=verdict,
            summary_ko=summary_ko,
            added_slugs=added_slugs,
            healed_slugs=healed_slugs,
            pricing_alerts=pricing_alerts,
            telemetry=telemetry,
            ai_backend=ai_backend,
            ci_ok=ci_ok,
        )

        git_pushed = False
        if not args.skip_push and (root / ".git").exists():
            subprocess.run(["git", "-C", str(root), "add", "data/", "reports/"], env=env, capture_output=True, check=False)
            diff_rc = subprocess.run(["git", "-C", str(root), "diff", "--cached", "--quiet"], env=env, check=False).returncode
            if diff_rc != 0:
                subprocess.run(
                    ["git", "-C", str(root), "commit", "-m", f"chore(operator): AI strategist review ({len(added_slugs)} new, {len(healed_slugs)} healed) [skip ci]"],
                    env=env,
                    capture_output=True,
                    check=False,
                )
                subprocess.run(["git", "-C", str(root), "pull", "--rebase", "-X", "theirs", "origin", "main"], env=env, capture_output=True, check=False)
                push_rc = subprocess.run(["git", "-C", str(root), "push", "origin", "main"], env=env, capture_output=True, check=False).returncode
                git_pushed = push_rc == 0

        print(
            json.dumps(
                {
                    "status": "ok",
                    "verdict": verdict,
                    "ai_backend": ai_backend,
                    "summary_ko": summary_ko,
                    "added_topics": added_slugs,
                    "healed_topics": healed_slugs,
                    "pricing_alerts": pricing_alerts,
                    "pitches_file": pitches_path,
                    "ci_ok": ci_ok,
                    "broken_urls": telemetry["health"]["broken_urls"],
                    "backfilled_syndications": backfilled,
                    "gist_sync": gist_res,
                    "indexnow": indexnow_res,
                    "websub_hubs": len(websub_res),
                    "log": str(log_path),
                    "git_pushed": git_pushed,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0
    finally:
        fcntl.flock(lock_fh.fileno(), fcntl.LOCK_UN)
        lock_fh.close()


def main() -> int:
    ap = argparse.ArgumentParser(description="StackReceipt Autonomous AI Chief Operator")
    ap.add_argument("--offline", action="store_true", help="Skip external HTTP/GitHub calls")
    ap.add_argument("--skip-ai", action="store_true", help="Skip AI strategist LLM calls")
    ap.add_argument("--check-pricing", action="store_true", help="Force AI pricing drift audit regardless of age")
    ap.add_argument("--skip-push", action="store_true", help="Do not commit/push report updates")
    ap.add_argument("--backend", default="agy", choices=["agy", "codex", "claude", "auto"], help="Preferred AI CLI")
    return run_operator(ap.parse_args())


if __name__ == "__main__":
    raise SystemExit(main())
