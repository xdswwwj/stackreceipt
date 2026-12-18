---
title: "프롬프트 캐싱 아키텍처 영수증: 자율 에이전트 토큰 비용을 60~85% 줄이는 구조"
slug: prompt-caching-architecture-agent-savings
pillar: ai-coding-economics
date: "2026-12-18"
updated: "2026-12-18"
summary: "80,000토큰의 고정 접두부를 20회 호출에 공유하면 월 $348을 $63.20으로 줄일 수 있다. Anthropic·OpenAI·Google·DeepSeek의 접두부 순서와 TTL, 캐시 쓰기 손익분기점으로 자율 에이전트의 60~85% 절감 조건을 계산한다."
verdict: "고정 접두부부터 캐시"
verdict_tone: save
verdict_detail: "Sonnet 5.5에서 5분 캐시의 쓰기 할증은 재사용 1회, 1시간 캐시의 쓰기 할증은 재사용 2회로 회수한다."
total_monthly: "$63.20 – $75.20/mo"
total_annual: "$758.40 – $902.40/yr"
setup_time: "45 min"
tags: ["prompt-caching", "agent-architecture", "token-costs", "api-pricing"]
tool_slug: "llm-cost-calculator"
product_cta: "next-session"
receipt:
  - label: "고정 접두부 · 5분 캐시"
    value: "$63.20/mo"
  - label: "고정 접두부 · 1시간 캐시"
    value: "$75.20/mo"
  - label: "5분 캐시 · 반복 만료"
    value: "$236.00/mo"
  - label: "캐시 미사용 기준"
    value: "$348.00/mo"
chart:
  title: "같은 에이전트 작업량, 다른 캐시 비용"
  subtitle: "월 USD · 100개 루프 × 루프당 20회 호출 · Sonnet 5.5"
  unit: "$"
  bars:
    - label: "안정적인 5분 캐시"
      sub: "루프당 접두부 쓰기 1회 + 읽기 19회"
      value: 63.2
      display: "$63.20/mo"
      tone: best
    - label: "안정적인 1시간 캐시"
      sub: "루프당 접두부 쓰기 1회 + 읽기 19회"
      value: 75.2
      display: "$75.20/mo"
      tone: neutral
    - label: "반복 만료"
      sub: "루프당 접두부 쓰기 10회 + 읽기 10회"
      value: 236
      display: "$236.00/mo"
      tone: warn
    - label: "캐시 미사용"
      sub: "루프당 접두부 일반 입력 과금 20회"
      value: 348
      display: "$348.00/mo"
      tone: high
faqs:
  - q: "Anthropic 캐시 쓰기 비용은 몇 번 재사용해야 회수하나?"
    a: "Sonnet 5.5의 5분 캐시는 재사용 1회면 된다. 1.25 + 0.05가 일반 입력 2회보다 저렴하다. 1시간 캐시는 재사용 2회가 필요하다. 2 + 0.05 + 0.05가 일반 입력 3회보다 저렴하다."
  - q: "80,000토큰 접두부를 캐시하면 전체 비용이 반드시 85% 줄어드나?"
    a: "아니다. 20회 호출에서 매번 변경 입력 2,000토큰과 출력 1,000토큰을 사용하면 계산상 절감률은 81.8%다. 출력을 6,500토큰으로 늘리면 62.2%로 낮아진다."
  - q: "이 영수증에서 캐시가 반복 만료되면 얼마가 드나?"
    a: "루프마다 5분 캐시 쓰기 10회와 읽기 10회가 발생하면 월 $236.00이다. 쓰기 1회와 읽기 19회일 때는 월 $63.20이다. 모두 월 100개 루프 기준이다."
sources:
  - label: "Anthropic API 요금"
    url: "https://platform.claude.com/docs/en/about-claude/pricing"
    checked: "2026-12-18"
  - label: "Anthropic 프롬프트 캐싱"
    url: "https://platform.claude.com/docs/en/build-with-claude/prompt-caching"
    checked: "2026-12-18"
  - label: "OpenAI 프롬프트 캐싱"
    url: "https://developers.openai.com/api/docs/guides/prompt-caching"
    checked: "2026-12-18"
  - label: "OpenAI API 요금"
    url: "https://developers.openai.com/api/docs/pricing"
    checked: "2026-12-18"
  - label: "Google 암시적 컨텍스트 캐싱"
    url: "https://aistudio.google.com/docs/caching"
    checked: "2026-12-18"
  - label: "Google GenerateContent 명시적 캐싱"
    url: "https://aistudio.google.com/docs/caching?generate-content=true"
    checked: "2026-12-18"
  - label: "Google Gemini API 요금"
    url: "https://aistudio.google.com/docs/pricing"
    checked: "2026-12-18"
  - label: "DeepSeek 컨텍스트 캐싱"
    url: "https://api-docs.deepseek.com/guides/kv_cache/"
    checked: "2026-12-18"
  - label: "DeepSeek API 요금"
    url: "https://api-docs.deepseek.com/quick_start/pricing/"
    checked: "2026-12-18"
  - label: "LobeHub 공식 저장소"
    url: "https://github.com/lobehub/lobehub"
    checked: "2026-12-18"
---

## 영수증: 접두부가 유지되면 월 $348이 $63.20이 된다

프롬프트 캐싱은 **반복 입력이 청구액의 대부분을 차지하는 자율 에이전트에서 토큰 비용을 60~85% 줄일 수 있다.** 조건은 명확하다. 접두부가 바뀌지 않아야 하고, 캐시 적용 요건을 충족해야 하며, 재사용 시점까지 캐시가 유효해야 한다. 출력 비중도 낮아야 한다.

이 영수증의 안정적인 캐시 시나리오는 **81.8% 절감**을 보여준다. 같은 작업량이라도 캐시가 반복 만료되면 절감률은 **32.2%**로 내려간다.

에이전트 실행 환경을 배포할 때 이 차이가 비용 설계의 핵심이 된다. [LobeHub는 자체 호스팅과 에이전트 작업을 지원한다.](https://github.com/lobehub/lobehub) 자체 서버에서 실행하더라도 모델 API에 같은 컨텍스트를 반복 전송하는 비용은 남는다. 배포 점검에는 서버 사양뿐 아니라 실제로 나가는 요청의 구조도 포함해야 한다.

아래 금액은 실측 배포 결과가 아닌 **계산 시나리오**다. 2026년 12월 18일 가격 기준표를 사용했으며, Sonnet 캐시 요금과 제공사별 동작 규칙은 공식 문서로 확인했다.

## 절감률보다 먼저 작업량을 고정한다

모델과 호출 횟수, 토큰 수를 다음과 같이 고정한다.

- 월 **100개 독립 루프**, 루프마다 모델 **20회 호출**.
- 호출마다 재사용하는 **고정 접두부 80,000토큰**. 공통 지침, 도구 정의, 참조 문서를 포함한다.
- 호출마다 바뀌는 **입력 2,000토큰**. 현재 작업 상태와 필요한 관측 결과를 담는다.
- 호출마다 **과금 대상 출력 1,000토큰**.
- 각 루프는 캐시가 없는 상태에서 시작한다.

이 계산은 컨텍스트 크기를 일정하게 유지하는 루프를 가정한다. 이전 출력은 요약하거나 필요한 부분만 골라 변경 입력에 넣는다. 대화 이력이 무한히 늘어나는 구조가 아니며, 캐시 대상은 고정 접두부뿐이다.

Sonnet 5.5의 요금은 백만 토큰당 **일반 입력 $2**, **캐시 읽기 $0.10**, **출력 $10**이다. 캐시 쓰기는 **5분 보관 $2.50**, **1시간 보관 $4**다. [Anthropic 공식 요금표](https://platform.claude.com/docs/en/about-claude/pricing)와 일치한다.

| 구조 | 루프당 접두부 과금 | 루프당 비용 | 월 비용 | 연 비용 | 절감률 |
|---|---|---:|---:|---:|---:|
| 안정적인 5분 캐시 | 쓰기 1회, 읽기 19회 | $0.632 | $63.20 | $758.40 | 81.8% |
| 안정적인 1시간 캐시 | 쓰기 1회, 읽기 19회 | $0.752 | $75.20 | $902.40 | 78.4% |
| 5분 캐시 반복 만료 | 쓰기 10회, 읽기 10회 | $2.360 | $236.00 | $2,832.00 | 32.2% |
| 캐시 미사용 | 일반 입력 과금 20회 | $3.480 | $348.00 | $4,176.00 | 0.0% |

연 비용은 매월 같은 작업량이 발생한다고 가정했다. 상단의 월·연 합계 범위는 안정적인 캐시 옵션 두 가지를 뜻한다. 세금, 인프라, 유료 도구, 배치 할인은 제외했다.

안정적인 5분 캐시의 월 청구액은 **접두부 쓰기 $20.00 + 접두부 읽기 $15.20 + 변경 입력 $8.00 + 출력 $20.00 = $63.20**이다.

## 접두부 순서는 아키텍처 제약이다

캐시 적중에는 재사용 가능한 접두부가 동일해야 한다. 뜻이 같은 문장으로 바꿔 쓰는 것만으로는 충분하지 않다.

애플리케이션에서는 다음 순서를 기본으로 삼는다. 실제 API 필드 배치는 제공사의 컨텍스트 구성 순서를 따른다.

```text
고정 도구 정의
고정 system 또는 developer 지침
버전을 고정한 참조 문서
유지하기로 한 기존 대화 이력
----- 고정 접두부 경계 -----
현재 작업 상태
최신 검색 결과와 도구 관측값
현재 요청
```

같은 접두부 버전 안에서는 도구 순서, 문서 순서, 공백, 직렬화 방식을 유지한다. 타임스탬프, 변경된 저장소 상태, 새 관측값은 고정 경계 뒤에 둔다. 대화를 이어 붙일 때는 앞선 메시지를 임의로 다시 쓰지 않는다.

Anthropic의 실제 순서는 **`tools` → `system` → `messages`**다. 마지막 고정 블록에 `cache_control`을 둔다. TTL을 혼합하면 **1시간 캐시 경계가 5분 캐시 경계보다 앞에** 있어야 한다. Sonnet 5.5의 최소 캐시 길이는 **512토큰**이며, 요청당 경계는 최대 **4개**다. 각 경계에서 이전 캐시 위치를 찾는 범위는 해당 경계를 포함해 **20블록**이다. 이력이 늘어나는 구조에서는 마지막 경계가 기존 쓰기 위치에서 너무 멀어지지 않도록 설계해야 한다. [Anthropic 캐시 규칙](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)

접두부를 수정하면 새로 쓰기 비용이 발생할 수 있다. 대화 압축도 마찬가지다. 압축 이후 줄어드는 입력 비용과 캐시 재작성 비용을 함께 비교해야 한다. 세션 사이에 필요한 상태를 보존하는 방법은 [세션 인수인계 프로토콜](/ko/posts/ai-session-handoff-protocol-context-rot/)에서 다룬다.

## 제공사와 모델 세대마다 TTL의 의미가 다르다

TTL은 언제나 캐시 데이터의 물리적 보관을 보장하는 시간이 아니다. 할인 과금의 최소 유효기간을 정하는 경우도 있고, 서버 여건에 따라 일찍 제거될 수 있는 보관 상한을 뜻하는 경우도 있다.

| 제공사·적용 범위 | 활성화와 경계 | 보관·유효기간 | 과금 영향 |
|---|---|---|---|
| Anthropic Messages API | `cache_control`로 지정 | 기본 5분, 선택 1시간. 적중 시 해당 수명 갱신 | 쓰기는 일반 입력의 1.25배 또는 2배. 읽기 배율은 모델별로 다름. [문서](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) |
| OpenAI GPT-5 기준 모델 등 이전 세대 | 자동 캐싱, 모델별 경계 | `in_memory`는 비활성 상태에서 통상 5~10분, 최대 1시간. 지원되는 `24h`는 통상 약 30분, 최대 24시간 | 별도 쓰기 할증 없음. 캐시 입력 단가는 모델별 적용. [문서](https://developers.openai.com/api/docs/guides/prompt-caching) |
| OpenAI GPT-5.6 이상 | 자동 또는 명시적 경계. 사용자에게 보이는 입력 최소 1,024토큰 | Responses API 최소 유효기간은 기본 30분 또는 선택 12시간 | 쓰기는 일반 입력의 1.25배 또는 2.5배. [문서](https://developers.openai.com/api/docs/guides/prompt-caching) |
| Google 암시적 캐싱 | 지원 모델에서 접두부 자동 재사용 | RAM 최대 24시간의 최선 노력 방식. Gemini 4는 생성 시점부터 최대 12시간의 영속 저장 계층도 사용 가능 | 작성일 기준 쓰기 할증·저장료 없음. [문서](https://aistudio.google.com/docs/caching) |
| Google 명시적 캐싱 | 이름 있는 캐시를 생성해 참조. 지원되는 Gemini 3·2.5 모델에 적용 | 기본 1시간. TTL 또는 만료 시각 설정 가능 | 캐시 입력료와 저장료 부과. Gemini 4는 명시적 캐싱 미지원. [문서](https://aistudio.google.com/docs/caching?generate-content=true) |
| DeepSeek | 디스크에 저장된 접두부 단위를 자동 재사용 | 최선 노력 방식. 미사용 캐시는 보통 수 시간~수일 안에 정리 | 적중·미적중 단가가 다르며 보장된 보관 시간은 없음. [문서](https://api-docs.deepseek.com/guides/kv_cache/) |

OpenAI의 새 모델에서는 경계 위치도 확인해야 한다. 요청마다 뒷부분이 달라지면 공통 접두부 끝에 명시적 경계를 둔다. 첫 요청 전체 뒤에 생긴 자동 경계만으로는 더 짧은 공통 부분을 재사용하지 못할 수 있다. **GPT-6.2 이상**에서 반복 지침은 첫 `developer` 메시지에 넣는다. 최상위 `instructions`는 입력 뒤에 붙고 매번 일반 입력으로 과금된다. [모델별 경계 규칙](https://developers.openai.com/api/docs/guides/prompt-caching)

Google 암시적 캐싱은 Gemini 4·3에서 **입력 4,096토큰 이상**을 요구한다. Gemini 4는 후속 턴에 추가된 내용이 **2,050토큰 미만**이면 이전 턴 끝의 **2,050토큰**을 일반 입력 요금으로 다시 처리한다. 기존 이력이 같아도 전부 캐시 단가가 적용되지는 않는다.

또한 Google은 **2027년 1월 12일**부터 Gemini 4 캐시 쓰기에 **1.25배 요금**과 기본 최소 **5분**의 할인 유효기간을 적용한다고 예고했다. 이 변경은 이번 영수증에서 제외했다. [Google 캐싱 문서](https://aistudio.google.com/docs/caching)

DeepSeek는 이미 디스크에 저장된 접두부 단위와 완전히 일치해야 적중한다. `A+B` 다음에 `A+C`를 보내면 공통 부분 `A`가 그때 별도 단위로 저장되고, 후속 `A+D`에서 재사용될 수 있다. 캐시 구성에는 수 초가 걸린다. 동시에 들어오는 최초 요청들이 모두 적중한다고 예산을 잡으면 안 된다. [DeepSeek 저장·적중 규칙](https://api-docs.deepseek.com/guides/kv_cache/)

## 에이전트 루프의 손익분기점

계산에 쓰는 변수는 다음과 같다.

- `P`: 고정 접두부 토큰 수.
- `D`: 호출마다 바뀌는 입력 토큰 수.
- `O`: 호출당 과금 대상 출력 토큰 수.
- `N`: 루프당 호출 횟수.
- `I`, `R`, `Q`: 백만 토큰당 일반 입력·캐시 읽기·출력 단가.
- `w`: 일반 입력 대비 캐시 쓰기 배율.

접두부를 처음 한 번 쓰고 이후 모든 호출에서 재사용하면 비용은 다음과 같다.

```text
C_uncached = N × ((P + D) × I + O × Q) / 1,000,000

C_cached = (
    P × w × I
    + (N - 1) × P × R
    + N × (D × I + O × Q)
) / 1,000,000

절감률 = 1 - C_cached / C_uncached
```

쓰기 이후 성공한 재사용 횟수를 `h`, 읽기 단가 비율을 `r = R/I`로 놓으면 손익분기 조건은 간단해진다.

```text
w + h × r < 1 + h

h > (w - 1) / (1 - r)
```

Sonnet 5.5는 `r = 0.05`다. 따라서 **5분 캐시는 재사용 1회**, **1시간 캐시는 재사용 2회**부터 일반 입력보다 저렴하다. 출력과 변경 입력 비용이 같다는 전제에서 접두부 과금만 비교한 결과다.

TTL은 실제 호출 간격에 맞춰 고른다. 매번 짧은 TTL 안에 재사용해 수명을 갱신할 수 있으면 쓰기 단가가 낮은 쪽이 유리하다. 긴 TTL의 가치는 도구 실행이나 대기 때문에 생기는 반복 쓰기를 막을 때 드러난다. 루프 전체 길이보다 **캐시 적중 사이의 간격**을 관측해야 한다.

여러 요청 중 접두부 접근의 적중 비율을 `f`라 하자. 미적중은 모두 캐시 쓰기로 과금한다고 가정하면 다음 조건에서 평균 접두부 비용이 일반 입력보다 낮아진다.

```text
f > (w - 1) / (w - r)
```

Sonnet 기준 임계치는 **5분 캐시 20.8%**, **1시간 캐시 51.3%**다. 이 수준을 넘으면 절감이 시작된다. 제목의 절감 범위에 도달하려면 훨씬 높은 재사용률이 필요하다.

## 코드로 영수증 재현하기

다음 코드는 Python에서 실행할 수 있으며 API를 호출하지 않는다.

```python
P, D, O = 80_000, 2_000, 1_000
N, loops = 20, 100
I, R, Q = 2.0, 0.10, 10.0

def cost(writes, reads, write_multiplier):
    assert writes + reads == N
    prefix = P * (writes * write_multiplier * I + reads * R)
    changing_and_output = N * (D * I + O * Q)
    return (prefix + changing_and_output) / 1_000_000

baseline = N * ((P + D) * I + O * Q) / 1_000_000
options = [
    ("Stable 5m", cost(1, 19, 1.25)),
    ("Stable 1h", cost(1, 19, 2.00)),
    ("Repeated expiry", cost(10, 10, 1.25)),
    ("Uncached", baseline),
]

for name, per_loop in options:
    monthly = per_loop * loops
    saving = 100 * (1 - per_loop / baseline)
    print(
        f"{name}: ${monthly:.2f}/mo; "
        f"${monthly * 12:.2f}/yr; saving {saving:.1f}%"
    )
```

대화 이력을 계속 추가해 컨텍스트가 커지는 구조에서는 고정 토큰 수 대신 요청별 실제 사용량을 합산한다.

```text
전체 토큰 비용 =
Σ[(일반 입력 토큰 × I
   + 캐시 쓰기 토큰 × 쓰기 단가
   + 캐시 읽기 토큰 × R
   + 과금 대상 출력 토큰 × Q) / 1,000,000]
+ 해당되는 캐시 저장료
```

같은 토큰을 일반 입력과 캐시 쓰기에 중복 계상하지 않는다. 쓰기 단가가 다른 TTL은 별도 항목으로 나눈다.

## 60~85% 절감이 성립하는 범위

안정적인 5분 캐시는 이 작업량에서 **루프당 입력 비용 $2.848**을 줄인다. 출력에는 계속 요금이 붙는다.

다른 조건을 그대로 두고 출력량만 바꾸면 다음과 같다.

| 호출당 과금 대상 출력 | 캐시 미사용 루프 비용 | 캐시 사용 루프 비용 | 절감률 |
|---:|---:|---:|---:|
| 500토큰 | $3.380 | $0.532 | 84.3% |
| 1,000토큰 | $3.480 | $0.632 | 81.8% |
| 6,500토큰 | $4.580 | $1.732 | 62.2% |

제목의 절감 범위는 이처럼 반복 입력 비중이 높은 운영 조건을 뜻한다. 출력이 많은 에이전트까지 같은 절감률을 보장하지는 않는다.

설정 시간 **45분은 작업 계획용 추정치**다. 고정 접두부 분리, 지원되는 캐시 설정, 과금 관측 항목 추가에 배정한다. 접두부 버전, 모델, 호출 간격, 쓰기·읽기 토큰, 일반 입력, 과금 대상 출력을 기록하고 제공사 사용량 기록과 대조한다.

모델을 바꿀 때는 [LLM API 가격 영수증](/ko/posts/llm-api-pricing-receipt-2026/)의 단가부터 갱신한다. 캐시 만료 뒤 다시 시작하는 작업은 [Next Session 인수인계](/go/buy-next-session/)로 결정 사항과 남은 행동을 짧게 남겨두면, 다음 세션에서 다시 읽혀야 할 컨텍스트를 줄일 수 있다.
