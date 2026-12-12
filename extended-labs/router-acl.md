# 라우터 ACL

[추가 실습 홈](README.md)

![라우터 ACL 구성](images/router-acl.png)

## P · 실습 목표

ACL 번호와 적용 방향에 따라 실습망에서 허용할 트래픽을 구분합니다.

## A · 설정과 풀이

표준 ACL은 출발지를, 확장 ACL은 프로토콜·양쪽 주소·포트를 함께 고려합니다. ACL 번호와 인터페이스의 in/out을 짝지어 읽습니다.

주소가 필요한 항목은 기존 주소의 하위 옥텟과 마스크 관계를 유지한 공개 실습 주소로 표시했습니다.

### 케이블 연결

| 장비 | 포트 | 장비 | 포트 |
| --- | --- | --- | --- |
| R2 | `Serial0/1` | R3 | `Serial0/0` |
| R3 | `Serial0/1` | R1 | `Serial0/1` |
| R1 | `Serial0/0` | R2 | `Serial0/0` |
| R2 | `FastEthernet0/0` | SW1 | `FastEthernet0/1` |
| SW1 | `FastEthernet0/2` | PC1 | `FastEthernet0` |
| PC2 | `FastEthernet0` | SW2 | `FastEthernet0/1` |
| SW2 | `FastEthernet0/2` | R3 | `FastEthernet0/0` |
| SW3 | `FastEthernet0/1` | R1 | `FastEthernet0/0` |
| PC3 | `FastEthernet0` | SW3 | `FastEthernet0/2` |
| R5 | `FastEthernet0/0` | SW4 | `FastEthernet0/1` |
| SW4 | `FastEthernet0/2` | PC6 | `FastEthernet0` |
| PC4 | `FastEthernet0` | SW6 | `FastEthernet0/2` |
| PC5 | `FastEthernet0` | SW5 | `FastEthernet0/1` |
| SW5 | `FastEthernet0/2` | R6 | `FastEthernet0/0` |
| SW6 | `FastEthernet0/1` | R4 | `FastEthernet0/0` |
| R6 | `Serial0/1` | R4 | `Serial0/1` |
| R4 | `Serial0/0` | R5 | `Serial0/0` |
| R5 | `Serial0/1` | R6 | `Serial0/0` |
| PC7 | `FastEthernet0` | SW7 | `FastEthernet0/1` |
| SW7 | `FastEthernet0/2` | R7 | `FastEthernet0/0` |
| SW8 | `FastEthernet0/1` | R8 | `FastEthernet0/0` |
| R9 | `Serial0/1` | R7 | `Serial0/0` |
| R7 | `Serial0/1` | R8 | `Serial0/1` |
| R9 | `FastEthernet0/0` | SW9 | `FastEthernet0/1` |
| SW9 | `FastEthernet0/2` | PC8 | `FastEthernet0` |
| R8 | `Serial0/0` | R9 | `Serial0/0` |
| Server1 | `FastEthernet0` | SW8 | `FastEthernet0/2` |
| Server2 | `FastEthernet0` | SW10 | `FastEthernet0/1` |
| Server3 | `FastEthernet0` | SW10 | `FastEthernet0/2` |
| SW10 | `FastEthernet0/3` | R10 | `FastEthernet0/0` |
| R10 | `FastEthernet1/0` | SW11 | `FastEthernet0/1` |
| R10 | `FastEthernet2/0` | SW12 | `FastEthernet0/1` |
| SW11 | `FastEthernet0/2` | PC9 | `FastEthernet0` |
| SW11 | `FastEthernet0/4` | PC10 | `FastEthernet0` |
| SW12 | `FastEthernet0/2` | PC11 | `FastEthernet0` |
| SW12 | `FastEthernet0/3` | PC12 | `FastEthernet0` |

### 단말 IPv4

| 장비 | 주소 | 마스크 | 게이트웨이 |
| --- | --- | --- | --- |
| PC1 | 10.1.2.2 | 255.255.255.0 | 10.1.2.1 |
| PC2 | 10.1.3.2 | 255.255.255.0 | 10.1.3.1 |
| PC3 | 10.1.1.2 | 255.255.255.0 | 10.1.1.1 |
| PC4 | 10.1.1.2 | 255.255.255.0 | 10.1.1.1 |
| PC5 | 10.1.3.2 | 255.255.255.0 | 10.1.3.1 |
| PC6 | 10.1.2.2 | 255.255.255.0 | 10.1.2.1 |
| PC7 | 10.1.3.2 | 255.255.255.0 | 10.1.3.1 |
| PC8 | 10.1.2.2 | 255.255.255.0 | 10.1.2.1 |
| Server1 | 10.1.1.2 | 255.255.255.0 | 10.1.1.1 |
| PC9 | 10.40.10.20 | 255.255.255.0 | 10.40.10.1 |
| PC10 | 10.40.10.10 | 255.255.255.0 | 10.40.10.1 |
| PC11 | 10.40.20.10 | 255.255.255.0 | 10.40.20.1 |
| PC12 | 10.40.20.20 | 255.255.255.0 | 10.40.20.1 |
| Server2 | 10.40.1.10 | 255.255.255.0 | 10.40.1.1 |
| Server3 | 10.40.1.20 | 255.255.255.0 | 10.40.1.1 |

### 저장된 IOS 명령 발췌

#### R1

```ios
interface FastEthernet0/0
 ip address 10.1.1.1 255.255.255.0
 ip access-group 1 out
interface Serial0/0
 ip address 10.1.10.1 255.255.255.0
 clock rate 2000000
interface Serial0/1
 ip address 10.1.15.1 255.255.255.0
router rip
network 10.0.0.0
access-list 1 permit 10.1.2.0 0.0.0.255
```

#### R2

```ios
interface FastEthernet0/0
 ip address 10.1.2.1 255.255.255.0
interface Serial0/0
 ip address 10.1.10.2 255.255.255.0
interface Serial0/1
 ip address 10.1.20.1 255.255.255.0
 clock rate 2000000
router rip
network 10.0.0.0
```

#### R3

```ios
interface FastEthernet0/0
 ip address 10.1.3.1 255.255.255.0
interface Serial0/0
 ip address 10.1.20.2 255.255.255.0
interface Serial0/1
 ip address 10.1.15.2 255.255.255.0
 clock rate 2000000
router rip
network 10.0.0.0
```

#### R4

```ios
interface FastEthernet0/0
 ip address 10.1.1.1 255.255.255.0
 ip access-group 1 out
interface Serial0/0
 ip address 10.1.10.1 255.255.255.0
 clock rate 2000000
interface Serial0/1
 ip address 10.1.15.1 255.255.255.0
router rip
network 10.0.0.0
```

#### R5

```ios
interface FastEthernet0/0
 ip address 10.1.2.1 255.255.255.0
interface Serial0/0
 ip address 10.1.10.2 255.255.255.0
interface Serial0/1
 ip address 10.1.20.1 255.255.255.0
 clock rate 2000000
router rip
network 10.0.0.0
```

#### R6

```ios
interface FastEthernet0/0
 ip address 10.1.3.1 255.255.255.0
interface Serial0/0
 ip address 10.1.20.2 255.255.255.0
interface Serial0/1
 ip address 10.1.15.2 255.255.255.0
 clock rate 2000000
router rip
network 10.0.0.0
```

#### R7

```ios
interface FastEthernet0/0
 ip address 10.1.3.1 255.255.255.0
interface Serial0/0
 ip address 10.1.20.2 255.255.255.0
interface Serial0/1
 ip address 10.1.15.2 255.255.255.0
 clock rate 2000000
router rip
network 10.0.0.0
```

#### R8

```ios
interface FastEthernet0/0
 ip address 10.1.1.1 255.255.255.0
 ip access-group 100 out
interface Serial0/0
 ip address 10.1.10.1 255.255.255.0
 clock rate 2000000
interface Serial0/1
 ip address 10.1.15.1 255.255.255.0
router rip
network 10.0.0.0
access-list 100 deny tcp 10.1.3.0 0.0.0.255 10.1.1.0 0.0.0.255 eq 20
access-list 100 deny tcp 10.1.2.0 0.0.0.255 any eq ftp
access-list 100 permit ip any any
```

#### R9

```ios
interface FastEthernet0/0
 ip address 10.1.2.1 255.255.255.0
interface Serial0/0
 ip address 10.1.10.2 255.255.255.0
interface Serial0/1
 ip address 10.1.20.1 255.255.255.0
 clock rate 2000000
router rip
network 10.0.0.0
```

#### R10

```ios
interface FastEthernet0/0
 ip address 10.40.1.1 255.255.255.0
 ip access-group 101 in
interface FastEthernet1/0
 ip address 10.40.10.1 255.255.255.0
interface FastEthernet2/0
 ip address 10.40.20.1 255.255.255.0
access-list 101 deny tcp host 10.40.1.20 10.40.10.0 0.0.0.255 eq ftp
access-list 101 deny tcp host 10.40.1.20 10.40.10.0 0.0.0.255 eq 20
access-list 101 deny tcp host 10.40.1.10 host 10.40.20.10 eq www
access-list 101 permit ip any any
```


## R · 확인한 구성

저장 파일에서 장비 37대와 연결 36개를 읽었습니다. 장비의 상태를 확인할 때는 `show access-lists`을 사용합니다.
