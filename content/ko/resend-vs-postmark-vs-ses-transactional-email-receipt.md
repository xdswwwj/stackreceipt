---
title: "Resend vs Postmark vs Amazon SES: 월 5만 통 트랜잭션 이메일 비용 영수증"
slug: resend-vs-postmark-vs-ses-transactional-email-receipt
pillar: solo-infra
date: "2026-12-28"
updated: "2026-12-28"
summary: "월 5만 통 기준 Resend $20, Postmark $55, Amazon SES 기본 발송료 $5부터 비교합니다. 무료 한도와 데이터 추가 요금, 45~180분의 설정 예산, 시간당 $60 기준 운영 손익분기점을 계산해 1인 SaaS에 맞는 선택을 정리합니다."
verdict: "RESEND FIRST"
verdict_tone: hybrid
verdict_detail: "시간당 $60 기준, SES가 Resend보다 절약하는 기본 발송료 월 $15는 추가 운영 15분에 해당하며 데이터·연계 서비스 요금만큼 여유가 줄어든다."
total_monthly: "$5 – $55/mo"
total_annual: "$60 – $660/yr"
setup_time: "45–180 min"
tags: ["transactional-email", "resend", "postmark", "amazon-ses"]
tool_slug: "saas-stack-tco"
product_cta: "next-session"
receipt:
  - label: "Resend Free: 월 3,000통·일 100통"
    value: "$0/mo; 목표 물량 미달"
  - label: "Resend Pro: 월 50,000통"
    value: "$20/mo"
  - label: "Postmark Basic: 월 10,000통"
    value: "$15/mo; 기본 포함량 부족"
  - label: "Postmark Basic: 월 50,000통"
    value: "$55/mo"
  - label: "SES à la carte: 수신자 기준 50,000회 발송"
    value: "$5/mo + 데이터"
  - label: "SES Essentials: 수신자 기준 50,000회 발송"
    value: "$8/mo + 데이터"
chart:
  title: "월 50,000통 기준 기본 발송료"
  subtitle: "USD/월. 세금·SES 데이터·연계 서비스·인건비 제외. 무료 요금제로는 목표 물량을 처리할 수 없다."
  unit: "$"
  bars:
    - label: "SES à la carte"
      sub: "수신자 기준 50,000회 발송·데이터 별도"
      value: 5
      display: "$5/mo"
      tone: best
    - label: "SES Essentials"
      sub: "수신자 기준 50,000회 발송·데이터 별도"
      value: 8
      display: "$8/mo"
      tone: neutral
    - label: "Resend Pro"
      sub: "월 50,000통 포함"
      value: 20
      display: "$20/mo"
      tone: neutral
    - label: "Postmark Basic"
      sub: "월 50,000통 물량 구간"
      value: 55
      display: "$55/mo"
      tone: high
faqs:
  - q: "Resend Free로 영수증 3,000통을 하루에 보낼 수 있나?"
    a: "불가능하다. 월 한도는 3,000통이지만 일 한도는 100통이다. Pro는 월 $20에 50,000통을 포함하며 일일 이메일 수 제한이 없다."
  - q: "운영 시간을 비용으로 잡으면 SES는 언제 Resend보다 저렴한가?"
    a: "SES à la carte의 기본 발송료 절감액은 월 $15다. 시간당 $60이면 추가 운영 15분에 해당한다. 데이터와 연계 서비스 요금이 발생하면 허용 시간은 더 짧아진다."
  - q: "Postmark 월 $15 요금제로 월 50,000통이 포함되나?"
    a: "아니다. Basic 월 $15 구간의 포함량은 10,000통이다. 50,000통 Basic 구간은 월 $55이며, 같은 요금이 12개월 유지되면 연 $660이다."
sources:
  - label: "Resend 공식 요금"
    url: "https://resend.com/pricing"
    checked: "2026-12-28"
  - label: "Resend 기계 판독용 요금표"
    url: "https://resend.com/pricing.md"
    checked: "2026-12-28"
  - label: "Postmark 공식 요금 계산기"
    url: "https://postmarkapp.com/pricing/"
    checked: "2026-12-28"
  - label: "Amazon SES 공식 요금"
    url: "https://aws.amazon.com/ses/pricing/"
    checked: "2026-12-28"
  - label: "Amazon SES 프로덕션 접근과 발송 한도"
    url: "https://docs.aws.amazon.com/ses/latest/dg/request-production-access.html"
    checked: "2026-12-28"
  - label: "Resend 발송 도메인 인증"
    url: "https://resend.com/docs/dashboard/domains/introduction"
    checked: "2026-12-28"
  - label: "Postmark 도메인 인증"
    url: "https://postmarkapp.com/support/article/how-do-i-verify-a-domain"
    checked: "2026-12-28"
---

## 월 5만 통, 기본 선택은 $20짜리 Resend Pro

영수증·인증 메일·비밀번호 재설정을 **월 50,000통** 보내는 1인 SaaS라면 Resend Pro의 **월 $20**을 출발점으로 잡기 좋다. Amazon SES à la carte는 기본 발송료가 **월 $5**로 가장 낮고, 같은 물량의 Postmark Basic은 **월 $55**다.

판단 기준은 운영 시간이다. SES가 Resend보다 절약하는 기본 발송료는 월 $15다. AWS 권한 관리와 이벤트 처리, 모니터링이 이미 갖춰져 있다면 의미 있는 절감이다. 반대로 이 체계를 새로 만들어야 한다면 초기 작업과 유지보수 비용을 함께 계산해야 한다.

Postmark는 메시지 조사 화면과 기록 보관, 지원 체계가 추가 비용을 얼마나 상쇄하는지 따져야 한다. 요금표만으로 어느 서비스의 받은편지함 도달률이 더 높다고 단정할 수는 없다.

## 비교 조건을 맞춘 비용 영수증

계산 대상은 **메일마다 수신자가 한 명인 발신 트랜잭션 이메일**이다. 수신 처리, 마케팅 캠페인, 전용 IP, 선택형 전달성 부가 상품, 세금, 프로모션 크레딧과 애플리케이션 인프라는 제외한다.

연간 금액은 월 기본요금에 **12**를 곱한 예산이다. 연간 약정 할인 가격이 아니며, 설정 인건비도 별도다.

| 선택지 | 포함량 또는 과금 기준 | 월 50,000통 기본 비용 | 연간 기본 예산 | 1,000통당 실효 기본 비용 |
|---|---|---:|---:|---:|
| Resend Free | 월 3,000통·일 100통 | 목표 물량 처리 불가 | 해당 없음 | 해당 없음 |
| Resend Pro | 월 50,000통 포함 | $20 | $240 | $0.40 |
| Postmark Basic | 50,000통 구간 선택 | $55 | $660 | $1.10 |
| SES à la carte | 수신자 기준 1,000회당 $0.10 | $5 | $60 | $0.10 |
| SES Essentials | 수신자 기준 1,000회당 $0.16 | $8 | $96 | $0.16 |

Resend Free의 월 한도와 일 한도는 별개다. 월 사용량이 적어도 하루에 영수증 발송이 몰리면 일 한도에 걸린다. Pro는 일일 이메일 수 제한을 없애지만 API 처리 속도 제한까지 사라진다는 뜻은 아니다. [Resend 공식 요금](https://resend.com/pricing.md), [요금제별 제한](https://resend.com/pricing)

Postmark의 **월 $15**는 **10,000통** 구간의 시작 가격이다. 월 50,000통 비교에는 **$55** 구간을 선택해야 한다. 시작 가격을 목표 물량 전체의 비용으로 쓰면 예산을 과소평가한다. [Postmark 공식 요금](https://postmarkapp.com/pricing/)

### SES 월 $5는 요금제 선택과 데이터 비용을 확인해야 한다

SES에는 여러 요금제가 있다. 신규 계정·리전 조합 중 기본 적용 대상은 Essentials로 시작하므로, à la carte 단가를 예산에 넣기 전에 실제 선택된 요금제를 확인해야 한다.

AWS 공식 예시와 같은 **통당 32 KB**, 십진 단위를 적용하면 월 50,000통의 데이터는 **1.6 GB**다. 여기에 **GB당 $0.12**를 적용한 데이터 요금은 **월 $0.192**다. 따라서 연계 서비스 비용을 제외한 예시는 à la carte 약 **$5.19**, Essentials 약 **$8.19**가 된다. [Amazon SES 공식 요금 및 계산 예시](https://aws.amazon.com/ses/pricing/)

상단 영수증과 차트의 $5·$8은 **기본 발송료**다. AWS 청구서 전체 예상액으로 읽으면 안 된다.

## 설정 시간은 실측치 대신 작업 예산으로 잡는다

아래 시간은 **계획용 가정**이다. 제품별 실측 벤치마크나 업체가 보장하는 완료 시간이 아니다. 기존 애플리케이션과 작업 큐가 있고, DNS를 수정할 수 있으며, 담당자가 해당 환경에 익숙하다고 가정한다. DNS 전파, 계정 심사, 발송 평판 형성에 필요한 대기 시간은 제외한다.

| 서비스 | 직접 작업 예산 | 포함한 작업 |
|---|---:|---|
| Resend | 45분 | 도메인 인증, 자격 증명, 발송 연동, 이벤트 처리, 테스트 발송 |
| Postmark | 60분 | 도메인 인증, 트랜잭션 스트림, 자격 증명, 이벤트 처리, 메시지 조사 |
| SES | 180분 | 리전별 발송 자격 설정, IAM, 프로덕션 접근 신청, 발송 연동, 이벤트 수집, 발송 제외 처리, 알람 |

이 가정에서 설정 시간 범위는 **45–180분**이다. AWS가 익숙하지 않거나 안정적인 백그라운드 작업 처리가 없는 앱은 이 예산을 넘길 수 있다.

SES에는 별도의 출시 의존성도 있다. 신규 계정은 리전별 샌드박스에서 시작하며, 인증된 수신자 등의 제한과 **24시간당 200통**, **초당 1통** 제한을 받는다. 목표 물량을 처리하려면 프로덕션 접근과 충분한 발송 한도를 확보해야 한다. [SES 프로덕션 접근 및 발송 한도](https://docs.aws.amazon.com/ses/latest/dg/request-production-access.html)

연동 코드 완성과 발송 승인은 일정에서 따로 관리해야 한다. 직접 작업을 끝냈다고 바로 운영 물량을 보낼 수 있는 것은 아니다.

## 전달성 설정은 DNS에서 시작해 운영으로 이어진다

운영 발송 전에는 DKIM과 서비스가 요구하는 SPF 또는 Return-Path 레코드를 설정하고, 사용자에게 보이는 From 도메인과 DMARC 정렬이 맞는지 확인한다. Postmark는 DKIM·커스텀 Return-Path·DMARC 설정을 안내하고, Resend는 도메인 인증과 용도별 서브도메인 구성을 문서화한다. [Postmark 도메인 인증](https://postmarkapp.com/support/article/how-do-i-verify-a-domain), [Resend 발송 도메인](https://resend.com/docs/dashboard/domains/introduction)

새 앱이라면 트랜잭션과 마케팅 발송 도메인을 구분해 평판을 분리하는 데 도움을 받을 수 있다. 이미 발송 평판이 쌓인 주소를 이전한다면 기존 발신 주소를 유지하는 방안부터 검토한다.

애플리케이션에는 다음 운영 흐름도 필요하다.

- 결제 완료 같은 비즈니스 이벤트와 이메일 작업이 함께 기록되도록 outbox 또는 동등한 신뢰성 장치를 둔다.
- 일시적 실패는 간격을 늘려 재시도하고, 같은 작업의 중복 발송을 방지한다.
- 반송과 스팸 신고 이벤트를 처리하고 발송 제외 목록을 반영한다.
- 큐 대기 시간과 발송 실패를 감시해 처리 정체를 발견한다.
- 고객 문의를 해당 발송 시도와 연결할 수 있는 메타데이터를 남긴다.

전달 이벤트는 보통 수신 메일 서버가 메시지를 받아들였다는 의미다. 받은편지함 배치나 열람, 비밀번호 재설정 완료까지 입증하지는 않는다. 서비스마다 근거 없는 도달률을 붙이기보다 실제 수신 도메인과 실패 원인을 관찰해야 한다.

## 1인 SaaS의 손익분기점은 월 15분

개발자 시간의 기회비용을 **시간당 $60**으로 가정하자. 실제 판단에서는 자신의 시간당 비용으로 바꾸면 된다.

SES à la carte와 Resend의 기본 발송료 차이는 **월 $15**다. 이 금액은 **월 15분**의 추가 작업에 해당한다. SES 쪽에서 더 쓰는 운영 시간이 이 수준에 이르면 기본요금 절감 효과가 사라진다. 데이터와 연계 서비스 요금까지 반영하면 허용 시간은 더 짧다.

초기 설정도 계산할 수 있다. 앞의 예산에서 SES는 Resend보다 **135분** 더 필요하다. 시간당 $60이면 추가 설정 비용은 **$135**다. 이후 유지보수 시간이 같고 추가 요금이 없다는 가정에서, 월 $15를 절약해 회수하는 데 **9개월**이 걸린다.

Postmark는 Resend보다 **월 $35** 비싸다. 같은 시간 단가라면 메시지 조사와 지원 업무에서 **매월 35분**을 절약하거나 그에 상응하는 사업 가치를 제공해야 추가 비용을 설명할 수 있다.

다음 코드는 외부 패키지 없이 실행할 수 있다.

```bash
python3 - <<'PY'
emails = 50_000
hourly_rate = 60.0
message_kb = 32

base = {
    "SES a la carte": emails / 1_000 * 0.10,
    "SES Essentials": emails / 1_000 * 0.16,
    "Resend Pro": 20.0,
    "Postmark Basic 50k": 55.0,
}

for name, monthly in base.items():
    print(f"{name}: ${monthly:.2f}/mo; ${monthly * 12:.2f}/yr base")

data_gb = emails * message_kb / 1_000_000
data_cost = data_gb * 0.12
base_saving = base["Resend Pro"] - base["SES a la carte"]
extra_setup_cost = (180 - 45) / 60 * hourly_rate

print(f"SES data: ${data_cost:.3f}/mo")
print(f"SES a la carte with data: ${base['SES a la carte'] + data_cost:.2f}/mo")
print(f"Base-fee maintenance allowance: {base_saving / hourly_rate * 60:.0f} min/mo")
print(f"Setup payback, base fees only: {extra_setup_cost / base_saving:.1f} months")
PY
```

스택 전체 예산에는 아래 식을 적용한다.

```text
월 총소유비용 =
  서비스 요금
  + 연계 서비스 요금
  + 월 유지보수 시간 × 시간당 비용
  + 초기 설정 시간 × 시간당 비용 ÷ 비용 배분 개월 수
```

서비스 이전 작업도 초기 설정 시간에 포함한다. 이미 안정적으로 동작하는 발송 체계가 있다면, 월 요금 차이보다 교체 비용이 클 수 있다.

## 이미 갖춘 운영 체계에 맞춰 고른다

**Resend Pro**는 AWS 이메일 운영 체계가 없는 상태에서 유료 발송을 시작할 때 우선 검토할 선택이다. 무료 구간에서는 월 총량뿐 아니라 하루 발송 집중도도 확인해야 한다.

**SES à la carte**는 AWS 권한 관리와 전달 이벤트 처리 체계가 이미 있거나, 예상 절감액으로 구현·유지보수 비용을 회수할 수 있을 때 적합하다. 현재 적용된 요금제 확인이 먼저다.

**Postmark Basic**은 메시지 조사와 운영 지원의 가치가 추가 요금을 상쇄할 때 선택한다. 고객 문의 처리 시간, 장애 원인 파악 시간, 필요한 기록 보관 범위를 근거로 판단하면 된다.

다음 작업 세션에는 예상 발송량, 순간 발송 집중도, 메시지 크기, 유지보수 시간을 스택 예산에 기록하자. 출시 완료 조건은 도메인 인증, 반송·신고에 따른 발송 제외, 실패 알림이 실제로 작동하는지로 잡으면 된다.
