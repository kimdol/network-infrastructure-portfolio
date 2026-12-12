# ARP·ICMP 패킷 흐름

[네트워크 실습](README.md)

## P · 발생 문제

다른 서브넷의 서버에 ICMP 요청을 보낼 때 패킷의 목적지 IP와 로컬 링크의 목적지 MAC을 구분해야 합니다.

## A · 분석 및 해결 방법

~~~mermaid
sequenceDiagram
    participant C as 클라이언트
    participant G as 기본 게이트웨이
    participant S as 서버
    C->>G: 게이트웨이 MAC 조회
    C->>G: 서버 IP로 ICMP 요청 전달
    G->>S: 서버 MAC 조회 후 전달
    S-->>G: ICMP 응답
    G-->>C: 응답 전달
~~~

## R · 결과

패킷 기록에는 ARP 요청·응답과 ICMP 요청·응답이 순서대로 남아 있습니다. 게이트웨이를 통과한 프레임의 MAC 주소가 다음 홉에 맞게 바뀌었고, ICMP 요청의 최종 목적지 IP는 유지됐습니다. [패킷 관찰 기록](arp-icmp-observations.csv)
