# OSPF 루프백

[추가 실습 홈](README.md)

![OSPF 루프백 구성](images/ospf-loopback.png)

## P · 실습 목표

라우터의 Loopback과 공유 링크를 Area 0에 등록합니다.

## A · 설정과 풀이

Loopback 주소와 와일드카드를 확인하고, 물리 인터페이스의 연결 상태와 분리해서 읽습니다.

주소가 필요한 항목은 기존 주소의 하위 옥텟과 마스크 관계를 유지한 공개 실습 주소로 표시했습니다.

### 케이블 연결

| 장비 | 포트 | 장비 | 포트 |
| --- | --- | --- | --- |
| R1 | `FastEthernet0/0` | SW1 | `FastEthernet0/2` |
| SW1 | `FastEthernet0/1` | R2 | `FastEthernet0/0` |

### 저장된 IOS 명령 발췌

#### R1

```ios
interface Loopback0
 ip address 10.40.1.2 255.255.255.0
interface FastEthernet0/0
 ip address 10.1.1.1 255.255.255.0
router ospf 1
network 10.1.1.0 0.0.0.255 area 0
network 10.40.1.0 0.0.0.255 area 0
```

#### R2

```ios
interface Loopback0
 ip address 10.40.1.1 255.255.255.0
interface FastEthernet0/0
 ip address 10.1.1.2 255.255.255.0
router ospf 1
network 10.1.1.0 0.0.0.255 area 0
network 10.40.1.0 0.0.0.255 area 0
```


## R · 확인한 구성

저장 파일에서 장비 3대와 연결 2개를 읽었습니다. 장비의 상태를 확인할 때는 `show ip route ospf`을 사용합니다.
