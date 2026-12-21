---
title: "Firecrawl vs Apify vs 로컬 Playwright: AI 에이전트·RAG 웹 수집 비용 영수증"
slug: firecrawl-vs-apify-ai-rag-scraping-receipt
pillar: ai-coding-economics
date: "2026-12-21"
updated: "2026-12-21"
summary: "월 5,000개 유효 페이지 기준 Firecrawl $19/$99, 최신 Apify $19/$199, VPS Playwright $18을 비교합니다. 1,000페이지당 실청구액과 프록시·재시도·유지보수 손익분기점을 계산하고, 크레딧 단가와 실제 추출 비용의 차이를 짚습니다."
verdict: "유지보수 시간을 사라"
verdict_tone: hybrid
verdict_detail: "월 5,000개 유효 페이지에서 $6 VPS가 Firecrawl Hobby보다 저렴하려면 프록시 비용과 유지보수비 합계가 월 $13 미만이어야 한다."
total_monthly: "$18 – $199/mo"
total_annual: "$216 – $2,388/yr"
setup_time: "60 min"
tags: ["web-scraping", "rag", "firecrawl", "apify"]
tool_slug: "llm-cost-calculator"
product_cta: "next-session"
receipt:
  - label: "VPS Playwright: 서버 $6 + 가정한 프록시 $12"
    value: "$18/mo"
  - label: "Firecrawl Hobby: 기본 수집 5,000크레딧"
    value: "$19/mo"
  - label: "Apify Starter: 최소 $19, 계산한 사용료 $20"
    value: "$20/mo"
  - label: "Firecrawl Standard: 기본 수집 100,000크레딧"
    value: "$99/mo"
  - label: "Apify Scale: 최소 $199, 계산한 사용료 $17.65"
    value: "$199/mo"
chart:
  title: "유효 페이지 5,000개 수집 시 월 추출 비용"
  subtitle: "가정에 따른 월 청구액. 인건비·세금·저장·추가 전송·후속 AI 비용 제외"
  unit: "$"
  bars:
    - label: "VPS Playwright"
      sub: "서버 $6 + 가정한 프록시 $12"
      value: 18
      display: "$18/mo"
      tone: best
    - label: "Firecrawl Hobby"
      sub: "기본 수집 5,000크레딧"
      value: 19
      display: "$19/mo"
      tone: best
    - label: "Apify Starter"
      sub: "컴퓨트·프록시 사용료 $20"
      value: 20
      display: "$20/mo"
      tone: neutral
    - label: "Firecrawl Standard"
      sub: "100,000크레딧 중 5,000 사용"
      value: 99
      display: "$99/mo"
      tone: warn
    - label: "Apify Scale"
      sub: "사용료 $17.65, 최소 결제 $199"
      value: 199
      display: "$199/mo"
      tone: high
faqs:
  - q: "Apify Starter는 아직 월 $29인가?"
    a: "제공된 12월 18일 기준표는 $29지만, 12월 21일 확인한 공식 요금표는 사용액 $19를 포함하는 월 $19다. 이 글은 최신 최소 결제액을 적용하며, 가정한 컴퓨트·프록시 사용료가 $20이므로 월 청구액도 $20이다."
  - q: "VPS Playwright가 Firecrawl Hobby보다 저렴한 조건은?"
    a: "월 5,000개 유효 페이지에서 서버비 $6을 빼면 프록시와 유지보수에 쓸 수 있는 금액은 $13 미만이다. 프록시 트래픽이 1.5GB이고 인건비가 없다면 GB당 약 $8.67이 손익분기점이다."
  - q: "Firecrawl Standard는 1,000페이지당 $0.99인가?"
    a: "유효 페이지마다 1크레딧만 쓰고 월 100,000크레딧을 모두 소진할 때만 그렇다. 이 글의 월 5,000페이지 조건에서는 청구액 $99를 나누므로 1,000페이지당 $19.80이다."
sources:
  - label: "Firecrawl 공식 요금표"
    url: "https://www.firecrawl.dev/pricing"
    checked: "2026-12-21"
  - label: "Firecrawl Scrape 문서"
    url: "https://docs.firecrawl.dev/features/scrape"
    checked: "2026-12-21"
  - label: "Apify 공식 요금표"
    url: "https://apify.com/pricing"
    checked: "2026-12-21"
  - label: "Apify Actor 사용량과 리소스"
    url: "https://docs.apify.com/actors/running/usage-and-resources"
    checked: "2026-12-21"
  - label: "Playwright 네트워크 문서"
    url: "https://playwright.dev/docs/network"
    checked: "2026-12-21"
  - label: "Hetzner Cloud 인프라 참고"
    url: "https://www.hetzner.com/cloud/"
    checked: "2026-12-21"
---

## 월 5,000페이지에서 직접 운영으로 아끼는 돈은 $1

**월 5,000개 유효 페이지**를 수집하는 아래 시나리오에서 VPS Playwright는 **$18**, Firecrawl Hobby는 **$19**, Apify Starter는 **$20**이다. 직접 운영의 절감액은 Firecrawl Hobby 대비 월 **$1**이다. 장애 확인이나 추출 규칙 수정에 시간을 쓰기 시작하면 이 차이는 쉽게 사라진다.

이는 실측 벤치마크가 아닌 **공식 과금 단위와 명시한 가정으로 계산한 영수증**이다. 같은 주소라도 브라우저 실행 시간, 재시도, 프록시 전송량, 본문 추출 성공 여부에 따라 실제 비용은 달라진다.

가격부터 정정해야 한다. 제공된 **2026년 12월 18일** 기준표에는 Apify Starter가 **$29**로 적혀 있지만, **12월 21일 확인한 [공식 요금표](https://apify.com/pricing)**는 **$19**, Scale은 **$199**다. 이 글은 최신 월 최소 결제액을 적용한다. 기존 계약에 다른 조건이 있다면 계약 요금으로 다시 계산해야 한다.

## 분모는 요청 횟수가 아니라 RAG에 넣을 수 있는 문서

여기서 유효 페이지란 본문 추출 검사를 통과해 RAG 수집 파이프라인에 넣을 수 있는 문서다. 응답이 정상이어도 본문 대신 접근 확인 화면이나 메뉴만 반환됐다면 성공 건수에 넣지 않는다.

비교 조건은 다음과 같다.

- 정제한 본문 또는 Markdown을 확보한 **유효 페이지 5,000개**.
- Playwright와 Apify는 유효 페이지당 평균 **1.2회** 시도하여 총 **6,000회** 요청.
- 시도당 과금 대상 프록시 트래픽 **0.25MB**. 십진 단위로 총 **1.5GB**.
- Apify는 재시도를 포함해 **4GB** 메모리를 할당한 작업이 총 **10시간** 실행되는 것으로 가정. 사용량은 **40CU**.
- VPS 서버 예산은 제공된 인프라 기준표의 **월 $6**.
- VPS용 별도 프록시 단가는 **GB당 $8**로 가정.

VPS 프록시 단가는 민감도 분석용 입력값이다. 확인된 판매 견적이 아니며, Apify 프록시를 외부 VPS에서 같은 조건으로 쓸 수 있다는 뜻도 아니다.

서버비 역시 예산값이다. [Hetzner Cloud 공식 페이지](https://www.hetzner.com/cloud/)의 지역·통화·세금·네트워크 조건을 확인한 뒤 실제 견적으로 바꿔야 한다. 모든 지역에서 동일한 구성을 $6에 구매할 수 있다고 단정하지 않는다.

Firecrawl은 유효 페이지마다 기본 수집 크레딧을 하나씩 사용하고, 중복 성공이나 과금되는 오류 페이지가 없다고 가정한다. 결과가 없는 수집은 과금하지 않지만, 일부 오류 응답은 반환되면서 크레딧을 쓴다. 따라서 **과금된 페이지와 유효 문서를 별도로 집계**해야 한다. [Firecrawl 공식 과금 규칙](https://www.firecrawl.dev/pricing)

이 영수증은 인건비, 세금, 저장소, 추가 플랫폼 전송료, 유료 Actor 비용, 임베딩, 벡터 데이터베이스, 후속 LLM 추론 비용을 제외한다. 설정 시간 **60분**은 계획용 배정 시간이며 배포 소요 시간을 측정한 결과가 아니다.

## 월 청구액을 1,000페이지 단가로 나누면

| 선택지 | 월 기본 결제 조건 | 가정한 리소스 계산 | 월 청구액 | 유효 1,000페이지당 |
|---|---:|---|---:|---:|
| VPS Playwright | 서버 $6 | $6 + 1.5GB × 가정 단가 $8 | **$18** | **$3.60** |
| Firecrawl Hobby | $19 | 기본 수집 5,000크레딧 포함 | **$19** | **$3.80** |
| Apify Starter | 선불 사용액 $19 | 40CU × $0.20 + 1.5GB × $8 | **$20** | **$4.00** |
| Firecrawl Standard | $99 | 100,000크레딧 중 5,000 사용 | **$99** | **$19.80** |
| Apify Scale | 선불 사용액 $199 | 40CU × $0.16 + 1.5GB × $7.50 | **$199** | **$39.80** |

Firecrawl은 월 결제 요금을 사용했다. 연간 약정으로 표시되는 월 환산 가격과 섞지 않았다. [Firecrawl 공식 요금표](https://www.firecrawl.dev/pricing)

Apify의 컴퓨트·주거용 프록시 단가를 적용하면 Starter 사용료는 **$20**, Scale 사용료는 **$17.65**다. 구독에 포함된 선불 사용액으로 해당 비용을 충당하므로 **구독료와 사용료를 그대로 더하면 중복 계산**이다. 다만 Scale은 사용료가 적어도 최소 **$199**를 결제한다. 별도 Store 요금이 없는 자체 Actor를 전제로 하며, 다른 Actor를 선택하면 결과당 요금 등이 추가될 수 있다. [Apify 공식 요금표](https://apify.com/pricing)

연간 범위 **$216–$2,388**은 같은 조건으로 월 청구액을 **12개월** 낸 값이다. 연간 구독 할인은 적용하지 않았다.

## 크레딧 단가와 실제 추출 단가는 다르다

Firecrawl의 크레딧을 전부 사용하면 계산은 다음과 같다.

```text
Hobby:    $19 ÷   5,000크레딧 × 1,000 = $3.80 / 1,000크레딧
Standard: $99 ÷ 100,000크레딧 × 1,000 = $0.99 / 1,000크레딧
```

Standard의 낮은 단가는 포함량을 모두 썼을 때 의미가 있다. 월 **5,000개**만 수집하면 실제 청구액 기준 단가는 여전히 **1,000페이지당 $19.80**이다. 남은 크레딧은 처리 용량이지 현금 절감액이 아니다.

추출 형식도 같아야 한다. Firecrawl의 [Scrape 문서](https://docs.firecrawl.dev/features/scrape)에 따르면 JSON 모드는 페이지당 **4크레딧을 추가**한다. 기본 수집과 합치면 페이지당 **5크레딧**, **5,000페이지에 25,000크레딧**이다. 이 경우 표의 Hobby 포함량으로는 감당할 수 없다.

관리형 JSON 추출과 브라우저의 원시 텍스트를 같은 결과물처럼 비교해서는 안 된다. 구조화 추출이 필요하다면 Playwright·Apify 쪽에도 파서 개발 또는 후속 모델 비용을 반영해야 한다.

## 프록시와 유지보수의 손익분기점

표의 작업량을 고정하면 VPS 비용은 다음 식으로 계산한다.

```text
VPS 월 비용 = $6 + 1.5 × 프록시 GB당 단가 + 월 유지보수비

Firecrawl Hobby보다 저렴한 조건:
1.5 × 프록시 GB당 단가 + 월 유지보수비 < $13
```

유지보수비를 영으로 두면 프록시 손익분기 단가는 **약 $8.67/GB**다. 가정한 **$8/GB**에서는 프록시에 **$12**를 쓰므로 남는 절감액은 **월 $1**이다.

노동 단가를 예시로 **시간당 $60**으로 잡으면 유지보수 **월 1분**이 그 절감액을 소진한다. 서버 임대료만 보고 직접 운영을 고르면 이 비용이 빠진다.

아래 코드는 Python에서 그대로 실행할 수 있다. 자신의 유효 페이지 수, 재시도, 전송량을 넣어 계산하면 된다.

```python
pages = 5_000
attempts_per_page = 1.2
mb_per_attempt = 0.25
proxy_gb = pages * attempts_per_page * mb_per_attempt / 1_000
compute_units = 4 * 10  # 할당 메모리 GB × 총 실행 시간

costs = {
    "VPS Playwright": 6 + proxy_gb * 8,
    "Firecrawl Hobby": 19,
    "Apify Starter": max(19, compute_units * 0.20 + proxy_gb * 8),
    "Firecrawl Standard": 99,
    "Apify Scale": max(199, compute_units * 0.16 + proxy_gb * 7.50),
}

for name, monthly in costs.items():
    per_thousand = monthly / pages * 1_000
    print(f"{name}: ${monthly:.2f}/mo; ${per_thousand:.2f}/1,000 pages")

threshold = (19 - 6) / proxy_gb
print(f"VPS proxy break-even, excluding labor: ${threshold:.2f}/GB")
```

이 코드는 회계 모델이다. VPS의 처리 성능이나 특정 사이트의 추출 성공률을 보장하지 않는다. 작업량이 포함 크레딧을 넘으면 Firecrawl 금액도 해당 요금제로 다시 계산해야 한다.

## 봇 차단은 유효 문서당 비용을 올린다

프록시를 구매해도 본문 확보가 보장되지는 않는다. 접근 확인 화면, 요청 제한, 불완전한 렌더링은 유효 문서를 늘리지 않으면서 전송량과 실행 시간을 늘릴 수 있다.

시도당 전송량을 유지하고 유효 페이지당 시도 횟수만 **1.2회에서 2.0회**로 올리면 프록시 트래픽은 **1.5GB에서 2.5GB**가 된다. VPS 월 비용은 인건비를 넣기 전에도 **$26**으로 오른다. Apify 역시 기존 실행 시간 가정을 그대로 사용할 수 없으므로 다시 측정해야 한다.

Apify CU는 할당 메모리와 실행 시간의 곱이다. 메모리를 줄였더라도 실행 시간이 늘면 예상한 절감이 사라질 수 있다. [Apify 리소스 문서](https://docs.apify.com/actors/running/usage-and-resources)

Playwright는 네트워크 요청 관찰과 가로채기를 지원한다. 불필요한 리소스를 줄일 때도 본문 추출이 완전한지 함께 검사해야 한다. 프록시 청구량은 공급자 사용 내역으로 대조하는 편이 정확하다. [Playwright 네트워크 문서](https://playwright.dev/docs/network)

파일럿에서는 유효 문서 수, 시도 횟수, 과금 전송량, 실행 시간, 실패 유형을 함께 기록한다. 반복 실패는 중단하고 접근 조건을 확인한 뒤 운영 방식을 조정한다.

## 선택 기준은 운영에 쓸 시간

**Firecrawl Hobby**는 기본 Markdown 수집이 포함량 안에 들어가고 빠른 연동이 중요할 때 적합하다. 이 시나리오에서 직접 운영 대비 추가 비용은 월 **$1**이다.

**Apify Starter**는 자체 Actor 로직과 관리형 실행 환경이 필요할 때 검토할 수 있다. Scale 전환은 실제 사용량이나 필요한 플랫폼 한도가 월 최소 결제를 정당화할 때 판단한다.

**로컬·VPS Playwright**는 이미 브라우저 실행 환경이 있고, 대상 페이지가 안정적이며, 유지보수 부담이 작을 때 유리하다. 로컬 실행도 기존 장비를 무료로 간주할지 별도로 정해야 한다. 이 글의 **$18**은 서버비를 포함한 VPS 시나리오다.

에이전트에 수집을 맡긴다면 URL 범위, 재시도 상한, 지출 한도를 먼저 정한다. 관련 설계는 [에이전트 폭주 비용과 가드레일 영수증](/ko/posts/mcp-server-agent-guardrails-runaway-cost-receipt/)에서 이어 볼 수 있다.

다음 실행자가 같은 계산을 재현할 수 있도록 작업량 가정, 유효 문서 집계, 청구 내역을 함께 남긴다. 코딩 세션 사이의 인수인계를 정리할 도구가 필요하면 [Next Session](/go/buy-next-session/)을 선택지로 검토할 수 있다. 수집 도구 구매는 실제로 확보한 문서와 운영 시간을 기준으로 결정한다.
