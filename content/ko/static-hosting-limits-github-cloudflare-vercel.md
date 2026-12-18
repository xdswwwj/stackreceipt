---
title: "정적 호스팅 한도 영수증 (2026년 12월): GitHub Pages vs Cloudflare Pages vs Vercel"
slug: static-hosting-limits-github-cloudflare-vercel
pillar: solo-infra
date: "2026-12-18"
updated: "2026-12-18"
summary: "수익형 블로그나 무료 웹 도구를 올리기 전에 꼭 확인해야 할 GitHub Pages·Cloudflare Pages·Vercel의 트래픽 한도, 상업적 이용 규정, 초과 요금 계산을 정리합니다."
verdict: "상업용은 Cloudflare Pages"
verdict_tone: save
verdict_detail: "Cloudflare Pages 무료 플랜은 정적 트래픽 무제한에 상업적 이용을 명시 허용합니다. GitHub Pages는 오픈소스·초기 배포용으로, Vercel Hobby는 상업 사이트에서 피하세요."
total_monthly: "$0 ~ $20/월"
total_annual: "연 0 ~ 34만 원+"
setup_time: "15분"
tags: ["cloudflare-pages", "github-pages", "vercel", "정적-호스팅", "1인-인프라"]
tool_slug: coding-stack-receipt
product_cta: next-session
receipt:
  - label: "Cloudflare Pages 무료 (정적 자산)"
    value: "$0/월 · 트래픽 무제한"
  - label: "Cloudflare Pages 상업적 이용"
    value: "공식 허용"
  - label: "GitHub Pages 무료 (공개 저장소)"
    value: "$0/월 · 월 100GB 소프트 한도"
  - label: "Vercel Hobby"
    value: "$0/월 · 비상업 개인 전용"
  - label: "Vercel Pro (1석, 1TB 포함)"
    value: "$20/월 (초과 GB당 약 $0.15)"
chart:
  title: "월 트래픽 1.5TB 상업 사이트의 연간 호스팅 비용 비교"
  subtitle: "Cloudflare 무료($0) vs Vercel Pro($20 기본 + 초과 500GB × $0.15 = 월 $95)"
  unit: "$"
  bars:
    - label: "Cloudflare Pages (무료)"
      sub: "정적 트래픽 무제한 · 상업적 이용 허용"
      value: 0
      display: "$0/년"
      tone: best
    - label: "Cloudflare Workers 유료"
      sub: "동적 함수 대량 호출 시 월 $5 기본"
      value: 60
      display: "$60/년"
      tone: best
    - label: "Vercel Pro (월 1TB 이하)"
      sub: "좌석당 월 $20 기본 요금"
      value: 240
      display: "$240/년"
      tone: warn
    - label: "Vercel Pro (월 1.5TB 시)"
      sub: "기본 $20 + 초과 500GB($75/월)"
      value: 1140
      display: "$1,140/년"
      tone: high
faqs:
  - q: "애드센스나 제휴 링크가 붙은 블로그를 Vercel Hobby 무료 플랜에 올려도 되나요?"
    a: "안 됩니다. Vercel Hobby 플랜은 비상업·개인 포트폴리오 전용으로 제한됩니다. 광고·제휴·유료 상품 판매 랜딩 페이지를 운영하려면 Vercel Pro(좌석당 월 $20)로 전환하거나 Cloudflare Pages를 써야 합니다."
  - q: "Cloudflare Pages 무료 플랜은 정말 정적 트래픽이 무제한인가요?"
    a: "HTML·CSS·JS·이미지 같은 정적 자산 전송량과 요청 수는 무료 플랜에서도 무제한입니다. 단, 월 빌드 500회, 배포당 파일 20,000개, 단일 파일 최대 25MiB, 동적 Pages Functions 하루 10만 회 제한은 적용됩니다."
  - q: "GitHub Pages에서 월 100GB 트래픽을 넘기면 요금이 자동 청구되나요?"
    a: "자동 과금은 되지 않습니다. 대신 100GB는 소프트 한도(전체 사이트 용량은 1GB 하드 한도)여서 초과 시 속도 제한(HTTP 429)이나 이전 안내 메일이 올 수 있습니다."
sources:
  - label: "Cloudflare Pages 공식 한도 문서"
    url: "https://developers.cloudflare.com/pages/platform/limits/"
    checked: "2026-12-18"
  - label: "GitHub Pages 공식 사용 한도"
    url: "https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits"
    checked: "2026-12-18"
  - label: "Vercel 공식 요금표"
    url: "https://vercel.com/pricing"
    checked: "2026-12-18"
---

## 트래픽이 터지는 첫 주에 무료 호스팅이 발목을 잡는 이유

대부분의 1인 빌더는 무료 정적 호스팅으로 출발하지만, 글 하나가 커뮤니티나 검색 상단에 올라가면 CPU가 아니라 **상업적 이용 약관**과 **트래픽 초과 과금**에서 문제가 생깁니다.

도메인을 연결하기 전에 세 플랫폼의 공식 한도를 한 표로 대조해 두어야 나중에 이전을 두 번 하지 않습니다.

## 2026년 12월 공식 한도 비교표

| 항목 | Cloudflare Pages (무료) | GitHub Pages (공개 무료) | Vercel Hobby | Vercel Pro |
| --- | --- | --- | --- | --- |
| **월 요금** | **$0** | **$0** | **$0** | **$20 / 좌석** |
| **상업적 이용** | **공식 허용** | 제한 (온라인 사업 불가) | **불가 (개인 전용)** | **허용** |
| **정적 트래픽** | **무제한** | 월 100GB (소프트 한도) | 월 100GB | 월 1TB (초과 약 $0.15/GB) |
| **배포 용량·파일** | 20,000파일 (파일당 25MiB) | 1GB 하드 한도 | 플랫폼 제한 | 플랫폼 제한 |
| **월 빌드 한도** | 500회 | 시간당 10회 (소프트) | 기본 제한 | 동시 빌드 확장 |
| **서버리스 함수** | 일 10만 회 (Workers 무료) | 없음 (순수 정적) | 비상업 전용 | $20 크레딧 내 종량 |
| **공식 문서** | [Cloudflare Pages](/go/cloudflare-pages/) | [GitHub 문서](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) | [Vercel 요금](/go/vercel/) | [Vercel 요금](/go/vercel/) |

## 바이럴 월간 트래픽 1.5TB 영수증

블로그나 계산기 사이트가 한 달 50만 페이지뷰를 기록하고 페이지당 평균 3MB를 전송하면 총 **1.5TB**가 나갑니다.

- **Cloudflare Pages 무료**: **$0** (정적 자산 전송량 무료).
- **GitHub Pages 무료**: 월 100GB 소프트 한도의 15배 초과로 HTTP 429 제한·이전 권고 위험.
- **Vercel Pro**: 기본 1TB 포함($20) + 초과 500GB × $0.15($75) = **월 $95 (연 환산 $1,140)**.

## 종속 없이 어디든 옮기는 정적 빌드 설계 원칙

자동화 블로그나 마이크로 도구 허브를 만들 때는 처음부터 플랫폼 종속을 없애 두는 편이 안전합니다.

1. **순수 HTML·CSS·JS를 `dist/`로 출력**: 프레임워크 전용 런타임 어댑터 없이 어떤 CDN에도 그대로 올릴 수 있게 만듭니다.
2. **`_headers`와 `404.html`을 빌드에 포함**: 보안 헤더와 오류 페이지가 Cloudflare Pages와 GitHub Pages 양쪽에서 동일하게 동작하게 둡니다.
3. **`SITE_URL`과 `BASE_PATH` 환경변수화**: 초기 구축과 CI 검증은 GitHub Actions + GitHub Pages로 즉시 시작하고, 커스텀 도메인(`yourdomain.com`)과 애드센스를 붙일 때 Cloudflare Pages로 1분 만에 전환할 수 있게 설계합니다.

## 수익형 정적 사이트 배포 전 점검표

- **단일 자산 용량 절감**: OG 이미지는 150KB 이하, 본문 차트는 인라인 SVG(15KB 이하)로 만들어 100만 조회에도 전송량을 낮게 유지하세요.
- **루트 도메인 `ads.txt`·`/privacy/` 확보**: Google AdSense는 `*.github.io`나 하위 도메인이 아니라 **루트 도메인**을 심사합니다.
- **`robots.txt`·`sitemap.xml`·`llms.txt` 동시 생성**: 검색엔진뿐 아니라 AI 답변 엔진(Perplexity·ChatGPT·Gemini)이 정확한 원문 URL을 인용할 수 있게 구조화하세요.
