---
title: "프리미어·캡컷 SRT 한글 깨짐(UTF-8 BOM) 해결과 월 구독 0원 한영 쇼츠 자막 워크플로우"
slug: srt-subtitle-hangul-encoding-bilingual-shorts-workflow
pillar: offline-workflows
date: "2026-12-18"
updated: "2026-12-18"
summary: "프리미어·캡컷·다빈치의 SRT 한글 깨짐을 UTF-8과 BOM으로 진단하고, 겹침·400ms 미만 자막을 로컬 코드로 검사한다. 12개월 구독료 $239.88~$348과 49,900원 일회 결제를 비교해 월 구독 0원 한영 쇼츠 작업의 조건을 정리했다."
verdict: "반복 편집은 로컬"
verdict_tone: save
verdict_detail: "환율 1달러당 1,400원에서 필요한 편집을 로컬로 처리할 수 있다면, 49,900원은 CapCut 월 $19.99를 두 번 낸 55,972원보다 적다."
total_monthly: "$0 – $29/mo"
total_annual: "$35.64 – $348/yr"
setup_time: "20 min"
tags: ["srt", "hangul", "bilingual-subtitles", "offline-shorts"]
tool_slug: "srt-bilingual-checker"
product_cta: "long2short-studio"
receipt:
  - label: "Long2Short Studio: 기준 구매비"
    value: "49,900원 1회 ≈ $35.64; 월 $0"
  - label: "OpusClip Pro: 월 결제 기준"
    value: "$29/월 × 12 = $348"
  - label: "CapCut Pro: 월 결제 기준"
    value: "$19.99/월 × 12 = $239.88"
  - label: "Vrew: 제공 기준표의 중간 예산 시나리오"
    value: "$24/월 × 12 = $288; 현행 요금제 견적 아님"
  - label: "로컬 SRT 검사 스크립트"
    value: "소프트웨어 구독료 $0; 네트워크 호출 없음"
  - label: "타이밍 검수 통과 기준"
    value: "의도하지 않은 겹침 0건; 400ms 미만 자막 0건"
chart:
  title: "12개월 소프트웨어 지출"
  subtitle: "제공 가격 기준표의 월 결제 구독료와 로컬 구매비 비교. 환율 1달러당 1,400원, Vrew는 예산 시나리오."
  unit: "$"
  bars:
    - label: "Long2Short Studio"
      sub: "기준 구매비 1회"
      value: 35.64
      display: "$35.64 1회"
      tone: best
    - label: "CapCut Pro"
      sub: "월 $19.99 기준"
      value: 239.88
      display: "$239.88/12개월"
      tone: warn
    - label: "Vrew 예산"
      sub: "월 $24 가정; 현행 요금제 아님"
      value: 288
      display: "$288/12개월"
      tone: neutral
    - label: "OpusClip Pro"
      sub: "월 $29 기준"
      value: 348
      display: "$348/12개월"
      tone: high
faqs:
  - q: "한글 SRT에는 반드시 UTF-8 BOM이 있어야 하나?"
    a: "아니다. BOM은 EF BB BF라는 선택적 3바이트 서명이다. 가져오기 도구가 이 힌트를 필요로 할 때 사용한다. CapCut의 자막 내보내기 문제 해결 문서는 오히려 BOM 없는 UTF-8을 권장한다."
  - q: "정확히 400ms인 자막도 짧은 노출 경고에 걸리나?"
    a: "아니다. 경고 조건은 0 < 표시 시간 < 400ms다. 정확히 400ms는 이 기준을 통과하지만, 한영 자막을 읽을 시간이 충분한지는 별도로 확인해야 한다."
  - q: "49,900원 구매비는 언제 CapCut 월 결제보다 적어지나?"
    a: "환율 1달러당 1,400원에서 월 $19.99를 두 번 내면 $39.98, 즉 55,972원이다. 필요한 기능을 로컬로 처리할 수 있다는 조건에서 소프트웨어 비용을 비교한 결과다."
sources:
  - label: "Unicode: UTF 인코딩과 BOM FAQ"
    url: "https://www.unicode.org/faq/utf_bom.html"
    checked: "2026-12-18"
  - label: "Adobe: 외부 서비스의 자막 파일 가져오기"
    url: "https://helpx.adobe.com/ca/premiere/desktop/add-text-images/insert-captions/import-caption-file-from-third-party-service.html"
    checked: "2026-12-18"
  - label: "CapCut: 자막 가져오기"
    url: "https://www.capcut.com/help/how-to-import-subtitles"
    checked: "2026-12-18"
  - label: "CapCut: 자막 내보내기 문제 해결"
    url: "https://www.capcut.com/help/captions-fail-to-export"
    checked: "2026-12-18"
  - label: "Blackmagic Design: DaVinci Resolve 19 신기능 가이드"
    url: "https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_19_New_Features_Guide.pdf"
    checked: "2026-12-18"
  - label: "OpusClip: 공식 요금표"
    url: "https://www.opus.pro/pricing"
    checked: "2026-12-18"
  - label: "CapCut: 공식 요금표와 최종 결제 가격 안내"
    url: "https://www.capcut.com/pricing"
    checked: "2026-12-18"
  - label: "Vrew: 2026년 12월 요금제 변경 공식 공지"
    url: "https://docs.channel.io/vrew-us/en/articles/Upcoming-changes-to-Vrew-Plans-and-Refund-Policy-on-December-1-2026-8b575244"
    checked: "2026-12-18"
---

## 한글 깨짐은 타임라인보다 디코딩부터 확인한다

SRT를 가져왔는데 한글만 깨진다면 먼저 파일의 문자 인코딩을 확인해야 한다. 가져오기 도구가 인코딩을 잘못 추정하는 환경에서는 UTF-8 BOM이 도움이 될 수 있다. 다만 **BOM 없는 UTF-8도 정상적인 UTF-8**이다. 프리미어·캡컷·다빈치 리졸브가 모두 한글 SRT에 BOM을 요구한다는 근거는 확인되지 않는다.

복구 순서는 원본 보존, 올바른 디코딩, 자막 구조와 타이밍 검사, 대상 앱에 맞는 인코딩으로 저장이다. 아래 검사 코드는 구독이나 네트워크 연결 없이 실행한다. 로컬 편집 프로그램을 구매한다면 별도의 초기 비용이 든다.

설정 시간 **20분**은 스크립트 준비와 가져오기 확인을 위한 계획값이다. 실측 작업 시간이나 완료 보장은 아니다.

## 영어는 멀쩡한데 한글만 깨지는 이유

SRT는 자막 번호, 타임코드, 본문을 담는 텍스트 파일이다. `.srt` 확장자만으로 문자 인코딩을 알 수 없으며, 인코딩 선언이 모든 가져오기 도구에서 일관되게 처리되지도 않는다.

영문 ASCII 문자와 숫자, 타임코드의 구두점은 UTF-8과 여러 기존 인코딩에서 같은 바이트로 표현된다. 한글은 그렇지 않다. 그래서 앱이 타임코드는 정상적으로 읽으면서 대사만 엉뚱한 문자로 표시할 수 있다.

UTF-8 BOM은 파일 앞에 붙는 `EF BB BF`라는 **3바이트 서명**이다. UTF-8임을 알리는 힌트이며 바이트 순서를 바꾸지 않는다. 이 서명을 인식하는 수신 프로그램도 있고, 예상하지 않는 프로그램도 있다. [Unicode BOM FAQ](https://www.unicode.org/faq/utf_bom.html)

증상에 따라 조치도 달라진다.

| 증상 | 먼저 의심할 원인 | 조치 |
|---|---|---|
| 한글이 엉뚱한 문자로 바뀜 | 잘못된 디코딩 또는 깨진 상태로 재저장 | 원본 바이트를 확보하고 확인된 원본 인코딩으로 읽기 |
| 한글 위치에 빈 사각형이 보임 | 글꼴의 한글 글리프 부족 또는 렌더링 문제 | 한글을 지원하는 글꼴로 바꾸고 출력 확인 |
| 텍스트가 나오기 전에 가져오기 실패 | 자막 구문·인코딩·가져오기 도구 문제 | 구조 검사 후 최소 예제로 확인 |
| 글자는 정상인데 영상과 어긋남 | 타임코드 기준점 또는 편집본 불일치 | 원본 클립 기준인지 시퀀스 기준인지 확인 |

이미 물음표로 대체되어 저장된 글자는 BOM을 붙여도 복구되지 않는다. 디코딩 오류를 무시하거나 대체 문자로 넘기는 옵션도 피한다. 복구에 필요한 바이트 정보를 잃을 수 있기 때문이다.

## 프리미어·캡컷·다빈치는 각각 확인한다

**프리미어:** Adobe는 SRT를 일반 미디어처럼 프로젝트로 가져온 뒤 시퀀스에 놓으면 자막 트랙이 생성된다고 설명한다. 해당 문서에는 BOM이 필수라는 조건이 없다. 정상 UTF-8 파일이 깨질 때 BOM 사본을 호환성 대안으로 시험하고, 성공한 앱 버전과 운영체제를 기록한다. [Adobe 자막 가져오기 안내](https://helpx.adobe.com/ca/premiere/desktop/add-text-images/insert-captions/import-caption-file-from-third-party-service.html)

**캡컷:** 가져오기 문서는 UTF-8을 지정한다. 별도의 자막 내보내기 문제 해결 문서는 인코딩 오류에 **BOM 없는 UTF-8**을 권장한다. 따라서 “캡컷 한글 깨짐은 무조건 BOM 추가”라는 처방은 맞지 않는다. 앱 사이에서 파일을 옮긴다면 BOM 유무가 다른 사본을 보관해 대상 작업에서 확인한다. [CapCut 가져오기 안내](https://www.capcut.com/help/how-to-import-subtitles), [내보내기 문제 해결](https://www.capcut.com/help/captions-fail-to-export)

**다빈치 리졸브:** Blackmagic의 가이드는 SRT를 이용한 전사 텍스트 입출력을 설명하면서 대상 클립과 파일의 타임코드가 맞아야 한다고 명시한다. 이 문서에서도 한글에 BOM이 필수라는 조건은 확인되지 않는다. 문자 디코딩과 시간 기준점은 따로 점검한다. [DaVinci Resolve 19 공식 가이드](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_19_New_Features_Guide.pdf)

인코딩을 바꿀 때는 타임코드를 유지한다. 시간을 바꾸는 작업은 음성·영상에 근거한 편집 판단으로 진행한다.

## 한영 자막은 같은 큐 안에 넣는다

여기서 큐는 시작·종료 시각과 본문을 묶은 자막 단위다. 한영 합본 마스터는 같은 큐 안에서 한국어와 영어를 줄바꿈으로 나누면 관리하기 쉽다.

```srt
1
00:00:01,000 --> 00:00:02,600
설정을 저장하세요.
Save your settings.

2
00:00:02,600 --> 00:00:04,200
자막을 다시 가져오세요.
Import the subtitles again.
```

각 큐의 표시 시간은 **1,600ms**다. 앞 큐의 종료 시각과 뒤 큐의 시작 시각이 같으므로 겹침은 **0ms**다.

언어별로 동일 시간의 큐를 중복 생성하지 않아도 두 언어가 함께 움직인다. 시청자가 언어를 선택하는 납품 방식이라면 언어별 마스터도 별도로 유지한다.

SRT는 주로 텍스트와 시간을 전달한다. 글꼴, 줄바꿈 결과, 위치, 애니메이션은 대상 프로젝트와 출력 영상에서 확인해야 한다. 편집 화면의 모양이 SRT에 그대로 보존된다고 가정하면 안 된다.

## 겹침과 400ms 미만 노출을 수식으로 검사한다

타임코드를 정수 밀리초로 바꾸면 경계 조건을 명확하게 정의할 수 있다.

```text
t_ms = ((시 × 60 + 분) × 60 + 초) × 1000 + 밀리초

표시시간_i = 종료_i - 시작_i

겹침(i, j) =
    max(0, min(종료_i, 종료_j) - max(시작_i, 시작_j))

잘못된_길이 = 표시시간_i <= 0
짧은_노출_경고 = 0 < 표시시간_i < 400
```

검사에서는 시작을 포함하고 종료를 제외하는 반열린 구간 `[시작, 종료)`를 쓴다. 앞 자막이 끝나는 순간 다음 자막이 시작하면 겹침으로 세지 않는다.

예를 들어 `[1000, 2500)`과 `[2400, 3000)`의 겹침은 **100ms**다.

```text
min(2500, 3000) - max(1000, 2400)
= 2500 - 2400
= 100ms
```

바로 앞 큐만 비교하면 긴 자막이 여러 짧은 자막을 가로지르는 문제를 놓칠 수 있다. 시작 시각순으로 검사하되 아직 끝나지 않은 이전 큐를 모두 비교해야 한다.

**400ms는 이 글에서 정한 편집 경고 기준**이다. 보편적인 접근성 표준이나 가독성 보장은 아니다. **399ms**는 경고 대상이고 **400ms**는 이 기준을 통과한다. 한영 합본은 읽을 내용이 늘어나므로 전체 문장과 실제 화면의 줄바꿈을 함께 본다.

짧은 큐를 일괄 연장하는 방식은 피한다. 다음 자막과 겹치거나 대사가 화면 전환을 넘어갈 수 있다. 음성과 화면을 보면서 병합, 문장 축약, 시간 조정을 선택한다.

## 로컬 코드로 검사하고 BOM 유무를 선택한다

아래 내용을 `srt_qa.py`로 저장한다. Python 표준 라이브러리만 사용하며, BOM이 있거나 없는 UTF-8을 읽는다. 원본 인코딩이 CP949로 확인된 파일도 명시적으로 변환할 수 있다.

잘못된 구조, 시간 경고, 원본 경로 덮어쓰기를 거부한다. 출력 파일이 이미 있어도 덮어쓰지 않는다. 겹침은 모두 중단 사유로 처리하므로, 의도적인 동시 자막은 별도 트랙 구성과 납품 기준에 맞춰 검토한다.

```python
import argparse
import re
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("input", type=Path)
parser.add_argument("output", type=Path)
parser.add_argument("--encoding", choices=["utf-8-sig", "cp949"],
                    default="utf-8-sig")
parser.add_argument("--bom", action="store_true")
args = parser.parse_args()

if args.input.resolve() == args.output.resolve():
    raise SystemExit("출력 경로는 원본과 달라야 합니다.")

# 디코딩 오류를 무시하거나 대체하지 않는다.
text = args.input.read_bytes().decode(args.encoding)
text = text.replace("\r\n", "\n").replace("\r", "\n").strip()
if not text:
    raise SystemExit("빈 SRT입니다.")
if "\ufffd" in text or "\ufeff" in text:
    raise SystemExit("대체 문자 또는 본문 내부 BOM: 원본을 확인하세요.")

stamp = r"\d{2,}:[0-5]\d:[0-5]\d,\d{3}"
timing = re.compile(rf"({stamp}) --> ({stamp})")

def ms(value):
    h, m, s, milli = map(int, re.split(r"[:,]", value))
    return ((h * 60 + m) * 60 + s) * 1000 + milli

cues = []
issues = []
for expected, block in enumerate(re.split(r"\n[ \t]*\n", text), 1):
    lines = block.splitlines()
    if len(lines) < 3 or lines[0] != str(expected):
        raise SystemExit(f"큐 {expected}: 구조 또는 연속 번호 오류")
    match = timing.fullmatch(lines[1])
    if not match or not any(line.strip() for line in lines[2:]):
        raise SystemExit(f"큐 {expected}: 타임코드 오류 또는 빈 본문")
    start, end = map(ms, match.groups())
    duration = end - start
    if duration <= 0:
        issues.append(f"큐 {expected}: 표시 시간 {duration}ms")
    elif duration < 400:
        issues.append(f"큐 {expected}: 짧은 노출 {duration}ms")
    cues.append((start, end, expected, lines[2:]))

if any(b[0] < a[0] for a, b in zip(cues, cues[1:])):
    issues.append("원본 큐가 시작 시각순으로 정렬되지 않았습니다.")

active = []
for start, end, number, body in sorted(cues):
    active = [cue for cue in active if cue[1] > start]
    if end > start:
        for old_start, old_end, old_number, _ in active:
            overlap = min(old_end, end) - max(old_start, start)
            if overlap > 0:
                issues.append(
                    f"큐 {old_number}/{number}: 겹침 {overlap}ms"
                )
        active.append((start, end, number, body))

if issues:
    print("\n".join(issues))
    raise SystemExit(1)

output_encoding = "utf-8-sig" if args.bom else "utf-8"
with args.output.open("x", encoding=output_encoding, newline="\n") as handle:
    handle.write(text + "\n")
print(f"PASS: {len(cues)}개 큐; {output_encoding} 저장 완료")
```

필요한 출력 형식에 맞춰 실행한다.

```bash
# BOM 없는 UTF-8
python3 srt_qa.py bilingual.srt bilingual.utf8.srt

# 대상 앱에서 BOM이 필요하다고 확인된 경우
python3 srt_qa.py bilingual.srt bilingual.bom.srt --bom

# 원본 인코딩이 CP949로 확인된 경우에만 사용
python3 srt_qa.py legacy.srt converted.bom.srt --encoding cp949 --bom
```

디코딩 성공이 본문의 정확성까지 증명하지는 않는다. 이미 깨진 글자도 유효한 유니코드일 수 있으므로 승인된 대본과 대조해야 한다. 이 코드는 연속 번호와 정해진 타임코드 형식을 요구하는 엄격한 SRT 부분집합을 처리하며, 앱별 확장 구문까지 지원하지 않는다.

## 12개월 비용 영수증: 월 구독료와 초기 구매비를 구분한다

비용 비교에 사용한 StackReceipt 가격 기준 데이터는 별도 파일 대신 [이 문서의 가격 기준표](#price-benchmarks)에 직접 수록했다. 표와 차트는 같은 기준 금액으로 계산한다. 비교 대상은 해당 제품의 **소프트웨어 비용**이다. 하드웨어, 전기, 노동, 추가 서비스, 계정별 세금과 할인은 제외한다. 별도로 사용하는 프리미어 등의 라이선스 비용도 포함하지 않는다.

모든 행이 현재 결제창의 실시간 견적은 아니다. OpusClip 공식 페이지에서는 월 결제 가격과 연 결제 대안을 확인할 수 있다. CapCut은 로그인 후 계정별 최종 가격을 확인하도록 안내한다. Vrew의 공식 요금제 변경 공지는 제공 기준표와 다르므로, 월 $24는 **현행 Standard 요금이 아닌 예산 시나리오**로 표시한다. 로컬 구매비 49,900원도 제공 기준표의 금액이며 결제창에서 독립적으로 재검증한 가격은 아니다. [OpusClip 공식 요금표](https://www.opus.pro/pricing), [CapCut 가격 안내](https://www.capcut.com/pricing), [Vrew 공식 변경 공지](https://docs.channel.io/vrew-us/en/articles/Upcoming-changes-to-Vrew-Plans-and-Refund-Policy-on-December-1-2026-8b575244)

<a id="price-benchmarks"></a>

### 가격 기준표

| 선택지 | 기준 결제 방식 | 반복 월 요금 | 첫 12개월 지출 | 선택 전 확인할 조건 |
|---|---|---:|---:|---|
| Long2Short Studio | 49,900원 1회 구매 | $0 | 약 $35.64 | 필요한 편집 기능과 라이선스 조건 |
| CapCut Pro | 월 구독 | $19.99 | $239.88 | 계정별 실제 가격과 기능 한도 |
| Vrew 예산 시나리오 | 월 예산 가정 | $24 | $288 | 구매 전 현행 크레딧 구간으로 교체 |
| OpusClip Pro | 월 구독 | $29 | $348 | 기준표상 월 300크레딧, 원본 영상 1분당 1크레딧 |

연 결제를 선택하면 비교가 달라진다. 제공 기준표의 OpusClip Pro는 **연 $174**, CapCut Pro는 **연 $179.99** 선결제다. 차트는 월 구독을 같은 기간 유지한 비용만 비교하므로 이 대안은 포함하지 않았다. OpusClip 공식 페이지에서도 연 $174와 **12개월간 3,600크레딧**을 확인할 수 있다. [OpusClip 연 결제 안내](https://www.opus.pro/pricing)

연 결제 비용은 청구액을 직접 사용한다. CapCut의 반올림된 월 환산액 **$15**에 기간을 곱하면 **$180**이 되어 기준표의 연 청구액 **$179.99**와 달라진다.

로컬 구매비의 달러 환산과 CapCut 월 결제 비교는 다음과 같다.

```text
로컬 구매비 환산 = 49,900원 ÷ 1,400원/USD
                  ≈ $35.64

로컬 구매비를 초과하는 CapCut 월 결제 횟수
= ceil(49,900 ÷ (19.99 × 1,400))
= 2회

두 번 결제 = $39.98 = 55,972원
```

이 기준은 필요한 작업을 로컬 편집으로 처리할 수 있을 때 적용된다. 자동 하이라이트 선정, 전사, 번역, 클라우드 협업에는 별도 가치가 있다. **월 구독료 0원은 기능이 모두 같거나 운영 비용까지 0원이라는 뜻이 아니다.**

## 자막 마스터와 검수 기록을 함께 납품한다

발행 전에는 텍스트 편집기, 가져온 자막, 최종 출력 영상에서 한글을 각각 확인한다. 영상의 시작·중간·끝과 수정한 타이밍 경계를 재생하고, 실제 시청 화면에서 한영 문장과 줄바꿈이 읽히는지 점검한다.

원본 바이트, 승인 대본, 검사를 통과한 SRT, 선택한 BOM 형식, 대상 앱 버전을 함께 보관한다. 다음 작업에서도 같은 조건으로 가져올 수 있는 기록이 된다.

구매 판단은 [OpusClip·CapCut·Vrew와 오프라인 쇼츠 편집 비용 비교](/ko/posts/opusclip-capcut-vrew-vs-offline-shorts-receipt/)에서, 로컬 파일 처리 방식은 [CSV·SRT·SKU 오프라인 브라우저 워크플로우](/ko/posts/offline-browser-workflows-csv-srt-sku-privacy/)에서 이어서 확인할 수 있다.

필요한 기능이 맞는다면 [Long2Short Studio 구매 페이지](/go/buy-long2short/)에서 **기준 구매비 49,900원**과 실제 판매 조건을 대조한다. 인코딩과 타이밍 검사는 구매 전에 진행할 수 있다. 두 문제를 고치는 데 추가 구독이 필수인 것은 아니다.
