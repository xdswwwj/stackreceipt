---
title: "Cloudflare Tunnel vs Tailscale vs VPS 리버스 프록시: 비용·지연·보안 노출 영수증"
slug: cloudflare-tunnel-vs-tailscale-vs-vps-reverse-proxy
pillar: local-automation
date: "2026-12-27"
updated: "2026-12-27"
summary: "월 $0인 Cloudflare Tunnel·Tailscale과 월 $6인 Nginx VPS의 비용·지연 경로·보안 노출을 비교한다. 무료 사용자·기기 한도와 미디어 전송 규칙, 월 1,500 GiB 송신 시 $11 청구 조건, 홈랩 장애와 에이전트 실행 승인까지 짚는다."
verdict: "비공개 우선"
verdict_tone: hybrid
verdict_detail: "공개 진입점을 직접 통제하는 가치가 연 $72와 관리 부담을 넘으면 월 $6 VPS를 선택하며, 계산상 월 총 송신량 1,000 GiB까지 기본요금이 유지된다."
total_monthly: "$0 – $11/mo"
total_annual: "$0 – $132/yr"
setup_time: "60 min"
tags: ["homelab", "cloudflare-tunnel", "tailscale", "reverse-proxy"]
tool_slug: "selfhost-vs-vps"
product_cta: ""
receipt:
  - label: "Cloudflare Tunnel + Access Free"
    value: "$0/mo; Access 사용자 50명 한도"
  - label: "Tailscale Personal"
    value: "$0/mo; 사용자 6명·태그 리소스 50개 포함"
  - label: "Nginx VPS: DigitalOcean Basic Regular"
    value: "$6/mo; RAM 1 GiB·송신 1,000 GiB 포함"
  - label: "VPS 송신 초과요금"
    value: "적립된 허용량 초과분 $0.01/GiB"
  - label: "VPS 월 총 송신량 1,500 GiB"
    value: "$11/mo; 같은 사용량 유지 시 $132/yr"
chart:
  title: "외부 접속 서비스 월 비용 영수증"
  subtitle: "USD 기준. 기존 홈서버·도메인 사용, VPS는 전체 청구 주기 운영. 세금·선택 서비스 제외."
  unit: "$"
  bars:
    - label: "Cloudflare Tunnel"
      sub: "무료 플랜·정책에 맞는 웹 트래픽"
      value: 0
      display: "$0/mo"
      tone: best
    - label: "Tailscale Personal"
      sub: "이용 자격에 맞는 비상업용 홈랩"
      value: 0
      display: "$0/mo"
      tone: best
    - label: "Nginx VPS"
      sub: "월 총 송신량 1,000 GiB 이하"
      value: 6
      display: "$6/mo"
      tone: neutral
    - label: "Nginx VPS: 전송량 증가"
      sub: "월 총 송신량 1,500 GiB"
      value: 11
      display: "$11/mo"
      tone: warn
faqs:
  - q: "Cloudflare Tunnel로 공개 미디어 서버를 월 $0에 운영해도 되나?"
    a: "무료 무제한 미디어 전송을 전제로 예산을 잡으면 안 된다. 공개 호스트명 경로에는 영상·대용량 파일 전송 정책이 적용되며, 터널 요금 $0이 무제한 미디어 전송 권한을 뜻하지 않는다."
  - q: "Tailscale Personal에는 아직 기기 100대 제한이 있나?"
    a: "확인한 가격표는 사용자 기기 무제한, 사용자 6명, 기본 포함 태그 리소스 50개를 명시한다. 태그 리소스와 임시 리소스는 별도 한도를 확인해야 하며 Personal은 비상업용이다."
  - q: "VPS에서 매월 1,500 GiB를 송신하면 얼마인가?"
    a: "허용량이 전부 적립됐고 다른 서비스·세금이 없다면 $6 + (1,500 − 1,000) × $0.01 = 월 $11이다. 같은 사용량을 유지하면 연 $132다."
sources:
  - label: "Cloudflare Zero Trust 요금"
    url: "https://www.cloudflare.com/plans/zero-trust-services/"
    checked: "2026-12-27"
  - label: "Cloudflare Tunnel 구조"
    url: "https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/"
    checked: "2026-12-27"
  - label: "Cloudflare 영상·대용량 파일 전송 정책"
    url: "https://developers.cloudflare.com/fundamentals/reference/policies-compliances/delivering-videos-with-cloudflare/"
    checked: "2026-12-27"
  - label: "Cloudflare Quick Tunnels"
    url: "https://developers.cloudflare.com/tunnel/get-started/quick-tunnels/"
    checked: "2026-12-27"
  - label: "Tailscale 요금·Personal 이용 자격"
    url: "https://tailscale.com/pricing"
    checked: "2026-12-27"
  - label: "Tailscale Funnel 제한"
    url: "https://tailscale.com/docs/features/tailscale-funnel"
    checked: "2026-12-27"
  - label: "Tailscale 연결 방식"
    url: "https://tailscale.com/docs/reference/connection-types"
    checked: "2026-12-27"
  - label: "DigitalOcean Droplet 요금"
    url: "https://www.digitalocean.com/pricing/droplets"
    checked: "2026-12-27"
  - label: "DigitalOcean 대역폭 과금"
    url: "https://docs.digitalocean.com/platform/billing/bandwidth/"
    checked: "2026-12-27"
---

## 터널보다 먼저 접속 대상을 정한다

**개인 관리용 접속은 Tailscale**, **전송 정책에 맞는 브라우저용 앱 공개는 Cloudflare Tunnel**, **공개 진입점을 직접 통제해야 한다면 Nginx VPS 리버스 프록시**가 출발점이다.

세 방식은 접속 대상이 다르다. 비공개 Tailscale 서비스에는 네트워크 접근 권한이 필요하다. Cloudflare의 공개 호스트명이나 Tailscale Funnel은 인터넷 방문자를 받을 수 있다. VPS를 선택하면 인터넷에 노출되는 서버의 인증, 패치, 인증서, 프록시 설정을 직접 운영한다.

모두 집 공유기에 수동 포트 포워딩을 설정하지 않는 구성이 가능하다. 다만 터널이 연결됐다는 사실만으로 애플리케이션의 인증과 권한 검사가 해결되지는 않는다.

이 영수증은 **기존 홈서버·인터넷 회선과 필요한 도메인이 있다는 조건에서 외부 접속에 추가되는 서비스 비용**을 비교한다. 하드웨어, 전기료, 도메인 갱신, 세금, 선택형 백업, 운영 인건비는 차트에서 제외했다. 설정 시간 **60분**은 기본 구성에 배정한 편집상 계획값이며 실측 기록이 아니다.

## 비용·한도·운영 책임 비교표

| 방식 | 월 서비스 비용 | 접속 대상과 경로 | 주요 한도 | 직접 관리할 부분 |
|---|---:|---|---|---|
| Cloudflare Tunnel + Access Free | $0 | 브라우저 → Cloudflare → 집의 아웃바운드 커넥터 | Access 사용자 50명, 공개 전송 정책 적용 | 커넥터 상태, 앱 보안, Access 정책 |
| Tailscale Personal 비공개 접속 | $0 | 허가된 기기 → 직접 또는 암호화된 중계 연결 → 홈서비스 | 비상업용, 사용자 6명, 리소스별 별도 한도 | 기기 등록, 접근 규칙, 앱 보안 |
| 이용 자격에 맞는 Personal의 Tailscale Funnel | $0 | 인터넷 방문자 → Funnel 중계 → 홈서비스 | 호스트명·포트 제한, 변경할 수 없는 대역폭 제한 | 공개 앱 인증, Funnel 설정 |
| Nginx VPS 기본 전송량 구간 | $6 | 인터넷 방문자 → VPS → 집에서 먼저 연결한 터널 | 허용량 전부 적립 시 월 송신 1,000 GiB 포함 | 서버, 프록시, 인증서, 방화벽, 터널, 앱 |
| 같은 VPS의 전송량 증가 시나리오 | $11 | 위와 동일 | 월 총 송신량 1,500 GiB | 위 항목과 초과요금 감시 |

Cloudflare Free Zero Trust는 **월 $0, 사용자 50명 한도**이며 가동시간 SLA가 포함되지 않는다. 이 사용자 수는 인증을 거치는 Zero Trust 이용 한도다. 익명 웹사이트 방문자 수 제한으로 읽으면 안 된다. [Cloudflare 공식 요금표](https://www.cloudflare.com/plans/zero-trust-services/)

Tailscale Personal은 **사용자 6명, 사용자 기기 무제한, 기본 포함 태그 리소스 50개, ACL 그룹 3개, 임시 리소스 월 1,000분**을 제공한다. 사용자 기기와 태그가 붙은 서버 리소스를 같은 항목으로 계산하지 않도록 주의한다. Personal은 비상업용이므로 업무 자동화 배포에는 별도 플랜 검토가 필요하다. [Tailscale 공식 요금·이용 자격](https://tailscale.com/pricing)

VPS 계산에는 DigitalOcean **Basic Regular의 RAM 1 GiB·1 vCPU·월 상한 $6** 구성을 썼다. 프록시용 소형 서버이며, 제공된 가격 기준표의 **월 $24·RAM 4 GiB** 앱 서버 구성과 구분한다. [DigitalOcean 공식 Droplet 요금표](https://www.digitalocean.com/pricing/droplets)

## 포트 포워딩이 없어도 공개 진입점은 남는다

Cloudflare Tunnel에서는 집에서 실행하는 `cloudflared`가 Cloudflare로 아웃바운드 연결을 만든다. 요청과 응답이 그 연결을 이용하므로 공유기에 인바운드 포워딩 규칙을 추가할 필요가 없다. 그러나 공개 호스트명에 Access 정책을 걸지 않았다면 애플리케이션은 인터넷에서 접근 가능한 상태일 수 있다. [Cloudflare Tunnel 구조](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/)

Tailscale의 비공개 접속은 등록된 기기와 tailnet 접근 정책을 기준으로 동작한다. Serve는 로컬 앱을 tailnet 내부에 제공할 수 있다. **Funnel을 켜면 접속 대상이 공개 인터넷으로 바뀐다.** 방문자는 tailnet 회원일 필요가 없다. Funnel 활성화 권한을 제한하는 정책과 공개 앱의 방문자 인증은 따로 설계해야 한다. [Tailscale Funnel 문서](https://tailscale.com/docs/features/tailscale-funnel)

VPS에 Nginx만 설치해서는 통신사 NAT 뒤의 홈서버에 도달할 수 없다. 집에서 VPS로 먼저 연결하는 백홀, 예를 들어 SSH 리버스 터널이 필요하다. 이 구성에서는 원격 포워딩의 수신 지점을 VPS 루프백 인터페이스에 묶고 Nginx가 그 지점으로 요청을 전달하게 한다.

공개 HTTPS는 Nginx에서 종료하고 VPS와 집 사이 전송은 SSH로 보호할 수 있다. 이 경우 VPS 관리자는 프록시를 통과하는 애플리케이션 내용을 볼 수 있다. 터널 계정의 포워딩 권한을 좁히고, 연결이 끊겼을 때 다시 시작하도록 프로세스를 감독해야 한다.

집 공유기에 포워딩한 포트는 없어도 **VPS는 의도적으로 인터넷 연결을 받는다.** 공격 표면의 위치가 달라지는 것이다.

## 무료 대역폭은 전송 정책까지 읽어야 한다

**Cloudflare Tunnel 무료 제공은 무제한 미디어 전송 권한을 뜻하지 않는다.** 공개 호스트명 경로에는 영상·대용량 파일 전송 정책이 적용된다. 적절한 유료 서비스 없이 영상을 제공하거나 대용량 파일 전송 비중이 지나치게 크면 리디렉션 등 조치가 가능하다. 공식 문서는 이 제한이 적용되는 공개 경로와 적용되지 않는 비공개 네트워크 경로를 구분한다. [Cloudflare 전송 정책](https://developers.cloudflare.com/fundamentals/reference/policies-compliances/delivering-videos-with-cloudflare/)

대시보드, 웹훅 수신기, 가벼운 웹 앱이라면 실제 요청 패턴을 기준으로 검토한다. 공개 미디어 라이브러리나 대량 다운로드 서버라면 서비스에 맞는 전송 계약과 비용을 먼저 정해야 한다.

개발용 Quick Tunnel의 한도도 별도다. **처리 중인 요청 200개**를 지원하며 초과 요청은 `429`를 받는다. Server-Sent Events도 지원하지 않는다. 이 수치를 모든 정식 Tunnel의 공통 한도로 일반화하면 안 된다. 상시 운영에는 구성된 터널과 안정적인 호스트명을 사용한다. [Quick Tunnels 제한](https://developers.cloudflare.com/tunnel/get-started/quick-tunnels/)

Tailscale Funnel은 tailnet 도메인의 호스트명과 **443·8443·10000 포트**만 지원한다. 문서에는 변경할 수 없는 대역폭 제한이 명시돼 있지만 해당 페이지에 수치화된 처리량 보장은 없다. 이를 임의의 Mbps 값이나 무제한 보장으로 바꾸어 해석하지 않는다. 이 제한은 Funnel에 관한 것이며 비공개 직접 연결과 구분해야 한다. [Funnel 제한](https://tailscale.com/docs/features/tailscale-funnel)

## VPS 영수증은 총 송신량으로 계산한다

선택한 DigitalOcean 플랜에는 **송신 1,000 GiB**가 포함된다. 수신은 무료이고, 초과 송신은 **GiB당 $0.01**이다. 허용량은 서버가 존재하는 시간에 따라 적립되며 팀 내 Droplet이 함께 사용한다. 아래 계산은 전체 허용량이 적립됐고 같은 풀을 사용하는 다른 Droplet이 없다는 조건이다. [DigitalOcean 대역폭 과금](https://docs.digitalocean.com/platform/billing/bandwidth/)

다음 코드는 Python이 설치된 터미널에서 실행할 수 있다.

```bash
python3 - <<'PY'
from decimal import Decimal

base = Decimal("6")
included_gib = Decimal("1000")
overage_per_gib = Decimal("0.01")

for outbound_gib in (Decimal("1000"), Decimal("1500")):
    excess = max(Decimal("0"), outbound_gib - included_gib)
    monthly = base + excess * overage_per_gib
    annual = monthly * Decimal("12")
    print(
        f"{outbound_gib:,.0f} GiB outbound: "
        f"${monthly:.2f}/mo; ${annual:.2f}/yr"
    )
PY
```

결과는 다음과 같다.

| 월 총 송신량 | 계산 | 월 비용 | 같은 사용량 유지 시 연 비용 |
|---|---|---:|---:|
| 1,000 GiB | $6 + $0 | $6 | $72 |
| 1,500 GiB | $6 + (1,500 − 1,000) × $0.01 | $11 | $132 |

프런트매터의 **월 $0~$11, 연 $0~$132**는 무료 방식과 위 시나리오를 묶은 범위다. 최대 청구액을 뜻하지 않는다.

전송량은 애플리케이션의 다운로드 파일 크기만으로 계산하면 부족하다. 방문자에게 보내는 응답뿐 아니라 **VPS가 집으로 전달하는 업로드 본문**도 공개 인터페이스를 통해 나가면 송신량에 들어간다. 그 밖의 관리·터널 트래픽도 총량에 반영해야 한다. [공개 인터페이스 기준 과금 규칙](https://docs.digitalocean.com/platform/billing/bandwidth/)

## 지연은 제품 이름보다 실제 경로에 좌우된다

사용할 클라이언트 네트워크에서 측정하지 않고 보편적인 밀리초 순위를 제시할 수는 없다. 이미 연결이 성립한 상태에서 작은 비캐시 요청을 처리한다면 다음과 같이 근사할 수 있다.

```text
비공개 직접 경로의 응답 시간
≈ RTT(클라이언트, 집) + 앱 처리 시간

프록시 경로의 응답 시간
≈ RTT(클라이언트, 프록시) + RTT(프록시, 집)
  + 프록시 처리 시간 + 앱 처리 시간

전송 시간 ≥ 응답 크기 / 실효 병목 처리량
```

RTT는 왕복 지연이다. 마지막 식은 응답 크기와 처리량에 같은 데이터 단위를 썼을 때 성립한다. 연결 수립, 혼잡, 버퍼링, 재전송, 캐시는 별도로 영향을 준다.

Tailscale에는 직접 UDP 연결, Peer Relay, DERP 중계 연결이 있다. 일반적으로 직접 연결의 지연이 낮고 처리량이 높지만 제한적인 NAT나 UDP 차단은 중계 경로를 강제할 수 있다. 느린 원인을 홈서버 성능으로 판단하기 전에 `tailscale status` 또는 `tailscale ping`으로 실제 연결 방식을 확인한다. [Tailscale 연결 방식](https://tailscale.com/docs/reference/connection-types)

Cloudflare와 VPS는 중간 경유지를 추가한다. 가까운 VPS가 특정 경로를 개선할 수도 있고, 먼 리전은 우회로가 될 수도 있다. Cloudflare 캐시는 적용 가능한 반복 요청을 줄여 주지만 개인화된 대시보드와 웹훅은 계속 집의 원본 서버에 의존한다.

실제 사용할 모바일망과 외부 회선에서 새 연결의 응답 시간, 연결 재사용 시 응답 시간, 지속 전송 성능, 중계 여부를 기록해야 한다. 이 글의 차트는 실측하지 않은 지연 수치 대신 서비스 비용을 비교한다.

## 터널을 바꿔도 남는 장애

모든 구성은 집의 전원, 업로드 회선, 애플리케이션 프로세스에 의존한다. 프록시가 살아 있어도 원본 서버가 꺼져 있으면 자동화 작업은 실행되지 않는다.

| 장애·실수 | 실제 영향 | 대응 |
|---|---|---|
| 집의 정전·회선 단절 | 원본 서비스 접근 불가 | 외부 상태 감시, 필요한 웹훅은 별도 저장형 수신 계층 사용 |
| 커넥터·백홀 프로세스 종료 | 공개 진입점에서 원본으로 연결 불가 | 프로세스 감독, 재연결 확인 |
| 지나치게 넓은 접근 정책 | 의도하지 않은 사용자가 앱에 접근 | 허용 계정과 차단 계정을 모두 검증 |
| 공개 웹훅의 인증 누락 | 신뢰할 수 없는 요청이 워크플로우에 유입 | 서명 검증, 재전송 공격 차단 |
| VPS 인증서·프록시 설정 오류 | 홈서비스가 정상이어도 공개 HTTPS 실패 | 갱신 감시, 설정 검증 |
| 완료된 작업을 앱이 재시도 | 중복 결제·발송 등 외부 효과 발생 | 멱등성 키, 영속 실행 기록 |

리버스 터널이 다시 연결돼도 앞선 요청이 성공했는지는 알 수 없다. 전송 경로 복구와 애플리케이션 작업 복구를 구분해서 설계해야 한다.

## Rust 봇이 방금 만든 코드를 실행할 때 필요한 승인

셀프호스팅 Rust 봇 팀에서도 **네트워크 접근 권한과 생성된 코드의 실행 권한은 별개**다. 인증된 운영자가 대시보드에 접속했다는 사실만으로 에이전트가 작성한 프로그램의 실행을 허용해서는 안 된다.

관리 화면은 가능하면 비공개로 유지하고, 외부 콜백에는 좁은 기능만 부여한다. 생성 코드는 자격 증명, 파일시스템 접근, 외부 통신 권한을 제한한 환경에서 실행한다. 읽기·조회 작업과 게시, 삭제, 인프라 변경, 비용 지출처럼 외부 효과가 있는 작업에는 서로 다른 승인 기준을 적용한다.

Cloudflare Access, tailnet 정책, Nginx 인증은 엔드포인트에 도달할 사람을 정한다. 실행 서비스는 승인된 요청이 수행할 수 있는 작업을 정해야 한다. 이 운영 경계는 [에이전트 가드레일·폭주 비용 영수증](/ko/posts/mcp-server-agent-guardrails-runaway-cost-receipt/)에서 이어서 확인할 수 있다.

## 직접 통제할 가치가 있는 구간에 비용을 쓴다

비상업용 개인 홈랩이라면 Tailscale 비공개 접속부터 시작할 수 있다. 브라우저 접속이나 외부 콜백에 공개 호스트명이 필요하고 전송 정책에 맞는다면 Cloudflare Tunnel을 추가한다. 공개 프록시 설정을 직접 소유하는 가치가 **연 $72와 유지보수 부담**을 넘을 때 **월 $6 Nginx VPS**를 선택한다.

공개 앱이 필요해도 관리 화면까지 함께 공개할 이유는 없다. 앱의 진입점과 운영자의 접속 경로를 분리하면 어느 전송 방식을 고르든 보안 노출을 줄일 수 있다.
