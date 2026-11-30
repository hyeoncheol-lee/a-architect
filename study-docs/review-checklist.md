# 검토 기준 요약 체크리스트 (작업 자료)

> 검토 agent가 읽는 유일한 기준 문서다(멘토 코멘트는 E절에 요약되어 있다). 원천 자료는 양식의 `<작성 방법>`, 강의 자료, `support/`의 피드백 PDF 두 개이며, 검토할 때 원천 자료를 다시 읽지 않는다.
> 판정 표기: ✅ 충족 / ⚠️ 보완 권장 / ❌ 위반. 모든 지적에는 **파일 경로와 해당 ID·문구**를 붙인다.

---

## A. 장을 넘나드는 연결 (가장 중요, 하나도 빠짐없이 대조)

각 연결은 **양방향**으로 본다. 앞 장의 모든 항목이 뒤 장에 쓰였는지, 뒤 장의 모든 항목이 앞 장에 근거가 있는지.

| # | 출발 | 도착 | 확인할 것 |
|---|---|---|---|
| A1 | 1.1 문제·범위 | 1.2 Stakeholder 애로사항 | 1.1의 문제마다 그 문제를 겪는 이해관계자가 있는가. 범위의 사용자·관련자가 1.2 목록과 같은가 |
| A2 | 1.2 Stakeholder | 1.3 BG | 이해관계자마다 BG가 하나 이상 있는가. BG가 그 이해관계자의 애로사항과 맞는가. 같은 용어를 쓰는가 |
| A3 | 1.1 문제 | 1.3 BG | 문제마다 그것을 해결하는 BG가 있는가. BG마다 1.1에 배경 문장이 있는가 |
| A4 | 1.3 BG | 2.2 SF | 모든 BG에 SF가 있는가(Related BG ID로 역추적). SF의 Related BG가 타당한가. SF 중요도가 관련 BG 중요도와 어긋나지 않는가 |
| A5 | 1.2 Stakeholder(시스템을 직접 쓰는 쪽) | 2.1 External Entity | 시스템과 직접 통신하는 대상만 EE인가(개발 범위가 서버이면 앱이 EE). 이해관계자와 EE의 관계가 설명되는가 |
| A6 | 2.1.1 External Interface | 3.1.1 Association | 인터페이스마다 Association이 있고 **방향이 같은가**(최초 통신 시작 방향). 이름이 같은 대상을 가리키는가 |
| A7 | 2.1 EE | 3.1.1 Actor | EE와 Actor가 같은 이름·같은 집합인가(Timer는 Actor에만 추가). multiplicity가 일관되는가 |
| A8 | 2.2 SF | 3.1 UC / 3.2 QA | SF마다 UC 또는 QA로 이어지는가. QA List의 Related UC·SF ID가 실제 내용과 맞는가 |
| A9 | 2.3 Assumptions | 3장 UC·QA 수치 | UC 규칙(예약 수량, 반납 확정 시각, 결제 실패 처리 등)과 QA의 부하·주기 수치가 가정과 같은가. 3장 이후에 쓰인 가정이 모두 2.3에 있는가(2.3 밖의 별도 가정 문서는 두지 않는다). 쓰이지 않는 가정이 남아 있지 않은가 |
| A10 | 2.1.2 EE 품질 수준 | 3.2 QA Environment·Stimulus | 장비·외부 시스템의 응답 시간, 가용성, 중복·재전송 특성이 QA에 같은 값으로 쓰이는가 |
| A11 | 1.3 BG 목표치 | 3.2 Response Measure 근거 | Measure의 목표치가 BG에서 도출되는가. 수치가 서로 모순되지 않는가 |
| A12 | 3.1 UC 명세 | 3.1.1 UC Diagram | 명세의 Actor 목록이 다이어그램 Association과 같은가. 흐름에 연결된 모든 Actor가 나오는가. include/extend가 그림과 명세에서 같은가 |
| A13 | 3.1 UC 간 공유 데이터 | 다른 UC | 같은 데이터는 같은 이름 `[데이터명]`으로 쓰는가 |
| A14 | 3.2 QA | 4장 Design Decision | (Final) QA마다 4.x 절이 있고 Design Goal이 그 QA의 장애 요인을 다루는가 |
| A15 | 4장 Decision | 5장 View | (Final) 선택한 설계안과 단점 대책이 Structure·Behavior·Deployment에 실제로 그려졌는가 |
| A16 | 3.1 UC | 5.2 Sequence | (Final) 상위 UC마다 Sequence가 있고 lifeline이 컴포넌트, message가 인터페이스 operation인가 |
| A17 | 5.1 BL 컴포넌트 | 5.3 Deployment Spec | (Final) 노드별 배치 BL 컴포넌트가 Structure View의 BL 컴포넌트와 같은가 |
| A18 | 2.1.1 Interface | 5.3 Comm. Path | (Final) EE는 «external» 노드, 인터페이스는 Comm. Path(존재·방향·Protocol·multiplicity)로 이어지는가 |
| A19 | 전체 ID·명칭 | 전체 | BG/SF/UC/QA/DD ID와 이름이 모든 장, 그림, 표에서 같은가. 번호 빠짐·중복이 없는가 |

---

## B. 장별 기준

### 1장 Project Overview (2쪽 이내)
- 1.1: 배경, 필요성, 시장·기존 제품(간략), 범위(장소, 사용자, 핵심 기능, 기대효과)
- 1.2: 이해관계자가 구체적인 사람·역할인가(조직 단위 아님). 생애주기(기획, 도입, 개발, 운영, 유지보수) 관련자를 포함하는가. 배경·역할·애로사항이 있는가. **애로사항이 시스템이 아닌 업무 관점**인가. 원하는 목표를 애로사항에 미리 쓰지 않았는가
- 1.3: BG가 **비즈니스 수준**인가(감지율, 정확도 같은 시스템 지표는 BG가 아님). 지표와 목표치가 있는가. 시스템으로 달성할 수 있는가. 중요도가 타당한가

### 2장 System Overview (2쪽 이내)
- 2.1.1: 시스템은 상자 하나(내부 구조 없음). 시스템과 직접 통신하는 모든 대상이 EE(외부 서버·알림 서버 등 누락 없음). EE 이름이 역할을 나타내고 multiplicity가 있는가. 인터페이스는 통신 채널별, 방향은 최초 제어 방향, 이름은 EE 입장의 목적
- 2.1.2: EE 유형(사용자, 외부 시스템, 외부 장치). 사용자는 단말 환경·숙련도, 장치·시스템은 가용성·성능·신뢰성 품질 수준
- 2.2: 모든 BG에 SF가 있는가. Title이 비즈니스 수준이고 Description을 이해관계자가 이해할 수 있는가. 중요도가 타당한가
- 2.3: 안내 자료에 없는 가정과, 안내 자료를 수정·확장한 내용을 밝혔는가

### 3장 Architectural Driver (UC·QA마다 1쪽 이내)
- UC Diagram: UC 20개 이내. Actor = EE(주기적 동작은 Timer Actor). UC는 사용자 관점의 기능 단위이고, 이름에 동사가 있으며 결과 중심인가. 설계 관점으로 잘게 쪼갠 기능은 합치고, 사용자 관점에서 다른 기능이나 시작 Actor가 다른 기능은 나누었는가. Association은 실제 입출력이 있는 곳에만, 방향은 최초 상호작용. include(공통 기능, Included UC가 Including UC를 모름)와 extend(일부 사용자만 받는 추가 기능)를 바르게 썼는가. UC 간 generalization은 쓰지 않음. **블랙박스**: UC는 시스템 내부 동작·구성 요소·설계를 드러내지 않는다. 시스템 내부 처리 단계(예: 점검, 결제 처리)를 별도 UC로 떼어 «include»하지 않는다. «include»는 Actor에게 보이는 공통 기능일 때만 쓴다
- UC 명세(상위 5개): 선행 조건이 시작 시점에 판정할 수 있고, 시스템이 구현할 수 있으며, 미충족 시 동작이 있는가. 후행 조건이 구체적인가. 각 Step은 주어(System 또는 Actor 하나)가 하나이고 능동태이며 Actor와 System이 번갈아 나오는가. 첫 Step은 시작 Actor의 입력이고 Association 방향과 맞는가. 연결된 모든 Actor가 흐름에 나오는가. 시스템 기능만 쓰는가. 대안(정상이지만 다른 상황)과 예외(외부 오류·시간 초과)를 구분했는가. 예외는 가용성 QA의 대상·장애 유형과 일관되는가
- QA List: 사업상 의미 있는 QA를 골랐는가. 중요도 순으로 번호를 매겼는가. QA Type이 ISO 25010 기준으로 맞는가(탐지·보고 시간은 가용성, 정확도는 정확성). (I, D)가 있는가. Related UC·SF가 있는가
- QA 시나리오: 6요소가 다 있는가. Source가 Stimulus를 만드는 주체이고 부하 규모가 있는가. Stimulus가 재현 가능할 만큼 구체적이고 External Interface와 일치하는가. Artifact가 Runtime QA는 처리 주체, Dev-time QA는 수정 대상인가. Environment가 Measure에 영향을 주는 조건인가. Response가 관찰할 수 있는가. Measure에 측정 기준, 목표치, 근거(BG·SF)가 있고 Response와 일관되는가

### 4장 Architectural Design Decision (Final)
- Design Goal(0.5쪽): QA를 다시 쓰지 않고, 달성을 막는 구체적인 설계 이슈를 적었는가(성능: 병목·부족 자원, 가용성: 탐지·복구가 어려운 이유, 변경용이성: 변경 항목·시점·어려운 이유, 정확성: 저해 요인)
- Approach(각 2쪽): **같은 문제, 같은 수준, 같은 View**의 대안끼리 비교하는가. 목표 QA에 장점이 없는 대안을 넣지 않았는가. 패턴·Tactic을 명시했는가. 일반론이 아니라 이 시스템에 적용한 구체 구조인가(Layer 수·역할, health check 수준, cache 대상·갱신, redundancy 동기화 대상·주기·비용). 플랫폼·알고리즘 선택이나 외부 인터페이스 방식은 대상이 아님
- Decision(1쪽): 목표 QA와 관련 AD 관점의 장단점이 모두 있는가. 사실 나열이 아니라 영향의 크기(얼마나)를 썼는가. 공통점이 아니라 차이를 썼는가. 선택이 분석과 맞는가. 선택안 단점의 위험 분석과 대책을 쓰고, 그 대책을 설계에 반영했는가. QA 하나에 DD 하나(한 DD로 여러 QA를 주장하지 않음)

### 5장 Architectural Design Description (Final)
- Structure: 노드별 구조도(Simplified/Strict)와 Component List. 컴포넌트 식별 규칙(사용자 입력은 UI, 다른 노드의 입력은 Front Controller, 다른 노드로의 출력은 Gateway, 외부 데이터는 DAC, OS·MW는 Wrapper). Layer는 위→아래 단방향 의존. 응집도가 높고 결합도가 낮은가(CCP/CRP/REP). 인터페이스는 ISP를 지키고 구현을 암시하지 않으며 Client 독립. Strict 버전은 Port와 통신 stereotype. 본문에 적은 기법이 그림에 보이는가
- Behavior: UC마다 Sequence. lifeline은 컴포넌트 인스턴스이고 노드가 Deployment와 같음. message는 받는 쪽 인터페이스 operation이고 인자가 일치. alt/opt/loop. include는 Interaction Use
- Deployment: Context와 일관(EE는 «external» 노드, 인터페이스는 Comm. Path). 노드 이름과 역할(Primary, Hot/Warm/Cold Spare 등). Comm. Path의 필요성·방향(Client→Server)·multiplicity. 상대가 N개면 결정 장치(LB, Broker). «execution environment»가 Protocol과 맞는가(HTTP면 Web Server). Spec의 BL 컴포넌트가 Structure와 같은가

---

## C. 공통 형식
- 규칙 2: 본문에 참고 자료의 흔적(체크리스트, 피드백, 작성 방법, 다른 프로젝트 사례, 메타 서술)이 없는가
- 분량: 장·절별 쪽수 제한(분량은 사용자가 Word로 확인하므로, 검토자는 지나치게 긴 절만 표시)
- 그림: 그림 번호·제목이 있고, 본문에서 참조하며, 원본 머메이드와 내용이 같은가

---

## E. 멘토 코멘트 (전체 검토 때 함께 참고)

원문: `study-docs/mentor-review-2026-11-30.md`. M3(프로토콜 제거)과 M13(범례)은 이미 반영했고 규칙 3에 들어 있다. 나머지는 전체 검토 때 다음을 확인한다.

| # | 확인할 것 | 대상 |
|---|---|---|
| M1 | 1.1 문제에 우선순위가 보이는가. 문제와 QA 시나리오의 연관이 드러나는가 | 1.1, 3.2 |
| M2 | 1.1 배경이 4·5장 설계 근거(규모, 피크 집중, 장비 다양성, 외부 연동 불안정)와 매핑될 만큼 명확한가 | 1.1 → 4·5장 |
| M4 | 시스템의 역할·정보 위주로 썼는가. QA 목표치에 필요 없는 세밀한 숫자가 남아 있지 않은가 | 2.1.2, 2.3, 전반 |
| M5 | BOK 준비(의미 확인 필요) | — |
| M6 | 선택한 DD의 약점을 비용(서버·인력 추가 등)으로 전가해 설명했는가 | 4장 Decision |
| M7 | DD를 큰 결정(전체 구조·노드 배치)부터 하위 결정 순으로 내렸는가 | 4장 순서 |
| M8 | DD 평가에 관련 QA를 모두 가져왔고, 선택안이 좋은 근거가 분명한가 | 4장 Decision |
| M9 | 선택한 DD의 단점 보완 방법이 조금이라도 적혀 있는가 | 4장 Decision |
| M10 | DD마다 예상 면접 질문에 답할 수 있게 근거가 정리되어 있는가 | 4장 |
| M11 | Approach 그림이 공통 부분은 같게, 다른 부분은 눈에 띄게 그려졌는가 | 4장 그림 |
| M12 | 그림의 색이 최소한이고, 쓴 색마다 이유가 범례에 있는가 | 모든 그림 |
| M14 | Design Approach가 2~3개인가 | 4장 |
| M15 | 장 사이 정합성(체크리스트 A 전체) | 전 장 |
| M16 | 디자인 패턴 이름 비교가 아니라 구조(노드·컴포넌트 배치) 비교 중심인가 | 4장 |
| M17 | QA List에 후보가 충분히(10개 안팎) 있고, 그중 상위 5개를 골라 상세화했는가 | 3.2.1 |
| M18 | QA마다 Type과 시나리오(Response·Measure)가 하나의 품질 특성으로 일치하는가(QA-04 특히) | 3.2 |
| M19 | 수치 근거에 실제 문서나 링크가 있는가 | 근거 전반 |

## D. 검토 결과 형식
- 파일: `study-docs/reviews/review-YYYY-MM-DD-HHMM.md`
- 구성:
  1. 요약: 검토 범위, ❌·⚠️ 개수
  2. A 연결 대조표: A1~A19 각각 판정과 근거(해당 없는 Final 항목은 "대상 아님")
  3. B 장별 지적: 판정, 위치(파일·ID), 문제, 고칠 방향
  3-1. E 멘토 코멘트 대조: M 항목별 판정과 위치
  4. 우선 고칠 것 5개 이내
- 검토자는 **md를 고치지 않는다.** 결과 파일만 쓴다.
