---
title: "서버 전송 0% 오프라인 브라우저 워크플로우: CSV 대조·SKU 사진 정리·이중 자막을 로컬에서 끝내는 법"
slug: offline-browser-workflows-csv-srt-sku-privacy
pillar: offline-workflows
date: "2026-12-18"
updated: "2026-12-18"
summary: "민감한 재고 표·미공개 상품 사진·자막 파일을 외부 웹 변환기에 올릴 때 생기는 유출 위험과 월 구독료를 없애는 로컬 브라우저 단일 파일 아키텍처와 비용 영수증입니다."
verdict: "로컬 단일 HTML"
verdict_tone: save
verdict_detail: "Chrome·Edge 내장 File API와 TextDecoder만으로 25,000행 CSV 대조와 2,500장 상품 사진 일괄 정리를 월 $0·서버 전송 0바이트로 처리할 수 있습니다."
total_monthly: "월 $0 (구독 없음)"
total_annual: "1회 0 ~ 4.5만 원"
setup_time: "5분"
tags: ["오프라인-도구", "csv-대조", "이중-자막", "상품-사진", "보안", "로컬-자동화"]
tool_slug: csv-diff-lite
product_cta: offline-ops-kit
receipt:
  - label: "클라우드 파일 변환 SaaS 3종 구독"
    value: "월 $27~$57 (연 45~96만 원)"
  - label: "로컬 오프라인 HTML 도구 (1회 결제)"
    value: "월 $0 (1회 9,900~19,900원)"
  - label: "외부 서버 파일 전송량"
    value: "0 바이트 (100% 브라우저 처리)"
  - label: "Windows + macOS 한글 인코딩"
    value: "UTF-8 BOM · CP949 · UTF-16"
chart:
  title: "12개월 비용 비교: 클라우드 파일 유틸리티 구독 vs 1회성 오프라인 HTML 도구"
  subtitle: "월 $15 유틸리티 3종 구독 대비 로컬 단일 파일 브라우저 도구 비용"
  unit: "$"
  bars:
    - label: "직접 만든 CLI 스크립트"
      sub: "무료 · 단, PC마다 Python/Node 설치 필요"
      value: 0
      display: "$0/년"
      tone: best
    - label: "1회성 오프라인 HTML 도구 3종"
      sub: "설치 없이 브라우저로 실행 (~$35 1회)"
      value: 35
      display: "$35 1회"
      tone: best
    - label: "클라우드 유틸리티 1종 구독"
      sub: "월 $15 반복 결제 기준"
      value: 180
      display: "$180/년"
      tone: warn
    - label: "클라우드 유틸리티 3종 구독"
      sub: "CSV 대조 + 이미지 일괄 + 자막 변환 합산"
      value: 540
      display: "$540/년"
      tone: high
faqs:
  - q: "서버 없이 브라우저만으로 파일 몇 행, 사진 몇 장까지 안정적으로 처리할 수 있나요?"
    a: "데스크톱 Chrome·Edge 기준으로 5MB 이하(약 25,000행·128열) CSV 대조는 1초 안에 끝나며, 상품 사진 일괄 이름 정리도 로컬 Blob 처리로 최대 2,500장(약 400MiB)까지 외부 전송 없이 처리할 수 있습니다."
  - q: "맥(macOS)에서 만든 CSV를 한국 Windows 엑셀에서 열면 왜 한글이 깨지나요?"
    a: "Windows 엑셀은 BOM 없는 UTF-8을 기본 CP949로 잘못 읽습니다. 읽을 때는 UTF-8·UTF-16 BOM·CP949를 자동 판별하고, 내보낼 때 UTF-8 BOM(\\uFEFF)과 CRLF 줄바꿈을 붙이면 양쪽 OS에서 글자가 깨지지 않습니다."
  - q: "인터넷이 막힌 사내 망이나 보안 PC에서도 쓸 수 있나요?"
    a: "네. 외부 CDN 스크립트 없이 모든 코드가 단일 Start.html 파일 안에 들어 있으면 오프라인 PC에서도 Chrome이나 Edge로 더블클릭해 바로 실행할 수 있습니다."
sources:
  - label: "MDN Web Docs — File API 공식 명세"
    url: "https://developer.mozilla.org/en-US/docs/Web/API/File_API"
    checked: "2026-12-18"
  - label: "MDN Web Docs — TextDecoder 인코딩 API"
    url: "https://developer.mozilla.org/en-US/docs/Web/API/TextDecoder"
    checked: "2026-12-18"
---

## "무료 온라인 변환기"에 숨어 있는 보안 리스크와 구독비

쇼핑몰 운영자, 영상 편집자, 실무 담당자는 매주 비슷한 파일 정리를 반복합니다.

1. **수백 장의 상품 사진을 품번(SKU) 표에 맞춰 일괄 이름 변경** (`IMG_4082.jpg` → `SKU104-01.jpg`).
2. **행 순서가 뒤바뀐 두 개의 재고·단가 CSV에서 실제 바뀐 셀만 추출**.
3. **두 언어 `.srt` 자막의 밀리초 싱크를 맞추고 누락 구간 검수**.

급할 때 검색해 나오는 온라인 변환기에 거래처 단가표나 미공개 상품 사진을 그대로 올리면 외부 서버에 파일이 남고, 제한을 풀려면 도구마다 **월 $12~$19** 구독료가 쌓입니다.

## 최신 브라우저 API만으로 서버 없이 끝나는 이유

데스크톱 Chrome과 Edge에는 이미 세 가지 작업을 로컬 메모리에서 끝내는 표준 API가 내장돼 있습니다.

- **`File` / `Blob` API**: 파일을 외부로 전송하지 않고 브라우저 메모리에서 직접 읽고 ZIP으로 내려받습니다(개발자 도구 Network 탭에서 전송 0바이트 확인 가능).
- **`TextDecoder`**: UTF-8, UTF-16 BOM, 한국 Windows의 `euc-kr` / `cp949`를 자동 판별해 한글 깨짐을 막습니다.
- **기준 키(SKU) 기반 셀 대조**: 단순 줄 비교(`diff`) 대신 고유 품번 열을 해시 인덱스로 묶고 `updated_at` 같은 변동 열을 제외해 진짜 변경 셀만 뽑습니다.

```javascript
// 브라우저 로컬에서 도는 기준 키 기반 CSV 대조 핵심 로직
function diffByKey(oldRows, newRows, keyCol, ignoreCols = new Set()) {
  const prev = new Map(oldRows.map((r) => [r[keyCol], r]));
  const changes = [];
  for (const row of newRows) {
    const before = prev.get(row[keyCol]);
    if (!before) { changes.push({ type: "ADD", key: row[keyCol] }); continue; }
    for (const col of Object.keys(row)) {
      if (ignoreCols.has(col)) continue;
      if (before[col] !== row[col]) {
        changes.push({ type: "EDIT", key: row[keyCol], col, from: before[col], to: row[col] });
      }
    }
    prev.delete(row[keyCol]);
  }
  for (const key of prev.keys()) changes.push({ type: "REMOVE", key });
  return changes;
}
```

## Windows와 macOS 양쪽에서 터지지 않게 막는 4가지 점검 기준

| 자주 터지는 문제 | 원인 | 해결 방법 |
| --- | --- | --- |
| **Windows 엑셀에서 CSV 한글 깨짐** | UTF-8 저장 시 BOM 누락 | 내보내기 맨 앞에 `\uFEFF` + `CRLF(\r\n)` 적용 |
| **사진 이름 변경 시 중복 파일 덮어쓰기** | 두 품번이 같은 출력 파일명으로 매핑 | 내보내기 전 중복 충돌을 먼저 검사하고 차단 |
| **이중 자막 싱크 밀림·음수 타임코드** | 아래 트랙 오프셋 적용 시 0초 미만 절삭 오류 | `00:00:00,000` 클램핑 및 400ms 미만 짧은 구간 경고 |
| **사내 망에서 도구 실행 실패** | 외부 CDN 스크립트 호출 | 모든 코드를 단일 `Start.html`에 인라인 번들 |

## 비용 영수증 요약

월 $15짜리 파일 유틸리티 구독 3종을 로컬 스크립트나 1회 결제 오프라인 HTML 도구로 대체하면 담당자 1명당 **연 70만 원 이상**을 절감하고, 외부 서버 파일 유출 위험을 원천 차단할 수 있습니다.
