# 정적 라우팅과 다음 홉

[추가 실습 홈](README.md)

![정적 라우팅과 다음 홉 구성](images/static-routing.png)

## P · 실습 목표

라우터가 목적지 네트워크에 도달할 다음 홉을 직접 지정합니다.

## A · 설정과 풀이

연결된 인터페이스의 마스크와 다음 홉을 먼저 대조한 뒤, 원격 LAN의 정적 경로와 반환 경로를 읽습니다.

주소가 필요한 항목은 기존 주소의 하위 옥텟과 마스크 관계를 유지한 공개 실습 주소로 표시했습니다.

### 케이블 연결

| 장비 | 포트 | 장비 | 포트 |
| --- | --- | --- | --- |
| R3 | `FastEthernet0/0` | PC3 | `FastEthernet0` |
| PC2 | `FastEthernet0` | R1 | `FastEthernet0/0` |
| PC1 | `FastEthernet0` | R2 | `FastEthernet0/0` |
| R2 | `Serial0/0` | R1 | `Serial0/0` |
| R1 | `Serial0/1` | R3 | `Serial0/1` |

### 단말 IPv4

| 장비 | 주소 | 마스크 | 게이트웨이 |
| --- | --- | --- | --- |
| PC1 | 10.40.10.10 | 255.255.255.0 | 10.40.10.1 |
| PC2 | 10.40.30.10 | 255.255.255.0 | 10.40.30.1 |
| PC3 | 10.40.50.10 | 255.255.255.0 | 10.40.50.1 |

### 저장된 IOS 명령 발췌

#### R1

```ios
interface FastEthernet0/0
 ip address 10.40.30.1 255.255.255.0
interface Serial0/0
 ip address 10.40.20.2 255.255.255.0
 clock rate 2000000
interface Serial0/1
 ip address 10.40.40.1 255.255.255.0
 clock rate 2000000
ip route 10.40.10.0 255.255.255.0 10.40.20.1
ip route 10.40.50.0 255.255.255.0 10.40.40.2
```

#### R2

```ios
interface FastEthernet0/0
 ip address 10.40.10.1 255.255.255.0
interface Serial0/0
 ip address 10.40.20.1 255.255.255.0
 clock rate 2000000
interface Serial0/1
 clock rate 2000000
ip route 10.40.40.0 255.255.255.0 10.40.20.2
ip route 10.40.30.0 255.255.255.0 10.40.20.2
ip route 10.40.50.0 255.255.255.0 10.40.20.2
```

#### R3

```ios
interface FastEthernet0/0
 ip address 10.40.50.1 255.255.255.0
interface Serial0/0
 clock rate 2000000
interface Serial0/1
 ip address 10.40.40.2 255.255.255.0
 clock rate 2000000
ip route 10.40.30.0 255.255.255.0 10.40.40.1
ip route 10.40.20.0 255.255.255.0 10.40.40.1
ip route 10.40.10.0 255.255.255.0 10.40.40.1
```


## R · 확인한 구성

저장 파일에서 장비 6대와 연결 5개를 읽었습니다. 장비의 상태를 확인할 때는 `show ip route`을 사용합니다.
