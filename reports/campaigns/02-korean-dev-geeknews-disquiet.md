# Campaign 2: 한국 개발자·1인 빌더 커뮤니티 (GeekNews / 디스콰이엇 / 쓰레드)

## 제목 후보
AI 코딩 구독·LLM API·맥미니 M4 vs VPS·쇼츠 편집기 비용을 공식 요금표로 계산하는 무료 웹 도구 모음 (스택영수증)

## 본문 요약 (숫자·실측 중심)
AI 모델 단가와 클라우드 구독료가 매달 바뀌어서, 공식 요금표(2026-12 검증)를 단일 JSON으로 정리하고 브라우저에서 바로 돌려볼 수 있는 무료 계산기·오프라인 도구 7종(영수증 PNG 저장 지원)과 1:1 비교 영수증 12종을 공개했습니다.

1. **LLM API · 프롬프트 캐싱 계산기**: Claude 5.5 · Gemini 4 · GPT-5 · DeepSeek V4 12개 모델의 일 요청량·캐시 적중률별 월 청구액 계산 (https://xdswwwj.github.io/stackreceipt/ko/tools/llm-cost-calculator/)
2. **맥미니 M4 vs 클라우드 VPS 손익분기 계산기**: 16GB 동급 VPS($64/월) 대비 9.6개월 본전, 4GB Hetzner($6/월) 대비 VPS 승 (https://xdswwwj.github.io/stackreceipt/ko/tools/selfhost-vs-vps/)
3. **프롬프트 토큰·문맥 낭비 계산기 (+ 무료 인수인계 `.md` 다운로드)**: 14,000토큰 대화 로그 복붙 vs 600토큰 구조화 인수인계서 비교 — Sonnet 5.5 기준 입력비 87.2% 절감 (https://xdswwwj.github.io/stackreceipt/ko/tools/prompt-token-estimator/)
4. **오프라인 한영 SRT 자막 검수·자동 보정기**: 서버 전송 0바이트로 타임코드 겹침·400ms 미만 깜빡임 진단 후 수정된 `.srt` 즉시 다운로드 (https://xdswwwj.github.io/stackreceipt/ko/tools/srt-bilingual-checker/)
5. **오프라인 CSV 키 비교 Lite**: SKU·이메일 키 기준으로 변경된 셀만 추출하고 엑셀용 UTF-8 BOM CSV로 바로 내보내기 (https://xdswwwj.github.io/stackreceipt/ko/tools/csv-diff-lite/)
6. **1:1 비용 비교 영수증 12종 (Claude vs Gemini, OpusClip vs CapCut, Cloudflare vs Vercel 등)**: https://xdswwwj.github.io/stackreceipt/ko/compare/

- 전체 계산기·영수증: https://xdswwwj.github.io/stackreceipt/ko/
- 오픈 소스 빌드·벤치마크 코드(`uv run python benchmarks/run_benchmarks.py`): https://github.com/xdswwwj/stackreceipt
