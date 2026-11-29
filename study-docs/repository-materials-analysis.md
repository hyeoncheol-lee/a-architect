# 저장소 자료 분석 (AA 인증과제)

> 분석일: 2026-11-29 · 대상: `study-docs/`, `support/`, 장별 폴더(01~05)

---

## 1. 저장소 구성

| 경로 | 내용 | 성격 |
|---|---|---|
| `study-docs/2026 AA 인증과제-보고서-양식-v4.2.docx` | 제출 보고서 양식(6개 장 + 장마다 `<작성 방법>`) | **제출 양식** |
| `study-docs/2026 AA 아키텍쳐 개론 11월 updated.pdf` (126p) | 이찬근 교수(중앙대)의 SA 개론 + 인증과제 리포트 작성 가이드 | **강의 자료** |
| `study-docs/software-architecture-spec-template-analysis.md` | 양식 docx를 장별로 분석한 문서(기존) | 분석 노트 |
| `support/취약계층돌봄-Interim-Report-Feedback-요약.pdf` (237p) | 「아키텍처 요구사항 검토」: 1~3장 피드백 | **채점 관점 자료** |
| `support/취약계층돌봄-Final-Report-Feedback-요약-1.pdf` (296p) | 「아키텍처 설계 검토」: 4~5장 피드백 | **채점 관점 자료** |
| `support/diagrams/` (+ 같은 내용의 `.zip`) | 머메이드 → draw.io → PNG 변환 도구와 다이어그램 규칙 | 작성 도구 |
| `01-Project_Overview/` ~ `05-Architectural_Design_Description/` | 비어 있음(`.gitignore`만 있음) | 작업 공간 |

- 장별 폴더는 1~5장만 있고 **6장 Epilogue 폴더는 없다.**
- 기존 분석 노트의 7절은 **전자칠판** 프로젝트에 대입해 보지만, `support/` 자료는 모두 **취약계층 돌봄 시스템**에 관한 것이다. 이 과제의 실제 대상 시스템과 그 시스템의 **CEP 안내 자료(문제 설명서)** 는 저장소에 없다.

---

## 2. 과제의 뼈대: 강의 자료와 양식의 공통 흐름

```
Stakeholder → BG(지표·목표치) → SF → UC(상위 5개) / QAS(5개)
   → QA별 Design Goal → 후보 설계안(CDA) 비교 → Decision
   → Structure View(노드별) / Behavior View(UC별 Sequence) / Deployment View
```

강의에서 강조하는 방법론은 다음과 같다.
- **ADD 3.0**: 첫 반복에서 Reference Architecture와 Deployment Pattern으로 큰 그림을 만든다. 그다음 Primary Functionality를 반영하고, QA마다 Tactic을 더한다.
- **Design Concepts 5종**: Reference Architecture, Deployment Pattern, Architecture Style, Tactics, Externally Developed Components.
- **QA 분류**는 ISO/IEC 25010을, 측정 지표는 ISO/IEC 25023을 따른다.
- **QAW / Utility Tree**로 QA를 고르고 (Importance, Difficulty)를 매긴다.

**11월 차수에서 범위가 바뀐 부분(강의 자료 기준)**

| 항목 | 상태 |
|---|---|
| Business Context Diagram | 생략(Skipped in current CEP) |
| External Interface List(별도 표) | **인증과제에 포함 안 됨**. 단, Context Diagram 위에 인터페이스 이름·방향을 그리는 것은 필요함 |
| 3.3 Constraints | **인증과제에 포함 안 됨** |

---

## 3. 피드백 자료에서 뽑은 "감점 포인트" 체크리스트

두 피드백 PDF는 다른 팀의 보고서(취약계층 돌봄, 창고 공조, 스마트홈, 열람실 CCTV, 주차장 등)에 실제로 단 지적을 모은 자료다. 양식의 `<작성 방법>`보다 구체적이어서 **자체 검토 기준**으로 쓰기 좋다.

### 3.1 1~2장 (Interim)
- **이해관계자 애로사항은 비즈니스 관점으로 쓴다.**
  - 지적 예: 보호자의 역할을 "생활 이상 문자를 받고 연락한다"라고 쓰면 시스템을 전제한 서술이다.
  - 시스템이 없을 때의 업무와 어려움을 써야 한다.
- **BG와 시스템 목표를 구분한다.**
  - "이상 상황의 95% 감지", "실제 이상 알림 비율 90%"는 지적 대상이었다. 이런 감지·정확도 목표는 BG가 아니라 시스템(QA) 목표다.
  - BG는 업무 시간 단축, 비용 절감, 가동률처럼 **업무 결과 지표**로 쓴다.
- **External Entity**에는 개발 범위 밖에서 시스템과 직접 입출력하는 대상을 **모두** 넣는다.
  - 예: MMS·Push 발송 서버.
  - 모바일 앱이 개발 범위 안인지 밖인지도 분명히 한다.
- **Multiplicity**는 프로젝트 배경(가구 수, 사용자 수)에서 끌어낸다.
- **EE 설명에 품질 수준을 넣는다.**
  - 사용자: 연령, 언어, 단말 환경, 숙련도. 각각 사용성·성능에 영향을 준다.
  - 장치·시스템: 가용성(다운 빈도, 복구 시간), 성능, 신뢰성.
- **인터페이스 방향은 최초 제어 방향(Client → Server)이다.** 양방향 화살표는 쓰지 않는다.
- **SF Title**은 "수집/저장"처럼 이해관계자에게 의미가 모호한 기능명을 피하고 비즈니스 가치로 쓴다.

### 3.2 3장 Architectural Drivers (Interim)
- **Timer Actor**: 주기적으로 시작되는 동작(예: "10초마다 확인")은 Timer Actor가 트리거해야 한다. 시스템은 스스로 시작하지 않는다.
- **UC를 합칠지 나눌지 판단하는 규칙**
  - 합친다: 설계 관점에서 쪼갠 기능(카드판독+암호확인+출금 → 출금), CRUD(출장신청·조회·변경·취소 → 출장관리), 예약·취소·노쇼(대안 시나리오).
  - 나눈다: 사용자 관점에서 서로 다른 기능(입출금 → 입금, 출금), Actor가 다른 기능(구매신청 / 도서구매).
  - 검색 후 반드시 예약한다면 UC 1개, 검색만 할 수도 있다면 UC 2개로 둔다.
- **UC 이름**에는 기능을 뜻하는 동사를 넣고, 사용자 입장에서 짓는다("접수"는 시스템 입장이라 지적됨).
- **Association**
  - Context Diagram의 인터페이스와 존재·방향이 일치해야 한다.
  - 입출력이 있는 Actor는 빠짐없이 연결한다.
  - 첫 Step의 주어와 일치해야 한다.
- **`<<include>>` / `<<extend>>`**
  - Included UC는 Including UC를 언급하지 않는다.
  - UC마다 사용자 인증을 include하면 사용성 측면에서 지적받는다.
- **시나리오 구분**
  - 실제 운영 중 일어날 수 있는 상황은 대안 시나리오다.
  - 오류는 예외 시나리오이며, 내부 오류보다 **통제할 수 없는 외부 오류**를 우선한다.
  - 예외 시나리오는 가용성 QAS와 대상·장애 유형이 일치해야 한다.
- **QA Type**은 ISO 25010 기준으로 고른다.
  - 예: "제어 정확성"은 신뢰성이 아니라 정확성으로 분류해야 한다고 지적됨.
  - 예: "장애 탐지 보고 시간"은 성능이 아니라 가용성이다.
- **Stimulus**는 객관적으로 재현할 수 있을 만큼 구체적으로 쓴다. 성능 QA라면 양, 주기, 분포까지 적는다.

### 3.3 4장 Design Decision (Final)
- **QA 하나에 DD 하나**: 한 DD로 여러 QA를 동시에 달성한다고 주장하면 지적받는다(성능+변경용이성 등).
- **Design Goal은 QA별 질문으로 구체화한다**
  - 성능: 입력 → 처리 → 출력 경로 중 **병목**과 부족한 자원이 무엇인가.
  - 가용성: 탐지 대상(Source), Fault 유형(Stimulus), 탐지·복구 결과(Response), 속도(Measure)가 각각 무엇이고 왜 어려운가.
  - 변경용이성: 변경 항목(Stimulus), 반영 시점(Environment, 개발 시점인지 실행 시점인지)이 무엇이고 왜 어려운가.
- **후보안은 같은 문제, 같은 수준, 같은 View로 비교한다**
  - 목적이 다른 패턴끼리 비교하지 않는다(Adapter는 구조 패턴, Abstract Factory는 생성 패턴).
  - 프로세스 crash를 탐지해야 하는데 노드 수준의 Ping/Echo를 쓰면 불일치다.
  - 개발 시점 변경용이성(Abstract Common Services)과 실행 시점 변경용이성(Plug-in)을 섞어 비교하지 않는다.
  - 유지보수성은 Structure View로, 성능·가용성은 Deployment View로 설계한다.
- **목표 QA에 장점이 없는 후보안은 내지 않는다.**
- **구체성**: 무엇을 replication·cache하는지, 언제·어떻게 동기화하는지, Hot/Warm/Cold Spare의 복구 시간과 상태 수준을 적는다.
- **장단점은 영향의 크기로 쓴다**
  - "오버헤드가 있다"로 끝내지 말고, 오버헤드가 몇 ms이고 목표치를 위협하는지까지 쓴다.
  - 선택안의 단점은 위험 분석 후 대책을 세우고, 그 대책을 실제 설계 그림에 반영한다.

### 3.4 5장 Design Description (Final)
- **컴포넌트 식별 규칙**

  | 상황 | 컴포넌트 유형 |
  |---|---|
  | 사용자 입력 | UI 컴포넌트 |
  | 다른 노드·장치에서 들어오는 입력 | Front Controller |
  | 다른 노드·장치로 나가는 출력 | Gateway |
  | 외부 데이터 접근 | DAC (Data Access Component) |
  | OS·미들웨어 접근 | Wrapper |

- **Layer**는 상위에서 하위로 가는 단방향 의존만 허용한다. 메시지 큐처럼 다른 노드에 있는 것은 하단 Gateway로 접근한다.
- **컴포넌트 = 변경·빌드·배포의 단위**
  - 높은 응집도, 낮은 outgoing 결합도(High Fan-out은 피함)를 지킨다.
  - CCP/CRP/REP 원칙으로 판단한다. 예: 탐지와 복구를 함께 바꾼다면 컴포넌트 1개, 따로 바꾼다면 2개.
- **Interface 원칙**
  - ISP를 지킨다(장치·Client별로 분리).
  - 구현을 암시하지 않는다. 암시하면 DIP·OCP 위반으로 지적받는다.
  - 이름이 같은 인터페이스는 기능도 같아야 한다.
- **Façade를 남용하지 않는다.** 메시지 하나를 여러 컴포넌트에 나눠 보내는 것은 Façade가 아니다.
- **Sequence Diagram**
  - lifeline은 컴포넌트, message는 인터페이스 operation이다.
  - UC와 동작이 일치해야 하고, 노드 구획을 표시한다.
- **Deployment View**
  - EE는 «external» 노드로, External Interface는 Comm. Path로 이어진다. 존재·방향·Protocol·multiplicity가 모두 맞아야 한다.
  - 서버 → 스마트폰 방향 Comm. Path는 지적 대상이다.
  - 상대 노드가 N개면 LB, Broker 같은 선택 장치를 설계한다. 단, Primary가 1대인데 LB를 두면 지적받는다.
  - HTTP(S)를 쓰면 Web Server가 필요하다. 이처럼 «execution environment»는 Protocol과 맞아야 한다.
  - 서버가 1대뿐이라면 다운 시 대책을 적는다.
  - Comm. Path의 Protocol·방향은 Gateway port의 Protocol, Provided·Required 인터페이스와 일관되어야 한다.

---

## 4. 다이어그램 도구(`support/diagrams`) 요약

- **방식**: 머메이드(.mmd)를 원본으로 두고, `mmdc` 렌더 SVG에서 좌표를 추출해 **편집 가능한 draw.io**로 만든 뒤 PNG로 렌더한다.
- **규칙**
  - 40 격자를 쓴다. 사각형은 200×80, 원은 160×160, 액터는 40×80이다.
  - 선은 직교선이고, 교차는 arc로 표시한다.
  - 점선은 문서 하나에서 한 가지 의미로만 쓴다.
  - 색은 머메이드 기본 테마를 따른다.
  - 본문에 적은 설계 기법(예: Ping/Echo)은 그림에도 보여야 한다. 실제로 지적받은 항목이다.
- **한계**
  - 최소판은 flowchart만 지원한다. Sequence와 UML Component 표기는 원 저장소의 전체 생성기 `tools/`에 있지만, 이 저장소에는 없다.
  - 글꼴은 Malgun Gothic으로 고정되어 있다.
- **필요 환경**: Node 18+, Python 3.9+, Playwright, `@mermaid-js/mermaid-cli@11.4.2`, draw.io의 `viewer-static.min.js`.
- `support/diagrams/tools/`의 `.js`는 이미 이름이 정상이다(`.txt`를 뗄 필요 없음). zip 안의 파일만 `.js.txt`이다.

---

## 5. 착수 전에 확인할 사항

1. **대상 시스템이 무엇인가?** 전자칠판(기존 분석 노트 7절), 취약계층 돌봄(support 자료), 다른 주제 가운데 무엇인지 정해야 한다.
2. **CEP 안내 자료(시스템 설명서)**: 양식 2.3절이 "안내 자료에 없는 가정"을 요구하므로 원문이 필요하다. 저장소에 추가해 달라.
3. 팀 과제인지 개인 과제인지, 제출 일정(Interim·Final)은 언제인지.
