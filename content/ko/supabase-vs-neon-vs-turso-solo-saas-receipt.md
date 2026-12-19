---
title: "Supabase Pro vs Neon Launch vs Turso 12개월 비용 영수증: 1인 SaaS DB 선택 기준"
slug: supabase-vs-neon-vs-turso-solo-saas-receipt
pillar: solo-infra
date: "2026-12-19"
updated: "2026-12-19"
summary: "Supabase 연 $300, Neon $36.60~$547.20, Turso $0~$59.88을 세 가지 SaaS 부하로 비교한다. SQLite는 기존 호스트 연 $12, 새 호스트 연 $84를 가정하며, 인증·백업·유휴 시간까지 따져 1인 운영자의 DB 선택 기준을 제시한다."
verdict: "유휴 시간부터 계산"
verdict_tone: save
verdict_detail: "DB 4GB와 복구 이력 1GB-month를 유지하면 Neon은 월 약 221 CU-hours에서 Supabase 기본료 $25에 도달한다."
total_monthly: "$0 – $45.60/mo"
total_annual: "$0 – $547.20/yr"
setup_time: "60 min"
tags: ["supabase", "neon", "turso", "database-costs"]
tool_slug: "saas-stack-tco"
product_cta: "next-session"
receipt:
  - label: "정상 운영: Supabase Pro, Micro 1개"
    value: "$25/mo"
  - label: "정상 운영: Neon 컴퓨트·DB·복구 이력"
    value: "$12.20/mo"
  - label: "정상 운영: Turso Developer, 연 결제 월 환산"
    value: "$4.99/mo"
  - label: "정상 운영: SQLite, 기존 호스트·백업 예산"
    value: "$1/mo"
  - label: "정상 운영: SQLite, 새 호스트·백업 예산"
    value: "$7/mo"
chart:
  title: "정상 운영 구간의 월 DB 예산"
  subtitle: "USD 기준. Turso는 연 결제 월 환산액, SQLite는 가정한 백업 예산 포함"
  unit: "$"
  bars:
    - label: "SQLite, 기존 호스트"
      sub: "호스트 비용은 이미 지출, 백업 예산만 추가"
      value: 1
      display: "$1/mo"
      tone: best
    - label: "Turso Developer"
      sub: "연 결제 월 환산액"
      value: 4.99
      display: "$4.99/mo"
      tone: best
    - label: "Neon Launch"
      sub: "100 CU-hours와 DB·복구 이력"
      value: 12.2
      display: "$12.20/mo"
      tone: neutral
    - label: "Supabase Pro"
      sub: "Micro 1개, Auth·Storage 묶음"
      value: 25
      display: "$25/mo"
      tone: warn
faqs:
  - q: "Neon Launch 비용이 Supabase Pro와 같아지는 지점은?"
    a: "DB 4GB와 복구 이력 1GB-month를 유지하면 월 220.75 CU-hours, 반올림해 약 221 CU-hours다. Neon의 DB 요금과 Supabase Micro 프로젝트 1개의 기본 청구액을 비교한 값이다."
  - q: "정상 운영 구간을 Turso Free로 처리할 수 있나?"
    a: "월 쓰기 1,200만 행이 Free의 1,000만 행 한도를 넘는다. Developer는 2,500만 행을 포함하며, 공식 표시 가격인 연 결제 월 $4.99를 적용하면 연 $59.88이다."
  - q: "SQLite와 Litestream은 정말 무료인가?"
    a: "이 모델의 DB 소프트웨어 비용은 $0이다. 백업 예산 월 $1을 더해 기존 호스트에서는 연 $12, 별도 호스트 예산 월 $6까지 더하면 연 $84다. 운영 인건비는 별도다."
sources:
  - label: "Supabase Pricing"
    url: "https://supabase.com/pricing"
    checked: "2026-12-19"
  - label: "Supabase Compute Usage"
    url: "https://supabase.com/docs/guides/platform/manage-your-usage/compute"
    checked: "2026-12-19"
  - label: "Neon Pricing"
    url: "https://neon.com/pricing"
    checked: "2026-12-19"
  - label: "Neon Plans and Metering"
    url: "https://neon.com/docs/introduction/plans"
    checked: "2026-12-19"
  - label: "Turso Pricing"
    url: "https://turso.tech/pricing"
    checked: "2026-12-19"
  - label: "Litestream Tips and Caveats"
    url: "https://litestream.io/tips/"
    checked: "2026-12-19"
  - label: "SQLite Appropriate Uses"
    url: "https://www.sqlite.org/whentouse.html"
    checked: "2026-12-19"
---

## 먼저 영수증: Postgres 비용은 쉬는 시간에 갈린다

아래의 정상 운영 시나리오에서 연간 DB 예산은 **Supabase Pro $300, Neon Launch $146.40, Turso Developer $59.88**이다. SQLite와 Litestream을 쓰면 **기존 호스트에서 $12, 새 호스트 예산까지 포함하면 $84**로 계산된다.

실제 고객 청구서나 처리량 벤치마크가 아니라, 공식 단가와 공개한 가정으로 재현할 수 있는 비용 모델이다. 같은 월 사용량이 12개월 이어진다고 계산했다. 세금, SQLite 항목에 배정한 호스트 외의 애플리케이션 호스팅, 이메일 발송, 결제 수수료, 개발·운영 인건비는 제외했다.

Supabase는 백엔드 묶음을 구매하는 선택이다. Neon은 Postgres 실행 자원과 저장량을 계량한다. Turso는 다른 DB 구조와 과금 단위를 제공한다. SQLite는 운영 책임을 직접 가져오는 선택이다. 가격표의 최저 금액은 애플리케이션 구조가 맞을 때 의미가 있다.

## 공식 요금표에서 확인한 조건

**Supabase Pro는 월 $25부터**다. 조직에 제공되는 **월 $10 컴퓨트 크레딧**으로 Micro 인스턴스 1개를 충당한다. 여기에 Micro 비용을 다시 더하면 중복 계산이다. 크레딧은 조직의 컴퓨트 합계에 적용되므로 프로젝트를 추가할 때마다 같은 혜택이 생기지는 않는다. [Supabase 컴퓨트 과금 문서](https://supabase.com/docs/guides/platform/manage-your-usage/compute)

Pro에는 **월 활성 사용자 100,000명, 프로젝트당 DB 디스크 8GB, 파일 저장소 100GB, 비캐시 이그레스 250GB**가 포함된다. DB 디스크와 파일 저장소는 별도 한도다. 파일 저장소의 여유분으로 DB 디스크 초과분을 상쇄할 수는 없다. [Supabase 요금표](https://supabase.com/pricing)

**Neon Launch는 월 최소 청구액이 $0인 종량제**다. 컴퓨트는 **CU-hour당 $0.106**, DB 저장량은 **GB-month당 $0.35**, 보관한 복구 이력은 **GB-month당 $0.20**다. 프로젝트당 월 공개 이그레스 **500GB**가 포함된다. 컴퓨트가 절전 상태여도 저장된 데이터와 복구 이력의 비용은 남는다. [Neon 요금표](https://neon.com/pricing), [요금제·계량 문서](https://neon.com/docs/introduction/plans)

**Turso Developer는 연 결제 시 월 환산 $4.99**로 표시된다. 따라서 이 글은 **연 $59.88**을 사용한다. 제공된 기준표의 월 $9는 현재 확인한 구독료로 적용하지 않았다. Free는 **저장량 5GB, 월 읽기 5억 행, 쓰기 1,000만 행**, Developer는 **9GB, 읽기 25억 행, 쓰기 2,500만 행**을 포함한다. [Turso 요금표](https://turso.tech/pricing)

인증 비용도 다시 확인해야 한다. 현재 Neon 요금표에는 관리형 인증이 포함돼 있다. Neon을 선택하면 외부 인증 구독이 반드시 추가된다고 계산하면 비용을 과대평가한다. [Neon 백엔드 요금표](https://neon.com/pricing)

## 세 가지 트래픽 구간을 이렇게 가정했다

출시 초기의 간헐적 사용, 정상 운영 중인 대시보드, 조회와 집계가 많은 리포팅 SaaS를 모델링했다. **사용자 수에서 CU-hours를 자동으로 환산하지 않는다.** 쿼리 복잡도, 인덱스, 접속 패턴에 따라 같은 사용자 수에서도 사용량은 달라진다.

| 월 사용량 입력값 | 간헐적 출시 | 정상 운영 | 리포팅 증가 |
|---|---:|---:|---:|
| 월 활성 사용자 | 100명 | 1,000명 | 10,000명 |
| 과금 대상 DB 저장량 | 1GB | 4GB | 8GB |
| Neon 컴퓨트 사용량 | 25 CU-hours | 100 CU-hours | 400 CU-hours |
| Neon 복구 이력 저장량 | 0.25 GB-month | 1 GB-month | 2 GB-month |
| Turso 과금 대상 읽기 | 200만 행 | 3,000만 행 | 3억 행 |
| Turso 과금 대상 쓰기 | 10만 행 | 1,200만 행 | 2,000만 행 |
| DB 응답 이그레스 | 10GB | 50GB | 200GB |
| Turso 임베디드 복제본 동기화 | 0GB | 0GB | 0GB |

쓰기는 주로 기존 레코드를 갱신한다고 가정했다. 쓰기 행 수가 많다고 DB가 같은 비율로 커지는 것은 아니다. Turso는 원격 쿼리 방식이며, 임베디드 복제본을 사용하면 동기화 사용량도 따로 계산해야 한다.

운영 DB는 하나다. 프리뷰 브랜치, 추가 복제본, 파일 업로드, 호스팅 함수 사용량은 넣지 않았다. Neon 복구 이력 저장량도 독립된 가정이다. 변경 행 수만으로 실제 보관되는 WAL 바이트를 알 수 없기 때문이다.

Supabase는 모든 구간에서 Micro 하나로 충분하고, 과금 대상 디스크가 포함량 이내라고 가정했다. **리포팅 증가 구간의 8GB는 포함 한도에 닿는 값**이다. 쿼리 지연, 연결 수, 쓰기 집중 구간을 측정해 증설 여부를 판단해야 한다. 표의 금액이 같다는 사실은 처리 성능까지 같다는 뜻이 아니다.

## 12개월 비용 비교

각 셀은 **월 비용 / 연 비용**이다.

| DB 구성 | 간헐적 출시 | 정상 운영 | 리포팅 증가 |
|---|---:|---:|---:|
| Supabase Pro, Micro 1개 | $25 / $300 | $25 / $300 | $25 / $300 |
| Neon Launch, 가정한 복구 이력 포함 | $3.05 / $36.60 | $12.20 / $146.40 | $45.60 / $547.20 |
| Turso, 조건을 충족하는 최저 요금제 | $0 / $0 | $4.99 / $59.88 | $4.99 / $59.88 |
| SQLite + Litestream, 기존 호스트 | $1 / $12 | $1 / $12 | $1 / $12 |
| SQLite + Litestream, 새 호스트 예산 | $7 / $84 | $7 / $84 | $7 / $84 |

Turso 유료 구간은 **연 결제 금액의 월 환산액**이다. 정상 운영 구간은 Free의 쓰기 한도를 넘고, 리포팅 증가 구간은 저장량 한도도 넘는다. 두 구간 모두 모델에 넣은 사용량은 Developer의 포함량 안에 있다.

SQLite 항목에는 **백업 예산 월 $1**을 넣었다. 특정 백업 서비스의 공식 정액 요금이 아니다. 새 호스트 구성은 제공된 인프라 기준표에서 가져온 **월 $6의 계획 예산**을 더했다. 실제 구매 전에는 리전별 호스트 가격, 백업 저장량, 요청 수, 복구 전송료로 교체해야 한다.

세 구간의 SQLite 예산이 같은 것도 호스트와 백업 예산으로 감당할 수 있다는 조건부 가정이다. **DB 소프트웨어 비용 $0은 디스크나 대역폭 제공량을 뜻하지 않는다.** 사용할 수 있는 자원과 장애 범위는 호스트에 달려 있다.

## 코드로 Neon 청구액과 교차점을 재현하기

아래 코드를 Python으로 실행하면 세 구간의 Neon 비용과 정상 운영 구간의 교차점을 확인할 수 있다.

```python
from decimal import Decimal as D

# 구간, 월 CU-hours, DB GB-months, 복구 이력 GB-months
tiers = [
    ("Intermittent", D("25"), D("1"), D("0.25")),
    ("Steady", D("100"), D("4"), D("1")),
    ("Busy", D("400"), D("8"), D("2")),
]

for name, compute, storage, history in tiers:
    monthly = (
        compute * D("0.106")
        + storage * D("0.35")
        + history * D("0.20")
    )
    print(f"{name}: ${monthly:.2f}/mo; ${monthly * 12:.2f}/yr")

fixed_storage = D("4") * D("0.35") + D("1") * D("0.20")
crossover = (D("25") - fixed_storage) / D("0.106")
print(f"Supabase base crossover: {crossover:.2f} CU-hours/mo")
```

정상 운영 구간의 Neon은 **컴퓨트 $10.60 + DB $1.40 + 복구 이력 $0.20 = 월 $12.20**이다. Supabase 기본료와의 차이는 **월 $12.80**다. Supabase의 통합 기능이 줄여 주는 별도 지출과 운영 작업을 이 차액에 견주면 된다.

DB와 복구 이력 저장량을 고정하면 교차점은 **월 220.75 CU-hours, 약 221 CU-hours**다. CU-hours는 컴퓨트 크기와 실행 시간을 곱한 값이므로, 요청 수나 실행 시간만으로 대체할 수 없다. [Neon 계량 문서](https://neon.com/docs/introduction/plans)

이 교차점은 청구액의 경계다. Supabase Micro가 해당 Neon 부하를 같은 성능으로 처리한다는 증거는 아니다. Supabase를 증설하거나 Neon에 실행 엔드포인트를 추가하면 양쪽 계산도 달라진다.

## 인증 묶음과 복구 책임까지 비교해야 한다

Supabase는 인증, 파일 저장소, 백엔드 연동이 실제 제품 요구를 채울 때 가치가 커진다. 쓰지 않는 포함량은 절감액으로 잡을 수 없다. 반대로 로그인과 업로드가 핵심인 서비스라면 DB 비용만 비교해서는 묶음의 가치를 충분히 반영하기 어렵다.

Neon은 컴퓨트가 오래 쉬는 패턴에서 유리하다. 주기적인 폴링과 백그라운드 작업은 절전 기회를 줄일 수 있다. 요청 건수로 비용을 추정하기보다 실제 청구된 CU-hours를 확인해야 한다. [Neon 요금제 문서](https://neon.com/docs/introduction/plans)

Turso는 이 모델의 저장량과 행 사용량에서 낮은 비용을 보인다. 다만 PostgreSQL 확장, 타입, 쿼리 동작에 의존하는 애플리케이션은 이전 검증이 먼저다. 저렴한 구독료만으로 마이그레이션 작업량을 상쇄했다고 판단하기는 어렵다.

SQLite는 애플리케이션과 DB를 같은 호스트에 두고 쓰기 경합을 관리할 수 있을 때 적합하다. **DB 파일 하나에는 동시에 하나의 쓰기 작업만 진행된다.** 쓰기를 짧게 끝내고 대기열로 처리할 수 있는지 확인해야 한다. 여러 앱 서버가 네트워크 파일시스템으로 DB 파일을 직접 공유하는 구성도 피하는 편이 안전하다. [SQLite 용도·구조 안내](https://www.sqlite.org/whentouse.html)

Litestream의 복구용 복제는 비동기다. 호스트가 완전히 손실되면 아직 복제되지 않은 최근 트랜잭션을 잃을 수 있다. 복원 시간도 백업 상태와 복원해야 할 데이터에 달려 있다. 대체 호스트로 실제 복원해 보기 전에는 백업 구성을 운영 완료로 간주하기 어렵다. [Litestream 주의사항](https://litestream.io/tips/)

또한 Litestream 복제만으로 대체 애플리케이션 서버의 자동 승격까지 마련되지는 않는다. 이 영수증은 동일한 고가용성·복구 수준을 구매하는 비교표가 아니다. 필요한 복구 시점과 허용 중단 시간을 먼저 정해야 한다.

인건비는 작은 요금 차이를 쉽게 뒤집는다. 기존 호스트의 SQLite는 이 모델에서 Supabase보다 **월 $24** 저렴하다. 개발 시간을 **시간당 $50**으로 평가한다는 가정 아래, 추가 운영에 **월 28.8분**을 쓰면 그 차액이 소진된다.

## DB가 정상이어도 에이전트가 바로 써도 되는 것은 아니다

에이전트가 DB에 접근하는 제품에서는 접속 성공과 운영 준비를 따로 판단해야 한다. 좁은 권한, 테넌트 격리, 쿼리 실행 제한, 변경을 되돌릴 절차가 필요하다.

가능하면 에이전트가 명시적인 애플리케이션 작업을 호출하게 설계한다. 리포트 작업에는 승인된 데이터의 읽기 권한을 주고, 스키마 변경과 파괴적인 작업에는 검토 절차를 둔다. 임시 환경과 자격 증명에는 종료 조건을 정한다.

실험 환경도 영수증에 포함해야 한다. Neon 브랜치는 별도 브랜치 요금이 발생하지 않는 범위에서도 컴퓨트와 변경된 저장량을 소비할 수 있다. [Neon 브랜치 계량 문서](https://neon.com/docs/introduction/plans)

SQLite 사본을 따로 만들었다면 백업 목적지와 삭제 시점도 정해야 한다. 여러 DB를 같은 복제 위치로 보내면 복구 데이터를 손상시킬 수 있다. [Litestream 복제 주의사항](https://litestream.io/tips/)

## 측정할 수 있는 부하를 기준으로 선택하기

**Supabase Pro**는 통합 백엔드가 줄여 주는 구현·유지보수 작업이 기본료를 정당화할 때 고른다. **Neon Launch**는 PostgreSQL 호환성이 필요하고 실제 컴퓨트 사용량에 유휴 시간의 이점이 반영될 때 유리하다.

**Turso**는 애플리케이션의 DB 동작과 사용량이 해당 구조·한도에 맞을 때 선택한다. **SQLite + Litestream**은 단일 호스트 구성과 직접 검증한 복구 절차를 감당할 수 있을 때 적합하다.

이 글의 **설정 시간 60분은 비용 계산표를 작성하는 계획 시간**이다. 운영 배포 완료 시간을 뜻하지 않는다. 그 시간에 컴퓨트, 저장량, 복구 이력, 읽기·쓰기 행 수, 복구 요구를 적고 실제 청구 지표로 가정을 교체하자.

호스트 비용까지 배정하려면 [맥미니와 클라우드 VPS 비용 영수증](/ko/posts/mac-mini-m4-vs-cloud-vps-ai-agents/)을 함께 참고하면 된다. 선택한 구성의 배포·복원 작업을 다음 실행 목록으로 정리하려면 [Next Session](/go/buy-next-session/)으로 이어갈 수 있다.
