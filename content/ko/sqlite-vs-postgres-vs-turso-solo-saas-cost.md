---
title: "1인 마이크로 SaaS DB 영수증: SQLite(Litestream) vs 매니지드 Postgres vs Turso 12개월 비용"
slug: sqlite-vs-postgres-vs-turso-solo-saas-cost
pillar: solo-infra
date: "2026-12-31"
updated: "2026-12-31"
summary: "기존 서버의 SQLite·Litestream은 추가 월 $0, Turso는 $5.99, Neon 예시는 $12.55, Supabase는 $25다. 월 활성 사용자 5만 명 미만의 SaaS를 위해 저장공간·연결 제한·백업 전송료와 12개월 현금 지출을 조건별로 비교한다."
verdict: "기존 서버라면 SQLITE"
verdict_tone: hybrid
verdict_detail: "쓰기 직렬화가 지연시간 요구를 충족한다면, 추가 호스팅·백업 요금과 운영 시간의 비용 합계가 월 $5.99 미만일 때 SQLite가 Turso Developer보다 경제적이다."
total_monthly: "$0 – $25/mo"
total_annual: "$0 – $300/yr"
setup_time: "90 min"
tags: ["sqlite", "postgres", "turso", "database-cost"]
tool_slug: ""
product_cta: ""
receipt:
  - label: "기존 서버의 SQLite + Litestream"
    value: "추가 $0/mo; $0/yr"
  - label: "Turso Developer 월간 결제"
    value: "$5.99/mo; $71.88/yr"
  - label: "Neon Launch 가정 사용량"
    value: "$12.55/mo; $150.60/yr"
  - label: "Supabase Pro, Micro 프로젝트 하나"
    value: "$25/mo; $300/yr"
  - label: "SQLite 백업 목적지: R2 Standard"
    value: "미사용 무료 제공량 이내 $0/mo"
chart:
  title: "12개월 데이터베이스 현금 지출"
  subtitle: "USD · 매월 같은 사용량 · 기존 앱 서버 활용 · 세전"
  unit: "$"
  bars:
    - label: "SQLite + Litestream"
      sub: "기존 서버와 R2 무료 제공량 활용"
      value: 0
      display: "$0/yr"
      tone: best
    - label: "Turso Developer"
      sub: "월 $5.99씩 12회 결제"
      value: 71.88
      display: "$71.88/yr"
      tone: neutral
    - label: "Neon Launch"
      sub: "100 CU-hours와 데이터·복구 이력"
      value: 150.60
      display: "$150.60/yr"
      tone: warn
    - label: "Supabase Pro"
      sub: "Micro 프로젝트 하나, 포함량 이내"
      value: 300
      display: "$300/yr"
      tone: high
faqs:
  - q: "월 활성 사용자 5만 명이면 SQLite를 포기해야 하나?"
    a: "MAU만으로 처리 용량을 판정할 수 없다. SQLite WAL은 데이터베이스당 동시에 쓰기 작업 하나를 허용한다. 쓰기 요청의 중첩, 트랜잭션 길이, 잠금 대기시간을 측정해야 한다."
  - q: "Neon Launch는 월 $12 정액제인가?"
    a: "아니다. 이 영수증은 100 CU-hours × $0.106, 데이터 5 GB-months × $0.35, 복구 이력 1 GB-month × $0.20을 합산한 월 $12.55 예시다."
  - q: "R2에서 SQLite 백업 5 GB를 내려받으면 얼마인가?"
    a: "R2에서 인터넷으로 직접 내려받는 이그레스는 $0이며 Standard에는 데이터 검색 처리료도 없다. 요청 요금까지 $0이려면 계정 전체 사용량이 무료 작업 제공량 이내여야 한다."
sources:
  - label: "SQLite WAL 동시성 문서"
    url: "https://www.sqlite.org/wal.html"
    checked: "2026-12-31"
  - label: "Litestream 동작 원리"
    url: "https://litestream.io/how-it-works/"
    checked: "2026-12-31"
  - label: "Litestream 복구 명령"
    url: "https://litestream.io/reference/restore/"
    checked: "2026-12-31"
  - label: "Cloudflare R2 요금"
    url: "https://developers.cloudflare.com/r2/pricing/"
    checked: "2026-12-31"
  - label: "Neon 요금"
    url: "https://neon.com/pricing"
    checked: "2026-12-31"
  - label: "Neon 사용량 계산"
    url: "https://neon.com/docs/introduction/usage-calculations"
    checked: "2026-12-31"
  - label: "Neon 연결 풀링"
    url: "https://neon.com/docs/connect/connection-pooling"
    checked: "2026-12-31"
  - label: "Turso 월간 요금"
    url: "https://turso.tech/pricing?frequency=monthly"
    checked: "2026-12-31"
  - label: "Turso TypeScript 클라이언트 레퍼런스"
    url: "https://docs.turso.tech/sdk/ts/reference"
    checked: "2026-12-31"
  - label: "Turso 과금과 쿼리 최적화"
    url: "https://turso.tech/blog/tips-for-maximizing-your-turso-billing-allowances-48a0fca163e9"
    checked: "2026-12-31"
  - label: "Supabase 요금과 연결 제한"
    url: "https://supabase.com/pricing"
    checked: "2026-12-31"
---

## 12개월 영수증: 기존 서버가 있으면 $0부터 시작한다

앱을 운영하는 영속 서버에 여유 자원이 있다면 SQLite + Litestream의 **추가 현금 지출은 연 $0**으로 설계할 수 있다. 아래 조건에서 Turso Developer는 연 $71.88, Neon Launch는 연 $150.60, Supabase Pro는 연 $300이다.

가격 차이에는 운영 책임의 차이가 들어 있다. SQLite를 직접 운영하면 서버와 복제 프로세스를 감시하고 복구 절차를 관리해야 한다. 매니지드 서비스는 그중 일부를 요금에 포함한다.

월 활성 사용자 5만 명 미만의 마이크로 SaaS라면 MAU보다 **쓰기 경합, 앱 배치 구조, 복구 요구사항**을 먼저 보자. 사용자 수만으로 데이터 크기나 동시 연결 수, 쿼리 비용을 계산할 수는 없다.

## 계산 조건: 월 활성 사용자 4만 명인 서비스

이 영수증은 사용량이 일정하다는 가정으로 만든 예산표다. 각 구성이 같은 순간 최대 트래픽을 처리한다는 벤치마크는 아니다.

앱의 MAU는 **40,000명**이며, 월 사용량을 다음과 같이 가정한다.

| 입력값 | 월 가정 사용량 |
|---|---:|
| 운영 DB 데이터 또는 디스크 과금량 | 5 GB-months |
| Turso 과금 대상 읽기 행 | 4억 행 |
| Turso 과금 대상 쓰기 행 | 500만 행 |
| Turso 임베디드 복제본 동기화 | 7 GB |
| 과금 대상 DB 외부 전송량 | 백업 내보내기 포함 10 GB |
| Neon 컴퓨트 | 100 CU-hours |
| Neon 보관 복구 이력 | 1 GB-month |

읽고 쓴 행 수는 HTTP 요청 수와 다르다. 실제 쿼리가 수행한 작업을 과금 기준에 맞게 집계해야 한다. Neon의 컴퓨트 사용량 역시 MAU나 행 수에서 자동으로 도출되지 않는다.

SQLite는 기존 서버의 영속 디스크·메모리·CPU가 충분해 증설하지 않는다고 가정한다. 별도 R2 백업 목적지의 월 사용량은 **저장 8 GB-months, Class A 작업 50만 회, Class B 작업 50만 회**다. 복구 훈련도 이 안에 포함한다. 이는 복제 실행 후 확인할 예산 조건이며, 운영 DB 크기에서 추정한 보장값이 아니다.

공통 앱 호스팅, 세금, 환전 비용, 인건비, 마이그레이션 비용은 현금 비교에서 제외했다. 설정 시간 **90분**은 초기 구성과 복구 확인에 배정한 편집상 계획값이다. 실측 설치 시간이 아니다.

## 월 청구액과 저장공간을 함께 비교하면

| 선택지 | 월 현금 지출 | 12개월 현금 지출 | 저장공간 처리 | 청구액을 늘리는 항목 |
|---|---:|---:|---|---|
| SQLite + Litestream | 추가 $0 | $0 | 기존 서버의 영속 디스크 사용 | 서버 증설, 백업 저장량·요청 |
| Turso Developer | $5.99 | $71.88 | 9 GB 포함 | 읽기·쓰기 행, 저장량, 동기화 초과 |
| Neon Launch | 가정값 $12.55 | $150.60 | $0.35/GB-month | 활성 컴퓨트, 복구 이력, 전송량 |
| Supabase Pro | $25 | $300 | DB 디스크 8 GB 포함 | 컴퓨트 증설, 디스크·전송량 초과 |

Turso는 기준표의 대략적인 월 $9 대신 공식 페이지에서 확인한 **월간 결제 $5.99**를 적용했다. Developer에는 월 읽기 **25억 행**, 쓰기 **2,500만 행**, 동기화 **10 GB**가 포함돼 위 가정은 초과 요금 없이 들어간다. 데이터베이스 개수가 무제한이어도 저장량과 처리량까지 무제한이라는 뜻은 아니다. [Turso 월간 요금](https://turso.tech/pricing?frequency=monthly).

Turso 무료 플랜은 이 모델의 동기화 사용량을 수용하지 못한다. 유료 플랜 비교가 필요한 이유는 사용자 수보다 이 동기화 조건에 있다. [Turso 요금](https://turso.tech/pricing?frequency=monthly).

Supabase는 **Micro 프로젝트 하나**를 전제로 한다. 월 $25 조직 요금에 포함된 **컴퓨트 크레딧 $10**이 해당 프로젝트의 **컴퓨트 요금 $10**을 상쇄한다. 추가 프로젝트나 더 큰 인스턴스는 별도다. 포함 이그레스 **250 GB**는 이 모델의 전송량을 충족한다. [Supabase 요금](https://supabase.com/pricing).

Neon의 기준표에 있는 월 약 $12는 정액 요금이 아니다. 이 영수증에서는 복구 이력까지 계산해 $12.55가 나온다. Launch의 공용 네트워크 전송량은 프로젝트당 **500 GB**까지 포함되며, 초과분은 **$0.09/GB**다. [Neon 사용량 계산](https://neon.com/docs/introduction/usage-calculations).

## 같은 숫자로 연간 비용 재현하기

다음 코드는 Python에서 실행할 수 있다. 소수점 계산에는 `Decimal`을 쓰며, 같은 사용량이 매월 반복된다고 가정한다.

```bash
python3 - <<'PY'
from decimal import Decimal as D

neon = (
    D("100") * D("0.106")   # 컴퓨트 CU-hours
    + D("5") * D("0.35")   # 데이터 GB-months
    + D("1") * D("0.20")   # 복구 이력 GB-months
)

monthly = {
    "SQLite + Litestream": D("0"),
    "Turso Developer": D("5.99"),
    "Neon Launch": neon,
    "Supabase Pro": D("25"),
}

for name, cost in monthly.items():
    print(f"{name}: ${cost:.2f}/month, ${cost * 12:.2f}/year")
PY
```

Neon 계산은 **컴퓨트 $10.60 + 데이터 저장 $1.75 + 복구 이력 $0.20 = 월 $12.55**다. 추가 브랜치, 별도 스냅샷, 다른 백엔드 서비스는 이 구성에서 제외했다. 자동 절전은 실제로 컴퓨트가 쉬는 구간이 있을 때 비용을 줄인다. [Neon 요금](https://neon.com/pricing), [사용량 계산](https://neon.com/docs/introduction/usage-calculations).

## 연결 제한은 같은 단위로 읽으면 안 된다

| 선택지 | 확인할 제한 또는 설정 | 운영상 의미 |
|---|---|---|
| SQLite WAL | DB당 동시 쓰기 작업 1개 | 쓰기 트랜잭션을 짧게 유지하고 잠금 대기 측정 |
| Neon 0.25 CU | 직접 연결 설정값 112개 | 앱 가용 연결은 이보다 적으므로 여유 확보 |
| Neon 풀링 엔드포인트 | 클라이언트 연결 최대 10,000개 | 실제 트랜잭션은 더 작은 DB 연결 풀을 공유 |
| Supabase Micro | 직접 연결 60개, 풀러 연결 200개 | 앱 인스턴스 전체의 연결 예산 관리 |
| Turso `@libsql/client` | 기본 동시 요청 20개 | SDK 설정값이며 서비스 처리 용량 보장은 아님 |

SQLite WAL에서는 읽기와 쓰기가 함께 진행될 수 있지만 쓰기 작업끼리는 직렬화된다. 월간 사용량이 작아도 긴 쓰기 트랜잭션이 겹치면 응답이 밀릴 수 있다. WAL을 사용하는 프로세스는 같은 호스트에 있어야 하므로, 네트워크 파일시스템으로 DB 파일을 여러 앱 서버에 공유하는 구조는 피해야 한다. [SQLite WAL 문서](https://www.sqlite.org/wal.html).

Neon의 풀링 연결 수는 받아들일 수 있는 클라이언트 수다. 그만큼의 쿼리를 동시에 실행한다는 뜻은 아니다. Supabase의 연결 상한도 처리량 보장으로 해석할 수 없다. 연결 누수와 인스턴스별 풀 크기를 함께 관리해야 한다. [Neon 연결 풀링](https://neon.com/docs/connect/connection-pooling), [Supabase 컴퓨트별 제한](https://supabase.com/pricing).

Turso는 선택한 엔진과 SDK를 구분해 확인하자. 클라이언트 동시 요청 설정만 보고 서버의 동시 처리 능력을 판단할 수 없다. 실제 클라우드 DB에서 서비스의 트랜잭션 패턴으로 부하를 측정해야 한다. [Turso 클라이언트 레퍼런스](https://docs.turso.tech/sdk/ts/reference).

## 백업 전송료 $0과 복구 가능성은 별개다

R2 Standard의 월 무료 제공량은 **저장 10 GB-months, Class A 작업 100만 회, Class B 작업 1,000만 회**다. 앞서 가정한 SQLite 백업은 이 범위에 들어간다. 단, 같은 계정의 다른 버킷에서 이미 사용한 제공량이 없어야 한다. R2의 직접 인터넷 이그레스는 무료이고 Standard에는 데이터 검색 처리료도 없다. 연결된 다른 서비스의 요금은 별도다. [Cloudflare R2 요금](https://developers.cloudflare.com/r2/pricing/).

운영 DB가 작다고 백업도 작아지는 것은 아니다. 스냅샷 수, 변경 파일 보관, 압축·병합 과정, 요청 빈도가 목적지 사용량을 결정한다. **운영 DB 5 GB와 백업 저장량 8 GB-months는 각각 측정할 값**이다. 보관 정책을 늘렸다면 무료 범위에 계속 들어가는지 다시 계산해야 한다.

Cloudflare는 **2027년 1월 1일**부터 시작하는 신규 구독에 Standard 저장 단가 **$0.0185/GB-month**를 적용한다고 공지했다. 이 영수증의 백업은 무료 제공량 이내이므로 해당 단가 변경만으로 계산 결과가 달라지지는 않는다. [R2 요금 변경 안내](https://developers.cloudflare.com/r2/pricing/).

복구 기능도 동일하지 않다. Supabase Pro는 **7일 보관 일일 백업**, Turso Developer는 **10일 시점 복구**를 제공한다. Neon은 복구 이력 저장량을 별도 계량한다. 보관 일수와 복구할 수 있는 시점의 세밀함을 함께 비교해야 한다. [Supabase 요금](https://supabase.com/pricing), [Turso 요금](https://turso.tech/pricing?frequency=monthly), [Neon 과금 문서](https://neon.com/docs/introduction/usage-calculations).

Litestream은 변경 내용을 지속적으로 복제하지만, 복구에는 사용할 수 있는 스냅샷과 연속해서 재생할 변경 파일이 필요하다. 별도 경로에 실제로 복구한 뒤 DB 무결성과 앱의 최신 데이터 표식을 확인하자. 업로드 성공이나 백업 파일 크기만으로 복구 가능성을 판정해서는 안 된다. [Litestream 동작 원리](https://litestream.io/how-it-works/), [복구 명령](https://litestream.io/reference/restore/).

## 감당할 수 있는 운영 방식으로 고르기

**SQLite + Litestream**은 영속 앱 서버가 이미 있고, 쓰기 직렬화가 지연시간 요구를 충족하며, 복구 훈련을 정기적으로 할 수 있을 때 유리하다. Turso Developer와 비교한 손익분기 조건은 다음과 같다.

```text
SQLite의 월 추가 호스팅비
+ 월 백업 요금
+ 월 운영 시간 × 시간당 비용
< $5.99
```

현금 영수증에서는 인건비를 제외했지만, 선택할 때는 시간을 포함해야 한다. 추가 인프라와 운영 시간의 비용 합계가 월 $5.99를 넘으면 이 비교에서 SQLite의 경제적 우위가 사라진다.

**Turso Developer**는 원격 SQLite 호환 접근과 관리형 복구에 월 구독료를 지불할 이유가 있을 때 맞는다. 쿼리 결과가 적어도 전체 테이블을 훑으면 읽기 행 과금량이 커질 수 있다. 실행 계획과 인덱스를 확인해야 한다. [Turso 과금 최적화](https://turso.tech/blog/tips-for-maximizing-your-turso-billing-allowances-48a0fca163e9).

**Neon Launch**는 PostgreSQL 호환성이 필요하고 컴퓨트가 간헐적으로 작동하는 앱에 적합한 후보다. 연간 예산을 확정하기 전에 가정한 CU-hours를 실제 계량값으로 바꾸자.

**Supabase Pro**는 DB와 함께 인증·파일 저장 기능까지 사용해 별도 서비스나 구현 작업을 줄일 때 평가할 만하다. 이 DB 비용 차트에는 부가 기능이 대체하는 비용을 할인으로 반영하지 않았다.

SQLite 때문에 서버를 새로 마련해야 한다면 서버 요금부터 더해야 한다. 다음 비용 항목은 [Railway·Render·Hetzner 호스팅 영수증](/ko/posts/railway-vs-render-vs-hetzner-coolify-receipt/)에서 비교할 수 있다.
