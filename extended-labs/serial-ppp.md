# 시리얼 PPP

[추가 실습 홈](README.md)

![시리얼 PPP 구성](images/serial-ppp.png)

## P · 실습 목표

양단의 시리얼 포트에 PPP 캡슐화와 PAP 방식이 설정되어 있습니다.

## A · 설정과 풀이

캡슐화 방식, DCE 쪽 클록, 인증 방식이 양쪽에서 어떻게 맞물리는지 확인합니다. 인증값은 실습 시스템에서 별도로 정의합니다.

주소가 필요한 항목은 기존 주소의 하위 옥텟과 마스크 관계를 유지한 공개 실습 주소로 표시했습니다.

### 케이블 연결

| 장비 | 포트 | 장비 | 포트 |
| --- | --- | --- | --- |
| R1 | `Serial0/0` | R2 | `Serial0/0` |

### 저장된 IOS 명령 발췌

#### R1

```ios
interface Serial0/0
 ip address 10.40.10.1 255.255.255.0
 encapsulation ppp
 ppp authentication pap
 clock rate 2000000
```

#### R2

```ios
interface Serial0/0
 ip address 10.40.10.2 255.255.255.0
 encapsulation ppp
 ppp authentication pap
```


## R · 확인한 구성

저장 파일에서 장비 2대와 연결 1개를 읽었습니다. 장비의 상태를 확인할 때는 `show interfaces serial`을 사용합니다.
