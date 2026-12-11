# View별 그림 샘플 (교수 자료 조사, 2026-12-11)

작업 자료다. 보고서 본문에 넣지 않는다(규칙 2). 그림 기준을 다시 정하기 위해, 교수 자료에서 우리가 그려야 할 View마다 대표 그림을 골라 두었다.

조사한 자료
- `2026 AA 인증과제-보고서-양식-v4.2.docx`(예시 그림 12개)
- `2026 AA 11월 Final 리포트 작성안내.pdf`(91쪽)
- `2026 AA 11월 Interim-Report-Feedback.pdf`(110쪽 가운데 그림이 있는 쪽)
- `2026 AA 11월 Design Concepts.pdf`(Deployment Pattern, Availability tactic 쪽)

## 1. 그려야 할 그림과 샘플

| 쓰는 곳 | View / 그림 | 샘플 파일 |
|---|---|---|
| 2.1.1 | System Context Diagram | `01-context_양식예시.png`, `01-context_Interim피드백-p25.png` |
| 3.1.1 | Use Case Diagram | `02-usecase_양식예시.png` |
| 4장 Design Approach | 「적절한 View(Structure, Behavior, Deployment)로 명확하게 표현」 | `03-dd-작성기준_Final작성안내-p90.png`, `03-dd-redundancy_DesignConcepts-p21.png` |
| 5.1 | Structure View(Simplified·Strict) + 인터페이스 정의 | `04-structure-simplified_양식예시.png`, `04-structure-strict_양식예시.png`, `04-structure-interface_Final작성안내-p32.png` |
| 5.2 | Behavior View(Sequence) | `05-behavior-sequence_양식예시.png` |
| 5.3.1 | Deployment Model | `06-deployment_양식예시.png`, `06-deployment-지적사항_Final작성안내-p57.png` |
| 5.3.2 | Deployment Specification(표) | `07-deployment-spec_Final작성안내-p98.png` |

## 2. 샘플에서 읽은 표기

**Context (2.1.1)**
- External Entity 상자 위에 종류 스테레오타입: «user», «external device», «external system».
- multiplicity는 상자 오른쪽 아래에 중괄호로 적는다: `{N개}`, `{N*F개}`. 기호(N, F)의 뜻은 노트 상자에 적는다.
- 양식 예시는 화살표에 글자가 없다. Interim 피드백 예시는 인터페이스 이름에 «ui», «https»를 붙이고, multiplicity를 노트(「OO 명」)로 단다.

**Use Case (3.1.1)**
- 막대 인형 Actor, 타원 UC(「UC-01 이름」), «include»·«extend»는 점선 화살표.
- 양식 예시에는 시스템 경계 상자가 없다.

**DD 그림 (4장)**
- 정해진 그림 형식은 없다. 「적절한 View(Structure, Behavior, Deployment)로 명확하게 표현」, 「일반적인 설명이 아니라 이 시스템에 적용한 모습을 구체적으로」, 「Passive redundancy면 동기화할 데이터·주기·비용」이 요구된다.
- Design Concepts의 Failover Cluster 그림은 Active/Passive 표시, heartbeat 선, 가상 주소(Virtual Host)를 한 그림에 담는다.

**Structure View (5.1)**
- «layer» 패키지(presentation / business logic / system access / data access) 안에 component(오른쪽 위 component 아이콘).
- Simplified: 제공 ball과 요구 socket만 맞물리고, 인터페이스 이름을 붙인다.
- Strict: port(작은 사각형)에 이름(`p관리`, `r제어`)을 붙이고, multiplicity(`r제어[1..Elevator 수]`)를 적는다. «socket» port로 바깥 장비와 이어진다. layer 사이 의존과 위임은 점선 화살표로 그린다.
- 인터페이스는 «interface» 상자에 operation(`이름(인자: 타입): 반환`)을 나열한다. 열거형은 «enumeration».
- 노드마다 한 장씩 그린다(Deployment에 있는 노드 가운데 SW 컴포넌트가 배치되는 노드).

**Behavior View (5.2)**
- 맨 위에 노드 구획(「:Elevator 관리 서버」처럼)을 두고, 그 아래 lifeline은 `:컴포넌트`.
- 메시지 번호와 operation 서명: `1.1 이름(인자: 타입): 반환`. 반환은 점선(`1.5 :값`).
- 다른 UC를 «include»하면 ref 프레임(`ref UC-04 … Behavior Model`)으로 표시한다.
- 실행 막대(activation)가 있고, 비동기 메시지는 열린 화살촉이다.

**Deployment View (5.3.1)**
- 3D 노드. 이름이 역할을 나타내야 한다(빨간 지적: 「노드의 역할이 이름으로 표현되어야 합니다」).
- 노드 이름 아래 중괄호로 대수와 역할을 적는다: `{2대(Primary 1대, Hot spare 1대)}`, `{N(Elevator 수)대}`. 빨간 지적: 「QA에 중요한 정보(multiplicity, 역할) 등을 기재」.
- 노드 안에 «executionEnvironment»(Tomcat → JRE, MariaDB → RedHat)를 넣고, 의존은 점선 화살표로 그린다.
- Communication Path에 프로토콜(HTTP, TCP/IP, gRPC, Modbus TCP)을 적고, 끝에 multiplicity(`*`)를 단다.
- 외부 요소는 회색 상자에 «external system», «external device»를 붙이고 `{N개}`를 단다.

**Deployment Specification (5.3.2)**
- 표: Name / Description / Deployed BL Components.
- Description에는 기능과 QA 관점의 역할, 여러 대면 대마다의 역할(Primary, Hot spare), 왜 그렇게 구성했는지를 적는다.

## 3. 확정 기준 (2026-12-11 사용자 결정)

- 2·3장 그림(Context, Use Case)은 지금 표기 그대로 둔다. 아래 4번 목록의 1~3은 적용하지 않는다.
- ~~5.1 Structure View = Strict판만 + 인터페이스 정의 그림~~ → **같은 날 저녁 바꿈(양식 docx 5장 작성 방법과 그림 7장 대조, 아래 5절)**.
- 5.2 Behavior View = `05-behavior-sequence_양식예시.png`.
- 5.3 Deployment View = `06-deployment-지적사항_Final작성안내-p57.png` + 빨간 지적(노드 이름 = 역할, `{대수(역할)}` 기재). 경로에 프로토콜과 multiplicity, 외부 요소는 회색 «external …» 상자에 `{n개}`. «executionEnvironment»는 제품명 대신 종류 이름(Linux, Java 런타임, RDBMS).
- 4장 DD 그림도 5장 기준 **그대로** 그린다. Approach마다 필요한 View만 그린다.
- 4·5장 그림은 흑백(흰 바탕, 검은 선, 외부 요소 연회색).
- 도구: 구조도·배치도는 `mmd2drawio.py`를 넓혀서(idef, ext, `{…}`, component 아이콘, 흑백) 쓰고, Sequence는 PlantUML 흑백 스타일로 그린다.

## 4. 조사 당시 규칙 3과 달랐던 점

1. **Context multiplicity와 스테레오타입**: 지금은 이름 아래 `[75만]`이고 종류 스테레오타입이 없다. 양식은 «external device»와 `{75만 개}`다.
2. **Context 화살표 글자**: 지금은 인터페이스 이름만 쓴다. 양식 예시는 글자가 없고, Interim 예시는 이름과 «https»를 함께 쓴다. Interim 제출본은 지금 방식이다.
3. **Use Case 시스템 경계**: 지금은 subgraph로 경계를 그린다. 양식 예시에는 경계가 없다(UML상 둘 다 허용).
4. **Deployment 노드 표기**: 대수와 역할을 `{…}`로 이름 아래 적는 방식이 지금 도구에 있는지 확인해야 한다. 지금 4장 그림은 `[N+1]`, `[주·예비]` 같은 대괄호를 쓴다.
5. **Deployment 선 글자**: 프로토콜과 multiplicity를 함께 적는다. 4장 그림은 선에 동작 이름(「처리 요청」, 「동기화」)을 쓴다.
6. **Sequence 메시지 표기**: 5장은 번호와 operation 서명(`1.1 op(인자: 타입): 반환`)을 쓴다. 4장 DD Sequence는 지금 자연어 메시지다.
7. **4장 DD 그림의 View 선택**: Approach마다 Structure, Behavior, Deployment 가운데 그 설계가 가장 잘 보이는 View를 고른다. 지금은 배치도 + Sequence가 섞여 있다.

## 5. 양식 docx 5장 작성 방법·그림 대조 뒤 바꾼 기준 (2026-12-11 저녁 사용자 결정)

양식 5장의 작성 방법 글과 예시 그림 7장(관리 서버 Simplified·Strict, 제어 서버 Simplified·Strict, UC-01·UC-04 Sequence, 배치도)을 지금 기준과 대조했다. 결정은 `CLAUDE.md` 규칙 3 「4·5장 그림 기준」에 옮겨 적었다.

| # | 양식 | 결정 |
|---|---|---|
| G1 | 5장 제목 「제시된 Diagram 및 표 양식만 작성」 | 동기화 통합표·QA 흐름 Sequence는 5장에 두지 않음. 동기화 규칙은 5.3.2 Description에 |
| G2 | 노드마다 Simplified·Strict | 두 판 모두 그림. «interface» 정의 그림 없음, operation은 Component List 「Provided Interfaces 설명」 칸에 |
| G3·N4 | Strict port에 communication mechanism stereotype(예시는 노드 밖 port에만 «socket») | 노드 경계를 넘는 port에만 stereotype |
| G4·N5 | ISP, Provider·Client 독립, 예시 이름 `I…` | 인터페이스 이름 `I…`, Client마다, 일반 용어 |
| G5·N3 | Component multiplicity(예시 `{Elevator 수}` 상자 안) | 상자 안 `{…}` |
| G6 | 패턴 이름(Layer, Front controller, Gateway, Wrapper, Master-slave) | Component List나 5.3.2에 이름 적음 |
| G7 | 노드 instance 역할 Primary, Spare(Hot·Warm·Cold) | `{2대(Active 1대, Hot spare 1대)}` 등. 4장 머리말 문구도 바꿈 |
| G8·N9 | Comm. Path 방향 Client → Server | 먼저 보내는 쪽 → 받는 쪽 |
| G9 | EE는 QA·Protocol과 일관(http면 Web server) | 종류 이름 + 프로토콜에 맞춤(HTTP → 웹 서버) |
| G10·N2 | 예시 presentation에 UI, 제어 서버 맨 위에 Front Controller | 앱·장비는 외부 시스템이므로 맨 위 layer에 「… Front Controller」 |
| N1 | layer 이름이 노드마다 다름(system interaction, device access, «sidecar» shared data access) | 노드에 맞게 예시 이름에서 고름 |
| N6 | Sequence에 DB 노드·외부 장비 lifeline 없음(data access·GW 컴포넌트에서 끝) | 5장은 같게. **4장 Sequence는 서버 단위 lifeline, DB도 lifeline**(컴포넌트가 아직 없음), 표기 형식만 5장과 같게 |
| N7 | 노드 머리 칸, Actor, 번호 1.0~, 반환 `1.5 :값`, 비동기 열린 화살촉, found message, alt/loop 조건 | 그대로 따름 |
| N8 | 배치도 노드 안에는 EE만 | 그대로 따름 |
