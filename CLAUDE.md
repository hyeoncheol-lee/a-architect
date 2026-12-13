# 작업 기본 규칙 (반드시 지킬 것)

이 저장소는 AA 인증과제(개인 과제) **「공공 자전거 대여 시스템」 소프트웨어 아키텍처 명세**를 작성하는 곳이다.
과제 원문은 `study-docs/과제.md`이다.
아래 규칙은 메인 세션과 모든 subagent에 똑같이 적용한다.

> **세션을 시작하면 가장 먼저 `logs/`의 가장 최근 날짜 파일을 읽는다.** 그 파일의 「현재 상태 요약」에서 진행 상황, 확정된 결정, 다음 할 일을 확인한 뒤 작업을 이어 간다.

## 규칙 1. 장별 폴더에 md 파일로 저장한다

보고서 내용은 **문서든 다이어그램이든** 해당 장의 폴더에 `.md` 파일로 저장한다.

| 장 | 폴더 |
|---|---|
| 1. Project Overview | `01-Project_Overview/` |
| 2. System Overview | `02-System_Overview/` |
| 3. Architectural Driver | `03-Architectural_Drivers/` |
| 4. Architectural Design Decision | `04-Architecture_Design_Decision/` |
| 5. Architectural Design Description | `05-Architectural_Design_Description/` |
| 6. Epilogue | `06-Epilogue/` (필요할 때 만든다) |

- **파일 이름**: 양식의 절 번호로 시작한다.
  - 예: `1.2-stakeholder-list.md`, `2.1.1-system-context-diagram.md`, `3.1.2-UC-01.md`
- **다이어그램**:
  - md 파일 안에 ` ```mermaid ` 블록으로 원본을 둔다(Sequence Diagram만 ` ```plantuml `, 규칙 3).
  - 그림 번호와 제목, 다이어그램에 대한 짧은 설명을 함께 적는다.
  - 결과물은 규칙 3의 도구로 만들어 같은 장 폴더의 `diagrams/` 아래에 둔다.
- **보고서 본문이 아닌 작업 자료**는 장 폴더에 넣지 않고 `study-docs/`에 둔다.
  - 예: 장을 넘나드는 ID 추적표, 작업 메모, 검토 결과.

## 규칙 2. 참고 자료를 확인한 흔적을 본문에 남기지 않는다

장별 폴더의 보고서 본문은 **작성자가 직접 분석·설계한 결과물**로만 읽혀야 한다.
아래 자료는 작성 시 참고만 하고, 본문에 그 흔적을 남기지 않는다.

- 참고만 하는 자료
  - `support/`의 피드백 자료
  - 강의 자료
  - 양식의 `<작성 방법>`
  - `study-docs/`의 분석 노트와 체크리스트
- 다음 표현을 쓰지 않는다
  - "체크리스트", "피드백", "지적 사항", "작성 방법", "작성 가이드", "평가 기준", "채점", "검토 의견에 따라"
  - "안내 자료", "과제", "보완", "확장" 같이 출제 자료를 고치거나 넓혔다는 표현(가정은 이 시스템의 사실로만 쓴다)
  - 강의나 교수에 대한 언급
- 다른 프로젝트의 사례와 문구를 가져오지 않는다.
  - 예: 취약계층 돌봄, 엘리베이터, 주차장, 스마트홈, 열람실, 창고 공조.
- 양식의 `<작성 방법>`, `<예시>` 블록과 예시 표 내용(Elevator 등)은 남기지 않는다.
- 메타 서술을 쓰지 않는다.
  - 예: "이 절은 ~ 기준을 충족하도록 작성하였다", "~를 고려하여 BG와 구분하였다", "누락되지 않도록 ~를 추가하였다".
  - 설계 근거는 **이 시스템의 요구·품질·제약** 관점으로만 쓴다.
- AI나 도구가 작성했다는 표시, 작업 과정 설명을 넣지 않는다.
- **예외**: 6장 Epilogue의 소감은 작성자 본인의 소회라 수업·교수 언급과 감사 인사를 그대로 둔다(12-13 사용자 결정).
- **예외**: docx에 다는 Interim 교수 메모(원문 그대로)와 그 반영 메모는 이 규칙을 받지 않는다. 메모를 남긴 채 제출하라는 교수 지시를 따른 것이다. 본문(md)에는 여전히 흔적을 남기지 않는다.
- 저장하기 전에 위 금지 표현이 있는지 확인한다.
  - 예: `grep -rnE "체크리스트|피드백|작성 방법|가이드|채점|평가 기준|안내 자료|과제|취약계층|엘리베이터|Elevator" 0*/`

## 규칙 3. 그림은 `support/diagrams` 도구로 그린다 (Sequence만 PlantUML)

Sequence Diagram을 뺀 모든 다이어그램(Context, Use Case, Component 구조도, Deployment 배치도 등)은 `support/diagrams/tools`의 변환 도구로 만든다.
Sequence Diagram은 UML 표기(점선 lifeline, ref 프레임)를 지키기 위해 `support/plantuml`로 만든다(아래 「Sequence Diagram」).
그리는 규칙(40 격자, 도형 크기, 선, 색, 표기)은 `support/diagrams/README.md`를 따른다.

**절차** (Sequence Diagram 외)

1. 장 폴더의 md 파일에 머메이드 원본을 쓴다.
   - 같은 내용을 `<장 폴더>/diagrams/<그림이름>.mmd`로도 저장한다.
   - **원본은 머메이드다.** 그림을 고칠 때는 머메이드를 고치고 다시 변환한다.
2. 환경 준비: `source support/diagrams/tools/setup_env.sh`
3. 변환: `support/diagrams/tools/convert.sh <장 폴더>/diagrams/<그림이름>.mmd <장 폴더>/diagrams "$DRAWIO_VIEWER"`
   - 결과는 `<그림이름>.drawio`와 `png/<그림이름>.png`이다.
4. 점검 결과(격자 벗어남, 겹침)가 **0**이어야 한다. PNG를 열어 직접 확인한다.
5. md 본문에서 PNG를 참조한다. 예: `![그림 2-1 System Context Diagram](diagrams/png/<그림이름>.png)`

**UML 표기**
- Use Case Diagram:
  - `class <노드> actor` / `usecase`로 모양을 지정한다.
  - 시스템 경계는 `subgraph`, include/extend는 점선 `-.->|«include»|`로 그린다.
- Context Diagram:
  - 가운데에 `«System»` 상자를 둔다.
  - 인터페이스 화살표에는 **이름만** 붙인다. 프로토콜(«https» 등)은 적지 않는다.
  - multiplicity는 External Entity 이름 아래에 `[n]`으로 적는다. 예: `RD["인식 리더기<br>[75만]"]`
  - `«System»` 상자에는 `class SYS hub`를 붙여 선이 곧게 나가게 한다. 그림은 좌→우(`flowchart LR`)로 그린다.
- **모든 그림에는 범례를 단다.** md에서 그림 캡션 바로 아래에 `**범례**: 기호 = 의미, …` 한 줄을 둔다(docx에도 그대로 들어간다).
- 색은 기본 테마 하나로 통일한다. 강조색은 이유가 있을 때만 쓰고, 그 의미를 범례에 적는다.
- 그림은 본문 폭(약 16cm)에 맞춰 줄어든다. 글자가 6pt보다 작아지지 않도록 가로 폭을 좁게 그린다(2~4장 그림). **5장 그림은 예외**(아래 「4·5장 그림 기준」).
- Component 구조도·Deployment 배치도: `class <id> <이름>`으로 모양을 지정한다(표기는 `support/diagrams/tools/mmd2drawio.py` 머리말, 예제는 `support/diagrams/example/{structure,deployment}_sample.mmd`).
  - subgraph: `node`(3D 노드), `exenv`(«executionEnvironment»), `component`(포트를 담는 상자), `layer`(«layer» 패키지)
  - 노드: `node`, `component`, `artifact`, `port`(component subgraph 안에 둔다), `iface`(제공 인터페이스 ball)
  - 선 글자 `"()이름"` = 요구·제공 인터페이스 ball/socket 맞물림, `"[a] 이름 [b]"` = 양 끝 multiplicity
- 노드가 한 줄에 많이 늘어서면 글자가 6pt보다 작아진다. 배치도는 두 줄 이상으로 접어 그린다.

**Sequence Diagram (PlantUML)**
1. 장 폴더의 md 파일에 ` ```plantuml ` 블록으로 원본을 쓴다(다른 그림처럼 `<details>` 안에 둔다).
   - 같은 내용을 `<장 폴더>/diagrams/<그림이름>.puml`로도 저장한다. **원본은 `.puml`이다.**
   - 첫 줄들은 `@startuml <그림이름>`, `!include style.puml`(맑은 고딕, 머메이드 기본 색), `hide footbox`.
   - 노드 구획은 `box "«node» 이름" ... end box`, 공통 흐름은 `ref over`, 조건은 `alt`/`opt`/`loop`/`par`.
   - 예제: `support/plantuml/example/sequence_sample.puml`
2. 환경 준비: `source support/plantuml/setup_plantuml.sh`(휴대용 JRE·plantuml을 `.cache/`에 받는다. Sequence는 Graphviz가 없어도 된다)
3. 변환: `support/plantuml/render.sh <장 폴더>/diagrams/<그림이름>.puml <장 폴더>/diagrams/png`
4. 점검 도구는 쓰지 않는다. PNG를 열어 글자 겹침·잘림을 직접 확인한다.
5. md 본문에서 PNG를 참조하는 방법과 범례는 위와 같다.

**4·5장 그림 기준** (2·3장 그림은 위 표기 그대로 둔다)
- 기준 샘플과 표기 정리: `study-docs/figure-samples/`(README의 「확정 기준」).
  - **5장에는 양식에 있는 그림과 표만 둔다**(5.1 구조도·Component List, 5.2 UC별 Sequence, 5.3.1 배치도, 5.3.2 표). 여러 절을 합친 동기화 표나 QA 흐름 Sequence는 두지 않는다(4장에 있음). 동기화 규칙은 5.3.2 Description에 노드별 문장으로 쓴다.
  - 5.1 Structure View: 노드마다 **Simplified판**(ball/socket과 인터페이스 이름)과 **Strict판**(이름 붙은 port `p…: I…`/`r…`, port multiplicity, socket → ball 점선) 두 장, 그 아래 Component List 표. «interface» 정의 그림은 따로 그리지 않고, operation은 Component List의 「Provided Interfaces 설명」 칸에 `이름(인자: 타입): 반환`으로 적는다.
    - «layer» 이름은 노드가 하는 일에 맞게 양식 예시 이름에서 고른다(presentation, system interaction, business logic, system access, device access, data access, «sidecar» shared data access). layer 사이 의존은 점선.
    - 바깥 요청을 받는 맨 위 layer에 「… Front Controller」 컴포넌트를 둔다(앱·장비는 외부 시스템이라 UI 컴포넌트는 없음).
    - 컴포넌트 multiplicity는 component 상자 안에 `{…}`. 노드 경계를 넘는 port에만 통신 방식 stereotype(`«REST»`, `«socket»`, `«SQL»` 등).
    - 인터페이스 이름은 `I…`. ISP(Client마다 인터페이스), Provider·Client에 기대지 않는 일반 용어. 적용한 패턴 이름(Layer, Front controller, Gateway, Wrapper, Master-slave)을 Component List나 5.3.2에 적는다.
  - 5.2 Behavior View: 노드마다 큰 머리 칸(`:노드 이름`) 아래 `:컴포넌트` lifeline, Actor는 `:이름`, 번호 붙은 operation 메시지(`1.0`부터, `1.1 이름(인자: 타입): 반환`), 반환 점선(`1.5 :값`), 비동기는 열린 화살촉, 다른 그림에서 이어지는 흐름은 found message, 실행 막대, `alt`/`opt`/`loop`에 조건 `[…]`, «include»는 `ref` 프레임. **DB와 외부 장비는 lifeline으로 두지 않는다**(data access·장비 연동 컴포넌트에서 끝남).
  - 5.3 Deployment View: 노드 이름이 역할을 나타낸다. 이름 아래 `{대수(역할)}`, 역할은 Primary·Replica, Active·Hot spare·Warm spare·Cold spare 용어(예: `{2대(Active 1대, Hot spare 1대)}`, `{N+1대}`). 노드 안에는 «executionEnvironment»만(제품명 대신 종류 이름: Linux, Java 런타임, RDBMS, **프로토콜과 맞게**: HTTP를 받으면 웹 서버)과 점선 의존. Communication Path 화살표는 **먼저 보내는 쪽(Client) → 받는 쪽(Server)**, 프로토콜과 끝 multiplicity. 상대가 N개면 보낼 상대를 정하는 장치(load balancer 등)를 둔다. 외부 요소는 회색 «external system»/«external device» 상자에 `{75만 개}`.
- **4장 DD 그림도 5장 기준 그대로** 그린다. Approach마다 그 설계가 가장 잘 보이는 View(Structure·Behavior·Deployment)만, 필요한 만큼 그린다. 다만 4장 Sequence는 아직 컴포넌트가 없으므로 **서버(노드) 단위 lifeline**으로 그리고 DB도 lifeline으로 둔다. 번호·반환 점선·노드 구획·ref·alt 같은 표기 형식은 5장과 같게 한다.
- 4·5장 그림은 **흑백**(흰 바탕·검은 선, 외부 요소 연회색)으로 그린다. 강조색은 이유가 있을 때만 쓰고 범례에 적는다.
- 범례 한 줄, 40 격자·겹침 점검 0은 그대로 지킨다. 6pt 이상 글자는 4장 그림까지만 지킨다.
- **5장 그림의 글자 크기**: 원본 그림 파일(PNG·drawio)을 따로 제출하므로 Word에서의 6pt는 강한 제약으로 두지 않는다. 구조(layer·의존)가 자연스럽게 보이는 배치를 우선하고 억지로 접지 않는다. Word에서는 컴포넌트·노드 이름이 대략 알아볼 정도(4~5pt)면 되고, port 이름·multiplicity 같은 세부는 원본 파일로 읽는다.

## 규칙 4. 진행한 모든 사항을 `logs/`에 기록한다

- **일자별로 파일 하나**를 쓴다: `logs/YYYY-MM-DD.md`
  - 날짜는 한국 시간(KST) 기준이다.
  - 그날 처음 작업할 때 파일을 만든다.
- **그 파일 하나만 읽어도 지금까지 진행한 내용 전체를 알 수 있어야 한다.** 그래서 파일마다 아래 구성을 지킨다.
  1. `현재 상태 요약`: 과제 개요, 마감, 장별 진행 상태 표, 확정된 결정, 열린 이슈와 다음 할 일.
     - 날짜와 상관없이 **누적 내용**이다.
     - 새 날짜 파일을 만들 때는 전날 파일에서 이 절을 가져와 갱신한다.
  2. `지난 진행 이력 (요약)`: 이전 날짜들의 핵심을 날짜별로 몇 줄씩 적는다.
  3. `오늘 진행 내역`: 시간순으로 작업·결정·산출물(파일 경로)·커밋을 적는다.
- 작업 하나를 마칠 때마다 그날 파일을 갱신하고, 산출물과 같은 커밋에 넣는다.
  - 기록할 작업: 문서 작성, 그림 작성, 결정, 사용자 지시, 규칙 변경.
- 로그는 작업 자료이므로 규칙 2의 금지 표현 제한을 받지 않는다. 다만 보고서 본문으로 옮겨 적지 않는다.

## 규칙 5. git은 main에서 바로 작업한다

- 별도 브랜치를 만들지 않는다. `main`에서 커밋하고 `origin main`으로 push한다.
- 작업 하나를 마칠 때마다 커밋하고 push한다.
- **예외: 보관 브랜치.** 버전을 되돌릴 때는 되돌리기 전 상태를 `archive/YYYY-MM-DD-<설명>` 브랜치로 push해 보관한다. 보관 브랜치에서는 작업하지 않는다. 되돌리기는 reset·force push 없이, 이전 커밋의 파일을 꺼내 새 커밋으로 올린다.
  - 보관 중: `archive/2026-12-11-feedback-applied`(아키텍트 피드백 반영본: 데이터센터 안 Active redundancy, 보안 QA 포함)
- **예외: 상시 에이전트 2개 구성**(Herdr 패널)
  - **메인**(`main` 폴더): grill로 결정, 장 본문 작성, 로그 작성, 커밋·push, `assistant` 결과 병합.
  - **`assistant`**(worktree `~/.herdr/worktrees/a-architect/support-work`, 브랜치 `support-work`): 그림 작성·변환·PNG 점검, 5장 그림 방법 시험, 메인이 정한 기계적 수정.
    - `support-work` 브랜치에 커밋만 하고 push하지 않는다. 메인이 `main`으로 병합해 push한다.
    - 결정을 내리지 않고, 로그를 쓰지 않는다. 끝나면 결과를 메인에 보고한다(메인이 로그에 적는다).
    - 장 본문 md는 메인이 맡는다. `assistant`는 주로 `diagrams/`와 `study-docs/`를 고친다.
  - Herdr 패널이 없는 PC에서는 `assistant`를 하위 agent(git worktree 격리)로 띄운다. 역할과 제한은 위와 같고, 메인이 결과 브랜치를 `main`에 병합한다.
  - 검토는 규칙 7대로 사용자가 요청할 때 report-reviewer를 띄운다.

## 규칙 6. Word 결과물은 사용자가 확인한다

- Claude는 **md 수정**과 **docx 변환 스크립트(`support/docx/md2docx.py`) 조정**만 한다.
- docx는 스크립트를 실행해 다시 만드는 데까지만 한다. 결과 docx를 PDF나 이미지로 바꿔 보거나, 쪽수·모양을 직접 확인하지 않는다(토큰 절약).
- 분량이나 모양 문제는 사용자가 알려 준다. 그 내용을 바탕으로 md나 스크립트를 고친다.
- docx에는 항상 Interim 교수 메모 22개와 반영 메모가 들어간다. 메모 원문은 실행할 때마다 Feedback docx에서 읽고, 달 자리와 반영 메모 문구는 `support/docx/feedback-comments.json`에서 고친다. 달 자리를 못 찾으면 스크립트가 경고하고 장 제목에 단다(경고가 나오면 json의 after·anchor를 고친다).
- 다이어그램 PNG 확인(규칙 3의 4)은 계속 한다. 그림 원본이 맞는지 보는 작업이고, Word 확인이 아니다.

## 규칙 7. 검토 agent는 사용자가 요청할 때만 돌린다

- **시점**: 사용자가 검토를 요청할 때만 돌린다. 작업할 때마다 자동으로 돌리지 않는다.
- **agent**: `.claude/agents/report-reviewer.md`(model: **sonnet**). 이 정의를 쓸 수 없는 세션이면 general-purpose agent를 `model: sonnet`으로 띄우고 같은 지시를 준다.
- **기준**: `study-docs/review-checklist.md`만 읽는다. 피드백 PDF와 강의 자료는 다시 읽지 않는다(토큰 절약).
- **범위**: 작성된 **모든 장**을 대상으로, 체크리스트 A의 장을 넘나드는 연결(A1~A19)을 양방향으로 하나하나 꼼꼼히 대조한다. 이어서 장별 기준(B), 공통 형식(C), 멘토 코멘트(E), Interim 교수 피드백(F, 원문 정리는 `study-docs/interim-feedback-2026-12-03.md`)을 본다.
- **결과**: `study-docs/reviews/review-YYYY-MM-DD-HHMM.md`. 검토 agent는 md를 고치지 않는다. 메인 세션이 결과를 사용자에게 요약해 보여 주고, 고칠지는 사용자가 정한다.
- 체크리스트를 보완할 때는 원천 자료를 다시 요약해 `study-docs/review-checklist.md`를 갱신한다.

## 기타

- **가정은 2.3에만 둔다.** 별도의 가정 상세 문서를 만들지 않는다. 3장 이후에 실제로 쓰이는 가정만 최소한으로 적는다(제약이 많으면 평가에 불리하다). 장비·외부 시스템의 품질 수준은 2.1.2 EE List에 둔다.
- **4장 QA별 설계는 서로 연관 짓지 않는다.** 4.1~4.5는 각각 4장 머리말의 「공통 기반 구성」에서 시작해 그 QA의 문제만 푼다. 다른 절의 선택(예: 4.1의 복제 범위, 4.4의 쓰기 줄이기)을 전제로 쓰지 않는다. 여러 절의 결정을 하나의 구조로 합치는 일은 5장에서 한다. 한 절을 검토할 때는 그 절만 고친다.
- ID 체계는 BG-xx, SF-xx, UC-xx, QA-xx, DD-xx를 쓴다. 모든 장에서 같은 ID와 명칭을 써야 한다.
- 본문은 한국어로 쓰고, 용어는 양식의 영문 항목명을 그대로 쓴다(예: Stimulus, Response Measure).
- **품질 속성과 tactic 이름은 교재 목록에 있는 것만 쓴다.**
  - QA Type: Interim 피드백 99쪽 ISO/IEC 25010:2023 도표의 빨간 항목만 쓴다. 주특성 Performance Efficiency, Interaction capability, Reliability, Security, Safety. 부특성 Functional Correctness, Interoperability, Availability, Adaptability, Scalability, Installability, Modifiability, Testability(빨간 항목이 아닌 Time Behaviour, Capacity, Recoverability, Fault Tolerance 등은 쓰지 않는다). 정리: `study-docs/professor-materials/02-interim-report-feedback.md` 8.4.
  - tactic: Design Concepts의 품질 속성별 tactic 목록(Availability는 p.46 도표)에 있는 이름만 쓴다. 정리: `study-docs/professor-materials/03-design-concepts.md` 4장. 목록에 없는 장치(예: 중재 서버)는 가장 가까운 tactic(예: Monitor)으로 묶어 설명한다.
