---
title: "Railway vs Render vs Hetzner(Coolify) 12개월 백엔드 호스팅 비용 영수증"
slug: railway-vs-render-vs-hetzner-coolify-receipt
pillar: solo-infra
date: "2026-12-22"
updated: "2026-12-22"
summary: "Railway Hobby $5·Pro $20, Render Starter $7·Standard $25, Hetzner 4GB VPS 약 $6를 앱 1개와 서비스 4개로 비교합니다. RAM·CPU 사용량으로 12개월 요금과 직접 운영의 손익분기점을 계산합니다."
verdict: "모아서 운영하면 절약"
verdict_tone: save
verdict_detail: "서비스당 평균 RAM 0.25GB·CPU 0.10vCPU라면 서비스 2개부터 월 약 $6 VPS가 Railway Hobby보다 저렴하며, 운영 인건비는 별도다."
total_monthly: "$5 – $100/mo"
total_annual: "$60 – $1,200/yr"
setup_time: "60 min"
tags: ["solo-saas", "hosting-costs", "paas", "self-hosting"]
tool_slug: "saas-stack-tco"
product_cta: "next-session"
receipt:
  - label: "Railway Hobby: 앱 1개 / 서비스 4개"
    value: "$5 / $18/mo"
  - label: "Railway Pro: 앱 1개 / 서비스 4개"
    value: "$20 / $20/mo"
  - label: "Render Starter: 앱 1개 / 서비스 4개"
    value: "$7 / $28/mo"
  - label: "Render Standard: 앱 1개 / 서비스 4개"
    value: "$25 / $100/mo"
  - label: "Hetzner + 자체 호스팅 Coolify: 두 구성 모두"
    value: "~$6/mo"
chart:
  title: "서비스 4개를 운영할 때의 월 호스팅 영수증"
  subtitle: "서비스당 평균 RAM 0.25GB·CPU 0.10vCPU 기준 컴퓨트 비용. 운영 인건비와 부대비용 제외"
  unit: "$"
  bars:
    - label: "Hetzner + Coolify"
      sub: "2vCPU·4GB VPS 1대 공유, 근사 예산"
      value: 6
      display: "~$6/mo"
      tone: best
    - label: "Railway Hobby"
      sub: "합산 컴퓨트 사용료가 최소요금 $5 초과"
      value: 18
      display: "$18/mo"
      tone: neutral
    - label: "Railway Pro"
      sub: "컴퓨트 $18이 최소요금 $20 안에 포함"
      value: 20
      display: "$20/mo"
      tone: neutral
    - label: "Render Starter"
      sub: "각각 0.5 CPU·512MB인 인스턴스 4개"
      value: 28
      display: "$28/mo"
      tone: warn
    - label: "Render Standard"
      sub: "각각 1 CPU·2GB인 인스턴스 4개"
      value: 100
      display: "$100/mo"
      tone: high
faqs:
  - q: "Railway Hobby는 기본료 $5에 서비스 4개의 사용료 $18을 더하나요?"
    a: "아닙니다. 기본료에 사용량 $5가 포함되므로 이 모델의 총액은 월 $18입니다. 같은 사용량이 12개월 유지되면 연 $216입니다."
  - q: "Render Starter 서비스 4개가 월 $7을 나눠 내나요?"
    a: "아닙니다. 별도 Starter 인스턴스를 각각 배정하면 4 × $7 = 월 $28, 연 $336입니다. $0 Hobby 워크스페이스를 전제로 하며 부대비용은 별도입니다."
  - q: "VPS 관리 시간이 얼마나 늘면 Railway Hobby 대비 절약액이 사라지나요?"
    a: "서비스 4개 기준 차액은 월 $18 − $6 = $12입니다. 시간 가치를 $30/시간으로 가정하면 월 24분의 추가 관리로 소진됩니다. 초기 구축과 다른 부대비용을 넣기 전 기준입니다."
sources:
  - label: "Railway 요금"
    url: "https://railway.com/pricing"
    checked: "2026-12-22"
  - label: "Railway 리소스 단가와 요금제"
    url: "https://docs.railway.com/pricing/plans"
    checked: "2026-12-22"
  - label: "Railway 청구와 포함 사용량"
    url: "https://docs.railway.com/pricing/understanding-your-bill"
    checked: "2026-12-22"
  - label: "Render 요금"
    url: "https://render.com/pricing"
    checked: "2026-12-22"
  - label: "Render 컴퓨트 사양과 기존 요금제 이름"
    url: "https://render.com/articles/set-up-self-hosted-github-actions-runners-on-render"
    checked: "2026-12-22"
  - label: "Hetzner Cloud"
    url: "https://www.hetzner.com/cloud/"
    checked: "2026-12-22"
  - label: "Coolify 요금"
    url: "https://coolify.io/pricing"
    checked: "2026-12-22"
  - label: "Coolify 설치와 하드웨어 요구사항"
    url: "https://coolify.io/docs/start-with-self-hosted"
    checked: "2026-12-22"
---

## 작은 앱 1개는 연 $60, 서버에 모으면 연 약 $72

아래 사용량 가정에서 Railway Hobby는 **앱 1개에 월 $5, 서비스 4개에 월 $18**이다. Render Starter는 인스턴스마다 월 $7이므로 서비스 4개에 **월 $28**이다. Hetzner는 같은 VPS에 모두 수용할 수 있다면 **월 약 $6, 연 약 $72**의 서버 예산을 유지한다.

작게 시작할 때는 Railway Hobby가 가장 저렴하다. 여러 서비스를 한 서버에 모으면 Hetzner의 인프라 비용이 낮아진다. 다만 서버 여유 용량과 직접 관리하는 시간을 함께 계산해야 한다.

이 글의 영수증은 **명시한 사용량으로 재현하는 견적**이다. 실제 배포 측정치나 결제 내역이 아니다. 연간 금액은 같은 월별 모델을 **12개월 반복한 값**이며, 연간 결제 할인과 프로모션 크레딧은 적용하지 않았다.

## 가격보다 먼저 고정할 RAM·CPU 조건

서로 다른 과금 방식을 비교하려면 워크로드를 먼저 정해야 한다.

- 서비스마다 상시 실행하며 평균 **RAM 0.25GB, CPU 0.10vCPU**를 사용한다.
- 각 서비스의 최대 메모리는 Render Starter의 **512MB** 한도보다 낮고, CPU 요구량도 **0.5 CPU** 배정 범위 안에 들어간다고 가정한다.
- 서비스 4개 구성은 같은 크기의 서비스가 각각 실행된다. 합계는 평균 **RAM 1GB, CPU 0.40vCPU**다.
- Render는 서비스마다 별도 인스턴스를 배정한다. Railway는 하나의 워크스페이스 구독을 공유하고, VPS 컨테이너는 서버 1대를 공유한다.
- 데이터베이스, 앱의 영구 저장공간, 백업 저장소, 네트워크 요금, 도메인, 유료 워크스페이스 업그레이드, 운영 인건비는 표에서 제외한다. 세금도 별도다.

따라서 서비스 4개 모델의 앱 자원 사용량은 앱 1개 모델의 4배다. 기존 앱을 분리하기만 하면 사용량이 무조건 4배가 된다는 뜻은 아니다.

Railway 계산에는 공식 문서의 컨테이너 월 환산 단가인 **RAM $10/GB, CPU $20/vCPU**를 사용했다. 실제 청구는 계측된 사용량과 실행 시간에 따라 달라진다. 아래 금액은 월 환산 단가로 정규화한 추정치다. [Railway 리소스 요금](https://docs.railway.com/pricing/plans)

Hetzner의 **월 약 $6**는 제공된 **12월 18일 가격 기준표**의 **2vCPU·4GB VPS 예산 가정**이다. 주문 화면에서 확정된 가격이 아니다. 지역, 결제 통화, 세금, IP 주소 선택에 따라 달라지므로 구매 시 확인해야 한다. [Hetzner Cloud](https://www.hetzner.com/cloud/)

## 앱 1개와 서비스 4개의 12개월 비교표

| 선택지 | 과금 기준 | 앱 1개 월액 | 앱 1개 연액 | 서비스 4개 월액 | 서비스 4개 연액 |
|---|---|---:|---:|---:|---:|
| Railway Hobby | 최소 $5, 사용량 $5 포함 | $5 | $60 | $18 | $216 |
| Railway Pro | 최소 $20, 사용량 $20 포함 | $20 | $240 | $20 | $240 |
| Render Starter | 0.5 CPU·512MB 인스턴스당 $7 | $7 | $84 | $28 | $336 |
| Render Standard | 1 CPU·2GB 인스턴스당 $25 | $25 | $300 | $100 | $1,200 |
| Hetzner + 자체 호스팅 Coolify | 2vCPU·4GB 서버 1대 공유 | 약 $6 | 약 $72 | 약 $6 | 약 $72 |

Railway의 구독료는 사용료에 충당된다. 기본료 전액과 리소스 사용료 전액을 더하면 포함 사용량을 중복 계산하게 된다. [Railway 청구 방식](https://docs.railway.com/pricing/understanding-your-bill)

Render는 **월 $0 Hobby 워크스페이스**에서 컴퓨트를 별도로 결제하는 조건이다. 표에서는 익숙한 Starter·Standard 이름을 썼다. 공식 문서의 대응 컴퓨트 식별자는 각각 `0.5c-512mb`, `1c-2g`다. [Render 요금](https://render.com/pricing), [Render 컴퓨트 사양](https://render.com/articles/set-up-self-hosted-github-actions-runners-on-render)

Standard는 이 워크로드에 필요한 것보다 큰 용량을 산다. 해당 행은 서비스마다 Standard를 선택했을 때의 지출이며, 다른 선택지와 동일한 자원 용량을 맞춘 성능 비교가 아니다.

## Railway는 사용료를 합산한 뒤 최소요금을 적용한다

서비스 1개의 월 환산 리소스 사용료는 다음과 같다.

```text
RAM = 0.25GB × $10/GB·월    = $2.50/월
CPU = 0.10vCPU × $20/vCPU·월 = $2.00/월
합계 = $2.50 + $2.00         = $4.50/월

Hobby 월액 = max($5, 전체 리소스 사용료)
Pro 월액   = max($20, 전체 리소스 사용료)
```

서비스 4개라면 **4 × $4.50 = 월 $18**이다. Hobby는 $18, Pro는 최소요금인 $20을 낸다. 서비스마다 최소요금을 곱하는 구조가 아니다. [Railway 요금](https://railway.com/pricing), [포함 사용량과 초과분 청구](https://docs.railway.com/pricing/understanding-your-bill)

아래 코드를 Python으로 실행하면 비교표의 월액과 연액을 재현할 수 있다. Hetzner 값은 근사 예산이다.

```python
from decimal import Decimal as D

per_service = D("0.25") * D("10") + D("0.10") * D("20")

for services in (1, 4):
    usage = services * per_service
    monthly = {
        "Railway Hobby": max(D("5"), usage),
        "Railway Pro": max(D("20"), usage),
        "Render Starter": services * D("7"),
        "Render Standard": services * D("25"),
        "Hetzner + Coolify (budget)": D("6"),
    }
    print(f"\n{services} service(s)")
    for name, amount in monthly.items():
        print(f"{name}: ${amount:.2f}/mo; ${amount * 12:.2f}/yr")
```

메모리 사용량이 달라지면 결과도 달라진다. CPU를 평균 **0.10vCPU**로 유지하고 RAM을 **0.50GB**로 늘리면 서비스당 사용료는 **월 $7**이다. 서비스 4개는 **월 $28**이므로 Railway Hobby와 Pro 모두 Render Starter 4개와 같은 컴퓨트 금액이 된다.

다만 평균 메모리가 Starter 한도에 가까워진 만큼, 이 비교를 실제 배포에 적용하려면 순간 최대 메모리까지 Starter에 들어가는지 확인해야 한다.

## Render는 서비스별 인스턴스 배정이 비용을 만든다

Render는 선택한 인스턴스 용량에 비용을 부과한다. 인스턴스를 적게 사용해도 한 달 내내 실행했다면 해당 월 컴퓨트 가격은 줄지 않는다. API, 워커, 웹훅 처리기, 스케줄러를 각각 상시 실행하는 Starter 인스턴스로 배포하면 컴퓨트 요금도 각각 발생한다. [Render 인스턴스 과금](https://render.com/articles/set-up-self-hosted-github-actions-runners-on-render)

기준 워크로드에서 Railway Hobby는 Starter 4개보다 **월 $10, 연 $120** 저렴하다. Render는 대신 구매한 용량 범위 안에서 사용률이 높아져도 컴퓨트 요금이 같은 구조다.

같은 총사용량을 Railway 서비스 여러 개로 나누는 경우에는 실제 소비량이나 프로세스 오버헤드가 늘지 않는 한 리소스 계산도 유지된다. Render에서는 분리한 서비스마다 인스턴스를 새로 배정하는 선택이 고정 지출을 늘린다.

## Hetzner + Coolify는 서버 용량과 관리 시간을 공유한다

**자체 호스팅 Coolify의 소프트웨어 구독료는 무료**다. Coolify가 제어 화면을 대신 운영하는 Cloud 상품은 별도 유료 상품이며 여기에는 포함하지 않았다. [Coolify 요금](https://coolify.io/pricing)

VPS의 RAM 전체를 앱에 쓸 수 있는 것은 아니다. 운영체제, Docker, Coolify와 부속 서비스, 리버스 프록시에도 자원이 필요하다. Coolify가 명시한 최소 하드웨어는 **CPU 2코어, RAM 2GB, 디스크 10GB**다. 이는 최소 서버 사양이며, Coolify가 상시 점유하는 메모리를 측정한 수치는 아니다. 같은 서버에서 빌드하면 자원이 부족해질 수 있다는 점도 고려해야 한다. [Coolify 설치 요구사항](https://coolify.io/docs/start-with-self-hosted)

보수적인 계획 예시로 **4GB 중 2GB**를 호스트·플랫폼·예비 용량에 배정해 보자. 앱 4개의 평균 사용량은 **1GB**이므로 **1GB**가 미배정 상태로 남는다. 이 배분은 용량 계획을 위한 가정이다. 최대 트래픽, 배포, 재시작이 겹쳐도 버티는지는 별도로 검증해야 한다.

가능하면 이미지를 다른 환경에서 빌드하고, 그 환경의 비용은 전체 예산에 넣는다. 메모리뿐 아니라 디스크도 확인해야 한다. 보관된 이미지와 로그가 쌓이면 앱의 RAM 사용량이 작아도 서버가 멈출 수 있다.

컨테이너를 나눠도 호스트 장애는 공유한다. 서버가 멈추면 모든 서비스가 함께 중단될 수 있다. Coolify가 배포 관리를 도와주지만 호스트 업데이트, 복구 절차, 백업 검증은 운영자의 몫이다.

## 서비스 2개부터 서버비는 절약되지만, 월 24분이 경계다

기준 사용량에서 Railway Hobby는 서비스 1개에 **월 $5**, 2개에 **월 $9**다. 따라서 월 약 $6 VPS는 **서비스 2개부터 인프라 비용만으로 더 저렴**해진다.

서비스 4개를 같은 VPS에 수용할 때의 차액은 다음과 같다. VPS 가격이 근사치이므로 절약액도 같은 가정에 따른 값이다.

| 비교 대상 | 월 인프라 절약액 | 연 인프라 절약액 |
|---|---:|---:|
| Railway Hobby | $12 | $144 |
| Railway Pro | $14 | $168 |
| Render Starter | $22 | $264 |
| Render Standard | $94 | $1,128 |

여기에 넣을 시간은 **VPS를 선택해서 추가로 드는 운영 시간**이다. 시간 가치를 **$30/시간**으로 가정하면 Railway Hobby 대비 월 $12 차액은 **월 24분**의 추가 관리로 소진된다.

메타데이터의 **초기 설정 60분**도 실측 기록이 아닌 계획상 배정 시간이다. 같은 시간 단가를 적용하면 초기 비용은 **$30**이다. 이를 반영한 첫해 절약액은 **$144 − $30 = $114**이며, 정기 유지보수와 다른 부대비용을 넣기 전 금액이다.

데이터베이스까지 이전할 계획이라면 [솔로 SaaS 데이터베이스 비용 영수증](/ko/posts/supabase-vs-neon-vs-turso-solo-saas-receipt/)으로 DB 예산을 따로 계산하자. 서버에 함께 넣을 때는 DB가 쓰는 메모리와 백업 용량도 다시 배정해야 한다.

## 직접 운영할 수 있는 범위에서 고른다

**작은 서비스 1개라면 Railway Hobby**가 유리하다. 측정 사용료가 최소요금 부근에 머물면 시작 비용이 낮다. Pro는 워크스페이스 기능과 운영 요구가 더 높은 최소요금을 정당화할 때 선택한다.

**인스턴스별 용량과 예측 가능한 컴퓨트 지출이 필요하면 Render**를 검토한다. 서비스 수만 세지 말고 각 서비스의 최대 메모리와 CPU 요구량으로 인스턴스를 고른다.

**여러 소형 서비스를 여유 있게 수용하고 호스트를 관리할 수 있다면 Hetzner + 자체 호스팅 Coolify**가 인프라 비용을 줄인다. 실제 총비용의 우위는 관리 시간까지 넣은 뒤 판단해야 한다.

이전 전에는 최대 메모리, 평균 CPU, 저장공간 증가량, 복구 요구사항을 기록하자. 그 측정값과 이 영수증의 가정을 [다음 인프라 검토 세션](/go/buy-next-session/)에서 함께 점검하면 된다.
