# 네트워크 인프라

[포트폴리오 홈](../README.md) · [장비별 설정과 상세 풀이](lab-configurations.md) · [PC IPv4 설정 이미지](images/pc-ipv4-configuration.png)

## 실습 파일

| 파일 | 실습 내용 |
| --- | --- |
| [IPv4 서브넷팅](ipv4-subnetting.pkt) | 서브넷 분할과 정적 경로 |
| [ARP·ICMP](arp-and-icmp.pkt) · [관찰 기록](arp-icmp-observations.csv) | MAC 주소 결정과 ICMP 왕복 |
| [DNS·HTTP](dns-and-http.pkt) · [ICMP Traceroute](icmp-traceroute.pkt) | 이름 해석, 웹 서비스, 경로 추적 |
| [VLAN·트렁크](vlan-and-trunk.pkt) · [스패닝 트리](spanning-tree.pkt) | VLAN 소속, 802.1Q, 스위치 이중 링크 |
| [OSPF](ospf-routing.pkt) · [EIGRP 설정](eigrp-variance-config.txt) | OSPF 인접 관계, EIGRP 대역폭과 variance |
| [토폴로지 목록](packet-tracer-topologies.csv) | 프로젝트별 장비 수와 링크 수 |

## P · 발생 문제

서브넷이 겹치거나 게이트웨이의 네트워크가 다르면 패킷을 전달할 수 없습니다. 경로가 두 개일 때는 메트릭을 바꾼 뒤 어떤 경로가 설치됐는지 확인해야 합니다.

## A · 분석 및 해결 방법

주소 블록과 사용 가능한 인터페이스 주소를 계산했습니다. [ARP·ICMP 기록](packet-path-and-troubleshooting.md)에서 로컬 MAC 해석과 라우터를 통과하는 IP 전달을 나눠 정리했습니다. [라우팅 기록](routing-and-segmentation.md)에서는 EIGRP 대역폭을 조정하고 연결 진단과 라우팅 표를 확인했습니다.

## R · 결과

제출 기록에 연결 진단 성공과 대역폭 변경 단계별 라우팅 표가 남아 있습니다. [IPv4 주소 검증](check_address_plan.py)은 정상 계획, 중복 서브넷, 무효 주소, 주소 용량 4개 검증을 통과했습니다. Packet Tracer 파일 7개의 장비 수와 링크 수를 [토폴로지 목록](packet-tracer-topologies.csv)에서 대조했습니다.

## 실습 이미지

![VLAN과 트렁크 토폴로지](images/vlan-and-trunk-topology.png)

| 실습 | 이미지 | 설정과 명령 |
| --- | --- | --- |
| IPv4 서브넷팅 | [토폴로지](images/ipv4-subnetting-topology.png) · [주소 계획 검증 결과](images/ipv4-address-validation.png) | [상세 풀이](lab-configurations.md#ipv4-subnetting) |
| ARP·ICMP | [토폴로지](images/arp-and-icmp-topology.png) · [패킷 관찰 순서](images/arp-icmp-flow.png) | [상세 풀이](lab-configurations.md#arp-and-icmp) |
| DNS·HTTP | [토폴로지](images/dns-and-http-topology.png) | [상세 풀이](lab-configurations.md#dns-and-http) |
| ICMP Traceroute | [토폴로지](images/icmp-traceroute-topology.png) | [상세 풀이](lab-configurations.md#icmp-traceroute) |
| VLAN·트렁크 | [토폴로지](images/vlan-and-trunk-topology.png) | [상세 풀이](lab-configurations.md#vlan-and-trunk) |
| 스패닝 트리 | [토폴로지](images/spanning-tree-topology.png) | [상세 풀이](lab-configurations.md#spanning-tree) |
| OSPF | [토폴로지](images/ospf-routing-topology.png) | [상세 풀이](lab-configurations.md#ospf-routing) |
| EIGRP | [토폴로지](images/eigrp-variance-topology.png) | [상세 풀이](lab-configurations.md#eigrp-variance) |
