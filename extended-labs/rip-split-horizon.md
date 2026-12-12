# RIP 스플릿 호라이즌

[추가 실습 홈](README.md)

![RIP 스플릿 호라이즌 구성](images/rip-split-horizon.png)

## P · 실습 목표

허브·스포크 Frame Relay 망에서 허브 포트의 RIP 광고를 비교합니다.

## A · 설정과 풀이

같은 인터페이스로 배운 경로를 그 포트로 다시 보내는 조건을 허브의 no ip split-horizon 설정과 비교합니다.

주소가 필요한 항목은 기존 주소의 하위 옥텟과 마스크 관계를 유지한 공개 실습 주소로 표시했습니다.

### 케이블 연결

| 장비 | 포트 | 장비 | 포트 |
| --- | --- | --- | --- |
| R2 | `Serial0/0` | Node1 | `Serial1` |
| Node1 | `Serial0` | R1 | `Serial0/0` |
| Node1 | `Serial2` | R3 | `Serial0/0` |
| R1 | `FastEthernet0/0` | PC1 | `FastEthernet0` |
| R3 | `FastEthernet0/0` | PC3 | `FastEthernet0` |
| R2 | `FastEthernet0/0` | PC2 | `FastEthernet0` |

### 단말 IPv4

| 장비 | 주소 | 마스크 | 게이트웨이 |
| --- | --- | --- | --- |
| PC1 | 10.40.0.10 | 255.255.255.0 | 10.40.0.1 |
| PC2 | 10.41.0.10 | 255.255.255.0 | 10.41.0.1 |
| PC3 | 10.42.0.10 | 255.255.255.0 | 10.42.0.1 |

### 저장된 IOS 명령 발췌

#### R1

```ios
interface FastEthernet0/0
 ip address 10.40.0.1 255.255.255.0
interface Serial0/0
 encapsulation frame-relay
ip address 10.0.0.1 255.255.255.0
no ip split-horizon
frame-relay map ip 10.0.0.2 102 broadcast
frame-relay map ip 10.0.0.6 103 broadcast
router rip
network 10.0.0.0
network 10.40.0.0
```

#### R2

```ios
interface FastEthernet0/0
 ip address 10.41.0.1 255.255.255.0
interface Serial0/0
 ip address 10.0.0.2 255.255.255.0
 encapsulation frame-relay
 frame-relay map ip 10.0.0.6 201 broadcast
 clock rate 2000000
router rip
network 10.0.0.0
network 10.41.0.0
```

#### R3

```ios
interface FastEthernet0/0
 ip address 10.42.0.1 255.255.255.0
interface Serial0/0
 ip address 10.0.0.6 255.255.255.0
 encapsulation frame-relay
 frame-relay map ip 10.0.0.1 301 broadcast
 frame-relay map ip 10.0.0.2 301 broadcast
router rip
network 10.0.0.0
network 10.42.0.0
```


## R · 확인한 구성

저장 파일에서 장비 7대와 연결 6개를 읽었습니다. 장비의 상태를 확인할 때는 `show ip protocols`을 사용합니다.
