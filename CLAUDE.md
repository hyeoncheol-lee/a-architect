# 작업 기본 규칙 (반드시 지킬 것)

이 저장소는 AA 인증과제(개인 과제) **「공공 자전거 대여 시스템」 소프트웨어 아키텍처 명세**를 작성하는 곳이다.
과제 원문은 `study-docs/과제.md`이다.
아래 규칙은 메인 세션과 모든 subagent에 똑같이 적용한다.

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
  - md 파일 안에 ` ```mermaid ` 블록으로 원본을 둔다.
  - 그림 번호와 제목, 다이어그램에 대한 짧은 설명을 함께 적는다.
  - 결과물은 규칙 3의 도구로 만들어 같은 장 폴더의 `diagrams/` 아래에 둔다.

## 규칙 3. 그림은 `support/diagrams` 도구로 그린다

모든 다이어그램은 `support/diagrams/tools`의 변환 도구로 만든다.
그리는 규칙(40 격자, 도형 크기, 선, 색, 표기)은 `support/diagrams/README.md`를 따른다.

**절차**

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
  - 인터페이스 화살표에는 `«ui»`나 `«https»` 같은 stereotype과 이름을 붙인다.
  - multiplicity는 `class <노드> note`로 만든 Note를 점선 `-.-`으로 연결해 표시한다.
- 도구가 지원하지 않는 그림(Sequence, Component의 포트·ball/socket, Deployment의 cube)은 그리기 전에 방법을 사용자와 정한다. 그림 원본이 머메이드라는 원칙은 그대로 지킨다.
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
  - 강의나 교수에 대한 언급
- 다른 프로젝트의 사례와 문구를 가져오지 않는다.
  - 예: 취약계층 돌봄, 엘리베이터, 주차장, 스마트홈, 열람실, 창고 공조.
- 양식의 `<작성 방법>`, `<예시>` 블록과 예시 표 내용(Elevator 등)은 남기지 않는다.
- 메타 서술을 쓰지 않는다.
  - 예: "이 절은 ~ 기준을 충족하도록 작성하였다", "~를 고려하여 BG와 구분하였다", "누락되지 않도록 ~를 추가하였다".
  - 설계 근거는 **이 시스템의 요구·품질·제약** 관점으로만 쓴다.
- AI나 도구가 작성했다는 표시, 작업 과정 설명을 넣지 않는다.
- 저장하기 전에 위 금지 표현이 있는지 확인한다.
  - 예: `grep -rnE "체크리스트|피드백|작성 방법|가이드|채점|평가 기준|취약계층|엘리베이터|Elevator" 0*/`

## 기타

- ID 체계는 BG-xx, SF-xx, UC-xx, QA-xx, DD-xx를 쓴다. 모든 장에서 같은 ID와 명칭을 써야 한다.
- 본문은 한국어로 쓰고, 용어는 양식의 영문 항목명을 그대로 쓴다(예: Stimulus, Response Measure).
