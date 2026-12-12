# VTP와 VLAN 저장 상태

[추가 실습 홈](README.md)

![VTP와 VLAN 저장 상태 구성](images/vtp-vlan-distribution.png)

## P · 실습 목표

트렁크로 이어진 스위치의 VTP와 VLAN 목록을 비교합니다.

## A · 설정과 풀이

VTP 버전, 투명 모드 명령과 각 스위치에 저장된 VLAN 번호를 비교해 VLAN 데이터베이스가 구분되는 위치를 찾습니다.

### 케이블 연결

| 장비 | 포트 | 장비 | 포트 |
| --- | --- | --- | --- |
| SW1 | `FastEthernet0/1` | SW2 | `FastEthernet0/2` |
| SW2 | `FastEthernet0/3` | SW3 | `FastEthernet0/3` |
| SW3 | `FastEthernet0/4` | SW4 | `FastEthernet0/4` |

### 저장된 IOS 명령 발췌

#### SW1

```ios
interface FastEthernet0/1
 switchport mode trunk
```

#### SW2

```ios
interface FastEthernet0/2
 switchport mode trunk
interface FastEthernet0/3
 switchport mode trunk
```

#### SW3

```ios
vtp mode transparent
interface FastEthernet0/3
 switchport mode trunk
interface FastEthernet0/4
 switchport mode trunk
```

#### SW4

```ios
interface FastEthernet0/4
 switchport mode trunk
```

### 저장된 VLAN과 VTP 버전

| 스위치 | VTP 버전 | 사용자 VLAN |
| --- | --- | --- |
| SW1 | 1 | 10, 20, 30 |
| SW2 | 1 | 10, 20, 30 |
| SW3 | 1 | 10 |
| SW4 | 1 | 10, 20, 30 |

## R · 확인한 구성

저장 파일에서 장비 4대와 연결 3개를 읽었습니다. 장비의 상태를 확인할 때는 `show vtp status`을 사용합니다.
