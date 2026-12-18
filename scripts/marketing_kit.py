"""Generate platform-native, zero-spam distribution campaign packs for StackReceipt launches and tools."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.config import SiteConfig
from engine.content import load_all_posts


def generate_campaigns(root: Path = ROOT) -> dict[str, str]:
    cfg = SiteConfig.load(root)
    posts_en = {p.slug: p for p in load_all_posts(root / "content", base_path=cfg.base_path)["en"]}
    posts_ko = {p.slug: p for p in load_all_posts(root / "content", base_path=cfg.base_path)["ko"]}
    camp_dir = root / "reports/campaigns"
    camp_dir.mkdir(parents=True, exist_ok=True)
    written: dict[str, str] = {}

    # Campaign 1: Show HN / Dev.to Launch (Engineering-as-Marketing — Calculators + Open Benchmarks)
    hn_text = f"""# Campaign 1: Show HN / Global Developer Communities (Value-First, Zero Hype)

## Suggested Title (Show HN)
Show HN: StackReceipt – Verified Dec 2026 AI API, Mac mini vs. VPS, and Shorts SaaS TCO calculators

## Body (Concise, factual, transparent)
Built a static, zero-backend set of client-side cost calculators and reproducible Python benchmarks comparing real bills across AI coding stacks and self-hosted hardware:

- Live calculators & offline utilities (100% browser-side, zero uploads, 1-click Receipt PNG export, open pricing JSON):
  - LLM API + prompt caching calculator (12 models: Claude 5.5, Gemini 4, GPT-5, DeepSeek V4): {cfg.abs_url('/tools/llm-cost-calculator/')}
  - Mac mini M4 ($599, 4.1W idle / 10W load) vs Hetzner & DigitalOcean 24-month TCO: {cfg.abs_url('/tools/selfhost-vs-vps/')}
  - Offline bilingual SRT timing & <400ms flash-cue QA + 1-click Auto-Fix `.srt` download: {cfg.abs_url('/tools/srt-bilingual-checker/')}
  - Offline CSV Key-Diff Lite (row-order independent, ignores volatile fields, Excel BOM `.csv` export): {cfg.abs_url('/tools/csv-diff-lite/')}
  - Prompt token & context-rot estimator + free `.md` handoff template download: {cfg.abs_url('/tools/prompt-token-estimator/')}
- 12 head-to-head buyer comparisons generated from the same verified JSON: {cfg.abs_url('/compare/')}
- Open JSON pricing table & benchmark scripts: {cfg.site['brand']['github_url']}
  - `benchmarks/run_benchmarks.py` reproduces 25k-row CSV key-diff (9.61 ms on Apple Silicon), 2k-cue SRT shift/QA (2.70 ms), and exact Decimal prompt handoff savings (87.2% input reduction).

Happy to fix any pricing drift or add providers if anyone spots outdated tiers.
"""
    p1 = camp_dir / "01-show-hn-global-launch.md"
    p1.write_text(hn_text, encoding="utf-8")
    written["show_hn"] = str(p1)

    # Campaign 2: Korean Developer & Indie Maker Communities (GeekNews / Disquiet / Velog)
    kr_dev = f"""# Campaign 2: 한국 개발자·1인 빌더 커뮤니티 (GeekNews / 디스콰이엇 / 쓰레드)

## 제목 후보
AI 코딩 구독·LLM API·맥미니 M4 vs VPS·쇼츠 편집기 비용을 공식 요금표로 계산하는 무료 웹 도구 모음 (스택영수증)

## 본문 요약 (숫자·실측 중심)
AI 모델 단가와 클라우드 구독료가 매달 바뀌어서, 공식 요금표(2026-12 검증)를 단일 JSON으로 정리하고 브라우저에서 바로 돌려볼 수 있는 무료 계산기·오프라인 도구 7종(영수증 PNG 저장 지원)과 1:1 비교 영수증 12종을 공개했습니다.

1. **LLM API · 프롬프트 캐싱 계산기**: Claude 5.5 · Gemini 4 · GPT-5 · DeepSeek V4 12개 모델의 일 요청량·캐시 적중률별 월 청구액 계산 ({cfg.abs_url('/ko/tools/llm-cost-calculator/')})
2. **맥미니 M4 vs 클라우드 VPS 손익분기 계산기**: 16GB 동급 VPS($64/월) 대비 9.6개월 본전, 4GB Hetzner($6/월) 대비 VPS 승 ({cfg.abs_url('/ko/tools/selfhost-vs-vps/')})
3. **프롬프트 토큰·문맥 낭비 계산기 (+ 무료 인수인계 `.md` 다운로드)**: 14,000토큰 대화 로그 복붙 vs 600토큰 구조화 인수인계서 비교 — Sonnet 5.5 기준 입력비 87.2% 절감 ({cfg.abs_url('/ko/tools/prompt-token-estimator/')})
4. **오프라인 한영 SRT 자막 검수·자동 보정기**: 서버 전송 0바이트로 타임코드 겹침·400ms 미만 깜빡임 진단 후 수정된 `.srt` 즉시 다운로드 ({cfg.abs_url('/ko/tools/srt-bilingual-checker/')})
5. **오프라인 CSV 키 비교 Lite**: SKU·이메일 키 기준으로 변경된 셀만 추출하고 엑셀용 UTF-8 BOM CSV로 바로 내보내기 ({cfg.abs_url('/ko/tools/csv-diff-lite/')})
6. **1:1 비용 비교 영수증 12종 (Claude vs Gemini, OpusClip vs CapCut, Cloudflare vs Vercel 등)**: {cfg.abs_url('/ko/compare/')}

- 전체 계산기·영수증: {cfg.abs_url('/ko/')}
- 오픈 소스 빌드·벤치마크 코드(`uv run python benchmarks/run_benchmarks.py`): {cfg.site['brand']['github_url']}
"""
    p2 = camp_dir / "02-korean-dev-geeknews-disquiet.md"
    p2.write_text(kr_dev, encoding="utf-8")
    written["korean_dev"] = str(p2)

    # Campaign 3: Direct Product Conversion Campaign (Long2Short Studio ₩49,900 + Next Session ₩12,000)
    kr_prod = f"""# Campaign 3: 유료 오프라인 실무 도구 전환 캠페인 (Long2Short Studio · 다음 세션)

## 앵글 A — 유튜브 쇼츠·한영 자막 크리에이터 타깃 (Long2Short Studio · 49,900원)
- **후킹**: OpusClip Pro 월 $29(연 48.7만 원), CapCut Pro 월 $19.99(연 33.6만 원). 한 달에 쇼츠 몇 편 안 뽑아도 매달 구독료가 나갑니다.
- **무료 선제공(리드 마그넷)**: 먼저 내 `.srt` 자막 파일에 겹침·0.4초 깜빡임·42자 초과 오류가 없는지 서버 업로드 없이 무료로 확인해 보세요 → {cfg.abs_url('/ko/tools/srt-bilingual-checker/')}
- **비용 비교 영수증**: 12개월 구독 vs 1회 결제 본전 시점(1.2~1.8개월) → {cfg.abs_url('/ko/posts/opusclip-capcut-vrew-vs-offline-shorts-receipt/')}
- **바로 구매 (Gumroad LIVE)**: Long2Short Studio (Windows + Mac 12.5MB ZIP, 49,900원 1회 결제) → {cfg.abs_url('/go/buy-long2short/')}

## 앵글 B — Claude Code / ChatGPT / Codex 장기 프로젝트 개발자 타깃 (다음 세션 · 12,000원)
- **후킹**: 며칠짜리 AI 코딩에서 새 창 열 때마다 이전 규칙 다시 설명하고 어제 고친 버그 또 터지는 문제 — 600토큰 4-섹션 인수인계서만 써도 입력 토큰이 87.2% 줄어듭니다.
- **무료 선제공(리드 마그넷)**: 내 프롬프트·대화 로그 토큰 수와 12개 모델 비용 즉시 측정 → {cfg.abs_url('/ko/tools/prompt-token-estimator/')}
- **프로토콜 영수증 글**: {cfg.abs_url('/ko/posts/ai-session-handoff-protocol-context-rot/')}
- **바로 구매 (Gumroad LIVE)**: 다음 세션 (한국어 오프라인 편집기 + 양식 3종 + 실전 예시 3세트 + 인쇄용 1분 PDF 카드, 12,000원) → {cfg.abs_url('/go/buy-next-session/')}
"""
    p3 = camp_dir / "03-paid-toolkit-conversion-copy.md"
    p3.write_text(kr_prod, encoding="utf-8")
    written["paid_toolkits"] = str(p3)

    # Also refresh per-post social digests for all published posts
    from scripts.syndicate import generate_social_digest

    for slug in sorted(posts_en.keys()):
        if slug in posts_ko:
            generate_social_digest(slug, root)

    return written


def main() -> int:
    print(json.dumps(generate_campaigns(), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
