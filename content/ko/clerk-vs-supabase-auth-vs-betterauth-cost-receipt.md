---
title: "Clerk vs Supabase Auth vs Better Auth: MAU 1만~5만 명 SaaS 인증 비용 영수증"
slug: clerk-vs-supabase-auth-vs-betterauth-cost-receipt
pillar: solo-infra
date: "2026-12-26"
updated: "2026-12-26"
summary: "MAU 1만~5만 명 SaaS의 인증 비용을 공식 요금제로 다시 계산했다. Clerk Hobby는 5만 MRU까지 무료이며 Pro와 Supabase Pro는 월 25달러다. Better Auth의 라이선스 0달러에 빠진 운영비와 실제 초과 과금 경계까지 비교한다."
verdict: "NO 10K CLIFF"
verdict_tone: hybrid
verdict_detail: "과금 대상 사용자 50,000명까지 Clerk Pro와 Supabase Pro는 월 $25로 같으며, Better Auth는 추가 운영비와 유지보수 시간의 합계가 월 $25 미만일 때 비용상 유리하다."
total_monthly: "$0 – $25/mo"
total_annual: "$0 – $300/yr"
setup_time: "30 min"
tags: ["authentication", "clerk", "supabase", "better-auth"]
tool_slug: "saas-stack-tco"
product_cta: "next-session"
receipt:
  - label: "Clerk Hobby: 앱당 50,000 MRU까지"
    value: "$0/mo"
  - label: "Clerk Pro: 50,000 MRU까지, 월간 결제"
    value: "$25/mo"
  - label: "Supabase Pro: 100,000 MAU 포함, 기본 프로젝트"
    value: "$25/mo"
  - label: "Better Auth: 셀프호스팅 라이브러리 라이선스만"
    value: "$0/mo"
chart:
  title: "과금 대상 사용자 50,000명일 때 월 비용"
  subtitle: "USD 기준. Clerk는 MRU, Supabase는 MAU. Better Auth는 인프라·인건비 제외."
  unit: "$"
  bars:
    - label: "Clerk Hobby"
      sub: "50,000 MRU, 무료 플랜 기능"
      value: 0
      display: "$0/mo"
      tone: best
    - label: "Clerk Pro"
      sub: "50,000 MRU, 월간 결제"
      value: 25
      display: "$25/mo"
      tone: neutral
    - label: "Supabase Pro"
      sub: "50,000 MAU, 기본 프로젝트"
      value: 25
      display: "$25/mo"
      tone: neutral
    - label: "Better Auth"
      sub: "라이브러리 라이선스, 운영비 제외"
      value: 0
      display: "$0/mo"
      tone: warn
faqs:
  - q: "활성 사용자 10,000명을 넘으면 Clerk 유료 전환이 필요한가?"
    a: "현재 공개 요금제에서는 아니다. Hobby는 앱당 월간 유지 사용자 50,000명까지 무료다. 유료 기능이 필요하면 월간 결제 기준 Pro 월 $25를 적용한다."
  - q: "과금 대상 사용자가 50,001명이 되면 얼마인가?"
    a: "Clerk는 50,001 MRU일 때 유예기간 이후 기본 과금 기준 Pro 월 $25.02다. Supabase Pro는 50,001 MAU에서도 기본 프로젝트 조건이면 월 $25다. 부가 기능 비용은 별도다."
  - q: "Better Auth가 월 $25 관리형 플랜보다 저렴해지는 조건은?"
    a: "라이브러리 라이선스는 $0다. 추가 호스팅·DB·메일 및 SMS·백업·모니터링 비용과 유지보수 시간의 금액 환산치를 합쳐 월 $25 미만이어야 총 추가 비용이 더 낮다."
sources:
  - label: "Clerk 공식 요금제"
    url: "https://clerk.com/pricing"
    checked: "2026-12-26"
  - label: "Clerk 요금 계산 설명"
    url: "https://clerk.com/articles/clerk-pricing-explained"
    checked: "2026-12-26"
  - label: "Clerk 요금제 변경 공지"
    url: "https://clerk.com/changelog/2026-02-05-new-plans-more-value"
    checked: "2026-12-26"
  - label: "Supabase 공식 요금제"
    url: "https://supabase.com/pricing"
    checked: "2026-12-26"
  - label: "Supabase MAU 집계 및 초과 요금"
    url: "https://supabase.com/docs/guides/platform/manage-your-usage/monthly-active-users"
    checked: "2026-12-26"
  - label: "Better Auth 공식 저장소 및 라이선스"
    url: "https://github.com/better-auth/better-auth"
    checked: "2026-12-26"
  - label: "Better Auth 설치 및 데이터베이스 구성"
    url: "https://better-auth.com/docs/installation"
    checked: "2026-12-26"
---

## 영수증의 첫 줄부터 정정: Clerk의 무료 한도는 1만 명이 아니다

**현재 Clerk에는 1만 명을 넘는 순간 발생하는 무료 한도 절벽이 없다.** Clerk는 2026년 2월 5일 앱당 무료 제공량을 10,000명에서 50,000 MRU로 늘렸다. 제공된 12월 가격 기준표의 Clerk 항목에는 이전 한도가 남아 있다. 이 영수증은 2026년 12월 26일 확인한 공식 요금제를 적용한다. [Clerk 요금제 변경 공지](https://clerk.com/changelog/2026-02-05-new-plans-more-value)

요청한 사용자 구간에서 Clerk Hobby는 월 $0, Clerk Pro는 월간 결제로 $25다. Supabase Pro도 기본 프로젝트 기준 월 $25다. Better Auth의 라이브러리 라이선스는 $0이며, 실제 배포에 드는 운영비는 따로 계산해야 한다. Clerk 공식 비교표에서도 과금 대상 사용자 10,000명과 50,000명일 때 두 관리형 Pro 플랜은 각각 월 $25다. [Clerk 요금 계산 설명](https://clerk.com/articles/clerk-pricing-explained)

기존 한도를 넣은 다음 식은 산술적으로는 맞다.

```text
$25 + (50,000 − 10,000) × $0.02 = $825/월
```

하지만 **현재 Clerk 견적에 적용할 식은 아니다.** 이 값을 이번 영수증에 쓰면 모델상 Clerk Pro 청구액을 월 $800 과대 계산하게 된다.

## MAU와 MRU부터 같은 단위인지 확인한다

Clerk의 과금 단위는 월간 유지 사용자, **MRU**다. 가입 후 최소 24시간이 지나 해당 월에 다시 방문한 사용자를 센다. Supabase의 **MAU**는 청구 주기 중 로그인하거나 토큰을 갱신한 고유 사용자이며, 같은 사용자의 반복 인증은 중복 집계하지 않는다. 같은 서비스에서도 두 수치는 달라질 수 있다. [Clerk MRU 정의](https://clerk.com/pricing), [Supabase MAU 정의](https://supabase.com/docs/guides/platform/manage-your-usage/monthly-active-users)

아래 표는 각 공급자의 과금 계량기에 **동일한 숫자가 기록됐다고 가정한 비교**다. 서비스 분석 도구의 MAU를 Clerk MRU로 그대로 대입해도 된다는 뜻은 아니다.

비용 범위는 다음처럼 고정했다.

- Clerk 앱 하나 또는 Supabase 조직 하나의 기본 Micro 프로젝트를 비교한다.
- 월간 결제를 기준으로 삼고, 연간 금액은 같은 월 청구액을 연중 유지한 환산값이다.
- 일반 사용자 인증을 대상으로 하며, 기업용 연결·조직 부가 기능·SMS·세금·기타 사용량 요금은 제외한다.
- Better Auth의 $0는 오픈소스 라이브러리 라이선스 비용이며, 인프라와 유지보수는 별도다.

상단의 `30 min`은 요금표와 운영 가정을 정리하는 데 배정한 편집상 작업 시간이다. 설치 실측치나 운영 준비 완료 시간을 뜻하지 않는다.

## 사용자 1만~5만 명의 실제 비교표

| 선택지 | 과금 기준 | 10,000명 | 10,001명 | 25,000명 | 50,000명 | 50,000명 기준 연 환산 |
|---|---|---:|---:|---:|---:|---:|
| Clerk Hobby | 앱당 MRU | $0 | $0 | $0 | $0 | $0 |
| Clerk Pro | MRU, 월간 결제 | $25 | $25 | $25 | $25 | $300 |
| Supabase Pro | MAU, 기본 프로젝트 | $25 | $25 | $25 | $25 | $300 |
| Better Auth | 라이브러리 라이선스만 | $0 | $0 | $0 | $0 | $0 |

관리형 플랜 금액은 [Clerk 공식 비교표](https://clerk.com/articles/clerk-pricing-explained)와 [Supabase 요금표](https://supabase.com/pricing)를 적용했다. Better Auth는 MIT 라이선스의 무료 오픈소스다. 표의 $0에는 서버나 운영 인력 비용이 포함되지 않는다. [Better Auth 공식 저장소](https://github.com/better-auth/better-auth)

Supabase의 월 $25는 인증만의 독립 상품 가격이 아니라 플랫폼 기본 구독료다. 유료 플랜에는 월 $10의 컴퓨트 크레딧이 포함되며, 기본 Micro 인스턴스 하나를 충당한다.

```text
Supabase 기본 프로젝트:
$25 구독료 + $10 컴퓨트 − $10 컴퓨트 크레딧 = $25/월
```

프로젝트 추가, 컴퓨트 증설, 다른 자원의 초과 사용은 청구액을 올릴 수 있다. 사용자 수가 포함 한도 안에 있다는 사실만으로 전체 플랫폼 비용이 고정되지는 않는다. [Supabase 컴퓨트 계산](https://supabase.com/pricing)

이미 해당 Supabase 조직을 유료로 사용하고 있고 포함량에 여유가 있다면, 기본 Auth를 추가하는 **구독료 증분은 $0**일 수 있다. 비교표에는 플랫폼 기본료 $25를 그대로 남겼다. 전체 스택 비용과 새 기능 도입으로 늘어나는 비용은 구분해서 봐야 한다.

## 실제 비용 경계는 50,001명에서 확인한다

Clerk의 사용자 수 경계는 현재 50,000 MRU다. 50,001 MRU일 때 Pro의 기본 월 청구액은 다음과 같다.

```text
$25 기본료 + (50,001 − 50,000) × $0.02 = $25.02/월
```

이미 Pro라면 초과 사용자 요금만 늘어난다. Hobby에서 넘어간다면 구독료도 새로 부담한다. Clerk는 무료 한도 초과 시 유료 전환과 유예기간을 안내하므로, 위 금액은 유예기간 이후의 기본 반복 청구액으로 읽어야 한다. 또한 MFA나 세션 유효기간 직접 설정처럼 Hobby에 없는 기능이 필요하면 사용자 한도에 도달하기 전에 Pro를 선택할 수 있다. [Clerk 플랜 및 전환 조건](https://clerk.com/pricing)

Supabase Pro는 일반 MAU 100,000명까지 포함하고, 이후 초과분에 사용자당 $0.00325를 적용한다. 따라서 50,001 MAU도 이번 기본 프로젝트 가정에서는 월 $25다. 기업용 SSO처럼 별도 계량 항목이 있는 기능은 일반 MAU 계산과 따로 견적을 내야 한다. [Supabase MAU 과금 문서](https://supabase.com/docs/guides/platform/manage-your-usage/monthly-active-users)

## Python으로 청구액을 다시 계산한다

다음 코드는 Python에서 바로 실행할 수 있다. Clerk는 첫 초과 요금 구간까지만 계산하도록 제한했다.

```python
from decimal import Decimal as D

def clerk_pro(mru):
    if not 0 <= mru <= 100_000:
        raise ValueError("Model covers Clerk's first overage band only.")
    return D("25") + D(max(0, mru - 50_000)) * D("0.02")

def supabase_pro(mau):
    if mau < 0:
        raise ValueError("MAU cannot be negative.")
    return D("25") + D(max(0, mau - 100_000)) * D("0.00325")

print("Users | Clerk Pro | Supabase Pro | Better Auth license")
for users in (10_000, 10_001, 25_000, 50_000, 50_001):
    print(
        f"{users:,} | "
        f"${clerk_pro(users):.2f} | "
        f"${supabase_pro(users):.2f} | $0.00"
    )
```

이 계산기는 정해진 구독료와 사용자 초과 요금만 다룬다. MAU로 서버 처리 용량을 추정하지는 않는다. 로그인 빈도, 토큰 갱신 패턴, DB 부하, 인증 메시지 발송량은 별도 입력값이다. 사용자 수가 같아도 이 값에 따라 인프라와 메시지 비용이 달라진다.

## Better Auth의 $0 옆에는 운영비 장부가 필요하다

Better Auth는 애플리케이션 안에서 구성하는 인증 라이브러리다. 공식 설치 문서에는 서버 설정, 환경변수, DB 연결과 스키마 구성이 포함된다. 일반적인 영속 데이터 기반 SaaS라면 애플리케이션 실행 환경과 DB 용량을 함께 확보해야 한다. [Better Auth 설치 문서](https://better-auth.com/docs/installation)

비교에 사용할 식은 다음과 같다.

```text
Better Auth 월 추가 비용 =
  추가 애플리케이션 호스팅
  + 추가 DB 용량
  + 인증 이메일·SMS
  + 백업·모니터링
  + 월 유지보수 시간 × 내부 시간당 가치
```

기존 서버와 DB에 여유가 있으면 추가 현금 지출은 작아질 수 있다. 다만 남는 자원이 운영 트래픽을 계속 감당한다는 보장은 없다. 인증 요청 지연, DB 경합, 장애 후 복구 동작을 확인한 뒤 가용 용량으로 잡아야 한다.

이번에 비교한 월 $25 관리형 기본료보다 저렴하려면 **Better Auth의 월 추가 비용 합계가 $25 미만**이어야 한다. 이미 사용 중인 Supabase의 Auth 포함량을 활용할 수 있다면 없앨 수 있는 구독료 증분부터 $0일 수 있으므로 비교 기준이 달라진다.

셀프호스팅에서는 패치 적용, 배포 복구, 남용 방지, 백업 복원 확인, 장애 대응도 운영자가 맡는다. 호스팅 청구서가 그대로여도 이 업무에 쓰는 시간은 비용 장부에 남겨야 한다. 라이선스가 무료라는 사실과 운영 부담이 적다는 판단은 별개다.

## 이미 필요한 스택을 기준으로 선택한다

**Clerk는 관리형 인증 흐름과 제공 UI가 구현 시간을 줄여 주는 경우에 적합하다.** 우선 필요한 기능이 Hobby에 들어 있는지 확인한다. 이번 구간에서는 사용자 수보다 기능 요구사항이 유료 전환을 먼저 결정할 수 있다.

**Supabase Auth는 DB 플랫폼까지 함께 활용할 때 비용 설명이 간단해진다.** 기존 유료 조직의 포함량을 쓰면 인증 구독료를 추가하지 않을 수 있다. Supabase에도 50,000 MAU를 포함한 Free 플랜이 있지만, 다른 자원 한도와 비활성 프로젝트 일시중지 정책을 함께 검토해야 한다. [Supabase 플랜 비교](https://supabase.com/pricing)

**Better Auth는 인증 실행 환경과 데이터 모델을 직접 소유해야 할 이유가 분명할 때 선택한다.** 운영 역량과 추가 비용을 확보했다면 라이브러리의 $0가 의미 있는 절감으로 이어진다. 무료 라이선스만 보고 결정하면 유지보수 비용을 뒤늦게 발견하기 쉽다.

DB 비용까지 이어서 계산하려면 [Supabase·Neon·Turso 비용 영수증](/ko/posts/supabase-vs-neon-vs-turso-solo-saas-receipt/)을 함께 확인하면 된다. 구현을 시작하기 전에 선택한 플랜, 과금 사용자 정의, 운영비 가정, 전환 조건을 [Next Session](/go/buy-next-session/)에 기록해 두면 다음 요금 검토 때 같은 기준으로 비교할 수 있다.
