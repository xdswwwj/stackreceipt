---
title: "ElevenLabs vs HeyGen vs 로컬 음성·자막: AI 크리에이터 월 구독 비용 영수증"
slug: elevenlabs-vs-heygen-vs-local-tts-creator-ai-receipt
pillar: offline-workflows
date: "2026-12-25"
updated: "2026-12-25"
summary: "ElevenLabs 월 $6·$22 음성 요금제와 HeyGen 월 $29 아바타를 로컬 TTS·자막 편집과 비교합니다. 월 30편 제작, 편집기 $35.64 일시불, 전기료를 반영한 월 $3.07~$54.07 예산과 재생성 한도, 보정 시간에 따른 손익분기점을 계산합니다."
verdict: "로컬 편집, AI는 필요한 만큼"
verdict_tone: hybrid
verdict_detail: "작업 시간을 시급 $30으로 계산하면 로컬 음성 보정이 월 12분 더 걸릴 때 ElevenLabs Starter 대비 $6 절감 효과가 사라진다."
total_monthly: "$3.07 – $54.07/mo"
total_annual: "$36.84 – $648.84/yr"
setup_time: "60 min"
tags: ["elevenlabs", "heygen", "local-tts", "creator-costs"]
tool_slug: "shorts-saas-tco"
product_cta: "long2short-studio"
receipt:
  - label: "Long2Short 편집기; 제공된 가격 스냅샷"
    value: "$35.64 1회 결제"
  - label: "모든 구성에 공통 적용한 로컬 처리 전기료 가정"
    value: "$0.10/mo"
  - label: "ElevenLabs Starter; 선택형 음성 요금제"
    value: "$6/mo · 30,000크레딧"
  - label: "ElevenLabs Creator; 대안 음성 요금제"
    value: "$22/mo · 121,000크레딧"
  - label: "HeyGen Creator; 선택형 아바타 구독"
    value: "$29/mo · 600크레딧"
  - label: "유료 재생성을 포함한 월 내레이션 작업량"
    value: "쇼츠 30편 · 27,000자 · 33.75분"
chart:
  title: "로컬 편집을 포함한 크리에이터 월 예산"
  subtitle: "편집기 구매비와 가정 전기료를 포함한 12개월 예산의 월 환산액; 정상 갱신가·세전"
  unit: "$"
  bars:
    - label: "로컬 TTS"
      sub: "기존 컴퓨터 사용; 아바타 없음"
      value: 3.07
      display: "$3.07/mo"
      tone: best
    - label: "ElevenLabs Starter"
      sub: "음성 생성 + 로컬 편집"
      value: 9.07
      display: "$9.07/mo"
      tone: best
    - label: "ElevenLabs Creator"
      sub: "음성 한도 확대 + 로컬 편집"
      value: 25.07
      display: "$25.07/mo"
      tone: neutral
    - label: "HeyGen Creator"
      sub: "아바타 예산 하한 + 로컬 편집"
      value: 32.07
      display: "$32.07/mo"
      tone: warn
    - label: "양쪽 Creator 구독"
      sub: "ElevenLabs·HeyGen + 로컬 편집"
      value: 54.07
      display: "$54.07/mo"
      tone: high
faqs:
  - q: "ElevenLabs Starter로 이 글의 월 내레이션 작업량을 처리할 수 있나?"
    a: "웹 TTS의 글자당 1크레딧을 적용하면 가능하다. 대본 30편 × 600자 × 유료 재생성 계수 1.5 = 27,000크레딧으로, 월 30,000크레딧 중 3,000크레딧이 남는다. 다른 기능에서 쓰는 크레딧은 별도로 차감해야 한다."
  - q: "HeyGen Creator 월 $29면 아바타 쇼츠 30편 제작이 보장되나?"
    a: "보장되지 않는다. 월 600크레딧으로 재생성 포함 33.75분을 처리하려면 다른 사용 없이 평균 차감량이 분당 약 17.78크레딧 이하여야 한다. 실제 선택한 아바타 기능과 설정의 차감량을 확인해야 한다."
  - q: "로컬 TTS는 보정 시간이 얼마나 늘면 경제성이 사라지나?"
    a: "편집기와 전기료를 동일하게 두고 시급 $30을 적용하면, 월 추가 보정 12분에서 Starter 구독료 $6과 같아진다. Creator 구독료 $22에 대응하는 시간은 44분이다."
sources:
  - label: "ElevenLabs 공식 요금"
    url: "https://elevenlabs.io/pricing"
    checked: "2026-12-25"
  - label: "HeyGen 공식 요금"
    url: "https://www.heygen.com/pricing"
    checked: "2026-12-25"
  - label: "Piper 공식 엔진 저장소"
    url: "https://github.com/OHF-Voice/piper1-gpl"
    checked: "2026-12-25"
  - label: "Piper 공식 음성 라이선스 안내"
    url: "https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/LICENSING.md"
    checked: "2026-12-25"
  - label: "Piper 공식 상업적 사용 모델 안내"
    url: "https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/COMMERCIAL_USE.md"
    checked: "2026-12-25"
---

## 채널에 필요한 제작 기능부터 고른다

기존 영상에 내레이션과 자막을 얹는 유튜브 쇼츠·릴스라면 로컬 편집에 로컬 TTS 또는 소액 음성 구독을 결합하는 구성이 출발점이다. 합성 진행자가 화면에 등장해야 하는 포맷이라면 아바타 구독을 검토할 이유가 생긴다.

음성 합성은 내레이션을 만들고, 아바타 생성은 말하는 인물을 만든다. 편집기는 이 결과물에 원본 영상, 자막, 컷을 조합한다. 클라우드 편집을 데스크톱 프로그램으로 옮겨도 음성과 아바타 생성 기능은 각각 확보해야 한다.

이 글의 **월 환산 예산은 $3.07~$54.07**이다. 기존 컴퓨터에서 사용하는 소프트웨어와 전기료를 계산한 금액이며, 인건비·새 하드웨어·세금·추가 저장장치·구독 한도 초과 비용은 제외했다. 아바타가 포함된 구성은 실제 생성 차감량을 대조하기 전까지 **예산 하한**으로 읽어야 한다.

## 월 제작량과 재생성 예산을 먼저 고정한다

계산 기준은 **월 30편, 편당 45초**다. 완성 영상은 총 **22.5분**이다. 수정 과정에서 버리는 생성 결과에 **50%**의 여유를 배정하면 생성 작업량은 **33.75분**이 된다.

대본은 별도로 **편당 제출 문자 600자**를 가정한다. 같은 재생성 계수를 적용한 월 과금 대상은 **27,000자**다. 글자 수와 발화 시간은 독립적인 계획값이다. 실제로 해당 대본이 목표 길이에 들어가는지는 언어, 목소리, 낭독 속도에 맞춰 확인해야 한다.

모든 구성에는 같은 로컬 편집기 구매비를 넣었다. 제공된 StackReceipt의 **2026-12-18 가격 스냅샷**에서 Long2Short Studio는 **49,900원 일시불**이다. 스냅샷의 기준 환율인 **달러당 1,400원**으로 환산하고 반올림한 **$35.64**를 계산에 사용했다. 이 제품 가격은 제공 자료에 근거하며, 이 글에서 결제 페이지 가격을 독립적으로 재확인한 값은 아니다.

전기료는 **월 0.5kWh × $0.20/kWh = $0.10**으로 가정했다. 구독료 차이를 비교하기 위해 모든 구성에 동일하게 적용한 계획값이다. 실제 예산에는 컴퓨터의 추가 소비전력을 측정해 대입해야 한다.

설정 시간 **60분**도 설치, 음성 선택, 내보내기 확인에 배정한 계획값이다. 처리 성능이나 설치 시간을 측정한 벤치마크는 아니다.

## 월 구독 비용 영수증

구독료는 정상 월 갱신가를 적용했다. 첫 달 할인과 연간 선결제 할인은 제외했다. 아래의 ‘월 환산’은 편집기 구매비를 **12개월**에 나눠 넣은 값이므로 실제 매달 청구되는 금액과 다르다.

| 제작 구성 | SaaS 구독료/월 | 전기료/월 | 편집기 일시불 | 월 환산 예산 | 12개월 예산 |
|---|---:|---:|---:|---:|---:|
| 로컬 TTS + 로컬 편집 | $0 | $0.10 | $35.64 | $3.07 | $36.84 |
| ElevenLabs Starter + 로컬 편집 | $6 | $0.10 | $35.64 | $9.07 | $108.84 |
| ElevenLabs Creator + 로컬 편집 | $22 | $0.10 | $35.64 | $25.07 | $300.84 |
| HeyGen Creator + 로컬 편집 | $29 | $0.10 | $35.64 | $32.07 | $384.84 |
| ElevenLabs Creator + HeyGen Creator + 로컬 편집 | $51 | $0.10 | $35.64 | $54.07 | $648.84 |

ElevenLabs Starter는 **월 $6·30,000크레딧**, Creator는 **월 $22·121,000크레딧**이다. Starter에는 상업적 이용 라이선스가 포함되고, Creator에는 전문 음성 복제 기능이 추가된다. 웹 TTS는 **글자당 1크레딧** 기준이다. Starter와 Creator는 서로 대체하는 요금제다. [ElevenLabs 공식 요금](https://elevenlabs.io/pricing)

HeyGen Creator는 **월 $29·600크레딧**이며, 아바타와 음성 생성 기능, **1080p** 내보내기를 제공한다. 기능과 생성 설정에 따라 차감량이 달라진다. 자체 음성 기능이 있으므로 별도의 음성 구독을 더할 때는 필요한 음색이나 제작 기능이 무엇인지 먼저 정해야 한다. [HeyGen 공식 요금](https://www.heygen.com/pricing)

## 글자 크레딧과 영상 크레딧을 구분한다

이 시나리오에서 ElevenLabs 웹 TTS 사용량은 **27,000크레딧**이다. 다른 기능을 쓰지 않는다면 Starter에서 **3,000크레딧**이 남는다. 따라서 Creator는 이 작업량을 처리하기 위한 필수 업그레이드라기보다 추가 기능과 여유 한도를 구매하는 선택이다. 다른 제품 사용도 같은 크레딧 잔액을 소비한다. [ElevenLabs 과금 기준](https://elevenlabs.io/pricing)

여기서 재생성 여유는 **유료로 차감되는 추가 생성**을 뜻한다. 무료 재생성 조건이 적용되는 작업은 실제 차감량이 줄 수 있지만, 모든 수정에 무료 조건이 적용된다고 가정하지 않았다. [ElevenLabs 재생성 안내](https://elevenlabs.io/pricing)

HeyGen은 일반 영상 모델의 클립당 요금을 아바타 분량에 그대로 적용하면 안 된다. 배경 영상 생성과 말하는 진행자 생성은 서로 다른 기능이다. 월 **600크레딧**으로 **33.75분**을 처리하려면 다른 사용 없이 평균 차감량이 **분당 약 17.78크레딧 이하**여야 한다. 이 수치는 공식 아바타 단가가 아니라 예산에서 역산한 허용 상한이다. 선택한 기능의 생성 전 차감 표시를 확인해야 월 제작량 충족 여부를 판단할 수 있다. [HeyGen 크레딧 설명](https://www.heygen.com/pricing)

아래 코드는 외부 패키지 없이 Python에서 실행할 수 있다. 구독료와 전기료, 편집기 구매비를 바꾸면 같은 방식으로 예산을 다시 계산한다.

```python
from decimal import Decimal as D

months = D("12")
editor = D("35.64")
power = D("0.5") * D("0.20")

plans = {
    "Local TTS": D("0"),
    "ElevenLabs Starter": D("6"),
    "ElevenLabs Creator": D("22"),
    "HeyGen Creator": D("29"),
    "Both Creator plans": D("22") + D("29"),
}

for name, subscription in plans.items():
    annual = editor + months * (subscription + power)
    print(f"{name}: ${annual / months:.2f}/mo; ${annual:.2f}/yr")

characters = D("30") * D("600") * D("1.5")
minutes = D("30") * D("45") / D("60") * D("1.5")

print(f"Billable characters: {characters:.0f}")
print(f"Generated minutes: {minutes:.2f}")
print(f"HeyGen capacity ceiling: {D('600') / minutes:.2f} credits/min")

hourly_labor = D("30")
for fee in (D("6"), D("22")):
    cleanup_minutes = fee / hourly_labor * D("60")
    print(f"${fee:.0f} voice fee = {cleanup_minutes:.0f} cleanup minutes")
```

## 로컬 TTS는 구독료를 줄이고 관리 작업을 가져온다

[Piper](https://github.com/OHF-Voice/piper1-gpl)는 로컬 신경망 음성 합성 엔진의 예다. 필요한 프로그램과 음성 파일을 설치하면 호스팅 추론 구독 없이 로컬에서 합성할 수 있다. 처리 가능한 분량은 컴퓨터 성능, 선택한 모델, 허용 가능한 렌더링 시간에 좌우된다.

이 구조에서는 대본을 로컬에서 처리하고 필요한 부분을 다시 생성할 수 있다. 대신 발음 교정, 음성 선택, 실행 환경 유지, 결과 검수를 제작자가 맡는다. 월 현금 지출이 낮아도 채널이 요구하는 전달력에 맞추는 데 시간이 오래 걸리면 절감 효과는 줄어든다.

엔진과 음성 모델의 이용 조건도 따로 확인해야 한다. Piper 엔진의 라이선스가 모든 다운로드 음성의 권리를 보장하지는 않는다. 공식 안내는 각 음성의 `MODEL_CARD`뿐 아니라 미세조정에 사용한 기반 음성의 학습 이력까지 살펴보도록 설명한다. 모델 파일과 함께 해당 문서를 보관하는 편이 좋다. [Piper 음성 라이선스 안내](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/LICENSING.md)

수익화 영상이라면 공식 상업적 사용 안내와 실제 설치한 모델의 문서를 대조해야 한다. 프로젝트는 학습 이력 전체의 데이터 이용 조건을 구분하며, 음성 모델에 대한 권리를 직접 부여하지 않는다고 명시한다. 이름이 같은 파일이어도 내려받은 사본의 학습 이력이 같다고 단정할 수 없다. [Piper 상업적 사용 안내](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/COMMERCIAL_USE.md)

한국어 채널에서는 지원 언어도 구매 전 조건이다. 영어 샘플의 자연스러움만으로 한국어 발음, 영문 약어 혼용, 제품명 낭독 품질을 판단할 수 없다. 실제 사용할 대본으로 목소리를 확인해야 한다.

## 생성과 편집을 분리하면 수정 비용을 통제하기 쉽다

대본, 내레이션, 원본 영상, 자막, 편집 프로젝트를 로컬에 보관하고 대본 검수를 마친 뒤 음성이나 진행자를 생성한다. 승인한 결과물을 편집기로 가져와 컷과 자막을 조합하는 순서다.

이 순서는 유료 재생성을 유발하는 수정을 줄이는 데 도움이 된다. 음성이 정확하다면 자막 오탈자는 편집 단계에서 고칠 수 있다. 발화 내용이 바뀌면 음성을 새로 만들고, 해당 구간의 아바타도 다시 생성해야 할 수 있다.

이중 언어 자막은 음성 품질과 별도로 인코딩과 타이밍을 점검해야 한다. 파일 전달과 한글 표시 문제는 [SRT 한글 인코딩·이중 언어 쇼츠 워크플로](/ko/posts/srt-subtitle-hangul-encoding-bilingual-shorts-workflow/)에서 이어서 확인할 수 있다.

이 영수증의 로컬 편집기 구매 항목은 [Long2Short Studio](/go/buy-long2short/)다. TTS와 아바타 생성은 각각 별도 구성 요소로 계산했으며, 편집기 구매에 해당 엔진이 포함된다고 가정하지 않았다.

## 음성 구독의 손익분기점은 보정 시간이다

작업 시간의 가치를 **시급 $30**으로 잡으면 추가 작업 **1분은 $0.50**다. 로컬 TTS 보정이 Starter보다 월 **12분** 더 걸리면 **$6**의 구독료 절감 효과가 사라진다. Creator의 **$22**에 대응하는 시간은 월 **44분**이다. 공통 편집기와 전기료를 동일하게 둔 비교다.

이 기준은 로컬 작업에 추가로 드는 시간을 비교한다. 전체 검수 시간이 아니라, 같은 납품 품질에 도달하기 위해 구독형 음성보다 얼마나 더 보정해야 하는지를 기록해야 한다.

이용 조건을 확인한 로컬 음성이 적은 수정으로 채널 기준을 충족하면 로컬 TTS를 선택할 근거가 충분하다. 호스팅 음성이 보정 시간을 줄여 준다면 Starter를 검토하고, 필요한 기능이나 추가 한도가 있을 때 Creator로 올린다.

HeyGen은 완성 영상에 합성 진행자가 필요한 경우에 선택하고, 실제 크레딧 차감량으로 제작량을 검증한다. 양쪽 Creator를 함께 쓰는 구성은 필요한 음성과 아바타 조합이 확인됐을 때 채택한다. 이 경우 공통 편집비와 전기료를 더하기 전부터 구독료가 **월 $51**이며, 이 글의 기준으로 월 환산 예산은 **$54.07**이다.
