# OSPF 다중접속과 DR

[추가 실습 홈](README.md)

![OSPF 다중접속과 DR 구성](images/ospf-designated-router.png)

## P · 실습 목표

스위치에 연결된 OSPF 라우터들의 Area 0 설정을 비교합니다.

## A · 설정과 풀이

공유 링크의 인터페이스와 OSPF 영역을 대조합니다. DR/BDR은 해당 세그먼트의 실제 이웃 상태에서 읽습니다.

### 케이블 연결

| 장비 | 포트 | 장비 | 포트 |
| --- | --- | --- | --- |
| R5 | `FastEthernet0/0` | SW1 | `FastEthernet0/1` |
| R4 | `FastEthernet0/0` | SW1 | `FastEthernet0/2` |
| R3 | `FastEthernet0/0` | SW1 | `FastEthernet0/3` |
| R2 | `FastEthernet0/0` | SW1 | `FastEthernet0/4` |
| R1 | `FastEthernet0/0` | SW1 | `FastEthernet0/5` |

### 저장된 IOS 명령 발췌

#### R1

```ios
interface FastEthernet0/0
 ip address 10.1.1.5 255.0.0.0
router ospf 1
network 10.0.0.0 0.255.255.255 area 0
```

#### R2

```ios
interface FastEthernet0/0
 ip address 10.1.1.4 255.0.0.0
router ospf 1
network 10.0.0.0 0.255.255.255 area 0
```

#### R3

```ios
interface FastEthernet0/0
 ip address 10.1.1.3 255.0.0.0
router ospf 1
network 10.0.0.0 0.255.255.255 area 0
```

#### R4

```ios
interface FastEthernet0/0
 ip address 10.1.1.2 255.0.0.0
router ospf 1
network 10.0.0.0 0.255.255.255 area 0
```

#### R5

```ios
interface FastEthernet0/0
 ip address 10.1.1.1 255.0.0.0
router ospf 1
network 10.0.0.0 0.255.255.255 area 0
```


## R · 확인한 구성

저장 파일에서 장비 6대와 연결 5개를 읽었습니다. 장비의 상태를 확인할 때는 `show ip ospf neighbor`을 사용합니다.
