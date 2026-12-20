---
title: "1인 FastAPI·백그라운드 워커 배포 영수증: Railway vs Hetzner vs DigitalOcean 12개월 비용"
slug: railway-vs-hetzner-vs-fly-solo-backend-receipt
pillar: solo-infra
date: "2026-12-20"
updated: "2026-12-20"
summary: "FastAPI와 백그라운드 워커의 1·4·8 GB 배포비를 비교한다. Railway 월 $20~$82.50, DigitalOcean $6~$48, Hetzner $6 예산 기준과 12개월 합계, 유지보수 시간 손익분기점, 가격 API 확인법을 정리했다."
verdict: "절약한 시간에 지불"
verdict_tone: hybrid
verdict_detail: "4 GB 비교 지점에서 시간 가치를 $60/시간으로 잡으면, Railway가 Hetzner 예산 기준보다 월 36.5분 넘게 절약할 때 추가 비용 $36.50을 상쇄한다."
total_monthly: "$6 – $82.50/mo"
total_annual: "$72 – $990/yr"
setup_time: "60 min"
tags: ["fastapi", "background-workers", "vps", "infrastructure-cost"]
tool_slug: "selfhost-vs-vps"
product_cta: ""
receipt:
  - label: "Hetzner 4 GB 제공된 예산 기준"
    value: "$6/mo · $72/yr"
  - label: "DigitalOcean Basic 4 GiB"
    value: "$24/mo · $288/yr"
  - label: "Railway Pro: 4 GB 사용량 시나리오"
    value: "$42.50/mo · $510/yr"
  - label: "DigitalOcean Basic 8 GiB"
    value: "$48/mo · $576/yr"
  - label: "Railway Pro: 8 GB 사용량 시나리오"
    value: "$82.50/mo · $990/yr"
chart:
  title: "4 GB 비교: 월 인프라 소계"
  subtitle: "Hetzner는 제공된 예산 기준, DigitalOcean은 할당 용량, Railway는 사용량 모델이다. 세금·백업·DB 비용 제외."
  unit: "$"
  bars:
    - label: "Hetzner Cloud"
      sub: "4 GB · 제공된 예산 기준"
      value: 6
      display: "$6/mo"
      tone: best
    - label: "DigitalOcean"
      sub: "4 GiB · Basic Regular"
      value: 24
      display: "$24/mo"
      tone: neutral
    - label: "Railway Pro"
      sub: "평균 RAM 4 GB · 평균 0.10 vCPU"
      value: 42.5
      display: "$42.50/mo"
      tone: warn
faqs:
  - q: "Railway Pro는 사용료 $42.50에 구독료 $20을 더 내나?"
    a: "아니다. 월 최소 결제액 $20에 사용료 $20이 포함된다. 모델상 사용료가 $42.50이면 월 소계는 $42.50이며, 같은 조건을 12개월 반복하면 $510이다."
  - q: "DigitalOcean Basic Droplet의 전원을 끄면 과금이 멈추나?"
    a: "아니다. 리소스를 예약한 Droplet은 삭제할 때까지 과금된다. 4 GiB Basic Regular를 한 달 내내 보유하면 전원이 꺼져 있어도 월 상한 $24에 도달한다."
  - q: "4 GB 비교에서 유지보수 시간을 얼마나 줄여야 Railway가 유리한가?"
    a: "Hetzner 월 $6 예산 기준보다 Railway가 월 $36.50 비싸다. 시간 가치를 $60/시간으로 가정하면 매월 36.5분 넘게 절약할 때 추가 비용을 상쇄한다."
sources:
  - label: "Railway 요금제"
    url: "https://docs.railway.com/pricing/plans"
    checked: "2026-12-20"
  - label: "Railway 청구서 이해하기"
    url: "https://docs.railway.com/pricing/understanding-your-bill"
    checked: "2026-12-20"
  - label: "DigitalOcean Droplet 가격"
    url: "https://www.digitalocean.com/pricing/droplets"
    checked: "2026-12-20"
  - label: "DigitalOcean Droplet 과금 문서"
    url: "https://docs.digitalocean.com/products/droplets/details/pricing/"
    checked: "2026-12-20"
  - label: "DigitalOcean Product Catalog 공개 미리보기"
    url: "https://docs.digitalocean.com/reference/api/reference/product-catalog-public-preview/"
    checked: "2026-12-20"
  - label: "Hetzner 비용 최적화 클라우드"
    url: "https://www.hetzner.com/cloud/cost-optimized/"
    checked: "2026-12-20"
  - label: "Hetzner Cloud 과금 FAQ"
    url: "https://docs.hetzner.com/cloud/billing/faq/"
    checked: "2026-12-20"
  - label: "FastAPI 배포 개념"
    url: "https://fastapi.tiangolo.com/deployment/concepts/"
    checked: "2026-12-20"
---

## 메모리 비용과 운영 시간을 함께 산다

FastAPI와 백그라운드 워커를 운영하는 1인 개발자에게 Railway의 가치는 배포 편의에 있다. VPS의 가치는 정해진 자원을 확보하고 컴퓨트 비용을 예측하기 쉽다는 데 있다.

**4 GB 비교 지점의 연간 소계는 Railway Pro $510, DigitalOcean Basic $288, Hetzner의 제공된 예산 기준 $72다.** 실제 청구서를 모은 결과나 동일 성능 벤치마크가 아니라, 명시한 조건으로 계산한 인프라 예산이다.

Railway가 배포와 호스트 관리 시간을 충분히 줄여 준다면 가격 차이를 지불할 이유가 있다. 반대로 메모리가 계속 상주하고 Linux 운영이 익숙하다면 VPS의 고정된 자원 구성이 유리해진다.

이 영수증은 **동일한 사용 조건과 단가가 12개월 유지된다는 가정**으로 계산했다. 장기 운영 실측이나 향후 가격 보장은 아니다.

## 먼저 웹과 워커의 자원 범위를 정한다

비교 대상은 FastAPI 웹 프로세스와 별도로 실행하는 백그라운드 워커다. 데이터베이스와 영속적인 작업 큐는 별도 예산으로 잡는다.

계산 조건은 다음과 같다.

- Railway의 애플리케이션 서비스 전체에서 과금되는 평균 메모리 합계를 **1·4·8 GB**로 설정한다.
- 모든 Railway 시나리오에 **평균 0.10 vCPU**, **월 과금 대상 외부 전송량 10 GB**를 적용한다.
- Railway는 **월 최소 결제액 $20인 Pro**를 사용한다.
- DigitalOcean은 자원을 묶어 판매하는 **Basic Regular Droplet**을 사용한다.
- 세금, 유료 영속 볼륨, 백업 서비스, 로드밸런서, 별도 공인 IP 비용은 소계에서 제외한다.

평균 CPU 사용량은 계산 입력값이다. 미디어 변환이나 연속적인 연산 작업을 수행하는 워커의 예상 사용량으로 받아들이면 안 된다.

또한 **Railway의 메모리 사용량과 VPS의 메모리 용량은 서로 다른 값**이다. VPS에는 운영체제, 컨테이너 런타임, 순간적인 사용량 증가, 배포 중 프로세스 중복 실행을 위한 여유가 필요하다. 앱만으로 표기 용량을 모두 쓰면 더 큰 서버를 골라야 한다.

DigitalOcean은 GiB, Railway는 GB로 메모리를 표기한다. 아래 표는 각 사업자의 단위를 유지한 구매 선택지 비교이며, 바이트 단위로 같은 용량이나 같은 처리 성능을 뜻하지 않는다.

## 1·4·8 GB의 12개월 영수증

Railway의 공개 단가는 **RAM GB당 월 $10**, **vCPU당 월 $20**, **외부 전송량 GB당 $0.05**다. 여기서는 공식 월 환산 단가를 사용했다. 실제 계량 금액은 사용량과 과금 기간에 따라 달라진다. [Railway 요금제](https://docs.railway.com/pricing/plans).

| 메모리 비교 지점 | Railway Pro: 월 / 연 | DigitalOcean Basic Regular: 월 / 연 | Hetzner Cloud: 예산 기준 월 / 연 |
|---|---:|---:|---:|
| 1 GB / 1 GiB | $20 / $240 | $6 / $72 | 제공된 4 GB 기준 사용: $6 / $72 |
| 4 GB / 4 GiB | $42.50 / $510 | $24 / $288 | 제공된 4 GB 기준 사용: $6 / $72 |
| 8 GB / 8 GiB | $82.50 / $990 | $48 / $576 | 현재 8 GB 견적 확인 필요 |

DigitalOcean의 공개 가격표에서 위 Basic Regular 금액을 확인할 수 있다. Basic은 공유 CPU 상품이므로 가격표만으로 워커의 지속 처리량을 판단할 수는 없다. [DigitalOcean Droplet 가격](https://www.digitalocean.com/pricing/droplets).

**Hetzner의 월 $6은 제공된 편집용 예산 기준이며, 이번에 확인한 구매 화면의 확정 견적이 아니다.** 공식 페이지에서는 CX23의 4 GB, CX33의 8 GB 사양을 확인했지만, 조회된 페이지에 계산에 쓸 가격이 표시되지 않았고 가용성 제한도 나타났다. 따라서 CX33의 연간 금액을 임의로 채우지 않았다. 구매 전 지역, 재고, 결제 통화와 네트워크 비용을 확인해야 한다. [Hetzner 비용 최적화 클라우드](https://www.hetzner.com/cloud/cost-optimized/).

상단의 월·연 비용 범위는 표에서 금액을 제시한 시나리오만 포함한다. 미확정 Hetzner 구성은 범위 계산에서 제외했다.

## Railway 구독료를 중복해서 더하지 않는다

Railway Pro의 월 $20은 사용료에 추가하는 고정 플랫폼 요금이 아니다. 해당 금액만큼 사용료를 포함하는 최소 결제액이다. 따라서 이 모델의 월 소계는 다음과 같다. [Railway 청구서 설명](https://docs.railway.com/pricing/understanding-your-bill).

```text
월 소계 = max(
    요금제 최소 결제액,
    평균 RAM × RAM 단가
    + 평균 vCPU × CPU 단가
    + 과금 대상 외부 전송량 × 전송 단가
)
연간 소계 = 월 소계 × 12
```

아래 명령은 별도 패키지 없이 실행할 수 있다.

```bash
python3 - <<'PY'
from decimal import Decimal as D

plan_minimum = D("20")
average_vcpu = D("0.10")
egress_gb = D("10")

for ram_gb in (1, 4, 8):
    usage = D(ram_gb) * D("10")
    usage += average_vcpu * D("20")
    usage += egress_gb * D("0.05")
    monthly = max(plan_minimum, usage)
    print(
        f"{ram_gb} GB: "
        f"${monthly:.2f}/mo | ${monthly * 12:.2f}/yr"
    )
PY
```

가장 작은 시나리오에서는 최소 결제액이 월 비용을 결정한다. 요청이 없어도 실행 중인 프로세스가 메모리를 유지하면 비용이 발생한다. 스테이징이나 별도 워커도 프로젝트 전체 사용량에 포함해 확인해야 한다. [Railway 과금 원리](https://docs.railway.com/pricing/understanding-your-bill).

## DigitalOcean의 새 가격 API를 실제 Droplet과 대조하는 법

DigitalOcean의 Product Catalog API는 **공개 미리보기** 상태이며 인증 없이 조회할 수 있다. 실행 중인 Droplet과 대조할 때는 메모리 용량만 보지 말고 정확한 크기 식별자부터 맞춘다. 아래는 `s-2vcpu-4gb`를 검색하는 명령이다. [Product Catalog 공식 문서](https://docs.digitalocean.com/reference/api/reference/product-catalog-public-preview/).

```bash
curl --fail --silent --show-error --get \
  'https://api.digitalocean.com/v2/catalog/product-groups/droplets/skus' \
  --data-urlencode 'filter=size_slug=s-2vcpu-4gb'
```

반환된 SKU, 통화, 과금 단위와 월 상한을 확인한다. 이어서 `/v2/catalog/products?sku=...`에 해당 SKU를 넣으면 상세 가격 레코드를 조회할 수 있다. 기존 Droplet의 크기 식별자와 지역은 계정의 제어판 설정과도 대조한다. [가격 조회 절차와 응답 필드](https://docs.digitalocean.com/reference/api/reference/product-catalog-public-preview/).

카탈로그와 설정이 일치해도 확인되는 것은 공시 컴퓨트 가격이다. 최종 영수증은 청구서의 스토리지, 네트워크, 백업 등 다른 항목까지 맞춰야 한다. 이 글에서는 계정에 접속해 실제 Droplet이나 청구서를 검사하지 않았다.

상품군도 구분해야 한다. 이 표의 번들형 CPU Droplet에는 월 상한이 있지만 **v5 구성에는 월 사용료 상한이 없다**. 번들형 Droplet은 전원을 꺼도 자원을 예약하므로 삭제할 때까지 과금된다. [DigitalOcean 과금 문서](https://docs.digitalocean.com/products/droplets/details/pricing/).

## 백그라운드 워커가 운영 조건을 바꾼다

웹과 워커를 분리하면 작업 실패, 메모리 제한, 재시작과 배포를 각각 제어하기 쉽다. 중단 후에도 작업을 이어 가야 한다면 큐와 작업 상태를 영속적으로 보관하고, 성공 후 완료 확인, 재시도, 중복 실행에 안전한 처리를 설계해야 한다.

웹 서버의 워커 프로세스 수를 늘리는 일도 메모리 예산에 영향을 준다. 프로세스는 일반적으로 각자의 메모리 공간을 사용하므로, 앱이 적재하는 데이터가 프로세스마다 반복될 수 있다. 동시성을 늘리기 전에 전체 메모리를 측정해야 한다. [FastAPI 배포 개념](https://fastapi.tiangolo.com/deployment/concepts/).

작은 VPS에서는 작업 동시성을 제한한 상태로 API 요청과 백그라운드 작업을 함께 실행해 피크 메모리를 확인한다. 이미지 내려받기, 앱 시작, 교체 프로세스가 겹치는 배포 구간도 포함해야 한다. 기존 프로세스를 종료한 뒤에만 새 프로세스가 들어간다면 중단 없는 교체를 위한 여유가 부족하다.

Railway에서는 웹과 워커의 시작 명령을 따로 설정하고 서비스별 사용량을 확인한다. 공개 API에 요청이 없어도 큐를 계속 확인하는 워커는 활성 상태를 유지할 수 있다. 이런 상주 부하를 기준으로 비용을 계산해야 한다.

VPS에서는 호스트 업데이트, 방화벽, TLS 종료, 프로세스 감시, 모니터링과 복구를 운영자가 맡는다. Hetzner는 Primary IP도 서버와 별도 항목으로 처리하며 Primary IPv6는 무료다. 월 $6 컴퓨트 예산을 공인 서비스 운영비 전체로 보면 안 된다. [Hetzner 과금 FAQ](https://docs.hetzner.com/cloud/billing/faq/).

## 월 36.5분을 절약할 수 있는가

4 GB 비교 지점에서 Railway는 Hetzner 예산 기준보다 **월 $36.50, 연 $438** 비싸다. 개발자의 시간 가치를 명시적으로 **$60/시간**으로 가정하면 손익분기점은 다음과 같다.

```text
$36.50 ÷ $60/시간 × 60분/시간 = 월 36.5분
```

비교할 시간은 VPS를 선택했을 때 **추가로 드는 운영 시간**이다. 애플리케이션 디버깅과 데이터베이스 설계 시간은 어느 플랫폼에서도 발생한다.

DigitalOcean과 비교하면 같은 지점에서 Railway의 추가 비용은 **월 $18.50, 연 $222**다. 같은 시간 가치 가정에서 손익분기점은 **월 18.5분**이다.

상단의 설정 시간 **60 min**은 가격 확인과 배포 준비를 위한 계획상 배정 시간이다. 실제 배포 실측이나 운영 준비 완료를 보장하는 수치가 아니다. 필요한 준비 시간은 앱과 복구 요구사항에 따라 달라진다.

배포와 호스트 관리에서 절약하는 시간이 가격 차이를 넘는다면 Railway를 선택할 근거가 생긴다. 측정한 자원 사용량에 충분한 여유를 더해도 VPS에 들어가고 운영 부담을 감당할 수 있다면 VPS가 유리하다. Hetzner는 현재 견적을 확보한 뒤 예산 기준을 실제 구매 비용으로 바꿔야 한다.

백업과 복구 비용은 처음부터 별도로 잡는다. 관리형 데이터베이스까지 포함한 예산은 [1인 SaaS 데이터베이스 비용 비교](/ko/posts/supabase-vs-neon-vs-turso-solo-saas-receipt/)와 함께 계산하면 된다.
