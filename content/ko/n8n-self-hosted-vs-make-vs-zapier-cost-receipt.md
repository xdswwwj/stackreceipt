---
title: "셀프호스팅 n8n vs n8n Cloud vs Make.com: 월 5만 회 실행 비용 영수증"
slug: n8n-self-hosted-vs-make-vs-zapier-cost-receipt
pillar: local-automation
date: "2026-12-18"
updated: "2026-12-18"
summary: "월 5만 회 작업을 같은 기준으로 비교한다. 기존 Mac mini 전기료 $1.73, VPS $6, 새 Mac mini 월 환산 $18.37, Make 추정 $52.95, n8n Cloud 기준 $60을 계산하고 과금 단위와 유지보수 손익분기를 짚는다."
verdict: "유지보수 전제 셀프호스팅"
verdict_tone: save
verdict_detail: "유지보수비를 제외하면 월 $6 VPS는 Make 선형 추정치와 월 5,666 표준 오퍼레이션에서 교차하며, 실제 구독료는 요금제 구간별로 달라진다."
total_monthly: "$1.73 – $60.00/mo"
total_annual: "$20.76 – $720.00/yr"
setup_time: "60–120 min"
tags: ["n8n", "make", "self-hosting", "automation-cost"]
tool_slug: "selfhost-vs-vps"
product_cta: ""
receipt:
  - label: "기존 Mac mini: 가정한 전기료만 반영"
    value: "$1.73/mo"
  - label: "Hetzner VPS: 편집 기준 인프라 예산"
    value: "$6.00/mo"
  - label: "신규 Mac mini: 구매비 월 배분과 전기료"
    value: "$18.37/mo"
  - label: "Make Core: 요금제 견적이 아닌 선형 추정"
    value: "$52.95/mo"
  - label: "n8n Cloud Pro: 편집 기준 달러 예산"
    value: "$60.00/mo"
chart:
  title: "동일한 워크플로 작업량의 월 비용 모델"
  subtitle: "월 10,000회 실행 × 표준 모듈 작업 5회; 유지보수·세금·백업 서비스·외부 API 제외"
  unit: "$"
  bars:
    - label: "기존 Mac mini"
      sub: "보유 장비의 전기료만 반영"
      value: 1.73
      display: "$1.73/mo"
      tone: best
    - label: "Hetzner VPS"
      sub: "Community Edition 운영 인프라 예산"
      value: 6
      display: "$6.00/mo"
      tone: best
    - label: "신규 Mac mini"
      sub: "구매비 36개월 배분과 전기료"
      value: 18.37
      display: "$18.37/mo"
      tone: neutral
    - label: "Make Core 모델"
      sub: "표준 크레딧 50,000개의 선형 추정"
      value: 52.95
      display: "$52.95/mo"
      tone: warn
    - label: "n8n Cloud Pro 모델"
      sub: "10,000 executions 편집 기준 예산"
      value: 60
      display: "$60.00/mo"
      tone: high
faqs:
  - q: "Make 오퍼레이션 50,000회면 n8n도 50,000회 실행해야 하나?"
    a: "아니다. 이 비교는 월 10,000회 실행마다 Make의 표준 유료 모듈 작업이 5회 발생하는 조건이다. Make는 표준 크레딧 50,000개, n8n은 워크플로 실행 10,000회로 계산한다."
  - q: "월 $6 VPS에 유지보수비를 얼마나 써야 절감 효과가 사라지나?"
    a: "이 작업량에서는 Make 추정치 $52.95 대비 월 $46.95, n8n Cloud 기준액 $60.00 대비 월 $54.00의 여유가 있다. 추가 인프라 비용도 이 금액에서 차감해야 한다."
  - q: "월 $6 VPS를 대체하려고 $599 Mac mini를 사도 되나?"
    a: "이 작업의 호스팅비 절감만으로는 유리하지 않다. 구매비를 36개월로 나누고 가정한 전기료를 더하면 월 $18.37로, VPS 예산 $6.00보다 높다."
sources:
  - label: "n8n 공식 가격"
    url: "https://n8n.io/pricing/"
    checked: "2026-12-18"
  - label: "Make 공식 가격"
    url: "https://www.make.com/pricing"
    checked: "2026-12-18"
  - label: "Make 크레딧 차감 문서"
    url: "https://help.make.com/how-features-use-credits"
    checked: "2026-12-18"
  - label: "Hetzner Cloud 공식 제품·가격 페이지"
    url: "https://www.hetzner.com/cloud/"
    checked: "2026-12-18"
  - label: "Apple Mac mini 기술 사양"
    url: "https://www.apple.com/mac-mini/specs/"
    checked: "2026-12-18"
  - label: "n8n 공식 Docker 설치 문서"
    url: "https://docs.n8n.io/hosting/installation/docker/"
    checked: "2026-12-18"
  - label: "n8n Community 라이선스 FAQ"
    url: "https://github.com/n8n-io/n8n-docs/blob/main/docs/n8n-community-license/license-faq.md"
    checked: "2026-12-18"
  - label: "Zapier 공식 태스크 집계 문서"
    url: "https://help.zapier.com/hc/en-us/articles/8496196837261-How-is-task-usage-measured-in-Zapier"
    checked: "2026-12-18"
---

## 영수증의 출발점은 같은 작업량이다

이 글의 조건에서는 셀프호스팅 n8n의 인프라 비용이 가장 낮다. 기존 Mac mini를 쓰면 가정한 전기료는 **월 $1.73**, Hetzner VPS를 쓰면 편집 기준 인프라 예산은 **월 $6.00**다. 자동화 전용으로 Mac mini를 새로 구매하면 구매비를 월별로 배분한 비용이 **월 $18.37**로 올라간다.

다만 제목의 ‘월 5만 회’를 워크플로 실행 횟수로 읽으면 비교가 어긋난다. 여기서는 **월 10,000회 워크플로 실행 × 실행당 Make 표준 유료 모듈 작업 5회**를 비교한다. Make에서는 **50,000 오퍼레이션, 즉 표준 크레딧 50,000개**이고, n8n에서는 **워크플로 실행 10,000회**다.

n8n Cloud는 단계 수와 무관하게 워크플로 실행을 과금 단위로 삼는다. Make는 일반적인 모듈 작업에 오퍼레이션별 크레딧을 차감하며, 기능에 따라 예외가 있다. 두 서비스의 ‘실행’을 같은 단위로 놓고 가격표만 비교해서는 안 된다. [n8n 공식 가격](https://n8n.io/pricing/), [Make 크레딧 차감 문서](https://help.make.com/how-features-use-credits).

## 계산 기준액과 실제 판매 가격을 구분한다

아래 영수증은 **2026-12-18 StackReceipt 편집 기준값**으로 계산했다.

- Hetzner 인프라 예산: **월 $6.00**
- n8n Cloud Pro 예산: **10,000 executions에 월 $60.00**
- Make Core 계산 단가: **표준 오퍼레이션 10,000회당 $10.59**
- Mac mini 구매비 가정: **$599를 36개월로 배분**

**이 금액들은 비용 모델의 입력값이며, 현재 결제 화면에서 확인한 판매 견적이 아니다.** 공식 페이지를 확인했을 때 n8n Pro는 **연간 결제 기준 월 €50**, Make Core는 **월 10,000크레딧 선택 상태에서 월 $12**로 표시됐다. 특히 Make의 편집 기준 단가는 이 표시 가격과 다르다. [n8n 가격 페이지](https://n8n.io/pricing/), [Make 가격 페이지](https://www.make.com/pricing).

따라서 **Make 월 $52.95는 기준 단가를 선형으로 확대한 추정치**다. 실제로 구매할 수 있는 **50,000크레딧 요금제의 확인된 가격**을 뜻하지 않는다. 결제 주기, 구매 구간, 통화와 세금에 따라 실제 비교 결과는 달라진다.

Hetzner의 **월 $6.00도 인프라 예산**이다. 특정 리전, IP 주소 구성, 백업 옵션까지 지정한 견적이 아니다. 공식 페이지에는 위치·통화·부가세 설정이 있으며, 이번에 읽은 페이지 내용만으로 해당 구성의 정확한 판매 가격을 확정할 수 없었다. [Hetzner Cloud](https://www.hetzner.com/cloud/).

## 표준 오퍼레이션 50,000회의 월 비용

매번 데이터 묶음 하나가 분기 없이 흐르는 조건이다. 재시도, 추가 실행, 반복 처리와 데이터 묶음 증가로 생기는 작업은 제외했다.

| 운영 방식 | 과금·비용 기준 | 월 비용 모델 | 연 환산 |
|---|---|---:|---:|
| 기존 Mac mini + Docker | 보유 장비 구매비는 매몰비용으로 처리, 전기료만 반영 | $1.73 | $20.76 |
| Hetzner + n8n Community Edition | 인프라 예산, 실행당 요금 미반영 | $6.00 | $72.00 |
| 신규 Mac mini + Docker | 구매비 36개월 배분 + 전기료 | $18.37 | $220.44 |
| Make Core 모델 | 50,000 ÷ 10,000 × $10.59, 선형 추정 | $52.95 | $635.40 |
| n8n Cloud Pro 모델 | 10,000 executions 편집 기준 예산 | $60.00 | $720.00 |

각 행은 대안이므로 서로 더하지 않는다. 연 환산은 **반올림한 월 예산에 12를 곱한 값**이다. 연간 구독 할인이나 실제 연간 청구액을 나타내지 않는다.

Mac mini 전기료에는 **평균 벽전력 12 W, 월 가동 720시간, 전력 단가 $0.20/kWh**를 가정했다. 실측치나 한국 주택용 전기요금이 아니다. Apple 기술 사양 페이지는 하드웨어 참고 자료이며, 이 전력 가정이나 **$599 구매가를 입증하는 근거로 사용하지 않았다**. 실제 소비전력은 작업과 주변기기에 따라 달라진다. [Apple Mac mini 기술 사양](https://www.apple.com/mac-mini/specs/).

이미 다른 용도로 계속 켜두는 장비라면 자동화 때문에 늘어난 전기료는 이 모델과 다를 수 있다. 새로 구매한다면 월 배분액과 별개로 **$599의 선지출**이 발생한다.

## 같은 영수증을 직접 계산하기

다음 명령은 외부 패키지 없이 표의 금액과 Make 대비 이론상 손익분기를 재현한다.

```bash
python3 - <<'PY'
from decimal import Decimal as D
from math import ceil

runs = 10_000
operations_per_run = 5
operations = runs * operations_per_run

make_rate = D("10.59") / D(10_000)
vps = D("6.00")
cloud = D("60.00")

power_raw = D(12) / D(1000) * D(720) * D("0.20")
money = lambda value: value.quantize(D("0.01"))

costs = {
    "Existing Mac mini": money(power_raw),
    "Hetzner VPS allowance": vps,
    "Purchased Mac mini": money(D(599) / D(36) + power_raw),
    "Make linear estimate": money(D(operations) * make_rate),
    "n8n Cloud baseline": cloud,
}

print(f"{runs:,} runs; {operations:,} standard operations")
for name, monthly in costs.items():
    print(f"{name}: ${monthly}/mo; ${money(monthly * 12)}/yr")

print("VPS / Make linear crossover:", ceil(vps / make_rate), "ops")
PY
```

이 코드는 비용을 계산한다. 서버의 처리량, 필요한 메모리나 가용성을 검증하지는 않는다.

## 손익분기에는 운영자의 시간도 들어간다

유지보수비를 제외한 VPS와 Make 선형 모델의 교차점은 다음과 같다.

```text
Make 월 추정 비용
= 월 오퍼레이션 수 × ($10.59 / 10,000)

인프라 비용만 비교한 교차점
= ceil($6.00 / ($10.59 / 10,000))
= 월 5,666 오퍼레이션

유지보수비를 포함한 교차점
= ceil(($6.00 + 월 유지보수비) / ($10.59 / 10,000))
```

**월 5,666 오퍼레이션은 수학적 교차점**이다. 실제 구독 전환 기준은 최소 구독료, 포함량과 요금제 구간을 함께 봐야 한다.

비교 작업량인 **월 50,000 오퍼레이션**에서 VPS는 Make 추정치보다 **월 $46.95**, n8n Cloud 기준액보다 **월 $54.00** 낮다. 이 차액이 추가 관리와 인프라에 쓸 수 있는 예산이다. 유료 백업이나 모니터링을 붙이면 운영 인건비에 남는 여유도 줄어든다.

예를 들어 유지보수에 **월 0.5시간**, 시간당 비용을 **$30**으로 잡으면 **$15.00**가 추가된다. VPS 총비용은 **월 $21.00**, Make 선형 모델과의 교차점은 **월 19,831 오퍼레이션**으로 올라간다. 이는 관측한 평균 작업 시간이 아니라, 자신의 시간 비용을 넣는 계산 예시다.

새 Mac mini의 **월 $18.37**은 VPS의 **월 $6.00**보다 높다. 이 작업의 호스팅비만 줄이려고 구매할 근거는 약하다. 로컬 파일 처리나 다른 서비스에도 장비를 쓴다면 비용 배분을 별도로 판단할 수 있다. 장비 전체의 용도는 [Mac mini와 클라우드 VPS 비용 비교](/ko/posts/mac-mini-m4-vs-cloud-vps-ai-agents/)에서 이어서 살펴볼 수 있다.

## 구조가 바뀌면 청구량도 바뀐다

Make에서는 입력 데이터 묶음이 늘면 후속 액션의 실행도 늘 수 있다. 화면에 보이는 모듈 수가 적어도 반복 처리가 많으면 크레딧 소비가 커진다. AI 기능은 사용량에 따라 크레딧이 달라질 수 있고, Make Code에는 별도 차감 규칙이 있다. 이 영수증은 그러한 예외를 제외한 표준 작업 모델이다. [Make 크레딧 차감 문서](https://help.make.com/how-features-use-credits).

n8n Cloud는 이번 조건에서 모델상 **10,000회 실행 한도를 모두 사용한다**. 노드가 늘어나는 것만으로 실행 횟수가 곱해지지는 않지만, 별도 과금 대상 실행이 추가되면 필요한 요금제를 다시 계산해야 한다. [n8n 공식 가격](https://n8n.io/pricing/).

셀프호스팅에서는 실행당 요금을 모델에 넣지 않았다. 그렇다고 서버 처리 능력이 무한해지는 것은 아니다. 실행 시간, 동시 작업, 보관하는 실행 데이터, DB 쓰기와 파일 크기가 자원 수요를 결정한다. **월 $6.00 예산은 해당 작업량의 성능 보증이 아니다.**

무료 Community Edition을 사용하는 범위도 확인해야 한다. 이 영수증은 조직 내부 자동화를 전제로 한다. 고객에게 워크플로 편집 기능을 제공하거나 n8n 자체를 호스팅 서비스로 판매하는 구성에는 같은 라이선스 가정을 그대로 적용할 수 없다. [n8n Community 라이선스 FAQ](https://github.com/n8n-io/n8n-docs/blob/main/docs/n8n-community-license/license-faq.md).

## Docker 설치 이후의 운영비

Docker로 실행해도 데이터 보존과 복구 책임은 운영자에게 있다. 애플리케이션 데이터와 암호화 키를 보존하고, 백업을 실제로 복원해 확인해야 한다. 업데이트 관리와 외부 웹훅용 HTTPS 접근 설정도 필요하다. Mac에서는 집이나 사무실의 인터넷 연결, 전원과 잠자기 설정까지 가용성에 영향을 준다.

n8n 공식 문서도 셀프호스팅에 서버·컨테이너 구성, 자원 관리와 보안 지식이 필요하다고 설명한다. 기존 Docker 설치 문서에는 오래된 내용이라는 표시와 Docker Compose 설치 안내가 있으므로 실제 배포 시 문서의 권장 경로를 따라야 한다. [n8n Docker 설치 문서](https://docs.n8n.io/hosting/installation/docker/).

**초기 설정 60–120분**은 Docker를 사용할 수 있는 숙련 운영자를 위한 계획용 추정치다. 워크플로 개발, 이전과 운영 환경 복구 시험은 포함하지 않는다. 본 영수증에는 Docker 실행 환경의 라이선스 비용, 유료 백업, 외부 API, 세금과 유지보수 인건비도 포함하지 않았다.

## Zapier는 태스크를 다시 세어야 한다

같은 작업을 Classic Zap으로 옮길 때는 별도 집계가 필요하다. **트리거 뒤에 성공하는 표준 앱 액션 4개**가 있다면 실행당 **4태스크**, 월 **10,000회 실행에 40,000태스크**다. 트리거는 태스크를 차감하지 않는다. [Zapier 공식 태스크 집계](https://help.zapier.com/hc/en-us/articles/8496196837261-How-is-task-usage-measured-in-Zapier).

따라서 이 흐름을 **Zapier 50,000태스크**와 비교하면 작업량부터 달라진다. 이 영수증은 소규모 요금제의 초과 단가를 대량 사용량에 그대로 적용하지 않고, Zapier의 금액 막대는 제외했다.

운영 담당자가 있고 추가 관리 비용을 절감 예산 안에서 감당할 수 있다면 셀프호스팅이 유리하다. 관리 부담이 그 예산을 넘는다면 관리형 서비스의 구독료를 지불할 이유가 생긴다. 구매 전에는 필요한 작업량과 결제 기간을 지정한 실제 견적으로 편집 기준액을 교체하자. 입력 가격이 바뀌어도 과금 단위를 맞추는 방법과 계산식은 그대로 사용할 수 있다.
