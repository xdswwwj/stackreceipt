---
title: "LLM API 가격 영수증 (2026년 12월): Claude 5.5 vs Gemini 4 vs GPT-5 vs DeepSeek V4"
slug: llm-api-pricing-receipt-2026
pillar: ai-coding-economics
date: "2026-12-18"
updated: "2026-12-18"
summary: "Anthropic·Google·OpenAI·DeepSeek 공식 토큰 단가를 실사용 에이전트 기준으로 계산하고, 프롬프트 캐싱과 혼합 라우팅으로 월 비용을 65% 이상 줄이는 법을 정리합니다."
verdict: "라우팅 + 캐싱"
verdict_tone: save
verdict_detail: "분류·추출은 Haiku 5.5 / DeepSeek V4.1 Flash로 돌리고, 시스템 프롬프트 70% 이상을 캐시 고정한 뒤에만 상위 모델을 호출하세요."
total_monthly: "$3.02 ~ $117.18/월"
total_annual: "연 5만 ~ 197만 원"
setup_time: "20분"
tags: ["llm-가격", "claude", "gemini", "openai", "deepseek", "프롬프트-캐싱"]
tool_slug: llm-cost-calculator
product_cta: next-session
receipt:
  - label: "기준 워크로드"
    value: "일 150회 · 입력 6k / 출력 900"
  - label: "Claude Haiku 5.5 (캐시 70%)"
    value: "$3.02/월 (약 4,200원)"
  - label: "DeepSeek V4.1 Flash 심야 (캐시 70%)"
    value: "$3.70/월 (약 5,200원)"
  - label: "Gemini 3.8 Flash (캐시 70%)"
    value: "$22.68/월 (약 31,800원)"
  - label: "Claude Sonnet 5.5 (캐시 70%)"
    value: "$58.59/월 (약 82,000원)"
  - label: "Claude Sonnet 5.5 (캐시 0%)"
    value: "$94.50/월 (약 132,300원)"
  - label: "Opus 5.5 / Gemini 4 Carbon (캐시 70%)"
    value: "$117.18/월 (약 164,100원)"
chart:
  title: "일 150회 호출 시 월간 API 청구액 비교 (입력 6,000 / 출력 900, 캐시 적중률 70%)"
  subtitle: "월 입력 2,700만 토큰 + 출력 405만 토큰 기준 · 2026년 12월 공식 요금표"
  unit: "$"
  bars:
    - label: "Claude Haiku 5.5"
      sub: "입력 $0.10 / 캐시 $0.01 / 출력 $0.50"
      value: 3.02
      display: "$3.02/월"
      tone: best
    - label: "DeepSeek V4.1 Flash (심야)"
      sub: "입력 $0.15 / 캐시 $0.003 / 출력 $0.60"
      value: 3.70
      display: "$3.70/월"
      tone: best
    - label: "Gemini 3.8 Flash"
      sub: "입력 $0.75 / 캐시 $0.075 / 출력 $3.75"
      value: 22.68
      display: "$22.68/월"
      tone: best
    - label: "Claude Sonnet 5.5 (캐시 70%)"
      sub: "입력 $2.00 / 캐시 $0.10 / 출력 $10.00"
      value: 58.59
      display: "$58.59/월"
      tone: warn
    - label: "Claude Sonnet 5.5 (캐시 없음)"
      sub: "프롬프트 앞부분 미고정 시 +$35.91 추가"
      value: 94.50
      display: "$94.50/월"
      tone: high
    - label: "Opus 5.5 / Gemini 4 Carbon"
      sub: "입력 $4.00 / 캐시 $0.20 / 출력 $20.00"
      value: 117.18
      display: "$117.18/월"
      tone: high
faqs:
  - q: "모델을 낮추는 것보다 프롬프트 캐싱이 비용 절감 효과가 큰 이유는 무엇인가요?"
    a: "에이전트와 코딩 워크플로우는 전체 토큰의 80~90%가 반복 전송되는 입력 컨텍스트(시스템 지침·도구 정의·코드 발췌)입니다. 캐시가 적중하면 Sonnet 5.5 입력 단가가 $2.00에서 $0.10으로 95% 내려가 품질 손실 없이 월 $94.50이 $58.59로 줄어듭니다."
  - q: "Batch API 50% 할인은 어떤 작업에 적용해야 하나요?"
    a: "최대 24시간 비동기 처리를 허용할 수 있는 야간 문서 검수, 대량 번역, 데이터 태깅, 회귀 평가 작업에 적합합니다. 실시간 채팅이나 인터랙티브 코딩에는 쓸 수 없습니다."
  - q: "개인 개발자는 어느 시점부터 API 종량제 대신 월 구독을 쓰는 게 유리한가요?"
    a: "대화형 코딩에 드는 상위 모델 API 비용이 월 $20를 넘는다면 Claude Pro($20)나 ChatGPT Plus($20), 매일 대량으로 돌린다면 $100 티어 구독이 동일 토큰 대비 훨씬 저렴합니다."
sources:
  - label: "Anthropic Claude API 공식 요금표"
    url: "https://platform.claude.com/docs/en/about-claude/pricing"
    checked: "2026-12-18"
  - label: "Google Gemini API 공식 요금표"
    url: "https://aistudio.google.com/docs/pricing"
    checked: "2026-12-18"
  - label: "OpenAI API 공식 요금표"
    url: "https://openai.com/api/pricing/"
    checked: "2026-12-18"
  - label: "DeepSeek API 공식 요금표"
    url: "https://api-docs.deepseek.com/quick_start/pricing/"
    checked: "2026-12-18"
---

## 100만 토큰 단가표만 보면 실제 청구서를 틀리는 이유

공식 가격표의 "1M 토큰당 $X" 숫자만 보고 예산을 잡으면 실제 월말 청구서와 크게 어긋납니다. 실무 자동화 에이전트와 코딩 파이프라인은 입력과 출력 비율이 1:1이 아닙니다. 시스템 지침, 도구 스키마, 참조 문서를 합쳐 **호출당 5,000~20,000 입력 토큰**을 보내고 **400~1,200 출력 토큰**을 받습니다.

출력 단가는 입력보다 **4~8배 비싸고**, 반대로 프롬프트 캐시 적중 입력은 **90~98% 저렴**합니다. 같은 모델을 같은 횟수만큼 호출해도 프롬프트 구조에 따라 월 청구액이 3배 이상 벌어집니다.

## 2026년 12월 공식 API 단가표 (100만 토큰 기준 USD)

모든 수치는 2026년 12월 18일 확인한 각 공급자 공식 요금 문서 기준입니다.

| 공급자 · 모델 | 등급 | 일반 입력 | 캐시 입력 | 출력 | Batch 할인 | 공식 문서 |
| --- | --- | --- | --- | --- | --- | --- |
| **Claude Haiku 5.5** | 경량 | $0.10 | $0.01 | $0.50 | 50% | [Anthropic 요금](/go/claude-pricing/) |
| **Claude Sonnet 5.5** | 균형 | $2.00 | $0.10 | $10.00 | 50% | [Anthropic 요금](/go/claude-pricing/) |
| **Claude Opus 5.5** | 최상위 | $4.00 | $0.20 | $20.00 | 50% | [Anthropic 요금](/go/claude-pricing/) |
| **Gemini 3.1 Flash-Lite** | 경량 | $0.25 | $0.025 | $1.50 | 50% | [Google AI Studio](/go/gemini-pricing/) |
| **Gemini 3.8 Flash** | 균형 | $0.75 | $0.075 | $3.75 | 50% | [Google AI Studio](/go/gemini-pricing/) |
| **Gemini 4 Hydrogen** | 균형 | $1.50 | $0.15 | $7.50 | 50% | [Google AI Studio](/go/gemini-pricing/) |
| **Gemini 4 Carbon** | 최상위 | $4.00 | $0.20 | $20.00 | 50% | [Google AI Studio](/go/gemini-pricing/) |
| **GPT-5 (기본)** | 균형 | $1.25 | $0.125 | $10.00 | 50% | [OpenAI 요금](/go/openai-pricing/) |
| **GPT-5 Pro** | 최상위 | $2.50 | $0.25 | $15.00 | 50% | [OpenAI 요금](/go/openai-pricing/) |
| **DeepSeek V4.1 Flash (주간)** | 경량 | $0.30 | $0.006 | $1.20 | 50% | [DeepSeek 요금](/go/deepseek-pricing/) |
| **DeepSeek V4.1 Flash (심야)** | 경량 | $0.15 | $0.003 | $0.60 | 심야 50% | [DeepSeek 요금](/go/deepseek-pricing/) |
| **DeepSeek V4 Pro (주간)** | 균형 | $1.32 | $0.044 | $3.96 | 50% | [DeepSeek 요금](/go/deepseek-pricing/) |

## 실사용 기준 월간 청구서 계산

1인 빌더가 자동화 에이전트를 **하루 150회**(월 4,500회), 호출당 **입력 6,000토큰**(월 2,700만)·**출력 900토큰**(월 405만)으로 돌린다고 가정합니다.

프롬프트 캐시 적중률 **70%**(신규 입력 8.1M + 캐시 입력 18.9M)일 때:

- **Claude Haiku 5.5**: `(8.1 × $0.10) + (18.9 × $0.01) + (4.05 × $0.50)` = **$3.02/월**
- **DeepSeek V4.1 Flash (심야)**: `(8.1 × $0.15) + (18.9 × $0.003) + (4.05 × $0.60)` = **$3.70/월**
- **Gemini 3.8 Flash**: `(8.1 × $0.75) + (18.9 × $0.075) + (4.05 × $3.75)` = **$22.68/월**
- **Claude Sonnet 5.5 (캐시 70%)**: `(8.1 × $2.00) + (18.9 × $0.10) + (4.05 × $10.00)` = **$58.59/월**
- **Claude Sonnet 5.5 (캐시 0%)**: `(27.0 × $2.00) + (4.05 × $10.00)` = **$94.50/월**
- **Claude Opus 5.5 / Gemini 4 Carbon (캐시 70%)**: `(8.1 × $4.00) + (18.9 × $0.20) + (4.05 × $20.00)` = **$117.18/월**

계산에서 바로 드러나는 핵심은 두 가지입니다.

1. **캐시가 붙으면 비용의 약 70%는 출력 토큰이 차지합니다.** Sonnet 5.5 기준 $58.59 중 출력이 $40.50입니다. 장황한 서론·반복 요약을 줄이는 프롬프트가 입력 압축보다 돈을 더 아낍니다.
2. **시스템 프롬프트 첫 줄에 현재 시각을 넣으면 캐시가 통째로 깨집니다.** 매 호출마다 prefix가 달라져 Sonnet 5.5 기준 **매달 $35.91(약 5만 원)을 조용히 더 내게 됩니다.**

## 혼합 라우팅으로 에이전트 비용 70% 줄이기

모든 호출을 상위 모델 하나로 보내지 말고, 작업 성격별로 모델을 나누는 것이 가장 안전합니다.

```python
# 프레임워크 없이 쓰는 최소 모델 라우터 패턴
def select_model(task_kind: str) -> str:
    if task_kind in {"classify", "extract_json", "lint_check", "summarize_diff"}:
        return "claude-haiku-5-5"      # 1M당 $0.10 / $0.50
    if task_kind in {"draft_article", "refactor_module", "write_tests"}:
        return "claude-sonnet-5-5"     # 1M당 $2.00 / $10.00
    return "claude-opus-5-5"           # 아키텍처·최종 감사에만 승격
```

전체의 **70%를 Haiku 5.5**($2.11), **25%를 Sonnet 5.5**($14.65), **5%만 Opus 5.5**($5.86)로 배분하면 월 총액이 **$117.18 → $22.62(약 31,700원)**로 내려갑니다.

## 배포 전 점검할 API 과금 함정 4가지

1. **시스템 프롬프트 상단의 동적 값**: 현재 시각·세션 ID·요청 번호는 프롬프트 맨 뒤나 최신 사용자 메시지로 내려야 앞부분 캐시가 유지됩니다.
2. **JSON 파싱 실패 시 무제한 재시도**: 깨진 JSON을 최상위 모델로 5회 재시도하면 출력 비용이 5배 뜁니다. 재시도는 1회로 제한하고 수리 단계는 경량 모델로 내리세요.
3. **야간 배치 작업의 정가 호출**: 일일 보고서·번역·색인 검증처럼 즉각 응답이 필요 없는 작업은 Batch API(50% 할인)나 DeepSeek 심야 시간대를 쓰면 품질 손실 없이 절반이 됩니다.
4. **대화형 코딩에 API 종량제 직결**: IDE·CLI 코딩을 API 키로 직접 쓰면 월 수천만 토큰이 금방 나갑니다. 월 고정 구독과 손익분기는 [AI 코딩 구독 비용 영수증](/ko/posts/ai-coding-subscriptions-cost-breakdown/)에서 확인하세요.

## 내 워크로드로 직접 계산해 보기

아래 계산기에서 일일 요청 수, 토큰 길이, 캐시 적중률을 움직여 원화(KRW)·달러(USD) 영수증을 바로 확인하세요.
