"""Generate actionable B2B sponsor & recurring-affiliate outreach pipeline + EN/KO pitch templates."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.config import SiteConfig


def build_sponsor_pipeline(root: Path = ROOT) -> Path:
    cfg = SiteConfig.load(root)
    data = json.loads((root / "config/sponsor-targets.json").read_text(encoding="utf-8"))
    targets = data.get("targets", [])
    links = cfg.monetization.get("links", {})

    rows = []
    for t in targets:
        slug = t["go_slug"]
        active = bool(links.get(slug, {}).get("active_affiliate"))
        status = "ACTIVE" if active else "READY_TO_APPLY"
        page_url = cfg.abs_url(t["matched_page"])
        rows.append(
            f"| **{t['priority']}** | **{t['brand']}** | `{t['pillar']}` | {t['model']} | `/go/{slug}/` | `{status}` | [Live Page]({page_url}) | [Partner/Brand]({t['signup_url']}) |"
        )

    media_kit_en = cfg.abs_url("/sponsor/")
    media_kit_ko = cfg.abs_url("/ko/sponsor/")

    md = f"""# StackReceipt Sponsor & High-Payout Affiliate Pipeline

Updated: `{data.get('updated_at')}` · Total Mapped Brands: **{len(targets)}** · Media Kit: [EN]({media_kit_en}) · [KO]({media_kit_ko})

## 1. Mapped Brands (Pre-Wired to Live `/go/` Routers & Calculators)

| Prio | Brand | Pillar | Monetization Model | Go Router | Status | Matched Live Asset | Signup / Brand |
| --- | --- | --- | --- | --- | --- | --- | --- |
{chr(10).join(rows)}

## 2. How to Activate Any Partner in 15 Seconds
1. Join the affiliate program above (start with **P0 recurring**: `n8n 30%`, `Make 20%`, `Apify 30%`, `ElevenLabs 22%`, `OpusClip 25%`, `DigitalOcean $25-$200`, `Coupang Partners 3%`).
2. Paste your tracking URL into `config/monetization.json` → `links.<slug>.affiliate_url` and set `"active_affiliate": true`.
3. Push to `main` — every article, comparison, and calculator using `/go/<slug>/` upgrades automatically with `rel="sponsored nofollow"`.

## 3. Ready-to-Send B2B Sponsor Pitch Email (English — DevRel / Growth)
```text
Subject: Live [BRAND] vs [COMPETITOR] TCO Calculator on StackReceipt (EN + KO)

Hi [Name],

We just published a verified Dec 2026 cost receipt and interactive browser calculator featuring [BRAND] on StackReceipt (bilingual EN + KO publication for AI engineers and solo SaaS builders):
- Live page: [MATCHED_LIVE_URL]
- Open pricing JSON: {cfg.abs_url('/pricing.json')}

Two quick things:
1. Could you confirm our [BRAND] tier limits & pricing look 100% accurate? Happy to update `pricing-2026.json` immediately if anything shifted.
2. We have an open Carbon-style native sponsor slot on the [PILLAR] calculator and comparison pages ($350/mo launch rate, EN + KO). Full media kit here: {media_kit_en}

Best,
Dohyun (StackReceipt)
{cfg.site['brand']['contact_email']}
```

## 4. 한국 브랜드·하드웨어(NAS·미니PC·모니터·키보드·AI 툴) 협찬 제안 메일 (국문)
```text
제목: [스택영수증] [브랜드/제품명] 실측 비용 영수증 리뷰 및 계산기 스폰서십 제안

안녕하세요, 개발자·1인 빌더 대상 비용 검증·실측 미디어 스택영수증(StackReceipt)입니다.
저희는 공식 요금표와 실측(소비전력·속도·12개월 총비용) 데이터를 바탕으로 영어·한국어 동시 발행 블로그와 무료 웹 계산기를 운영하고 있습니다.

현재 [브랜드/제품명] 관련 비교 페이지와 계산기를 라이브 운영 중입니다:
- 라이브 페이지: [MATCHED_LIVE_URL]
- 협찬 미디어킷 (패키지·단가·공개 자산): {media_kit_ko}

1) 실측 벤치마크·비용 영수증 심층 리뷰(제품 대여/협찬) 또는
2) 관련 계산기·비교표 상단 네이티브 스폰서 슬롯 협업에 관심이 있으시다면 회신 부탁드립니다.

감사합니다.
스택영수증 운영자 드림 ({cfg.site['brand']['contact_email']})
```
"""
    out = root / "reports/sponsor-pipeline.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(md, encoding="utf-8")
    return out


if __name__ == "__main__":
    p = build_sponsor_pipeline()
    print(f"Wrote {p}")
