# Interim 리포트 피드백 (교수 제공 PDF, 원문 요약)

원문: study-docs/not-markdown/2026 AA 11월 Interim-Report-Feedback.pdf (작업 자료, 보고서 본문 아님)

## 0. 문서 성격과 읽는 법

- 총 114쪽 슬라이드. 표지 제목은 「인터림 리포트 피드백」이다.
- 개별 학생 보고서에 대한 항목별 채점 코멘트가 아니라, 제출된 Interim 리포트들 전반에 대한 공통 피드백이다. 체크리스트 형태의 평가 기준 슬라이드, 예제 슬라이드, 오류 사례(「Find What is Wrong」)와 코멘트 슬라이드가 섞여 있다.
- 쪽 번호는 PDF 쪽 번호이다. 장 구분은 원문 슬라이드 구성(Project Overview 7~22쪽, System Overview 23~40쪽, Architectural Drivers 41~114쪽)을 따랐다.
- 한국어 문구는 원문 그대로 인용했다. 긴 문단은 「요약」으로 표시했다. 영어로만 된 개념 설명 슬라이드(include/extend/generalization 정의, ISO 25010 표, QAS 6요소 정의)는 항목화하지 않고 8장에 목록만 적었다.
- 그림만 있고 추출되는 글이 없는 쪽(그림 속 글자는 읽지 못함)은 「그림 쪽」으로 표시했다. 해당 쪽: 21, 22, 27(하단 그림), 28, 38, 44, 46, 48, 50, 52, 54, 66, 73, 90, 91, 92, 111.
- 분류(카테고리): Stakeholder, BG, SF, EE, EI, Context Diagram, UC 다이어그램, UC 명세, QA, 제약, 평가, 일반, 형식.

## 1. 평가 범위와 비중 (2~3쪽)

### F-01 보고서 평가 범위 및 비중 (2쪽) [평가]
- 총점 600. Interim 30%(180점), Final 70%(420점).
- Architectural Requirement 파트: 1장 Project overview, 2장 System overview, 3장 Architectural Drivers. 표의 비중 값 배치: 1장 10%, 2장 10%, 3장 70%(Interim 열), 3장 15%(Final 열). 표 레이아웃이 추출 과정에서 흐트러져 열 대응은 원문 불명확. 「원문 불명확」
- Architectural Design 파트: 4장 Architecture Design Decision 40%, 5장 Architecture Design Description 35%(Final 열로 추정). 원문 불명확. 「원문 불명확」
- Conclusion 파트: 6장 Epilogue, Overall Traceability 10% / 10%.

### F-02 Interim 리포트 평가 항목 비중 (3쪽) [평가]
| 가중치 | 점검사항 |
|---|---|
| 10 | Project Overview |
| 10 | System Overview |
| 15 | Use Case Diagram 충실도/정확성 |
| 15 | Use Case Description 충실도/정확성 |
| 10 | Use Case 다이어그램과 명세와의 일치성 |
| 30 | Quality Attribute Scenario |
| 10 | Overall Tracebility |

### F-03 Interim 산출물 구성 (5쪽) [형식]
- 1장 Project Overview: 1.1 Project Background, 1.2 Stakeholder List, 1.3 Business Goal List
- 2장 System Overview: 2.1.1 System Context Diagram, 2.1.2 External Entity List, 2.2 System Feature List, 2.3 Assumptions about the System
- 3장 Architectural Drivers: 3.1 Primary Functionality, 3.2 Quality Attribute Scenario
- 4~6장은 Interim 범위가 아님(표에 장 이름만 있음).

### F-04 Basic Concepts (6쪽) [일반]
- 1장 Project Overview와 2장 System Overview의 관계: Business Context Diagram, Stakeholder, Business Goal은 「Why do stakeholders need a system?」에 해당.
- System Context Diagram, System Feature는 「What features does the system have to achieve the goal?」에 해당.
- 3장 Architectural Drivers(Use Case, QA Scenario, Constraint)는 「How can the features be provided by the system?」에 해당.

## 2. 1장 Project Overview (7~22쪽)

### 2.1 1.1 Project Background

#### F-05 Project Background 작성 기준 (9쪽) [일반]
- 원문: 「Describe the project and its purpose and scope」 / 「That is, describe the background information on the domain of your system in order to help stakeholders understand the project and the system.」

### 2.2 1.2 Stakeholder List

#### F-06 Business Context Diagram은 인증과제에 포함되지 않음 (10쪽) [Stakeholder]
- 원문 제목: 「Business Context Diagram (인증과제 포함 안됨)」. 조직 수준에서 기업·조직 간 관계와 정보 교환을 보여 주는 도식이라는 설명(영문). 그림에는 Central Entity(Stakeholder), Stakeholder, Stakeholder Interface가 있다.

#### F-07 Stakeholder 식별 기준 (11쪽) [Stakeholder]
- 「Stakeholder: 시스템이 아니라 비즈니스 관점에서의 이해관계자」
- 「System이 운영될 조직(Central Entity)과 관련된 이해관계자(조직)이 모두 식별되었는가?」
- 「사용자를 포함하여 획득, 개발, 인증, 배포/판매, 운영/관리, 유지보수 등 다양한 이해관계자(조직)이 식별되었는가?」
- 「서비스/시스템은 이해관계자가 아님」
- 「개발조직도 중요한 stakeholder」

#### F-08 이해관계자 예: 창고 공조 시스템 (12쪽) [Stakeholder]
- 표 머리글: 「Stakeholder / 업무 애로사항/관심사 ➔ BG로 연결」. 창고 운영자, 화주, 공조시스템 개발업체, 센서/공조 장치 제공 업체별 관심사(예: 가동률, 보관 비용, 시장 점유율, 유지관리 비용)를 나열한 예시. 이해관계자별 업무 애로사항/관심사가 BG로 이어진다는 구조를 보이는 예이다.

#### F-09 이해관계자 예: 공공자전거 대여시스템 (13쪽) [Stakeholder]
- 이 시스템을 대상으로 한 예시 목록: 「이용자 / 관리자 / 결제 대행사 / 운영기관 / 관제센터 직원 / 재배치 기사 / 정비 업체 / 개발조직 (우리 시스템 개발, 앱 개발 등) / 지자체 / 문화체육관광부, 국토교통부」

#### F-10 Stakeholder List 점검 기준 (14쪽) [Stakeholder]
- 「Business Context Diagram의 각 Stakeholder에 대하여 기술하였는가?」
- 「Business Goal을 이해에 도움이 될 수 있는 역할, 관심사/애로사항 등의 배경을 기술하였는가?」
- 「시스템 관점이 아니라 비즈니스 관점에서의 관심사/애로사항」
- 「Business Goal을 고려하여 Stakeholder를 상세하게 분류하였는가?」

#### F-11 Stakeholder List 예 (15쪽) [Stakeholder]
- 예시 표(다른 도메인의 주차장 예). 항목 구조: Stakeholder, Description에 「배경:」과 「관심사:」를 둠. 이해관계자 예: 사용자, 소유주, 시스템 관리자, 시설 관리자, 요금 관리자, 시스템 개발자. 「관심사」는 운영 편의, 비용, 장애 대응 등 비즈니스 관점으로 쓴 형태.

### 2.3 1.3 Business Goal List

#### F-12 BG 제시 방식 (16쪽) [BG]
- 「각 이해관계자 별로 시스템 개발의 목표/필요성이 제시되어야 함」
- 판매: 고객 만족도 개선, 시장 점유율 확대, 매출 증대
- 운영: 운영 비용 절감, 안전성 확보
- 사용: 업무 효율성 개선
- 검사/인증: 검사/인증 편의성, 검사/인증 비용 절감
- 시스템 개발: 개발 편의성 개선, 개발 비용 절감
- 시스템 유지보수: 유지보수 편의성 개선, 비용 절감

#### F-13 Business Goal 점검 기준 (17쪽) [BG]
- 타당성: 「시스템이 아니라 비즈니스 수준에서의 목표 제시」, 「Business goal이 해당 이해관계자의 역할/애로사항과 부합되는가?」
- 명확성: 「business goal의 달성 여부를 판단할 수 있도록 명확한가? (달성 여부, 달성 수준을 평가할 수 있는 객관적 기준/수치 제시)」
- 달성 가능성: 「Business goal이 시스템을 통하여 달성될 수 있는가? 즉 추후 설정되는 System feature를 통해서 business goal의 실현이 가능한가?」, 「제시된 목표치가 시스템을 통해서 달성이 가능한 수치인가?」

#### F-14 BG 타당성의 이해관계자별 예 (18쪽) [BG]
- 최종 사용자: 업무 편의성/효율성 개선, 만족도 개선
- 비즈니스 관리자/운영자: 고객 만족도 개선, 시장 점유율 확대, 매출 증대, 관리/운영 비용 절감
- 시스템 개발/판매 조직: 개발 측면(개발 편의성 개선, 개발 비용 절감), 판매 측면(시장 점유율 확대, 매출 증대)
- 시스템 관리자/운영자: 비즈니스 연속성 제고, 고객(비즈니스 관리자/운영자) 만족도 제고
- 시스템 유지보수 조직: 유지보수 편의성 개선, 유지보수 비용 절감, 고객(시스템 관리자/운영자) 만족도 개선

#### F-15 Goal – Feature – Requirement 예 (19쪽) [BG][SF]
- 건물주 예(다른 도메인): 안전사고 연 1건 이내를 목표 → BG 「명성 실추 예방」, SF 「안전사고 방지」, Requirement 「안전 사고 장비에 대한 사전 점검 시점 안내, 이상 상황 실시간 모니터링」.
- 운영 업체 예: 인건비 10% 절감 → BG 「인건비 10% 절감」, SF 「최적의 점검 주기 제시」, Requirement 「장비 중요도 별 점검 주기 결정」.
- 두 예 모두 BG는 이해관계자의 비즈니스 목표(정량 목표 포함), SF는 그 목표를 위한 기능 수준, Requirement는 더 구체적인 요구 수준으로 나뉜다.

#### F-16 BG vs Feature vs Requirement (20쪽) [BG][SF]
- 그림: Stakeholder 관점의 BG는 Why(Project Overview), System Feature는 What(System Overview), Developer 관점의 Functional Requirement와 Quality Requirement는 How(Architectural Drivers).

#### F-17 사례 지적: BG의 달성을 체크할 수 있는 정량적 목표 부재 (21쪽) [BG]
- 원문 제목 그대로: 「BG의 달성을 체크할 수 있는 정량적 목표 부재」. 아래 그림은 제출 리포트의 BG 표 캡처로 보이나 그림 속 글자는 읽지 못함(그림 쪽).

#### F-18 사례 지적: System feature/Requirement 수준의 BG (22쪽) [BG]
- 원문 제목 그대로: 「System feature/Requirement 수준의 BG」. 그림 쪽(그림 속 글자는 읽지 못함).

## 3. 2장 System Overview (23~40쪽)

### 3.1 2.1.1 System Context Diagram

#### F-19 System Context Diagram 점검 기준 (26쪽) [Context Diagram]
- System: 「개발 대상을 의미함」, 「하나의 요소로 표현하며 시스템 내부 구조를 표현하지 않음」
- External Entity:
  - 「System의 개발 범위 외부의 대상이어야 한다」
  - 「시스템과 직접적으로 상호 작용하는 모든 대상(사용자, 시스템, 장치 등)이 External entity이다」
  - 「Stakeholder 중에서 System과 interaction하는 사용자는 external entity에 해당된다」
  - 「Use Case Model의 actor와 일치한다」
  - 「프로젝트 범위 및 BG에 부합되도록 각 EE에 대한 Multiplicity 추정값과 근거 제시 필요」
  - 「External entity의 명칭이 구체적이며 해당 Entity의 역할을 의미하고 있는가?」
- External Interface:
  - 「External entity와 시스템 간의 communication channel 별로 interface를 정의한다」
  - 「Interface의 화살표 방향은 최초 제어의 방향을 나타낸다」
  - 「Interface의 목적/특성 등이 반영된 이름을 정의한다」

#### F-20 사례 지적: 개발 범위 밖에 두어야 할 대상과 장비 EE (27쪽) [Context Diagram][EE]
- 원문: 「External Entity」 / 「System의 개발 범위 외부에 존재하는 것!」
- 코멘트 박스 2건(과제 입력 문서의 요청 문구 인용으로 보임): 「고장판별 기능을 우리 시스템의 설계 범위 내로 설정해주시기 바랍니다.」 / 「거치대에 설치된 개별적 장치들을 EE로 설정해주시기 바랍니다.」
- 화살표 주석: 「→ 설계시에는 거치대 시스템들을 대표하는 Gateway 장치로 연계 가능」
- 하단 그림은 그림 쪽.

#### F-21 사례 지적: Uncompressed Block으로 System 표현 (28쪽) [Context Diagram]
- 원문: 「Uncompressed Block으로 System표현」, 「단, 이미 그러한 설계가 constraint로 주어졌으면 OK」. 그림 쪽(그림 속 글자는 읽지 못함). System을 내부 구성 블록으로 펼쳐 그린 사례를 가리키는 것으로 보이나 원문 불명확. 「원문 불명확」

### 3.2 2.1.2 External Entity List / External Interface

#### F-22 External Entity List 점검 기준 (29쪽) [EE]
- 「System Context Diagram의 모든 External Entity에 대하여 기술되었는가?」
  - 「External entity는 개발 범위 외부의 대상임」, 「External entity는 개발 시스템과 직접적으로 연동(I/O)하는 대상임」, 「External entity는 개발 시스템과 연동(I/O)는 모든 대상임」
- 「External Entity의 유형에 따라서 특성이 기술되었는가?」
  - User: 「사용 패턴」, 「연령별로 UI 조작 용이성에 상당한 차이가 있는지?」
  - System/Device: 「성능, 가용성 (복구 방법) 등」, 「잠금장치 성능과 가용성 (고장시 외부에서 리셋으로 복구 가능?)」, 「결제 대행 시스템의 성능, 가용성」, 「카메라 이미지 데이터 크기」

#### F-23 External Entity List 예와 주의 (30쪽) [EE]
- 예시 표(주차장 도메인): 사용자는 「핵심 기대 사항」과 「시스템 숙련도」, 결제 중계 시스템과 Barrier Controller는 「역할 / 특징 / 사양」(예: 초당 거래 건수, 가용성 99.999% 또는 99%, 유지 보수 중단 시간, HW/OS/Connectivity)으로 기술.
- 강조 박스: 「아키텍처 설계를 위한 외부 연계 시스템의 현황(품질 속성 등)을 파악 하는 것이 목적이며, 우리 시스템에 대해 기대하는 바가 아닙니다.」

#### F-24 External Interface List는 인증과제에 포함되지 않음 (31쪽) [EI]
- 원문 제목: 「External Interface List (인증과제 포함 안됨)」. 참고용 점검 기준:
  - 「System Context Diagram의 모든 External Interface에 대하여 기술되었는가?」
  - 「시스템 관점에서 각 External interface의 역할을 기술한다.」
  - 유형별 방법: User interface / Device interface: Protocol / System interface: Protocol
  - 「품질(성능, 신뢰성, 가용성 등)영향을 줄 수 있는 특성이 기술되었는가?」: 입출력 규모, 입출력 주기/빈도, 입출력 신뢰도

#### F-25 External Interface의 성격 (32쪽) [EI]
- 「인터페이스의 현재 특성(입출력 규모, 빈도, 신뢰성 등)을 그대로 파악하는 것이며 인터페이스에 대한 요구사항이 아님」
- 이 시스템 예: 「예약/대여/반납」은 「빈도 (집중 시간대 고려 필요)」, 「자전거 파손 여부 판단」은 「빈도 (집중 시간대 고려 필요)」와 「용량 (이미지 크기)」.

### 3.3 2.2 System Feature List

#### F-26 SF 개념 (33쪽) [SF]
- 「Business goals are refined into system features by which the goals are realized.」 (BG → SF 예시 표는 영문 출처 예, 『Software and systems architecture in action(2014)』)

#### F-27 System Feature List 점검 기준 (34쪽) [SF]
- 「Stakeholder 관점에서 이해/평가할 수 있는 수준으로 제시되어야 함. 즉, 구체적인 기능/품질을 의미하지 않음」
- 「Business goal을 달성하기 위하여 필요한 시스템이 제공할 feature를 나열. 즉, 관련있는 Business goal 별로 feature가 제시되어야 함.」
- Title: 「시스템의 기능/역할이 아니라 이해관계자의 Business Goal 수준으로 기술」, 「시스템 수준이 아니라 비즈니스 수준에서 기술」
- Description: 「시스템이 어떤 역할을 함으로써 목표로 하는 Business goal을 달성시킬 수 있는 지를 서술함.」, 「즉, 시스템이 제공할 핵심 역할을 통해서 어떻게 Business goal이 충족될 수 있는 지를 서술함.」, 「개발자가 아니라 이해관계자가 이해할 수 있는 수준으로 서술함.」
- Importance: 「Feature의 Importance가 타당해야 함. 즉 관련 Business goal의 Stakeholder들이 동의해야 함.」

#### F-28 System Feature vs System Requirements (35쪽) [SF]
- 「You define high-level requirements that the system need to provide system features.」 / 「System requirements(UC/QA) are derived from system features」
- 그림: System Feature 1 → UC-01, UC-02 / System Feature 2 → UC-03, FR-nn / System Feature k → QA-01, QA-nn.

#### F-29 System Feature List 예제와 표현 수준 (36쪽) [SF]
- 예제 표: SF-01 「시스템 페이지 표시가 빠르게 됨」, SF-02 「서버 장애 탐지 및 복구」, SF-03 「새로운 결제 시스템 지원」, SF-04 「식음료 선택 편의성」(음식점 도메인 예). Description은 이해관계자가 얻는 이익으로 서술.
- 지시문: 「시스템의 기능/역할이 아니라 이해관계자의 Business Goal 수준으로 기술」
- 시스템 수준 → 비즈니스 수준 전환 예: 「장애 탐지/복구, 가용성, 안정성」 → 「24시간 식당 운영 지원」, 「새로운 결제 시스템 지원」 → 「신규 페이 즉시 지원」.

#### F-30 사례 지적: SF가 기능에만 치우침 (37쪽) [SF][QA]
- 제목: 「BG -> System Feature -> QA」
- 「QAS 가용성이 중요 -> Feature에서도 암시되어야 -> BG」
- 「Feature에서 UC로 모델링될 점만 언급하는 리포트 다수」
- 박스: 「System feature에서 기능에 대한 것만 다룰 필요 없습니다. 예를 들어 확장성이 QA에서 중요하게 다뤄진다면 관련된 feature가 언급될 필요가 있습니다.」

#### F-31 사례 지적: QAS를 도출하게 된 System Feature의 표현 부족 (38쪽) [SF][QA]
- 원문 제목 그대로: 「QAS를 도출하게된 System Feature의 표현 부족」. 그림 쪽.

#### F-32 사례 지적: System Feature의 Abstraction 수준 (39쪽) [SF]
- 인용 코멘트(원문 그대로): 「"feature가 UC와 거의 동일한 수준의 정보로 보입니다. system feature는 requirement 보다 상위 수준에서 stakeholder가 주요 기능과 특성을 알 수 있는 정도로 (예를 들어 마케팅 목적의 서비스/시스템에 대한 설명) 작성해주시면 됩니다. "」

#### F-33 2.2 System Feature List 점검 질문 (40쪽) [SF]
- 「System의 Feature가 Stakeholder의 Business goal을 충족시키는데 기여하는가?」
- 「Stakeholder 관점에서 이해/평가할 수 있는 수준으로 제시되고 있는가? 구체적인 기능/품질을 의미하지 않음」
- 「각 System Feature의 중요도가 해당 Business Goal의 중요성과 일관성이 있는가?」
- 「각 Business goal을 위한 System Feature가 제시되었는가?」

### 3.4 2.3 Assumptions about the System
- 이 PDF에는 2.3에 대한 별도 슬라이드나 코멘트가 없다(목차 쪽 5, 24쪽에 항목명만 있음).

## 4. 3장 Architectural Drivers: 3.1 Primary Functionality (41~92쪽, 113쪽)

### 4.1 구성과 위치

#### F-34 3장 구성 (42~43쪽) [형식]
- 3.1 Primary Functionality: 3.1.1 Use Case Diagram, 3.1.2~3.1.6 UC-01~UC-05 [Name]
- 3.2 Quality Attribute Scenario: 3.2.1 QA Scenario List, 3.2.2~3.2.6 QA-01~QA-05 Title Scenario
- 43쪽 그림: System Feature에서 Use Case Description과 Quality Attribute Scenarios가 도출된다.

#### F-35 Use Case Model 예 (44쪽) [UC 다이어그램]
- 그림 쪽. 보이는 글자는 「도서반납완료시점」뿐.

### 4.2 3.1.1 Use Case Diagram

#### F-36 Use Case Diagram 점검 기준 (45쪽) [UC 다이어그램]
- Actor: 「System과 interaction하는 모든 요소가 Actor로 식별되었는가?」, 「System Context Model의 External Entity와 일치하는가?」, 「System의 개발 범위 외부에 존재하는가?」
- Use Case: 「시스템이 제공할 기능을 의미하는가?」, 「모든 기능 요구사항이 Use case로 식별되었는가?」, 「사용자 관점의 궁극적인 결과를 바탕으로 명명되었는가?」, 「다양한 시나리오를 하나의 Use case로 정의하였는가?」
- Association: 「Use case를 위하여 필요한 interaction의 대상 Actor와 모든 Association이 정의되었는가?」, 「각 Association이 System과 Actor간의 실제적인 interaction을 의미하는가?」, 「Association의 방향은 initial interaction을 의미함」, 「Use case의 association은 data flow 가 아니라 communication에 해당」, 「대개 양방향 communication이며, 화살표는 initial interaction을 표시함」

#### F-37 Timer Actor (46쪽) [UC 다이어그램]
- 「특정 시점/주기로 시작되는 동작의 Triggering은 Timer 사용」
- 「상이한 시점/주기로 시작되는 동작은 별도 Timer 사용」
- 「System Context diagram에서는 나타나지 않음」
- 그림 쪽.

#### F-38 연관 관계의 방향 (47쪽) [UC 다이어그램]
- 방향 유형 3가지: 「1) 활성화: 액터가 유스케이스를 활성화 시킴」, 「2) 수행결과 통보: 유스케이스 결과가 액터에게 통보됨」, 「3) 외부서비스 요청: 외부 시스템의 서비스 실행을 요청함」 (표 열 대응은 추출 과정에서 일부 흐트러짐)

### 4.3 「Find What is Wrong」 사례 코멘트 (48~55쪽)

그림은 모두 제출 리포트의 UC 다이어그램 캡처로 보이며 그림 속 글자는 읽지 못함. 코멘트 글만 정리한다. 아래 UC 번호는 해당 사례 다이어그램 안의 번호이다.

#### F-39 사례 1 (49쪽) [UC 다이어그램]
- 「UC14, 9, 5, 13은 현재 활성화 될 수 있는 경로가 없습니다.」
- 「UC6, UC4도 activate하는 액터가 없습니다.」
- 「Include/extend 관계 활용도 고려해보시기 바랍니다.」
- 「문제에서 주어진 대여소 장비들 (거치대 카메라, 키오스크, 잠금장치 등)이 액터로 나타나야 합니다.」

#### F-40 사례 2 (51쪽) [UC 다이어그램]
- 「UC9, UC4, UC5는 현재 활성화 될 수 있는 경로가 없습니다.」

#### F-41 사례 3 (53쪽) [UC 다이어그램][EE]
- 「UC16은 현재 활성화 될 수 있는 경로가 없습니다.」
- 「문제에서 주어진 대여소 장비들이 external system으로 나타나야 합니다. (거치대 카메라, 키오스크, 잠금장치 등)」
- 「고장 판별은 우리가 설계하는 시스템에서 수행해야 합니다.」
- 「extend 관계가 있는 base UC에는 extension point가 정의되어야 합니다.」
- 「관리자가 UC-04를 activate하는 경우가 있는지요?」
- 「거치대 단말 시스템이 UC-04를 activate하는 경우가 있는지요?」

#### F-42 사례 4 (55쪽) [UC 다이어그램]
- 「extend 관계가 있는 base UC에는 extension point가 정의되어야 합니다.」
- 「UC5와 UC17 사이의 association은 잘못된 표현입니다.」
- 「UC10->UC11, UC11->UC12 등 UC 간의 association은 잘못된 표현입니다.」

### 4.4 UC 식별 (56~60쪽)

#### F-43 Use Case 점검 기준 (56쪽) [UC 다이어그램]
- 「UC는 시스템이 제공하는 기능」: 타당성 「UC는 시스템이 제공하는 기능이어야 함」, 완전성 「시스템의 모든 기능은 UC로 식별되어야 함」
- UC 식별 방법: 「사용자 관점의 기능 단위」, 병합(사용자 관점에서 너무 세분화된 경우 하나의 UC로), 분할(사용자 관점에서 복수 개의 기능인 경우 기능별로 UC 분할)

#### F-44 UC 타당성 예제 (57쪽) [UC 명세]
- 「UC는 시스템이 제공하는 기능이어야 함」. 잘못된 예: UC-05 「유지보수」(개발업체의 배포, 연동 테스트, 시스템 대체 등 개발업체/운영자의 작업을 단계로 기술한 UC). 시스템이 제공하는 기능이 아닌 활동을 UC로 쓰지 말라는 사례이다.

#### F-45 UC 병합 기준 (58쪽) [UC 다이어그램]
- Case 1) 「설계/구현 관점에서 세분화된 여러 기능 ➔ 하나의 UC로」 예: 「카드판독, 암호확인, 출금처리, 현금인출 ➔ 출금」
- Case 2) 「유관한 기능(즉 여러 시나리오)은 개별 UC가 아니라 하나의 UC로」 예: 「현금 입금, 수표 입금 ➔ 입금」
- Case 3) 「CRUD는 하나의 UC로; CRUD 별 UC가 아니라 하나의 UC로」 예: 「출장신청, 출장조회, 출장변경, 출장취소 ➔ 출장관리」

#### F-46 UC 분리 기준 (59쪽) [UC 다이어그램]
- Case 1) 「동일 Actor에게 구분되는 기능들」 예: 「입출금 ➔ 입금, 출금」
- Case 2) 「동일 Actor에게 분리되는 기능들」 예: 「기차표검색/예약 ➔ 기차표 검색, 기차표 예약」, 「기차표예약/결제 ➔ 기차표 예약, 기차표 결제」
- Case 3) 「다른 Actor에 의해서 시작되는 기능들 ➔ Actor 별로 UC」 예: 「도서구매관리 ➔ 구매신청(도서관이용자), 도서구매(구매담당자)」

#### F-47 UC 간 선후 관계 (60쪽) [UC 다이어그램]
- 「유스케이스 간의 선/후행 관계는 액티비티 다이어그램을 이용해서 표현할 수 있다.」 (예: 신용대출시스템의 대출신청, 대출심사, 대출집행, 대출상환)

## 5. 3장 Use Case Description (61~92쪽)

#### F-48 Use Case Scenario (61쪽) [UC 명세]
- 「Scenario specifies the specific interaction between the system and the associated actors」, 「시스템과 액터간의 인터랙션을 기술한다.」 (ATM 출금 예)

#### F-49 작성 분량 (62쪽) [UC 명세][형식]
- 「Use case diagram의 각 Use case에 대하여 명세를 하였는가?」
- 「use case diagram으로 유스케이스 최대 20개 도출」
- 「use case text는 유스케이스 5개 작성」

#### F-50 유스케이스 명세서 항목 (63쪽) [UC 명세]
- 유스케이스 이름: 「명확한 동사구 형태로 표현」
- 개요: 「모든 이해관계자는 가장 먼저 유스케이스 명세서의 개요 항목을 통해서 유스케이스를 이해한다.」
- 관련 액터: 「주 액터와 보조 액터를 구분하여 기록 한다.」
- 우선 순위: 「기능의 중요도와 개발 난이도를 바탕으로 결정된다.」
- 선행조건: 「유스케이스의 시작 시 만족되어야 할 조건으로서 만족되지 않으면 유스케이스는 시작되지 않는다.」
- 후행 조건: 「유스케이스의 종료 시 만족해야 하는 조건으로 유스케이스의 정상 동작 여부에 대한 최소한의 판단 기준으로 사용될 수 있다.」
- 시나리오: 「하나의 유스케이스에는 기본 시나리오과 대안 시나리오로 구분하여 기술한다.」
- 비기능적 요구사항: 「성능, 신뢰도, 보안 등 이 유스케이스와 관련된 비기능적 요구사항을 기술한다.」
- (긴 문장은 항목명 뒤 핵심 구절만 인용하고 나머지를 요약함.)

#### F-51 Pre-condition / Post-condition 점검 (64쪽) [UC 명세]
- Pre-condition: 「해당 시나리오의 시작 시점에서 필요한/타당한 조건인가?」, 「System이 선행 조건에 대한 판단과 대처를 할 수 있는가?」 (예: 「유저의 로긴 유무」, ATM의 거래 가능 현금 충분 정도)
- Post-condition: 「해당 시나리오의 종료 시점에서 필요한/타당한 조건인가?」

#### F-52 잘못된 선행 조건 사례 (65쪽) [UC 명세]
- 사례: 「응찰」 UC의 precondition 「응찰조건: 현재 최고가보다 더 높은 가격으로 응찰한다」. main flow 1단계에서 현재 최고 가격을 표시한 뒤 2단계에서 응찰한다. 시나리오 중에 일어나는 행위를 선행조건에 적은 사례로 제시됨(명시적 해설문은 없음, 원문 불명확). 「원문 불명확」

#### F-53 선/후행 조건에 action 기재 (66쪽) [UC 명세]
- 제목: 「선/후행 조건에 action 기재」. 그림 쪽(그림 속 글자는 읽지 못함). 113쪽 공통 코멘트(F-69)와 같은 취지로 보임.

#### F-54 후행조건 (67쪽) [UC 명세]
- 「유스케이스 수행 전과 수행 후의 시스템의 상태 변화에 대한 제약으로 표현된다.」

#### F-55 Flow of events 점검 기준 (68쪽) [UC 명세]
- 「각 Step은 System이 제공할 기능만을 기술하고 있는가?」
- 「각 Step은 오직 하나의 System 또는 Actor의 동작이 명시되었는가? 즉 System/Actor를 주어로 하는 능동태 문장으로서 하나의 동작/행위만을 표현하였는가?」
- 「각 Step은 구체적인 interaction을 명확하게 기술하였는가? 즉 Actor와의 입력/출력이 구체적인가?」
- 「Use case diagram에서 해당 Use case와 Association된 모든 Actor가 언급되었는가?」

#### F-56 시나리오 문체: 도메인 용어 (69쪽) [UC 명세]
- 「시나리오는 명확하고 이해가 용이한 문장 스타일로 기술해야 한다.」
- 「유스케이스 시나리오를 기술할 때는 개발자의 기술적인 용어를 사용하지 않고 도메인의 용어를 사용한다.」
- 피해야 할 용어 예: 트랜잭션, 쓰레드, 태스크, 데이터베이스, 자료구조, 파일, save/load, 네트웍, 소켓, IP, XML

#### F-57 시나리오 문체: 능동태 (70쪽) [UC 명세]
- 「각 스텝은 주어는 시스템 또는 액터를 주어로는 능동태의 문장으로 기술한다.」
- 부적절 → 적절 예: 「카드가 삽입된다.」 → 「ATM사용자는 카드를 삽입한다.」 / 「암호입력화면이 보인다.」 → 「시스템은 암호입력화면을 출력한다.」 / 「출금처리결과를 소켓으로받는다.」 → 「은행서버시스템은 출금처리결과를 시스템에게 전달한다.」 / 「검색 키워드가 입력된다.」 → 「도서관사용자는 도서 검색을 위한 키워드를 입력한다.」 / 「로그인 실패 메시지가 출력된다.」 → 「시스템은 로그인 실패 메시지를 출력한다.」

#### F-58 include 관계 (71~73쪽, 78~82쪽) [UC 명세][UC 다이어그램]
- 영문 정의 슬라이드 71~72쪽(항목화하지 않음, 8장 참조).
- 78쪽 「유스케이스 포함이 필요한 상황」: 출금/이체 시나리오에서 「C1, C2, C3 스텝이 공통임 !」
- 79쪽: 「포함 유스케이스는 두 개 이상의 유스케이스의 부분적인 공통 시나리오를 표현한다.」 그림은 출금/이체가 암호확인·카드판독을 <<include>>. 기초 유스케이스 / 포함 유스케이스 / 추상 유스케이스 라벨 있음.
- 80~82쪽: 공통 단계를 별도 UC(카드판독, 암호확인)로 빼고 기초 UC 시나리오에서 「카드판독 유스케이스를 포함한다.」 「암호확인 유스케이스를 포함한다.」로 쓰는 변환 예.

#### F-59 extend 관계 (74~77쪽, 83~88쪽) [UC 명세][UC 다이어그램]
- 영문 정의 슬라이드 74~77쪽(8장 참조). 76쪽: 「There is an extension point overdueBook just before step 4 of the flow of events」, 「Extension points are not numbered, as they are not part of the flow」
- 83쪽 「유스케이스 확장이 필요한 상황」: 도서반납 시나리오 중 연체 시 연체료 계산·기록. 「연체료 부과는 도서 반납과 성격이 다름.」
- 84쪽: 「확장 유스케이스는 기존 유스케이스에 대한 확장 기능을 표현한다.」(도서반납 –extension point–<<extend>> 연체료부과)
- 85쪽 포함과 확장 비교: 목적(포함: 「여러 유스케이스에서 공통적인 기능의 표현」, 확장: 「한 유스케이스에 대한 부가적인 부분 기능의 표현」), 의존(포함: 「의존함」, 확장: 「의존하지 않음」).
- 86쪽: 「기초 유스케이스의 확장점은 확장이 필요한 시점만을 언급하며 구체적인 확장 기능을 정의하지 않는다.」 「extension point의 이름은 extending use case의 이름과 독립적인 것이 좋습니다.」 부적절한 확장점 예: 확장점 이름이 「도서대출가능통보」처럼 구체적 확장 기능을 지시함(「대출가능통보 기능만 연결될 수 있음」).
- 87쪽: 적절한 확장점 예: 「신규도서등록시」(「확장될 수 있는 상황/조건만을 기술함」). 「"신규도서등록시" 도서대출가능통보 기능도 확장됨」
- 88쪽: 「UC 확장 ≠ UC 일반화/상세화」 (예: 예약 / Zone 예약 / 부름 예약을 <<extend>>로 그린 것과 일반화로 그린 것의 대비 그림)

#### F-60 generalization (89~92쪽) [UC 다이어그램]
- 89쪽 영문 정의(8장 참조). 90~92쪽은 그림 쪽(제목만 「Use case Generalization」).

## 6. 3장 Architectural Drivers: 3.2 Quality Attribute Scenario (93~111쪽)

#### F-61 3.2 QA Scenario List 점검 기준 (93쪽) [QA]
- 제목: 「3.2 Quality Attribute Scenario List (5개만 작성)」
- 「System feature를 실현하기 위하여 필요한 모든 QA를 식별한다.」
- 「QA Type이 올바른가? 즉 해당 QA에 올바른 QA Type을 기술하였는가? (ISO 25010 주/부 특성 참조)」
- 「Title이 QA를 구체적으로 표현하고 있는가?」
- 「Importance가 stakeholder(특히 사용자) 관점에서 타당하고 합의되었는가?」
- 「Difficulty가 개발자 관점에서 타당하고 합의되었는가?」
- 「QA와 관련된 기능 요구사항이 Use case로서 올바르게 제시되었는가?」
- QA 목록 표 컬럼: ID / Type / Title / I(Importance) / D(Difficulty) / Related Use Case / System Feature ID.

#### F-62 QA Type (94쪽) [QA]
- 「QA Type이 올바른가? 즉 해당 QA에 올바른 QA Type을 기술하였는가? (ISO 25010 주/부 특성 참조)」
- 참고 도표: ISO/IEC 25010:2011(95쪽), ISO/IEC 25010:2023(96, 99쪽)의 품질 특성/부특성 표, 2023 특성 설명(97~98쪽). 도표 내용은 8장에 목록만 적음.

#### F-63 QA Priority(Importance) (100쪽) [QA]
- 「Importance: QA 설계 시 trade-off 발생할 때 활용」 (예: 성능 vs 정확도, 성능 vs 유지보수성, 성능 vs 신뢰성, 성능 vs 사용성)
- 「Business 측면에서 설정」

#### F-64 QA Traceability (101쪽) [QA][SF]
- 「각 QA가 타당한 System Feature에 기반하고 있는가?」
- 「traceability (특히 성능, scalability 등)」
- 「어떤 feature와 관련이 있다가 아니라, 그러한 feature 때문에 해당 QAS가 도출되었다는 명확한 근거 필요」

#### F-65 QAS 6요소와 요소별 설명 (102~105쪽) [QA]
- 영문 정의 슬라이드(Six parts of QAS; Stimulus and Response; Response Measure; Environment). 8장 참조. 품질 유형별 Response Measure/Environment 예(성능: latency, deadline, throughput, jitter, miss rate / 가용성: 가용 비율, 장애 감지·복구 시간 / 변경용이성: 영향받는 산출물 수·크기, 노력)가 표로 있음.

#### F-66 QAS Check List (106쪽) [QA]
- Stimulus: 「Artifact에 대한 Response를 유발할 수 있는 Stimulus인가?」, 「QA에 따른 타당한 Stimulus인가?」, 「Stimulus를 객관적으로 생성할 수 있을 정도로 구체적인가?」
- Source of the stimulus: 「Stimulus에 대한 타당한 Source인가?」, 「QA에 따른 타당한 Source인가?」
- Artifact: 「Stimulus의 대상이면서 Response의 대상인가?」
- Environment: 「Artifact에 대한 조건을 기술하였는가?」, 「Response 및 Response Measure에 대한 조건을 기술하였는가?」
- Response: 「Stimulus에 대한 Artifact의 결과를 기술하였는가?」, 「QA에 따른 타당한 Response인가?」, 「Response의 발생 여부를 객관적으로 판단할 정도로 구체적인가?」
- Response Measure: 「Response에 대하여 가능한 Measure인가?」, 「QA에 따른 타당한 Measure인가?」, 「Measure의 수치에 대한 객관적인 평가가 가능한가?」

#### F-67 QAS 유형별 요소 설명과 성능 QAS 주의 (107~109쪽) [QA]
- 107쪽(성능), 108쪽(가용성), 109쪽(변경용이성): 6요소별로 쓸 수 있는 값의 범위를 영문으로 정리한 표(8장 참조).
- 107쪽 하단 코멘트(원문 그대로, 일부 글자 오타 포함): 「성능의 Measure는 시스템에 가해지는 부하에 의존;부하는 Stimulus와 Environment를 통해서 정의」 / 「특히 Stimulus는 Source로부터의 입력에 대하 부하를 기술합니다. 즉 입력의 크기와 빈도 등의 서술 필요;」 / 「이에 대한 서술은 이미 External interface의 항목에 있으니, EI와 일과성 필요」 (「일과성」은 일관성의 오기로 보임. 원문 그대로 인용.)

#### F-68 Common QAS 오류 (110쪽) [QA]
- 「Description은 요약에 불과합니다. 이 내용을 6개 항목에 적절히 배치하시기 바랍니다.」
- 「보다 정확하게 측정할 구간을 표현해주시기 바랍니다.」
  - 「고객앱에서 요청한 시점부터 고객앱에 결과가 표출될 때까지 경과 시간」
  - 「서버에 그러한 요청이 도착되어 처리된 후 서버에서 응답을 보내는 순간까지」
- 「가장 중요한 5개의 QAS로 선정될 만한 것인가 검토 필요」
  - 「순서도 중요함 →그들간 conflict 발생하면?」
  - 「가용성 시나리오를 1개만 선택했는데 연계 시스템의 고장 검출/통보만 목표로함 →우리 시스템의 서버 혹은 DB가고장 난다면?」

#### F-69 3장은 Requirement, Not Solution (111쪽) [QA][제약]
- 「3장의 내용은 Requirement, Not Solution!」
- 「QAS에서 특정한 아키텍처 결정을 하는 것은 바람직하지 않음」
- 「- 문제와 적정한 수준만 결정하고, 설계에서 해당 문제를 다양한 해결책을 가지고 고민해야 함!」
- 「- 미리 정해야 한다면 constraint로 기재해야 함」
- 그림 부분은 그림 쪽.

#### F-70 3.3 Constraint는 인증과제에 포함되지 않음 (112쪽) [제약]
- 원문 제목: 「3.3 Constraint (인증과제 포함안됨)」. 영문 정의 슬라이드(business constraint, technical constraint; 『Design It!』(2017) 인용). 8장 참조.

## 7. 공통 코멘트 (113~114쪽)

#### F-71 공통 코멘트: UC 다이어그램 (113쪽) [UC 다이어그램]
- 「모든 UC는 적어도 하나의 활성화 경로가 필요함」
- 「두개 이상의 incoming association이 있다면 그 actor들이 동일한 절차로 이 UC를 실행하는지?」
- 「관련 데이터가 공유된다고 해당 데이터를 취급하는 UC로 연결하는 것은 잘못」
- 「UC간 호출 관계를 모델링 할 필요 없음 (UC 다이어그램에서는)」

#### F-72 공통 코멘트: UC 명세 (113쪽) [UC 명세]
- 「included 된 UC는 base UC를 모름」
- 「base UC는 extending UC를 모름」
- 「precondition/postcondition : condition 임. action은 flow에 기술」
- 「불필요하게 다른 UC 이름을 언급하는 것은 오류」
- 「각 문장에 actor들이 주어 혹은 목적어로 언급되는지?」
- 「능동태 표현 → 주어가 생략되지 않게함」

#### F-73 공통 코멘트: QAS (114쪽) [QA]
- 「아키텍처 설계 및 평가에서 활용」
- 「실제로 아키텍처 설계에 사용될 재료를 선택하는 것이 유리」: 「아키텍처 설계 결과는 Architectural Driver로 선정된 QAS를 만족해야 하며, 아키텍처 명세는 그러한 설계를 담고 있어야함」
- 「앱 UI 사용성 관련 QAS」: 「앱 UI는 default 설계 범위가 아님」
- 「너무 단순화된 문제, 너무 쉬운 QAS」: 「시스템 설계할 재료가 부족함」, 「아키텍처 패턴, tactic 어디에 쓸지?」

## 8. 일반/전체 의견 및 형식·제출 관련

### 8.1 일반/전체 의견
- 이 PDF에는 총평 형태의 서술 슬라이드가 없다. 전체에 해당하는 의견은 아래 「공통 코멘트」 슬라이드(F-71~F-73)가 유일하다.
- 흐름에 관한 전체 원칙: BG(Why) → System Feature(What) → UC/QA(How) 순으로 이어지며(F-04, F-16, F-28), QA는 System Feature에서, SF는 BG에서 근거가 추적되어야 한다(F-30, F-64). 「QAS 가용성이 중요 -> Feature에서도 암시되어야 -> BG」(37쪽).
- 인증과제에 포함되지 않는다고 명시된 항목: Business Context Diagram(10쪽), External Interface List(31쪽), 3.3 Constraint(112쪽).
- 분량 관련 명시: UC 다이어그램 최대 20개, UC 명세 5개(62쪽), QAS 5개(93쪽).

### 8.2 형식·제출 관련
- 보고서 장/절 구성(5쪽, 42쪽)과 ID 항목 구성(QA 목록 컬럼 ID / Type / Title / I / D / Related Use Case / System Feature ID, 93쪽)이 전부이다.
- 제출 방식, 분량(쪽수), 파일 형식, 기한에 대한 슬라이드는 이 PDF에 없다.
- 다이어그램 표기에 관한 별도 형식 지침은 없고, 점검 기준(F-19, F-36)과 오류 사례(F-39~F-42)만 있다.

### 8.3 항목화하지 않은 영문 개념 슬라이드 목록
- 71~73쪽 include 정의, 74~77쪽 extend 정의, 89쪽 generalization 정의
- 95쪽 ISO/IEC 25010:2011 모델, 96·99쪽 ISO/IEC 25010:2023 모델, 97~98쪽 2023 특성 설명
- 102쪽 Six parts of QAS, 103쪽 Stimulus and Response, 104쪽 Response Measure, 105쪽 Environment
- 107쪽 성능, 108쪽 가용성, 109쪽 변경용이성 QAS 요소표
- 112쪽 Constraint 정의
- 33쪽 BG→SF 영문 예, 35쪽 영문 도입문

## 9. 읽지 못한 부분

- 그림 쪽(그림 속 글자): 21, 22, 27 하단, 28, 38, 44, 46, 48, 50, 52, 54, 66, 73, 90, 91, 92, 111 하단. 이 쪽들은 슬라이드 제목과 주변 텍스트만 반영했다.
- 2쪽 평가 비중 표는 열 대응이 불분명하다(F-01).
- 그 외 텍스트는 모두 읽었다.

### 8.4 99쪽 ISO/IEC 25010:2023 도표의 빨간색 항목 (2026-12-04 PDF 글자색으로 확인)
- 사용자 전언: 교수님이 이 빨간색 항목들을 품질 속성으로 일반적으로 쓴다고 설명함
- 주특성(빨간색): Performance Efficiency, Interaction capability, Reliability, Security, Safety
- 부특성(빨간색): Functional Correctness(기능 적합성), Interoperability(호환성), Availability(신뢰성), Adaptability·Scalability·Installability(유연성), Modifiability·Testability(유지보수성)
- 빨간색이 아닌 것(참고): Time Behavior·Capacity, Fault Tolerance, Recoverability, Faultlessness, 사용성 부특성 전부, Security 부특성 전부, Safety 부특성 전부
