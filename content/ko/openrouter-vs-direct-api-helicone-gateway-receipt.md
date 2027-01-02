---
title: "OpenRouter(5.5% 수수료) vs 직계약 API + Helicone: LLM 게이트웨이·관측성 비용 영수증"
slug: openrouter-vs-direct-api-helicone-gateway-receipt
pillar: ai-coding-economics
date: "2027-01-02"
updated: "2027-01-02"
summary: "OpenRouter Standard의 5.5% 수수료와 Helicone Pro 월 $79를 비교합니다. 손익분기점은 추론비 월 $1,436.36, 저장비 $3.25 반영 시 $1,495.45입니다. 무료 10,000건 한도와 BYOK까지 같은 조건으로 계산했습니다."
verdict: "KEYS FIRST"
verdict_tone: hybrid
verdict_detail: "OpenRouter Standard 크레딧 구매와 비교한 Helicone Pro의 손익분기점은 사용량 과금 제외 시 월 추론비 $1,436.36, 저장비 $3.25 포함 시 $1,495.45입니다."
total_monthly: "$2,000 – $2,110/mo"
total_annual: "$24,000 – $25,320/yr"
setup_time: "60 min"
tags: ["openrouter", "helicone", "llm-gateway", "api-costs"]
tool_slug: "llm-cost-calculator"
product_cta: "next-session"
receipt:
  - label: "공통 추론비"
    value: "$2,000/mo"
  - label: "OpenRouter Standard 크레딧 수수료"
    value: "$110/mo"
  - label: "Helicone Hobby: 요청 10,000건·저장 1 GB"
    value: "$0/mo"
  - label: "Helicone Pro 기본료"
    value: "$79/mo"
  - label: "Pro 저장비: 1 GB 전체 과금 가정"
    value: "$3.25/mo"
  - label: "직계약 API + Pro 합계"
    value: "$2,082.25/mo"
chart:
  title: "동일한 월 추론비 $2,000의 청구액 비교"
  subtitle: "로그 요청 10,000건·저장 1 GB 기준. Pro는 보수적으로 1 GB 전체 과금, 세금·인건비 제외"
  unit: "$"
  bars:
    - label: "직계약 API + Hobby"
      sub: "Hobby 한도 충족"
      value: 2000
      display: "$2,000/mo"
      tone: best
    - label: "OpenRouter BYOK"
      sub: "월 $25,000 허용량 이내·Helicone 제외"
      value: 2000
      display: "$2,000/mo"
      tone: best
    - label: "직계약 API + Pro"
      sub: "기본료 $79 + 저장비 $3.25"
      value: 2082.25
      display: "$2,082.25/mo"
      tone: neutral
    - label: "OpenRouter 크레딧"
      sub: "Standard·구매 수수료 5.5%"
      value: 2110
      display: "$2,110/mo"
      tone: warn
faqs:
  - q: "월 추론비가 얼마일 때 Helicone Pro가 OpenRouter의 5.5% 수수료보다 저렴한가요?"
    a: "기본료만 비교한 등가점은 $79 ÷ 0.055 = 월 $1,436.363636…입니다. 저장비 $3.25를 더하면 월 $1,495.454545…입니다. 추론비가 같다는 전제에서 해당 금액을 넘으면 Pro가 저렴합니다."
  - q: "Helicone Pro는 월 $79에 로그 요청이 무제한인가요?"
    a: "아닙니다. 월 요청 10,000건까지 무료이며 이후 요청은 종량 과금됩니다. $79는 기본료이고 저장비도 추가될 수 있습니다."
  - q: "OpenRouter에 공급자 API 키를 연결해도 추론비에 5.5%가 붙나요?"
    a: "공급자가 직접 청구하는 BYOK 추론비는 OpenRouter 선불 추론 크레딧과 별개입니다. Standard는 정가 기준 월 $25,000의 BYOK 추론까지 OpenRouter 수수료가 없으며, 초과분에는 5% BYOK 수수료가 크레딧에서 차감됩니다."
sources:
  - label: "OpenRouter 공식 요금 및 BYOK 허용량"
    url: "https://openrouter.ai/pricing"
    checked: "2027-01-02"
  - label: "OpenRouter 공식 크레딧 구매 수수료 FAQ"
    url: "https://openrouter.ai/docs/faq"
    checked: "2027-01-02"
  - label: "Helicone 공식 요금제 및 한도"
    url: "https://www.helicone.ai/pricing"
    checked: "2027-01-02"
  - label: "Helicone 공식 사용량 과금 구간 정의"
    url: "https://raw.githubusercontent.com/Helicone/helicone/main/packages/pricing/tiers.ts"
    checked: "2027-01-02"
  - label: "Helicone 공식 프록시·비동기 연동 비교"
    url: "https://docs.helicone.ai/references/proxy-vs-async"
    checked: "2027-01-02"
  - label: "Helicone 공식 비용 추정 방식"
    url: "https://docs.helicone.ai/guides/cookbooks/cost-tracking"
    checked: "2027-01-02"
---

## 손익분기점은 월 $1,436.36, 사용량 과금은 별도다

Helicone Pro 기본료와 OpenRouter Standard의 크레딧 구매 수수료가 같아지는 지점은 **월 추론비 $79 ÷ 0.055 = $1,436.363636…**다. 추론비가 이 금액을 넘으면 직계약 API와 Pro 조합이 저렴해진다. 단, **양쪽 추론비가 같고 Helicone의 추가 사용료가 없어야 한다.**

이 조건을 빼면 계산이 달라진다. Helicone Pro에는 종량 과금이 붙는다. 무료 Hobby 한도에 들어오는 작업이라면 기본료부터 지출할 필요가 없다. OpenRouter 역시 공급자 키를 연결하는 BYOK에 별도 무료 허용량을 제공한다. [Helicone 공식 요금표](https://www.helicone.ai/pricing), [OpenRouter 공식 요금표](https://openrouter.ai/pricing).

따라서 선택의 출발점은 결제 구조다. OpenRouter 크레딧으로 추론비를 낼지, Anthropic·Google·OpenAI에 직접 결제하고 로그를 수집할지, 공급자 키를 게이트웨이에 연결할지부터 구분해야 한다.

## 같은 추론비를 놓고 비교한다

월 추론비를 **B**라고 하자. Anthropic·Google·OpenAI에서 발생한 추론 요금의 합계이며, 게이트웨이와 관측성 비용은 제외한다.

B를 같게 놓으려면 모델, 공급자 엔드포인트, 입력·출력 토큰 구성, 캐시 적중, 서비스 등급, 완료한 작업량을 맞춰야 한다. 직계약 할인이나 라우팅 결과가 달라지면 B도 달라진다. 수수료 비교만으로 그 차이를 상쇄했다고 볼 수는 없다.

이번 영수증은 특정 모델의 토큰 단가에 의존하지 않는 다음 조건을 사용한다.

- 동일 작업의 추론비 **월 $2,000**.
- 로그로 남기는 모델 요청 **월 10,000건**.
- 저장 로그 **1 GB**.
- OpenRouter Standard에서 해당 월 추론 소비량만큼 카드 크레딧을 한 번 구매.
- 세금, 환전 비용, 프로모션 크레딧, 개발·운영 인건비 제외.

미리 여러 달 치 크레딧을 구매하면 결제 시점의 현금 지출은 달라진다. 여기서는 해당 월 소비량에 배분한 비용을 비교한다.

설정 시간 **60분**은 공급자 키가 준비된 기존 애플리케이션의 연동 계획을 위한 편집상 추정치다. 실제 배포 시간을 측정한 결과는 아니다.

## 월 $2,000 추론비의 실제 비교 영수증

| 결제·연동 구조 | 추론비 | 게이트웨이·관측성 비용 | 월 합계 | 연 환산 |
|---|---:|---:|---:|---:|
| 직계약 API + Helicone Hobby | $2,000 | $0 | **$2,000** | **$24,000** |
| OpenRouter BYOK, 허용량 이내·Helicone 제외 | $2,000 | $0 | **$2,000** | **$24,000** |
| 직계약 API + Helicone Pro, 저장비 보수 반영 | $2,000 | $79 + $3.25 | **$2,082.25** | **$24,987** |
| OpenRouter Standard 선불 추론 크레딧 | $2,000 | $110 | **$2,110** | **$25,320** |

연 환산은 같은 월 사용량이 계속된다는 가정이다. 연간 결제 할인을 적용한 금액이 아니다.

Hobby의 공개 한도에는 이번 비교에 사용한 요청량과 저장량이 들어간다. 다만 로그 보존 기간, 좌석, 분당 수집량에도 제한이 있으므로 월 요청 수만 맞췄다고 무료 이용 조건을 충족하는 것은 아니다. [Helicone 요금제 비교](https://www.helicone.ai/pricing).

**Pro의 $3.25는 확정 청구액이 아니라 보수적인 예산 가정이다.** 공식 요금제 표에는 무료 저장 허용량이 표시되지만, 같은 페이지의 계산기는 저장비를 표시한다. 공개 과금 코드의 바이트 가격 상수도 무료 저장량을 두지 않는다. 첫 저장 구간 단가는 **GB당 $3.25**다. 계정에 적용되는 실제 청구 방식을 확인하기 전까지는 저장한 1 GB 전체를 유료로 계산했다. [Helicone 요금표·계산기](https://www.helicone.ai/pricing), [공식 과금 정의](https://raw.githubusercontent.com/Helicone/helicone/main/packages/pricing/tiers.ts).

이 가정에서 직계약 API + Pro는 OpenRouter 선불 크레딧보다 **월 $27.75, 연 $333** 저렴하다. Hobby는 **월 $110, 연 $1,320**를 절약한다.

## 기본료가 아니라 추가 청구액까지 분자에 넣는다

OpenRouter Standard의 카드 구매 수수료는 구매한 크레딧 금액 **위에 더해진다**. 추론 잔액에서 수수료를 떼는 구조가 아니므로 비례 비용은 `B × 1.055`다.

카드 구매에는 **건당 최소 수수료 $0.80**도 있다. 여러 번 충전한다면 각 구매액에 대해 `max(구매액 × 0.055, 0.80)`을 구한 뒤 합산해야 한다. 소액 충전을 자주 하면 실효 수수료율이 높아질 수 있다. 아래 계산은 최소 수수료가 적용되지 않는 구매 규모를 전제로 한다. [OpenRouter 수수료 FAQ](https://openrouter.ai/docs/faq).

Helicone Pro 기본료 외 월 요청·저장 과금액을 **U**라고 놓으면 계산은 다음과 같다.

```text
OpenRouter Standard = B + 0.055B
직계약 API + Pro    = B + 79 + U

비용이 같아지는 조건:
0.055B = 79 + U

손익분기 월 추론비:
B* = (79 + U) / 0.055
```

| Helicone 추가 과금 가정 | U | Pro 총 부대비용 | 손익분기 월 추론비 B |
|---|---:|---:|---:|
| 기본료만 적용 | $0 | $79 | **$1,436.36** |
| 이번 영수증: 저장 1 GB 전체 과금 | $3.25 | $82.25 | **$1,495.45** |
| 요청 20,000건 + 저장 1 GB 전체 과금 | $10.25 | $89.25 | **$1,622.73** |

마지막 행의 요청비는 **$7**이다. 첫 **10,000건**은 무료이고, 다음 **10,000건 × $0.0007 = $7**이다. 여기에 저장비 $3.25를 더하면 U는 $10.25가 된다. 더 많은 요청량에는 후속 누진 구간을 적용해야 한다. [공식 요청·저장 과금 구간](https://raw.githubusercontent.com/Helicone/helicone/main/packages/pricing/tiers.ts).

표는 표시를 위해 소수점 아래를 반올림했다. 실제 등가점은 순환소수이므로 경계에 가까운 지출이라면 반올림 전 공식과 청구서의 금액 처리 규칙을 사용해야 한다.

## API 키 없이 계산 재현하기

다음 명령은 Python의 십진수 연산으로 월·연 합계와 손익분기점을 재현한다.

```bash
python3 - <<'PY'
from decimal import Decimal as D

inference = D("2000")
fee_rate = D("0.055")
pro_base = D("79")
storage = D("3.25")

options = {
    "Direct + Hobby": inference,
    "OpenRouter BYOK within allowance": inference,
    "Direct + Pro, conservative storage": inference + pro_base + storage,
    "OpenRouter Standard credits": inference * (1 + fee_rate),
}

for name, monthly in options.items():
    print(f"{name}: ${monthly:.2f}/mo; ${monthly * 12:.2f}/yr")

for usage in (D("0"), D("3.25"), D("10.25")):
    threshold = (pro_base + usage) / fee_rate
    print(f"Pro usage ${usage:.2f}: break-even ${threshold:.2f}/mo")
PY
```

운영비까지 비교하려면 직계약 구조로 바꿨을 때 **순증하는 월 유지보수 비용**을 분자에 더한다. 공급자별 어댑터와 장애 대응을 관리하는 시간이 늘어난다면 그 비용도 손익분기점을 높인다.

## 관측성을 붙여도 라우팅 책임은 남는다

비동기 연동에서는 애플리케이션이 Anthropic·Google·OpenAI를 직접 호출하고, 관측 데이터를 Helicone으로 보낸다. Helicone은 추론 요청의 핵심 경로 밖에 놓인다.

이때 공급자 선택, 재시도, 장애 시 대체 공급자로 전환하는 로직은 애플리케이션 쪽에서 구현해야 한다. Helicone 프록시를 사용하면 요청 경로에서 제어 기능을 적용할 수 있지만, 요청을 전달하는 계층에 의존하게 된다. 공식 문서도 프록시와 비동기 연동의 기능 차이를 구분한다. [Helicone 프록시·비동기 연동 비교](https://docs.helicone.ai/references/proxy-vs-async).

요청량은 사용자 행동 횟수가 아니라 **로그로 기록되는 모델 호출 수**로 집계해야 한다. 에이전트 세션 안에서 여러 호출이 발생하면 추론비와 관측성 과금도 함께 늘어날 수 있다. 로그를 샘플링하면 기록량은 줄지만 장애 분석에 사용할 근거도 줄어든다.

비용 대시보드는 공급자 청구서와 대조해야 한다. Helicone은 게이트웨이를 거치지 않는 직접 연동의 비용을 모델 식별과 토큰 수에 기반한 최선의 추정치로 설명한다. 이 추정액을 실제 청구액으로 간주하면 영수증의 기준부터 달라진다. [Helicone 비용 계산 방식](https://docs.helicone.ai/guides/cookbooks/cost-tracking).

## 이전하기 전에 OpenRouter BYOK부터 확인한다

선불 크레딧의 5.5% 비교가 모든 OpenRouter 사용 방식에 적용되는 것은 아니다.

Standard는 **정가 기준 월 $25,000의 BYOK 추론까지 OpenRouter 수수료가 없다.** 허용량을 넘으면 초과분의 정가 환산 추론비에 **5%**를 부과하고 OpenRouter 크레딧에서 차감한다. 모델 추론비 자체는 공급자가 직접 청구한다. [OpenRouter BYOK 요금](https://openrouter.ai/pricing).

이번 영수증의 작업량에서는 BYOK의 게이트웨이 수수료도 무료다. 다만 Helicone과 관측성 기능이 같다는 뜻은 아니다. 여기에 유료 Helicone 로그 수집을 추가하면 별도 비용을 더해야 한다.

무료 한도와 직접 라우팅 관리가 맞으면 직계약 API + Hobby를 선택할 수 있다. Pro는 관측성 기능의 가치가 기본료와 종량 과금을 정당화할 때 적합하다. 통합 라우팅과 결제가 필요하면 OpenRouter 수수료를 운영비와 비교하고, 공급자 키가 있다면 BYOK도 함께 검토한다.

전환을 준비한다면 공급자 추론비, 게이트웨이 수수료, 로그 호출량, 저장량, 유지보수 작업을 [Next Session](/go/buy-next-session/)에 기록해 두자. 이 입력값으로 다시 계산하면 실제 운영 조건에서 비용이 같아지는 지점을 판단할 수 있다.
