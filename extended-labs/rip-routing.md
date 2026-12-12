# RIP 네트워크 등록

[추가 실습 홈](README.md)

![RIP 네트워크 등록 구성](images/rip-routing.png)

## P · 실습 목표

직접 연결된 네트워크를 RIP에 등록합니다.

## A · 설정과 풀이

각 라우터의 인터페이스 주소를 해당 network 문과 대조하고, 이웃이 학습할 접두사를 확인합니다.

주소가 필요한 항목은 기존 주소의 하위 옥텟과 마스크 관계를 유지한 공개 실습 주소로 표시했습니다.

### 케이블 연결

| 장비 | 포트 | 장비 | 포트 |
| --- | --- | --- | --- |
| PC1 | `FastEthernet0` | R1 | `FastEthernet0/0` |
| PC2 | `FastEthernet0` | R3 | `FastEthernet0/0` |
| R1 | `Serial0/0` | R2 | `Serial0/0` |
| R1 | `Serial0/1` | R3 | `Serial0/1` |
| R2 | `Serial0/1` | R3 | `Serial0/0` |

### 단말 IPv4

| 장비 | 주소 | 마스크 | 게이트웨이 |
| --- | --- | --- | --- |
| PC1 | 10.40.0.10 | 255.255.0.0 | 10.40.0.1 |
| PC2 | 10.44.0.10 | 255.255.0.0 | 10.44.0.1 |

### 저장된 IOS 명령 발췌

#### R1

```ios
interface FastEthernet0/0
 ip address 10.40.0.1 255.255.0.0
interface Serial0/0
 ip address 10.41.0.1 255.255.0.0
 clock rate 2000000
interface Serial0/1
 ip address 10.42.0.1 255.255.0.0
 clock rate 2000000
router rip
network 10.40.0.0
network 10.41.0.0
network 10.42.0.0
```

#### R2

```ios
interface Serial0/0
 ip address 10.41.0.2 255.255.0.0
interface Serial0/1
 ip address 10.43.0.1 255.255.0.0
 clock rate 2000000
router rip
network 10.41.0.0
network 10.43.0.0
```

#### R3

```ios
interface FastEthernet0/0
 ip address 10.44.0.1 255.255.0.0
interface Serial0/0
 ip address 10.43.0.2 255.255.0.0
interface Serial0/1
 ip address 10.42.0.2 255.255.0.0
router rip
network 10.43.0.0
network 10.44.0.0
network 10.42.0.0
```


## R · 확인한 구성

저장 파일에서 장비 5대와 연결 5개를 읽었습니다. 장비의 상태를 확인할 때는 `show ip protocols`을 사용합니다.
