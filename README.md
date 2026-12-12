# Network Infrastructure Portfolio

주소 설계부터 스위칭, 라우팅, 패킷 분석까지 다룬 네트워크 실습 포트폴리오입니다. Packet Tracer 프로젝트와 장비별 IOS 명령, PC 주소표, 토폴로지 이미지를 함께 볼 수 있습니다.

## 실습 보기

| 주제 | 내용 | 자료 |
| --- | --- | --- |
| IPv4 주소 설계 | /27 서브넷 분할, 호스트 범위와 게이트웨이, 정적 경로 | [서브넷 실습](labs/lab-configurations.md#ipv4-subnetting) |
| 스위칭 | VLAN 10·30, 802.1Q 트렁크, STP, VTP | [VLAN·STP](labs/README.md#실습-이미지) · [VTP](extended-labs/vtp-vlan-distribution.md) |
| 라우팅 | 정적 경로, RIP, OSPF Area 0, DR, EIGRP 비용과 variance | [장비별 설정](labs/lab-configurations.md#ospf-routing) · [추가 라우팅 실습](extended-labs/README.md) |
| 연결 분석 | ARP·ICMP, DNS·HTTP, Traceroute | [패킷 관찰 기록](labs/packet-path-and-troubleshooting.md) · [서비스 설정](labs/lab-configurations.md#dns-and-http) |
| 접속 제어와 WAN | IOS ACL 적용 방향, 직렬 PPP, Frame Relay, 스플릿 호라이즌 | [추가 실습 설정과 풀이](extended-labs/README.md) |

## 대표 실습

[![VLAN 토폴로지와 장비별 주소·포트 설정](labs/images/vlan-and-trunk-topology.png)](labs/lab-configurations.md#vlan-and-trunk)

- [Packet Tracer 프로젝트·상세 풀이](labs/README.md)
- [학교과제에서 추가로 확인한 실습 9개](extended-labs/README.md)
- [네트워크관리사 2급과의 대응 범위](certification-map.md)
- [검증 환경과 결과](verification-results.md)

## 주소 계획 검증 실행

~~~sh
python labs/check_address_plan.py
~~~
