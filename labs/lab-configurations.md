# 네트워크 실습 설정과 풀이

[네트워크 실습 홈](README.md)

## PC와 서버 설정 화면

- Packet Tracer PC에서 **Desktop → IP Configuration**을 열고 표의 IPv4, Subnet Mask, Default Gateway, DNS Server를 입력합니다. 연결 확인에는 **Desktop → Command Prompt**를 사용합니다.
- Packet Tracer 서버의 IPv4는 **Desktop → IP Configuration**, DNS·HTTP는 **Services**에서 설정합니다.
- Windows 실습 PC에서 같은 값을 입력할 때는 네트워크 어댑터의 **인터넷 프로토콜 버전 4(TCP/IPv4) 속성**을 사용합니다. 독립 실습망의 현재 주소는 ipconfig /all로 확인합니다.
- 표의 —는 해당 설정값이 비어 있다는 뜻입니다.
- IOS 블록은 장비의 **CLI → enable → configure terminal**에서 장비별로 적용합니다. 연결된 포트에는 저장 설정과 포트 상태를 반영해 shutdown 또는 no shutdown을 적었습니다.

## 실습 목록

- [IPv4 서브넷팅 · 정적 경로](#ipv4-subnetting)
- [ARP · ICMP](#arp-and-icmp)
- [DNS · HTTP](#dns-and-http)
- [ICMP Traceroute](#icmp-traceroute)
- [VLAN · 802.1Q](#vlan-and-trunk)
- [스패닝 트리](#spanning-tree)
- [OSPF 라우팅](#ospf-routing)
- [EIGRP 경로 선택](#eigrp-variance)

## IPv4 Subnetting

**IPv4 서브넷팅 · 정적 경로** · [Packet Tracer 프로젝트](ipv4-subnetting.pkt)

### 설정 풀이

- 마스크 255.255.255.224는 /27이며 블록 크기는 32입니다. 192.168.95.32/27의 호스트 범위는 .33~.62, 브로드캐스트는 .63입니다.
- RouterA의 기본 경로는 .98입니다. RouterB는 .32/27·.64/27을 RouterA의 .97로, .192/27을 RouterC의 .130으로 보냅니다. RouterC는 RouterB의 .129를 통해 다른 서브넷으로 돌아갑니다.
- PC0에서 PC7로 가는 설정상 경로는 PC0 → RouterA → RouterB → RouterC → PC7입니다. PC0의 Command Prompt에서 `ping 192.168.95.222`, 각 라우터에서 `show ip route`로 확인합니다.

### PC와 서버 IPv4

| 장비 | IPv4 | 서브넷 마스크 | 게이트웨이 | DNS | 서비스 |
| --- | --- | --- | --- | --- | --- |
| Q1_PC6 | 192.168.95.194 | 255.255.255.224 | 192.168.95.193 | — | — |
| Q1_PC7 | 192.168.95.222 | 255.255.255.224 | 192.168.95.193 | — | — |
| Q1_PC4 | 192.168.95.162 | 255.255.255.224 | 192.168.95.161 | — | — |
| Q1_PC5 | 192.168.95.190 | 255.255.255.224 | 192.168.95.161 | — | — |
| Q1_PC1 | 192.168.95.62 | 255.255.255.224 | 192.168.95.33 | — | — |
| Q1_PC0 | 192.168.95.34 | 255.255.255.224 | 192.168.95.33 | — | — |
| Q1_PC2 | 192.168.95.66 | 255.255.255.224 | 192.168.95.65 | — | — |
| Q1_PC3 | 192.168.95.94 | 255.255.255.224 | 192.168.95.65 | — | — |

### 케이블과 포트

| 장비 A | 포트 A | 장비 B | 포트 B |
| --- | --- | --- | --- |
| Q1_PC1 | `FastEthernet0` | Switch2 | `FastEthernet0/3` |
| Q1_PC0 | `FastEthernet0` | Switch2 | `FastEthernet0/2` |
| Switch3 | `FastEthernet0/2` | Q1_PC2 | `FastEthernet0` |
| Switch3 | `FastEthernet0/3` | Q1_PC3 | `FastEthernet0` |
| Switch2 | `FastEthernet0/1` | Q1_RouterA | `FastEthernet0/0` |
| Q1_RouterA | `FastEthernet0/1` | Switch3 | `FastEthernet0/1` |
| Q1_RouterA | `Serial0/0` | Q1_RouterB | `Serial0/0` |
| Q1_RouterB | `Serial0/1` | Q1_RouterC | `Serial0/1` |
| Q1_RouterC | `FastEthernet0/0` | Switch0 | `FastEthernet0/1` |
| Switch0 | `FastEthernet0/2` | Q1_PC6 | `FastEthernet0` |
| Switch0 | `FastEthernet0/3` | Q1_PC7 | `FastEthernet0` |
| Q1_RouterB | `FastEthernet0/0` | Switch1 | `FastEthernet0/1` |
| Switch1 | `FastEthernet0/2` | Q1_PC4 | `FastEthernet0` |
| Switch1 | `FastEthernet0/3` | Q1_PC5 | `FastEthernet0` |

### 라우터·스위치 명령

#### Q1_RouterB

```ios
ip route 192.168.95.32 255.255.255.224 192.168.95.97
ip route 192.168.95.64 255.255.255.224 192.168.95.97
ip route 192.168.95.192 255.255.255.224 192.168.95.130
interface FastEthernet0/0
 ip address 192.168.95.161 255.255.255.224
 duplex auto
 speed auto
 no shutdown
 exit
interface Serial0/0
 ip address 192.168.95.98 255.255.255.224
 no shutdown
 exit
interface Serial0/1
 ip address 192.168.95.129 255.255.255.224
 clock rate 2000000
 no shutdown
 exit
```

#### Q1_RouterC

```ios
ip route 192.168.95.160 255.255.255.224 192.168.95.129
ip route 192.168.95.96 255.255.255.224 192.168.95.129
ip route 192.168.95.32 255.255.255.224 192.168.95.129
ip route 192.168.95.64 255.255.255.224 192.168.95.129
interface FastEthernet0/0
 ip address 192.168.95.193 255.255.255.224
 duplex auto
 speed auto
 no shutdown
 exit
interface Serial0/0
 clock rate 2000000
 shutdown
 exit
interface Serial0/1
 ip address 192.168.95.130 255.255.255.224
 no shutdown
 exit
```

#### Switch0

```ios
spanning-tree mode pvst
interface FastEthernet0/1
 no shutdown
 exit
interface FastEthernet0/2
 no shutdown
 exit
interface FastEthernet0/3
 no shutdown
 exit
```

#### Switch1

```ios
spanning-tree mode pvst
interface FastEthernet0/1
 no shutdown
 exit
interface FastEthernet0/2
 no shutdown
 exit
interface FastEthernet0/3
 no shutdown
 exit
```

#### Switch2

```ios
spanning-tree mode pvst
interface FastEthernet0/1
 no shutdown
 exit
interface FastEthernet0/2
 no shutdown
 exit
interface FastEthernet0/3
 no shutdown
 exit
```

#### Switch3

```ios
spanning-tree mode pvst
interface FastEthernet0/1
 no shutdown
 exit
interface FastEthernet0/2
 no shutdown
 exit
interface FastEthernet0/3
 no shutdown
 exit
```

#### Q1_RouterA

```ios
ip route 0.0.0.0 0.0.0.0 192.168.95.98
interface FastEthernet0/0
 ip address 192.168.95.33 255.255.255.224
 duplex auto
 speed auto
 no shutdown
 exit
interface FastEthernet0/1
 ip address 192.168.95.65 255.255.255.224
 duplex auto
 speed auto
 no shutdown
 exit
interface Serial0/0
 ip address 192.168.95.97 255.255.255.224
 clock rate 2000000
 no shutdown
 exit
interface Serial0/1
 clock rate 2000000
 exit
```

## ARP and ICMP

**ARP · ICMP** · [Packet Tracer 프로젝트](arp-and-icmp.pkt)

### 설정 풀이

- PC0와 Server0의 IPv4는 같은 /24입니다. 저장본에서는 두 장비가 Router0의 서로 다른 포트에 연결돼 있고 라우터 포트 IPv4는 미설정입니다. PC1에는 주소가 있으며 연결된 케이블은 없습니다.
- 같은 서브넷의 직접 ARP 실습은 PC0와 Server0을 실습용 스위치에 연결하고 PC0에서 `ping 192.168.10.1`을 실행합니다. Simulation의 ARP와 ICMP 이벤트 순서에서 요청·응답을 확인합니다.
- 라우터를 지나는 관찰 결과는 [패킷 제출 기록](packet-path-and-troubleshooting.md)에 있습니다.

### PC와 서버 IPv4

| 장비 | IPv4 | 서브넷 마스크 | 게이트웨이 | DNS | 서비스 |
| --- | --- | --- | --- | --- | --- |
| PC0 | 192.168.10.10 | 255.255.255.0 | — | — | — |
| Server0 | 192.168.10.1 | 255.255.255.0 | — | — | HTTP |
| PC1 | 192.168.10.20 | 255.255.255.0 | — | — | — |

### 케이블과 포트

| 장비 A | 포트 A | 장비 B | 포트 B |
| --- | --- | --- | --- |
| PC0 | `FastEthernet0` | Router0 | `FastEthernet0/0` |
| Router0 | `FastEthernet0/1` | Server0 | `FastEthernet0` |

### 라우터·스위치 명령

#### Router0

```ios
interface FastEthernet0/0
 duplex auto
 speed auto
 shutdown
 exit
interface FastEthernet0/1
 duplex auto
 speed auto
 shutdown
 exit
```

## DNS and HTTP

**DNS · HTTP** · [Packet Tracer 프로젝트](dns-and-http.pkt)

### 설정 풀이

- 라우팅 그룹의 PC0와 Server0은 Router0을 경계로 서로 다른 /24에 있습니다. DNS 그룹의 PC1·Server1·CopyServer1은 Switch0에 연결됩니다.
- PC1의 DNS는 192.168.10.1입니다. Server1의 Services → DNS에 www.aaa.com → 192.168.10.20 A 레코드가 있고, CopyServer1에서 HTTP가 켜져 있습니다.
- DNS 그룹은 Packet Tracer 안의 PC1 Web Browser에서 `http://www.aaa.com`, 라우팅 그룹은 PC0에서 `http://192.168.1.10`으로 흐름을 확인합니다.

### PC와 서버 IPv4

| 장비 | IPv4 | 서브넷 마스크 | 게이트웨이 | DNS | 서비스 |
| --- | --- | --- | --- | --- | --- |
| PC0 | 192.168.10.10 | 255.255.255.0 | 192.168.10.1 | — | — |
| Server0 | 192.168.1.10 | 255.255.255.0 | 192.168.1.1 | — | HTTP |
| PC1 | 192.168.10.10 | 255.255.255.0 | — | 192.168.10.1 | — |
| Server1 | 192.168.10.1 | 255.255.255.0 | — | — | HTTP, DNS |
| CopyServer1 | 192.168.10.20 | 255.255.255.0 | — | — | HTTP, DNS |

- **Server1 DNS A 레코드** · `www.aaa.com` → `192.168.10.20`, TTL 86400초

- **CopyServer1 DNS A 레코드** · `www.aaa.com` → `192.168.10.20`, TTL 86400초

### 케이블과 포트

| 장비 A | 포트 A | 장비 B | 포트 B |
| --- | --- | --- | --- |
| PC0 | `FastEthernet0` | Router0 | `FastEthernet0/0` |
| Server0 | `FastEthernet0` | Router0 | `FastEthernet0/1` |
| PC1 | `FastEthernet0` | Switch0 | `FastEthernet0/21` |
| Server1 | `FastEthernet0` | Switch0 | `FastEthernet0/1` |
| Switch0 | `FastEthernet0/2` | CopyServer1 | `FastEthernet0` |

### 라우터·스위치 명령

#### Router0

```ios
interface FastEthernet0/0
 ip address 192.168.10.1 255.255.255.0
 duplex auto
 speed auto
 no shutdown
 exit
interface FastEthernet0/1
 ip address 192.168.1.1 255.255.255.0
 duplex auto
 speed auto
 no shutdown
 exit
router rip
 exit
```

#### Switch0

```ios
spanning-tree mode pvst
interface FastEthernet0/1
 no shutdown
 exit
interface FastEthernet0/2
 no shutdown
 exit
interface FastEthernet0/21
 no shutdown
 exit
```

## ICMP Traceroute

**ICMP Traceroute** · [Packet Tracer 프로젝트](icmp-traceroute.pkt)

### 설정 풀이

- PC LAN은 192.168.1.0/24이고 서버 LAN은 192.168.30.0/24입니다. 세 라우터는 중간의 192.168.10.0/24와 192.168.20.0/24로 연결됩니다.
- 각 라우터의 RIP에는 직접 연결된 두 네트워크가 설정되어 있습니다. PC0의 `tracert 192.168.30.10`으로 경로를 보고, 라우터에서 `show ip protocols`와 `show ip route`를 확인합니다.

### PC와 서버 IPv4

| 장비 | IPv4 | 서브넷 마스크 | 게이트웨이 | DNS | 서비스 |
| --- | --- | --- | --- | --- | --- |
| PC0 | 192.168.1.10 | 255.255.255.0 | 192.168.1.1 | — | — |
| Server0 | 192.168.30.10 | 255.255.255.0 | 192.168.30.1 | — | HTTP |

### 케이블과 포트

| 장비 A | 포트 A | 장비 B | 포트 B |
| --- | --- | --- | --- |
| PC0 | `FastEthernet0` | Router0 | `FastEthernet0/0` |
| Router0 | `FastEthernet0/1` | CopyRouter0 | `FastEthernet0/0` |
| CopyRouter0 | `FastEthernet0/1` | CopyRouter0(1) | `FastEthernet0/0` |
| CopyRouter0(1) | `FastEthernet0/1` | Server0 | `FastEthernet0` |

### 라우터·스위치 명령

#### Router0

```ios
interface FastEthernet0/0
 ip address 192.168.1.1 255.255.255.0
 duplex auto
 speed auto
 no shutdown
 exit
interface FastEthernet0/1
 ip address 192.168.10.1 255.255.255.0
 duplex auto
 speed auto
 no shutdown
 exit
router rip
 network 192.168.1.0
 network 192.168.10.0
 exit
```

#### CopyRouter0

```ios
interface FastEthernet0/0
 ip address 192.168.10.2 255.255.255.0
 duplex auto
 speed auto
 no shutdown
 exit
interface FastEthernet0/1
 ip address 192.168.20.1 255.255.255.0
 duplex auto
 speed auto
 no shutdown
 exit
router rip
 network 192.168.10.0
 network 192.168.20.0
 exit
```

#### CopyRouter0(1)

```ios
interface FastEthernet0/0
 ip address 192.168.20.2 255.255.255.0
 duplex auto
 speed auto
 no shutdown
 exit
interface FastEthernet0/1
 ip address 192.168.30.1 255.255.255.0
 duplex auto
 speed auto
 no shutdown
 exit
router rip
 network 192.168.20.0
 network 192.168.30.0
 exit
```

## VLAN and Trunk

**VLAN · 802.1Q** · [Packet Tracer 프로젝트](vlan-and-trunk.pkt)

### 설정 풀이

- VLAN 10과 30을 스위치의 액세스 포트로 나눴습니다. Switch0–Switch1 연결은 양쪽 Fa0/20의 트렁크이며, Switch0의 Fa0/10에서 Router0의 Fa0/0으로 이어집니다.
- Router0의 Fa0/0.10은 dot1Q 10과 10.21.10.1/24, Fa0/0.30은 dot1Q 30과 10.21.30.1/24를 사용합니다.
- PC1에서 같은 VLAN의 PC2는 10.21.10.20, 다른 VLAN의 PC0는 10.21.30.10입니다. 두 번째 경로는 PC1의 게이트웨이 10.21.10.1을 사용합니다. 스위치의 `show vlan brief`와 `show interfaces trunk`로 설정을 확인합니다.

### PC와 서버 IPv4

| 장비 | IPv4 | 서브넷 마스크 | 게이트웨이 | DNS | 서비스 |
| --- | --- | --- | --- | --- | --- |
| PC0 | 10.21.30.10 | 255.255.255.0 | 10.21.30.1 | — | — |
| PC1 | 10.21.10.10 | 255.255.255.0 | 10.21.10.1 | — | — |
| PC2 | 10.21.10.20 | 255.255.255.0 | 10.21.10.1 | — | — |
| PC3 | 10.21.30.20 | 255.255.255.0 | 10.21.30.1 | — | — |

### 케이블과 포트

| 장비 A | 포트 A | 장비 B | 포트 B |
| --- | --- | --- | --- |
| Switch0 | `FastEthernet0/20` | Switch1 | `FastEthernet0/20` |
| PC0 | `FastEthernet0` | Switch0 | `FastEthernet0/1` |
| PC1 | `FastEthernet0` | Switch0 | `FastEthernet0/2` |
| Switch1 | `FastEthernet0/10` | PC2 | `FastEthernet0` |
| Switch1 | `FastEthernet0/11` | PC3 | `FastEthernet0` |
| Router0 | `FastEthernet0/0` | Switch0 | `FastEthernet0/10` |

### 라우터·스위치 명령

#### Switch0

```ios
vlan 10
 exit
vlan 30
 exit
spanning-tree mode pvst
spanning-tree vlan 1 priority 24576
interface FastEthernet0/1
 switchport access vlan 30
 no shutdown
 exit
interface FastEthernet0/2
 switchport access vlan 10
 no shutdown
 exit
interface FastEthernet0/10
 switchport mode trunk
 no shutdown
 exit
interface FastEthernet0/20
 switchport mode trunk
 no shutdown
 exit
```

#### Switch1

```ios
vlan 10
 exit
vlan 30
 exit
spanning-tree mode pvst
interface FastEthernet0/10
 switchport access vlan 10
 no shutdown
 exit
interface FastEthernet0/11
 switchport access vlan 30
 no shutdown
 exit
interface FastEthernet0/20
 switchport mode trunk
 no shutdown
 exit
```

#### Router0

```ios
interface FastEthernet0/0
 duplex auto
 speed auto
 no shutdown
 exit
interface FastEthernet0/0.10
 encapsulation dot1Q 10
 ip address 10.21.10.1 255.255.255.0
 exit
interface FastEthernet0/0.30
 encapsulation dot1Q 30
 ip address 10.21.30.1 255.255.255.0
 exit
```

## Spanning Tree

**스패닝 트리** · [Packet Tracer 프로젝트](spanning-tree.pkt)

### 설정 풀이

- 상단 VLAN 1 스위치 그룹에는 중복 링크가 있습니다. Switch0의 설정 우선순위는 20480, Switch3은 24576입니다. 같은 VLAN에서 더 낮은 브리지 우선순위가 루트 후보 비교에서 앞섭니다.
- 하단 Router0의 게이트웨이는 VLAN 10에서 10.21.10.1/24, VLAN 20에서 10.21.20.1/24입니다. Switch7의 VLAN 10·20 포트는 아래 명령 블록에서 대조합니다.
- 스위치의 `show spanning-tree vlan 1`로 루트와 포트 역할을 읽고 `show vlan brief`로 액세스 포트를 확인합니다.

### PC와 서버 IPv4

| 장비 | IPv4 | 서브넷 마스크 | 게이트웨이 | DNS | 서비스 |
| --- | --- | --- | --- | --- | --- |
| PC0 | 10.21.1.2 | 255.255.255.0 | — | — | — |
| PC1 | 10.21.1.1 | 255.255.255.0 | — | — | — |
| PC2 | 10.21.1.3 | 255.255.255.0 | — | — | — |
| PC3 | 10.21.30.10 | 255.255.255.0 | — | — | — |
| PC4 | 10.21.20.10 | 255.255.255.0 | — | — | — |
| PC5 | 10.21.10.10 | 255.255.255.0 | — | — | — |
| PC6 | 10.21.10.20 | 255.255.255.0 | — | — | — |
| PC7 | 10.21.20.30 | 255.255.255.0 | — | — | — |
| PC8 | 10.21.10.100 | 255.255.255.0 | 10.21.10.1 | — | — |
| PC9 | 10.21.20.100 | 255.255.255.0 | 10.21.20.1 | — | — |

### 케이블과 포트

| 장비 A | 포트 A | 장비 B | 포트 B |
| --- | --- | --- | --- |
| Switch1 | `FastEthernet0/1` | Switch0 | `FastEthernet0/1` |
| Switch0 | `FastEthernet0/2` | Switch3 | `FastEthernet0/2` |
| Switch3 | `FastEthernet0/1` | Switch2 | `FastEthernet0/1` |
| Switch2 | `FastEthernet0/2` | Switch1 | `FastEthernet0/2` |
| PC0 | `FastEthernet0` | Switch4 | `FastEthernet0/2` |
| PC1 | `FastEthernet0` | Switch4 | `FastEthernet0/1` |
| PC2 | `FastEthernet0` | Switch4 | `FastEthernet0/3` |
| PC5 | `FastEthernet0` | Switch5 | `FastEthernet0/1` |
| PC4 | `FastEthernet0` | Switch5 | `FastEthernet0/2` |
| PC3 | `FastEthernet0` | Switch5 | `FastEthernet0/3` |
| PC6 | `FastEthernet0` | Switch6 | `FastEthernet0/4` |
| PC7 | `FastEthernet0` | Switch6 | `FastEthernet0/5` |
| Switch5 | `FastEthernet0/10` | Switch6 | `FastEthernet0/10` |
| PC8 | `FastEthernet0` | Switch7 | `FastEthernet0/1` |
| PC9 | `FastEthernet0` | Switch7 | `FastEthernet0/2` |
| Switch7 | `FastEthernet0/20` | Router0 | `FastEthernet0/0` |

### 라우터·스위치 명령

#### Switch0

```ios
spanning-tree mode pvst
spanning-tree vlan 1 priority 20480
interface FastEthernet0/1
 no shutdown
 exit
interface FastEthernet0/2
 no shutdown
 exit
```

#### Switch1

```ios
spanning-tree mode pvst
interface FastEthernet0/1
 no shutdown
 exit
interface FastEthernet0/2
 no shutdown
 exit
```

#### Switch2

```ios
spanning-tree mode pvst
interface FastEthernet0/1
 no shutdown
 exit
interface FastEthernet0/2
 no shutdown
 exit
```

#### Switch3

```ios
spanning-tree mode pvst
spanning-tree vlan 1 priority 24576
interface FastEthernet0/1
 no shutdown
 exit
interface FastEthernet0/2
 no shutdown
 exit
```

#### Switch4

```ios
vlan 10
 exit
spanning-tree mode pvst
interface FastEthernet0/1
 switchport access vlan 10
 no shutdown
 exit
interface FastEthernet0/2
 no shutdown
 exit
interface FastEthernet0/3
 no shutdown
 exit
```

#### Switch5

```ios
vlan 10
 exit
vlan 20
 exit
vlan 30
 exit
spanning-tree mode pvst
interface FastEthernet0/1
 no shutdown
 exit
interface FastEthernet0/2
 no shutdown
 exit
interface FastEthernet0/3
 no shutdown
 exit
interface FastEthernet0/10
 no shutdown
 exit
```

#### Switch6

```ios
spanning-tree mode pvst
interface FastEthernet0/4
 no shutdown
 exit
interface FastEthernet0/5
 no shutdown
 exit
interface FastEthernet0/10
 no shutdown
 exit
```

#### Router0

```ios
interface FastEthernet0/0
 ip address 10.21.10.1 255.255.255.0
 duplex auto
 speed auto
 no shutdown
 exit
interface FastEthernet0/1
 ip address 10.21.20.1 255.255.255.0
 duplex auto
 speed auto
 exit
```

#### Switch7

```ios
vlan 10
 exit
vlan 20
 exit
spanning-tree mode pvst
interface FastEthernet0/1
 switchport access vlan 10
 no shutdown
 exit
interface FastEthernet0/2
 switchport access vlan 20
 no shutdown
 exit
interface FastEthernet0/13
 switchport access vlan 10
 exit
interface FastEthernet0/14
 switchport access vlan 20
 exit
interface FastEthernet0/20
 no shutdown
 exit
```

## OSPF Routing

**OSPF 라우팅** · [Packet Tracer 프로젝트](ospf-routing.pkt)

### 설정 풀이

- 라우터 세 대의 저장된 OSPF 프로세스 번호는 7이고, 등록된 영역은 모두 0입니다. /24에 쓰인 와일드카드 마스크는 0.0.0.255입니다.
- LAN은 10.23.7.0/24·10.23.9.0/24·10.23.8.0/24, 라우터 간 링크는 10.23.10.0/24·10.23.11.0/24·10.23.12.0/24입니다. 루프백과 해당 network 문도 아래에 포함했습니다.
- 라우터에서 `show ip ospf neighbor`와 `show ip route ospf`를 조회하고, PC1에서는 `ping 10.23.9.2`로 다른 LAN에 접근합니다.

### PC와 서버 IPv4

| 장비 | IPv4 | 서브넷 마스크 | 게이트웨이 | DNS | 서비스 |
| --- | --- | --- | --- | --- | --- |
| PC1 | 10.23.7.2 | 255.255.255.0 | 10.23.7.1 | — | — |
| PC2 | 10.23.9.2 | 255.255.255.0 | 10.23.9.1 | — | — |
| PC3 | 10.23.8.2 | 255.255.255.0 | 10.23.8.1 | — | — |

### 케이블과 포트

| 장비 A | 포트 A | 장비 B | 포트 B |
| --- | --- | --- | --- |
| R1 | `Serial0/1` | R3 | `Serial0/0` |
| R2 | `Serial0/1` | R3 | `Serial0/1` |
| R2 | `Serial0/0` | R1 | `Serial0/0` |
| PC2 | `FastEthernet0` | R2 | `FastEthernet0/0` |
| PC1 | `FastEthernet0` | R1 | `FastEthernet0/0` |
| R3 | `FastEthernet0/0` | PC3 | `FastEthernet0` |

### 라우터·스위치 명령

#### R1

```ios
interface Loopback0
 ip address 10.11.1.1 255.255.255.0
 exit
interface FastEthernet0/0
 ip address 10.23.7.1 255.255.255.0
 duplex auto
 speed auto
 no shutdown
 exit
interface Serial0/0
 ip address 10.23.10.2 255.255.255.0
 no shutdown
 exit
interface Serial0/1
 ip address 10.23.11.2 255.255.255.0
 clock rate 2000000
 no shutdown
 exit
router ospf 7
 network 10.23.7.0 0.0.0.255 area 0
 network 10.23.10.0 0.0.0.255 area 0
 network 10.23.11.0 0.0.0.255 area 0
 network 10.11.1.0 0.0.0.255 area 0
 exit
```

#### R2

```ios
interface Loopback0
 ip address 10.12.2.2 255.255.255.0
 exit
interface FastEthernet0/0
 ip address 10.23.9.1 255.255.255.0
 duplex auto
 speed auto
 no shutdown
 exit
interface Serial0/0
 ip address 10.23.10.1 255.255.255.0
 clock rate 2000000
 no shutdown
 exit
interface Serial0/1
 ip address 10.23.12.1 255.255.255.0
 clock rate 2000000
 no shutdown
 exit
router ospf 7
 network 10.23.10.0 0.0.0.255 area 0
 network 10.23.9.0 0.0.0.255 area 0
 network 10.23.12.0 0.0.0.255 area 0
 network 10.12.2.0 0.0.0.255 area 0
 exit
```

#### R3

```ios
interface Loopback0
 ip address 10.13.3.1 255.255.255.0
 exit
interface FastEthernet0/0
 ip address 10.23.8.1 255.255.255.0
 duplex auto
 speed auto
 no shutdown
 exit
interface Serial0/0
 ip address 10.23.11.1 255.255.255.0
 no shutdown
 exit
interface Serial0/1
 ip address 10.23.12.2 255.255.255.0
 no shutdown
 exit
router ospf 7
 network 10.23.11.0 0.0.0.255 area 0
 network 10.23.8.0 0.0.0.255 area 0
 network 10.23.12.0 0.0.0.255 area 0
 network 10.13.3.0 0.0.0.255 area 0
 exit
```

## EIGRP Variance

**EIGRP 경로 선택** · [라우터별 IOS 파일](eigrp-variance-config.txt)

### 설정 풀이

- 공개 설정의 AS는 100입니다. RouterA와 RouterD 사이 Serial0/1의 대역폭은 각각 256 kbps이며, RouterA의 저장된 variance는 5입니다.
- RouterA에서 RouterC의 LAN 172.20.1.0/24로 가는 후보는 RouterB 경유와 RouterD 경유입니다. bandwidth는 EIGRP 메트릭을 위한 설정이고 clock rate는 시리얼 DCE 쪽 클록입니다.
- 보조 경로는 feasibility condition을 충족해야 하고 비용이 최적 경로 비용과 variance의 곱에 들어야 다중 경로 후보가 됩니다. RouterA의 `show ip eigrp topology`와 `show ip route 172.20.1.0`를 함께 확인합니다.

### PC와 서버 IPv4

| 장비 | IPv4 | 서브넷 마스크 | 게이트웨이 | DNS | 서비스 |
| --- | --- | --- | --- | --- | --- |
| PC1 | 10.1.1.10 | 255.255.255.0 | 10.1.1.1 | — | — |
| PC2 | 10.1.1.20 | 255.255.255.0 | 10.1.1.1 | — | — |
| PC6 | 172.21.95.10 | 255.255.255.0 | 172.21.95.1 | — | — |
| PC5 | 172.20.1.10 | 255.255.255.0 | 172.20.1.1 | — | — |
| PC3 | 10.1.2.30 | 255.255.255.0 | 10.1.2.1 | — | — |
| PC4 | 10.1.2.40 | 255.255.255.0 | 10.1.2.1 | — | — |

### 케이블과 포트

| 장비 A | 포트 A | 장비 B | 포트 B |
| --- | --- | --- | --- |
| RouterA | `Serial0/0` | RouterB | `Serial0/0` |
| RouterA | `Serial0/1` | RouterD | `Serial0/1` |
| RouterD | `Serial0/0` | RouterC | `Serial0/1` |
| RouterC | `Serial0/0` | RouterB | `Serial0/1` |
| RouterD | `FastEthernet0/0` | PC6 | `FastEthernet0` |
| RouterC | `FastEthernet0/0` | PC5 | `FastEthernet0` |
| RouterB | `FastEthernet0/0` | Switch1 | `FastEthernet0/1` |
| Switch1 | `FastEthernet0/3` | PC3 | `FastEthernet0` |
| Switch1 | `FastEthernet0/4` | PC4 | `FastEthernet0` |
| Switch0 | `FastEthernet0/1` | RouterA | `FastEthernet0/0` |
| PC1 | `FastEthernet0` | Switch0 | `FastEthernet0/10` |
| Switch0 | `FastEthernet0/20` | PC2 | `FastEthernet0` |

### 라우터·스위치 명령

#### RouterA

```ios
interface FastEthernet0/0
 ip address 10.1.1.1 255.255.255.0
 no shutdown
 exit
interface Serial0/0
 ip address 10.1.10.1 255.255.255.0
 clock rate 2000000
 no shutdown
 exit
interface Serial0/1
 bandwidth 256
 ip address 172.22.95.1 255.255.255.0
 clock rate 2000000
 no shutdown
 exit
router eigrp 100
 variance 5
 network 10.0.0.0 0.0.255.255
 network 10.1.0.0 0.0.255.255
 network 172.22.95.0 0.0.0.255
 exit
```

#### RouterB

```ios
interface FastEthernet0/0
 ip address 10.1.2.1 255.255.255.0
 no shutdown
 exit
interface Serial0/0
 ip address 10.1.10.2 255.255.255.0
 no shutdown
 exit
interface Serial0/1
 ip address 10.1.20.1 255.255.255.0
 no shutdown
 exit
router eigrp 100
 network 10.0.0.0 0.0.255.255
 network 10.1.0.0 0.0.255.255
 exit
```

#### RouterD

```ios
interface FastEthernet0/0
 ip address 172.21.95.1 255.255.255.0
 no shutdown
 exit
interface Serial0/0
 ip address 172.19.95.2 255.255.255.0
 clock rate 2000000
 no shutdown
 exit
interface Serial0/1
 bandwidth 256
 ip address 172.22.95.2 255.255.255.0
 no shutdown
 exit
router eigrp 100
 network 172.22.95.0 0.0.0.255
 network 172.18.0.0 0.0.255.255
 network 172.19.0.0 0.0.255.255
 network 172.21.95.0 0.0.0.255
 exit
```

#### RouterC

```ios
interface FastEthernet0/0
 ip address 172.20.1.1 255.255.255.0
 no shutdown
 exit
interface Serial0/0
 ip address 10.1.20.2 255.255.255.0
 clock rate 2000000
 no shutdown
 exit
interface Serial0/1
 ip address 172.19.95.1 255.255.255.0
 no shutdown
 exit
router eigrp 100
 network 172.20.1.0 0.0.0.255
 network 172.18.0.0 0.0.255.255
 network 172.19.0.0 0.0.255.255
 network 10.0.0.0 0.0.255.255
 network 10.1.0.0 0.0.255.255
 exit
```

#### Switch0

```ios
spanning-tree mode pvst
interface FastEthernet0/1
 no shutdown
 exit
interface FastEthernet0/10
 no shutdown
 exit
interface FastEthernet0/20
 no shutdown
 exit
```

#### Switch1

```ios
spanning-tree mode pvst
interface FastEthernet0/1
 no shutdown
 exit
interface FastEthernet0/3
 no shutdown
 exit
interface FastEthernet0/4
 no shutdown
 exit
```
