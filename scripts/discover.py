"""Autonomous public trend scanner & commercial-intent topic queue scorer for StackReceipt."""
from __future__ import annotations

import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.config import SiteConfig
from engine.content import load_all_posts

HN_QUERIES = [
    "supabase OR neon postgres OR turso OR railway pricing",
    "n8n OR make.com OR zapier automation pricing",
    "firecrawl OR apify OR openrouter OR helicone pricing",
    "mac mini m4 OR ugreen nas OR synology OR hetzner pricing",
    "claude code pricing OR cursor pricing OR prompt caching",
]

# Curated high-commercial-intent evergreen backlog covering all 4 pillars
EVERGREEN_CANDIDATES: list[dict[str, Any]] = [
    {
        "slug": "srt-subtitle-hangul-encoding-bilingual-shorts-workflow",
        "pillar": "offline-workflows",
        "title_en": "Bilingual SRT Encoding & Shorts Timing Receipt: Fixing Garbled Hangul (UTF-8 BOM) at $0/mo",
        "title_ko": "프리미어·캡컷 SRT 한글 깨짐(UTF-8 BOM) 해결과 월 구독 0원 한영 쇼츠 자막 워크플로우",
        "angle": "Why Premiere/CapCut/DaVinci break non-BOM Korean SRT files, exact overlap/<400ms flash QA math, and 12-month cost receipt comparing OpusClip/CapCut/Vrew vs one-time ₩49,900 local Shorts editing.",
        "keywords": ["srt", "utf-8 bom", "bilingual subtitles", "shorts", "capcut", "vrew", "opusclip"],
        "commercial_intent": 44,
        "tool_slug": "srt-bilingual-checker",
        "product_cta": "long2short-studio",
        "go_slugs": ["buy-long2short", "opusclip", "capcut", "vrew"],
    },
    {
        "slug": "claude-pro-chatgpt-usage-limit-handoff-cost-receipt",
        "pillar": "ai-coding-economics",
        "title_en": "Beating Claude Pro & ChatGPT Plus Rate Limits: How 600-Token Handoffs Double Usable Sessions",
        "title_ko": "클로드 프로·챗지피티 사용량 제한 2배 늘리는 법: 600토큰 인수인계로 문맥 낭비 차단 영수증",
        "angle": "Exact multi-turn token accumulation math showing why 30-turn threads drain 5-hour Claude Pro/ChatGPT Plus quotas, how resetting with a 600-token structured handoff cuts input overhead by 87.2%, and when to stay on $20 Pro vs $100 Max.",
        "keywords": ["claude pro", "chatgpt plus", "usage limit", "context rot", "handoff", "token cost"],
        "commercial_intent": 43,
        "tool_slug": "prompt-token-estimator",
        "product_cta": "next-session",
        "go_slugs": ["buy-next-session", "claude-pricing", "openai-pricing"],
    },
    {
        "slug": "prompt-caching-architecture-agent-savings",
        "pillar": "ai-coding-economics",
        "title_en": "Prompt Caching Architecture Receipt: Cutting Autonomous Agent Token Spend by 60–85%",
        "title_ko": "프롬프트 캐싱 아키텍처 영수증: 자율 에이전트 토큰 비용을 60~85% 줄이는 구조",
        "angle": "Exact prefix-ordering rules, TTL windows across Anthropic/OpenAI/Google/DeepSeek, and break-even math for multi-turn agent loops.",
        "keywords": ["prompt caching", "anthropic", "deepseek", "token cost", "agent"],
        "commercial_intent": 36,
        "tool_slug": "llm-cost-calculator",
        "product_cta": "next-session",
        "go_slugs": ["claude-pricing", "gemini-pricing", "openai-pricing", "deepseek-pricing"],
    },
    {
        "slug": "cloudflare-tunnel-vs-tailscale-vs-vps-reverse-proxy",
        "pillar": "local-automation",
        "title_en": "Cloudflare Tunnel vs Tailscale vs Nginx VPS Reverse Proxy: Cost, Latency & Exposure Receipt",
        "title_ko": "Cloudflare Tunnel vs Tailscale vs VPS 리버스 프록시: 비용·지연·보안 노출 영수증",
        "angle": "Compare zero-port-forwarding home-lab exposure methods with free-tier caps, bandwidth rules, and failure modes.",
        "keywords": ["cloudflare tunnel", "tailscale", "reverse proxy", "mac mini", "self-hosted"],
        "commercial_intent": 35,
        "tool_slug": "selfhost-vs-vps",
        "product_cta": "",
        "go_slugs": ["tailscale", "cloudflare-pages", "hetzner-cloud"],
    },
    {
        "slug": "n8n-self-hosted-vs-make-vs-zapier-cost-receipt",
        "pillar": "offline-workflows",
        "title_en": "Self-Hosted n8n vs n8n Cloud vs Make.com vs Zapier: 18,000 Monthly Operations Cost Receipt",
        "title_ko": "셀프호스팅 n8n vs n8n Cloud vs Make.com vs Zapier: 월 1.8만 스텝 비용 영수증",
        "angle": "Exact per-step vs per-execution billing math across self-hosted n8n on $6 Hetzner VPS, n8n Cloud ($24/$60), Make Core ($10.59/10k ops), and Zapier Pro ($29.99/750 tasks) with reproducible Python cost code.",
        "keywords": ["n8n", "make.com", "zapier", "workflow automation", "self-hosted"],
        "commercial_intent": 44,
        "tool_slug": "automation-roi-calculator",
        "product_cta": "next-session",
        "go_slugs": ["n8n", "make", "zapier", "hetzner-cloud"],
    },
    {
        "slug": "supabase-vs-neon-vs-turso-solo-saas-receipt",
        "pillar": "solo-infra",
        "title_en": "Supabase Pro vs Neon Launch vs Turso Cost Receipt: Real 12-Month Solo SaaS Database Bills",
        "title_ko": "Supabase Pro vs Neon Launch vs Turso 12개월 비용 영수증: 1인 SaaS DB 선택 기준",
        "angle": "Compare bundled Supabase Pro ($25/mo incl. Auth+Storage) vs metered Neon Launch ($0 min, $0.106/CU-hr) vs Turso ($0-$9/mo) vs self-hosted SQLite/Litestream across 3 realistic traffic tiers.",
        "keywords": ["supabase", "neon", "turso", "postgres", "saas database pricing"],
        "commercial_intent": 43,
        "tool_slug": "saas-stack-tco",
        "product_cta": "next-session",
        "go_slugs": ["supabase", "neon", "turso", "hetzner-cloud"],
    },
    {
        "slug": "railway-vs-render-vs-hetzner-coolify-receipt",
        "pillar": "solo-infra",
        "title_en": "Railway vs Render vs Hetzner + Coolify: 12-Month Solo SaaS Hosting Receipt",
        "title_ko": "Railway vs Render vs Hetzner(Coolify) 12개월 백엔드 호스팅 비용 영수증",
        "angle": "Exact RAM/CPU cost math comparing Railway Hobby ($5)/Pro ($20), Render Starter ($7)/Standard ($25), and Hetzner 4 GB VPS (~$6) for 1 app vs 4 microservices.",
        "keywords": ["railway", "render", "hetzner", "coolify", "paas pricing"],
        "commercial_intent": 42,
        "tool_slug": "saas-stack-tco",
        "product_cta": "next-session",
        "go_slugs": ["railway", "render", "hetzner-cloud", "digitalocean"],
    },
    {
        "slug": "firecrawl-vs-apify-ai-rag-scraping-receipt",
        "pillar": "ai-coding-economics",
        "title_en": "Firecrawl vs Apify vs Self-Hosted Playwright: AI Agent & RAG Web Scraping Cost Receipt",
        "title_ko": "Firecrawl vs Apify vs 로컬 Playwright: AI 에이전트·RAG 웹 수집 비용 영수증",
        "angle": "Compare per-1,000-page extraction costs across Firecrawl ($19/$99), Apify ($29/$199), and VPS Playwright with proxy/anti-bot break-even analysis.",
        "keywords": ["firecrawl", "apify", "web scraping", "rag", "ai agents"],
        "commercial_intent": 42,
        "tool_slug": "llm-cost-calculator",
        "product_cta": "next-session",
        "go_slugs": ["firecrawl", "apify", "hetzner-cloud"],
    },
    {
        "slug": "openrouter-vs-direct-api-helicone-gateway-receipt",
        "pillar": "ai-coding-economics",
        "title_en": "OpenRouter (5.5% Fee) vs Direct API + Helicone: LLM Gateway & Observability Cost Receipt",
        "title_ko": "OpenRouter(5.5% 수수료) vs 직계약 API + Helicone: LLM 게이트웨이·관측성 비용 영수증",
        "angle": "Calculate exact monthly break-even points for OpenRouter 5.5% credit fees vs direct Anthropic/Google/OpenAI keys + Helicone free (10k req) / Pro ($79/mo).",
        "keywords": ["openrouter", "helicone", "llm gateway", "observability", "api pricing"],
        "commercial_intent": 41,
        "tool_slug": "llm-cost-calculator",
        "product_cta": "next-session",
        "go_slugs": ["openrouter", "helicone", "claude-pricing", "openai-pricing"],
    },
    {
        "slug": "ugreen-nas-vs-synology-mac-mini-homelab-receipt",
        "pillar": "local-automation",
        "title_en": "UGREEN NASync DXP2800 vs Synology DS224+ vs Mac mini M4: 24-Month Home-Lab Power & TCO Receipt",
        "title_ko": "UGREEN NASync DXP2800 vs 시놀로지 DS224+ vs 맥미니 M4: 24시간 홈서버 전기세·총비용 영수증",
        "angle": "Hardware purchase + 2-bay HDD + 24/7 watt-draw electricity comparison for solo developers choosing between Intel N100 NAS, DSM backup NAS, and Apple Silicon local AI nodes.",
        "keywords": ["ugreen nas", "synology", "mac mini m4", "home server", "tco"],
        "commercial_intent": 42,
        "tool_slug": "selfhost-vs-vps",
        "product_cta": "next-session",
        "go_slugs": ["ugreen-nas", "synology-nas", "mac-mini-m4", "tailscale"],
    },
    {
        "slug": "resend-vs-postmark-vs-ses-transactional-email-receipt",
        "pillar": "solo-infra",
        "title_en": "Resend vs Postmark vs Amazon SES: 50,000 Monthly Transactional Email Cost Receipt",
        "title_ko": "Resend vs Postmark vs Amazon SES: 월 5만 통 트랜잭션 이메일 비용 영수증",
        "angle": "Compare Resend Free (3k)/Pro ($20/50k), Postmark ($15–$55), and Amazon SES ($5/50k) with deliverability setup time and solo-SaaS break-even.",
        "keywords": ["resend", "postmark", "amazon ses", "email api", "saas pricing"],
        "commercial_intent": 41,
        "tool_slug": "saas-stack-tco",
        "product_cta": "next-session",
        "go_slugs": ["resend", "supabase"],
    },
    {
        "slug": "clerk-vs-supabase-auth-vs-betterauth-cost-receipt",
        "pillar": "solo-infra",
        "title_en": "Clerk vs Supabase Auth vs Better Auth: 10k to 50k MAU SaaS Authentication Receipt",
        "title_ko": "Clerk vs Supabase Auth vs Better Auth: MAU 1만~5만 명 SaaS 인증 비용 영수증",
        "angle": "Exact MAU cliff math: Clerk Free (10k MAU) / Pro ($25 + $0.02/MAU) vs Supabase Pro (100k MAU bundled in $25) vs self-hosted Better Auth ($0).",
        "keywords": ["clerk", "supabase auth", "better auth", "mau pricing", "saas auth"],
        "commercial_intent": 42,
        "tool_slug": "saas-stack-tco",
        "product_cta": "next-session",
        "go_slugs": ["clerk", "supabase", "neon"],
    },
    {
        "slug": "polar-vs-paddle-vs-lemonsqueezy-vs-gumroad-fees-receipt",
        "pillar": "offline-workflows",
        "title_en": "Polar.sh vs Paddle vs Lemon Squeezy vs Gumroad: Merchant-of-Record Fee Receipt on $1,000–$10,000 Sales",
        "title_ko": "Polar vs Paddle vs Lemon Squeezy vs Gumroad: 해외 결제 MoR 수수료 실수령액 영수증",
        "angle": "Exact payout math comparing Gumroad (10% + $0.50), Lemon Squeezy / Paddle (5% + $0.50), and Polar.sh (4% + $0.40) for solo digital products & micro-SaaS.",
        "keywords": ["polar", "paddle", "gumroad", "lemon squeezy", "merchant of record"],
        "commercial_intent": 43,
        "tool_slug": "my-stack-receipt",
        "product_cta": "next-session",
        "go_slugs": ["polar", "buy-next-session", "buy-long2short"],
    },
    {
        "slug": "elevenlabs-vs-heygen-vs-local-tts-creator-ai-receipt",
        "pillar": "offline-workflows",
        "title_en": "ElevenLabs vs HeyGen vs Local TTS: Monthly AI Voice & Video Creator Cost Receipt",
        "title_ko": "ElevenLabs vs HeyGen vs 로컬 음성·자막: AI 크리에이터 월 구독 비용 영수증",
        "angle": "Compare recurring voice/avatar SaaS subscriptions against hybrid local Shorts editing for YouTube & Reels creators.",
        "keywords": ["elevenlabs", "heygen", "ai voice", "shorts", "creator pricing"],
        "commercial_intent": 42,
        "tool_slug": "shorts-saas-tco",
        "product_cta": "long2short-studio",
        "go_slugs": ["elevenlabs", "opusclip", "buy-long2short"],
    },
    {
        "slug": "setapp-vs-standalone-macos-dev-tools-cost-receipt",
        "pillar": "local-automation",
        "title_en": "Setapp ($9.99/mo) vs Buying macOS Developer Utilities One-Time: 24-Month Break-Even Receipt",
        "title_ko": "Setapp(월 $9.99) vs macOS 개발 유틸리티 개별 영구 구매: 24개월 본전 계산 영수증",
        "angle": "Compare Setapp's $120/yr subscription against one-time utilities and free open-source equivalents for MacBook & Mac mini developers.",
        "keywords": ["setapp", "macos", "developer tools", "raycast", "subscription"],
        "commercial_intent": 40,
        "tool_slug": "my-stack-receipt",
        "product_cta": "next-session",
        "go_slugs": ["setapp", "mac-mini-m4"],
    },
    {
        "slug": "sqlite-vs-postgres-vs-turso-solo-saas-cost",
        "pillar": "solo-infra",
        "title_en": "SQLite (Litestream) vs Managed Postgres vs Turso for Solo Micro-SaaS: 12-Month Database Receipt",
        "title_ko": "1인 마이크로 SaaS DB 영수증: SQLite(Litestream) vs 매니지드 Postgres vs Turso 12개월 비용",
        "angle": "Compare storage, connection limits, backup egress, and monthly billing for side projects under 50k monthly active users.",
        "keywords": ["sqlite", "postgres", "turso", "supabase", "database pricing"],
        "commercial_intent": 34,
        "tool_slug": "",
        "product_cta": "",
        "go_slugs": ["hetzner-cloud", "railway", "digitalocean"],
    },
    {
        "slug": "mcp-server-agent-guardrails-runaway-cost-receipt",
        "pillar": "ai-coding-economics",
        "title_en": "MCP Server & Autonomous Agent Guardrails: Preventing $500 Overnight Token Spikes",
        "title_ko": "MCP 서버와 자율 에이전트 안전장치: 하룻밤 70만 원 토큰 폭탄을 막는 비용·권한 가드레일",
        "angle": "Hard spend caps, max-turn budgets, read-only tool scopes, and retry-circuit-breaker code patterns for autonomous agents.",
        "keywords": ["mcp", "ai agents", "guardrails", "token limit", "claude code"],
        "commercial_intent": 35,
        "tool_slug": "llm-cost-calculator",
        "product_cta": "next-session",
        "go_slugs": ["claude-pricing", "openai-pricing"],
    },
    {
        "slug": "ai-session-handoff-protocol-context-rot",
        "pillar": "offline-workflows",
        "title_en": "Solving AI Context Rot Across Multi-Day Coding Projects: The 4-File Handoff Receipt",
        "title_ko": "며칠짜리 AI 코딩에서 문맥이 무너질 때: 토큰과 시간을 아끼는 4-파일 인수인계 프로토콜",
        "angle": "Measure token waste from re-explaining repos in fresh sessions vs structured handoff ledgers with verified invariants.",
        "keywords": ["context rot", "handoff", "claude code", "codex", "workflow"],
        "commercial_intent": 33,
        "tool_slug": "coding-stack-receipt",
        "product_cta": "next-session",
        "go_slugs": ["claude-pricing", "openai-pricing"],
    },
    {
        "slug": "mac-mini-m4-local-llm-mlx-ollama-vs-api-receipt",
        "pillar": "local-automation",
        "title_en": "Running Local LLMs (MLX / Ollama) on a 16 GB Mac mini M4 vs Economy Cloud APIs: Real Cost & Speed Receipt",
        "title_ko": "16GB 맥미니 M4 로컬 LLM(MLX·Ollama) vs 저가 클라우드 API: 실속도·전력·비용 영수증",
        "angle": "Honest math showing where 16 GB local models shine (privacy, zero-egress OCR/extraction) vs where $0.10/M Haiku/DeepSeek APIs still crush local hardware.",
        "keywords": ["ollama", "mlx", "local llm", "mac mini m4", "deepseek", "haiku"],
        "commercial_intent": 37,
        "tool_slug": "selfhost-vs-vps",
        "product_cta": "",
        "go_slugs": ["mac-mini-m4", "claude-pricing", "deepseek-pricing"],
    },
    {
        "slug": "offline-bilingual-subtitle-srt-workflow-guide",
        "pillar": "offline-workflows",
        "title_en": "Bilingual SRT Subtitle Merging & Timing Sync Without Cloud Uploads: Encoding, Offset & QA Receipt",
        "title_ko": "클라우드 업로드 없는 한영 이중 자막(SRT) 병합·싱크 검수: 인코딩·오프셋·짧은 구간 QA 영수증",
        "angle": "Compare recurring video SaaS subscriptions against offline SRT tooling, covering millisecond shifts, UTF-8 BOM, and <400ms cue detection.",
        "keywords": ["srt", "subtitles", "bilingual", "offline", "video workflow"],
        "commercial_intent": 32,
        "tool_slug": "",
        "product_cta": "offline-ops-kit",
        "go_slugs": ["cloudflare-pages"],
    },
    {
        "slug": "railway-vs-hetzner-vs-fly-solo-backend-receipt",
        "pillar": "solo-infra",
        "title_en": "Railway vs Hetzner Cloud vs DigitalOcean for Solo FastAPI & Background Workers: 12-Month Receipt",
        "title_ko": "1인 FastAPI·백그라운드 워커 배포 영수증: Railway vs Hetzner vs DigitalOcean 12개월 비용",
        "angle": "Compare PaaS developer speed vs raw VPS predictable billing across 1 GB, 4 GB, and 8 GB memory footprints.",
        "keywords": ["railway", "hetzner", "digitalocean", "fastapi", "hosting cost"],
        "commercial_intent": 38,
        "tool_slug": "selfhost-vs-vps",
        "product_cta": "",
        "go_slugs": ["railway", "hetzner-cloud", "digitalocean"],
    },
    {
        "slug": "multi-model-code-review-pipeline-cost-receipt",
        "pillar": "ai-coding-economics",
        "title_en": "Cross-Model Adversarial Code Review (Claude + Codex + Gemini): Cost Per PR & Catch-Rate Receipt",
        "title_ko": "교차 AI 코드·콘텐츠 검수 파이프라인(Claude+Codex+Gemini): 건당 비용과 환각 차단 설계",
        "angle": "How pairing distinct model families in a fail-closed CLI gate catches factual and race-condition bugs at pennies per run.",
        "keywords": ["code review", "claude", "codex", "gemini", "multi-model"],
        "commercial_intent": 34,
        "tool_slug": "llm-cost-calculator",
        "product_cta": "next-session",
        "go_slugs": ["claude-pricing", "openai-pricing", "gemini-pricing"],
    },
]


def _fetch_json(url: str, timeout: int = 12) -> Any:
    req = urllib.request.Request(url, headers={"User-Agent": "StackReceipt-SignalScanner/1.0 (+https://github.com/xdswwwj/stackreceipt)"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", "replace"))


def collect_public_signals() -> list[dict[str, Any]]:
    signals: list[dict[str, Any]] = []
    seen_titles: set[str] = set()

    # 1. Hacker News Algolia public search
    for query in HN_QUERIES:
        qs = urllib.parse.urlencode({"query": query, "tags": "story", "hitsPerPage": 8})
        url = f"https://hn.algolia.com/api/v1/search_by_date?{qs}"
        try:
            data = _fetch_json(url)
            for hit in data.get("hits", []):
                title = str(hit.get("title") or "").strip()
                pts = int(hit.get("points") or 0)
                if not title or pts < 15 or title.lower() in seen_titles:
                    continue
                seen_titles.add(title.lower())
                signals.append(
                    {
                        "source": "hackernews",
                        "title": title,
                        "points": pts,
                        "comments": int(hit.get("num_comments") or 0),
                        "url": hit.get("url") or f"https://news.ycombinator.com/item?id={hit.get('objectID')}",
                        "created_at": str(hit.get("created_at") or "")[:10],
                    }
                )
        except (urllib.error.URLError, TimeoutError, ValueError):
            continue

    # 2. Dev.to public top articles
    for tag in ("ai", "devops", "selfhosted"):
        url = f"https://dev.to/api/articles?tag={tag}&top=7&per_page=8"
        try:
            items = _fetch_json(url)
            if not isinstance(items, list):
                continue
            for item in items:
                title = str(item.get("title") or "").strip()
                reactions = int(item.get("public_reactions_count") or 0)
                if not title or title.lower() in seen_titles:
                    continue
                seen_titles.add(title.lower())
                signals.append(
                    {
                        "source": f"devto:{tag}",
                        "title": title,
                        "points": reactions,
                        "comments": int(item.get("comments_count") or 0),
                        "url": str(item.get("url") or ""),
                        "created_at": str(item.get("published_at") or "")[:10],
                    }
                )
        except (urllib.error.URLError, TimeoutError, ValueError):
            continue

    signals.sort(key=lambda s: (s["points"], s["comments"]), reverse=True)
    return signals[:40]


def score_queue(
    root: Path = ROOT,
    signals: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    cfg = SiteConfig.load(root)
    posts_by_lang = load_all_posts(root / "content", base_path=cfg.base_path)
    published_slugs = {p.slug for p in posts_by_lang["en"]}

    # Count published posts per pillar to boost underrepresented pillars
    pillar_counts: dict[str, int] = {p["slug"]: 0 for p in cfg.site["pillars"]}
    for p in posts_by_lang["en"]:
        if p.pillar in pillar_counts:
            pillar_counts[p.pillar] += 1
    max_pillar = max(pillar_counts.values(), default=1)

    # Load self-learning revenue/traffic weights generated by growth_monitor.py
    growth_bonus_by_pillar: dict[str, int] = {}
    gw_file = root / "data/growth-weights.json"
    if gw_file.is_file():
        try:
            growth_bonus_by_pillar = dict(json.loads(gw_file.read_text(encoding="utf-8")).get("pillar_bonus") or {})
        except ValueError:
            pass

    failed_counts: dict[str, int] = {}
    fail_file = root / "data/failed-topics.json"
    if fail_file.is_file():
        try:
            raw_fails = json.loads(fail_file.read_text(encoding="utf-8"))
            failed_counts = {k: int((v or {}).get("count", 0)) for k, v in raw_fails.items() if isinstance(v, dict)}
        except ValueError:
            pass

    signal_corpus = "\n".join(s["title"].lower() for s in (signals or []))

    # Preserve existing queue items if any custom ones were added
    queue_file = root / "data/queue.json"
    existing_by_slug: dict[str, dict[str, Any]] = {}
    if queue_file.is_file():
        try:
            old = json.loads(queue_file.read_text(encoding="utf-8"))
            for item in old.get("items", []):
                existing_by_slug[item["slug"]] = item
        except ValueError:
            pass

    merged: dict[str, dict[str, Any]] = {**existing_by_slug}
    for cand in EVERGREEN_CANDIDATES:
        slug = cand["slug"]
        if slug not in merged:
            merged[slug] = {**cand, "status": "pending"}
        else:
            merged[slug] = {**cand, **merged[slug]}

    scored_items: list[dict[str, Any]] = []
    for slug, item in merged.items():
        if slug in published_slugs:
            item["status"] = "published"
        elif item.get("status") not in ("pending", "rejected"):
            item["status"] = "pending"

        p_count = pillar_counts.get(item.get("pillar", ""), 0)
        balance_bonus = max(0, (max_pillar - p_count + 1) * 10)
        balance_bonus = min(25, balance_bonus)

        kw_hits = 0
        matched_signals: list[str] = []
        for kw in item.get("keywords", []):
            if re.search(re.escape(kw.lower()), signal_corpus):
                kw_hits += 1
        for sig in (signals or []):
            stitle = sig["title"].lower()
            if any(kw.lower() in stitle for kw in item.get("keywords", [])):
                matched_signals.append(sig["title"])
                if len(matched_signals) >= 3:
                    break

        trend_bonus = min(25, kw_hits * 7)
        commercial = int(item.get("commercial_intent", 30))
        growth_bonus = int(growth_bonus_by_pillar.get(item.get("pillar", ""), 0))
        failure_penalty = failed_counts.get(slug, 0) * 35
        total_score = commercial + balance_bonus + trend_bonus + growth_bonus - failure_penalty

        scored_items.append(
            {
                **item,
                "score": total_score,
                "score_breakdown": {
                    "commercial_intent": commercial,
                    "pillar_balance": balance_bonus,
                    "trend_match": trend_bonus,
                    "growth_weight": growth_bonus,
                    "failure_penalty": -failure_penalty,
                },
                "matched_signals": matched_signals,
            }
        )

    scored_items.sort(key=lambda x: (x["status"] == "pending", x["score"]), reverse=True)
    now_iso = datetime.now(timezone.utc).isoformat(timespec="seconds")

    result = {
        "updated_at": now_iso,
        "pillar_counts": pillar_counts,
        "pending_count": sum(1 for x in scored_items if x["status"] == "pending"),
        "published_count": sum(1 for x in scored_items if x["status"] == "published"),
        "items": scored_items,
    }
    return result


def main() -> int:
    offline = "--offline" in sys.argv
    signals = [] if offline else collect_public_signals()
    now_iso = datetime.now(timezone.utc).isoformat(timespec="seconds")

    data_dir = ROOT / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    (data_dir / "signals.json").write_text(
        json.dumps({"updated_at": now_iso, "count": len(signals), "signals": signals}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    queue = score_queue(ROOT, signals=signals)
    (data_dir / "queue.json").write_text(json.dumps(queue, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    top = next((x for x in queue["items"] if x["status"] == "pending"), None)
    print(
        json.dumps(
            {
                "signals_collected": len(signals),
                "pending_topics": queue["pending_count"],
                "next_topic": top["slug"] if top else None,
                "next_score": top["score"] if top else 0,
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
