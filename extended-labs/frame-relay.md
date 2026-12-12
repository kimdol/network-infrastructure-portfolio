# Frame Relay DLCI

[추가 실습 홈](README.md)

![Frame Relay DLCI 구성](images/frame-relay.png)

## P · 실습 목표

WAN 랩에서 DLCI가 연결별 가상 회선을 식별합니다.

## A · 설정과 풀이

frame-relay map ip의 다음 홉 주소와 DLCI를 함께 읽고, 인터페이스 DLCI와 연결표를 대조합니다.

### 케이블 연결

| 장비 | 포트 | 장비 | 포트 |
| --- | --- | --- | --- |
| PC1 | `FastEthernet0` | R1 | `FastEthernet0/0` |
| R1 | `Serial0/0` | Node1 | `Serial0` |
| Node1 | `Serial1` | R2 | `Serial0/0` |
| R2 | `FastEthernet0/0` | PC2 | `FastEthernet0` |
| R3 | `Serial0/0` | Node2 | `Serial0` |
| Node2 | `Serial1` | R4 | `Serial0/0` |
| Node2 | `Serial2` | R5 | `Serial0/0` |

### 단말 IPv4

| 장비 | 주소 | 마스크 | 게이트웨이 |
| --- | --- | --- | --- |
| PC1 | 10.1.1.10 | 255.255.255.0 | 10.1.1.1 |
| PC2 | 10.1.2.10 | 255.255.255.0 | 10.1.2.1 |

### 저장된 IOS 명령 발췌

#### R1

```ios
interface FastEthernet0/0
 ip address 10.1.1.1 255.255.255.0
interface Serial0/0
 ip address 10.1.10.1 255.255.255.0
 encapsulation frame-relay
 frame-relay map ip 10.1.10.2 110 broadcast
 clock rate 2000000
interface Serial0/1
 clock rate 2000000
router rip
network 10.0.0.0
```

#### R2

```ios
interface FastEthernet0/0
 ip address 10.1.2.1 255.255.255.0
interface Serial0/0
 ip address 10.1.10.2 255.255.255.0
 encapsulation frame-relay
 frame-relay map ip 10.1.10.1 120 broadcast
interface Serial0/1
 clock rate 2000000
router rip
network 10.0.0.0
```

#### R3

```ios
interface Serial0/0
 encapsulation frame-relay
 clock rate 2000000
ip address 10.1.10.1 255.255.255.0
frame-relay interface-dlci 510
ip address 10.1.20.1 255.255.255.0
frame-relay interface-dlci 520
interface Serial0/1
 clock rate 2000000
```

#### R4

```ios
interface Serial0/0
 ip address 10.1.10.2 255.255.255.0
 encapsulation frame-relay
interface Serial0/1
 clock rate 2000000
```

#### R5

```ios
interface Serial0/0
 ip address 10.1.20.2 255.255.255.0
 encapsulation frame-relay
interface Serial0/1
 clock rate 2000000
```


## R · 확인한 구성

저장 파일에서 장비 9대와 연결 7개를 읽었습니다. 장비의 상태를 확인할 때는 `show frame-relay map`을 사용합니다.
