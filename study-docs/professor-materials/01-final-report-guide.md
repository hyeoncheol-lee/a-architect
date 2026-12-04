# Final 리포트 작성 안내 (교수 제공, 원문 요약)

원문: study-docs/not-markdown/2026 AA 11월 Final 리포트 작성안내.pdf (작업 자료, 보고서 본문 아님)

- 표지: "Final Report 작성가이드", 중앙대학교 소프트웨어학부 이찬근 교수, cglee@cau.ac.kr. 슬라이드 91쪽(슬라이드 하단 번호는 최대 99).
- 목차(원문 Index): 1. Views and Viewpoints / 2. Top-level Design Views / 3. Architectural Design Techniques / 4. Architectural Design Decisions / 5. Writing Final Report
- 이 PDF에서 텍스트로 읽히지 않는 부분(그림, 도식, 예시 이미지)은 「그림 전용」으로 표시한다. 마감일, 분량(쪽수) 제한, 제출 방식(파일명, 제출처)은 원문에 **없음**(「원문 불명확」이 아니라 기재 자체가 없다).

---

## 0. Where We Are Now (슬라이드 3)

| 구분 | 내용 |
|---|---|
| AA CEP(인증과제) | "CEP AD 1 ~ 3장" / "CEP AD 4 ~ 5장" 두 구간을 구분해 보여 주는 그림 (구간 표시의 세부는 그림 전용 · 원문 불명확) |

---

## 1. Views and Viewpoints (슬라이드 4~17)

### 1.1 Software Architecture
- 정의 인용: "The software architecture of a system is the set of structures needed to reason about the system, which comprise software elements, relations among them, and properties of both."
- 관점: Views(Static Structure, Behavior 등)가 Functionalities, Qualities를 다룬다. 정의는 View에 따라 달라진다("Depends on View").

### 1.2 Viewpoints and Views
| 용어 | 설명 |
|---|---|
| Viewpoint | 아키텍처 수준에서 시스템을 바라보는 관점. 이해관계자의 concerns를 구성(frames). 그 view의 규약(conventions)을 정함: view의 작성·해석·분석을 위한 language, notations, model kinds, design rules, modelling methods, analysis techniques 등 |
| View | 시스템 요소와 그 관계의 표현. 하나 이상의 concerns를 다룸. 자기 viewpoint의 지배를 받음 |
- 근거 문장: "Modern systems are more than complex enough to make it difficult to grasp them all as a single structure" → "No single view accurately represents the system".

### 1.3 Architectural Design
- "Views in our AA CEP architecture document"가 ISO/IEC/IEEE 42010:2011의 아키텍처 기술 개념 모델(conceptual model of an architecture description)에 대응한다는 그림(그림 전용).

### 1.4 UML Component Type (Structure View에서 사용)
| Design Element | 설명(원문) |
|---|---|
| Component | modular part of a system whose behavior is defined by interfaces |
| Port | interaction point through which communications take place (may include multiplicity) |
| Interface | declares a set of coherent public features and obligations |
| Package (for Grouping) | namespace used to group together elements that are semantically related and might change together |

### 1.5 UML Component Instance (**Structure View에서 사용하지 않음**)
- 표기: `:`로 구분. 이름 있는 예 "lib1:Catalog", 익명 예 ":Catalog".
- Port 표시 시: type과 일관되어야 함, 같은 type의 port가 여러 개일 수 있음.
- "We are using Component Instance (in simpler form) in Behavior View" (`:C1 :C2 :C3` 라이프라인과 op11(), op21(), op31(), op32() 메시지 그림).

### 1.6 Package vs. Module vs. Component
| 항목 | Package | Module | Component |
|---|---|---|---|
| Role | namespace | Functional | Implementation |
| Runtime instance | No | No | Yes |
| Multiple instances | No | No | Yes |
| Encapsulation | No | Yes | Yes |
| Communicates via | X | interface | Port/connector |
- 출처 표기: Just enough software architecture - A risk driven approach(2010).

---

## 2. Top-level Design Views (슬라이드 18~57)

### 2.1 Top-level Design
- 입력: System Context Model, Architectural Drivers(Use Case, QA Scenario, Constraint). Decomposition을 거쳐 Top-level Design Results(`«component»` Component1~3, 컴포넌트 간 `:C1 :C2 :C3` 상호작용)가 나온다는 그림.

### 2.2 Design Views in AA CEP document
| View | Design Elements | UML Diagram |
|---|---|---|
| Structure View | Component with Port, Interface | Component Diagram, Class Diagram |
| Behavior View | Lifeline and Message | Sequence Diagram |
| Deployment View | Node, Artifact, Execution Environment, Communication Path | Deployment Diagram |

### 2.3 Structure View
**Design Elements** (표는 1.4와 같은 내용: Component, Port, Interface, Package).

**Component**
- Definition: "a unit of composition with contractually specified interfaces and explicit context dependencies only"; "component can be deployed independently and is subject to composition by third parties".
- 특정 책임(particular responsibilities)을 가짐. **"보고서에서 Naming 중요!"**
- 잘 정의된 인터페이스(Provided/Required)를 노출해 다른 요소와 연결 가능.
- 출처: Software systems architecture (2012).

**Interface**
- 정의: 한 요소의 기능에 다른 요소가 접근하는 잘 정의된 메커니즘.
- Provided interfaces: 컴포넌트가 실현하는 인터페이스(제공 서비스). 다른 컴포넌트·클래스는 이를 통해 상호작용.
- Required interfaces: 컴포넌트가 동작하기 위해 필요로 하는 인터페이스(기대 서비스). 이를 실현하는 다른 클래스/컴포넌트가 필요.
- 인터페이스는 각 operation의 inputs, outputs, semantics와 호출에 필요한 상호작용의 성격으로 정의된다.

**Component vs Interface**: Component = Implementation of required behavior, Interface = Specification of required behavior. 예시 그림 (1)~(4)(ISort/Sorting, IQuickSort/QuickSorting 조합; 그림 전용).

**Port**
- 컴포넌트가 환경과 통신하는 상호작용 지점. 형태: function/method calls, remote procedure calls, Web service requests, data streams, shared memory, message passing.
- 출처: Documenting software architecture: Views and beyond, 2nd edition(2010).

**Port with Stereotypes**  **(보고서 작성 지시)**
- 원문: "보고서에서는 일반적인 method call/return 이 아닌 경우 stereotype으로 별도 표시해주시기 바랍니다."
- 원문: "주로 노드 간 통신을 담당하는 포트들이 이에 해당할 것입니다."
- 예시 stereotype: «RMI», «socket», «REST».

**Assembly Connectors**
- 두 컴포넌트 사이 connector는 한 컴포넌트가 제공하는 서비스를 다른 컴포넌트가 필요로 함을 정의.
- "It must only be defined from a required interface to a provided interface".
- 표기: "ball-and-socket" 연결.

**Delegation Connector**
- 컴포넌트의 외부 계약을 내부 실현에 연결. 신호 전달(forwarding of signals)을 나타냄.
- "It must only be defined between used interfaces or ports of the same kind".

**Structure View 예시**: Holiday Reservation System("Describe components that implement the functionalities and QAs"), Online Shopping System (그림 전용).

#### 컴포넌트 식별 (슬라이드 31)
- 노드 별로 컴포넌트 식별
  - 컴포넌트의 Deploy가 필요한 노드(Node in Deployment View) 별로 컴포넌트를 식별
  - 노드에 부여된 역할(기능/QA)을 반영한 컴포넌트 식별
- Layer 구조를 적용한 컴포넌트 식별
  - 각 layer의 역할이 명확해야 함
  - Layer에는 해당 layer의 역할에 부합되는 component만 배치
  - Layer 간의 의존관계는 단방향이어야 함
- Architecture pattern을 적용한 컴포넌트 식별
  - Front Controller, UI(MVC, MVP, …)
  - Façade, Pipe-and-filter, Master-slave
  - DAC(Data Access Component), Gateway, Wrapper, …

#### Structure View 예시 (슬라이드 32~35)
- "Structure View: Elevator 관리 서버", "Structure View: Elevator 제어 서버", "Structure View: 도서관 빈자리 알림 시스템 – 빈자리관리 서버 / 빈자리 판단/알림 서버" (그림 전용. 다른 도메인 예시이므로 내용은 그림에만 있음).

#### 컴포넌트 설계 평가 기준 (슬라이드 36)
- Use case 및 QA를 충족시킬 수 있는 모든 Component가 식별되었는가?
- 각 Component의 Responsibility가 명확한가?
- 규모
  - 컴포넌트는 개발(변경/빌드/배포)의 단위
  - 너무 작으면: Scattered functionality smell, Shotgun surgery smell 발생
  - 너무 크면: 낮은 응집도 초래, 강한 결합도 초래
- 응집도
  - Component가 하나의 기능을 제공하는가?
  - Component가 하나의 변경요인을 갖고 있는가?
- 결합도
  - 약한 결합도 필요: 낮은 의존성, 강한 독립성 필요
  - 강한 incoming 결합도: Ripple effect 초래
  - 강한 outgoing 결합도: 과도한 의존성 ➔ 독립성 약화 ➔ Modularity 약화, 재사용성 약화
- Component/Port Multiplicity 설계: 성능, 가용성 등 고려
- 컴포넌트 간의 통신 설계: Inter-node 통신인 경우는 protocol 표현 필요
- Deployment View와 일관성 필요

#### 컴포넌트 명명 지침 (슬라이드 37)
- 역할(기능/QA) 표현: 이름만으로 컴포넌트의 역할(UC/QA)을 파악할 수 있어야 함
- 구체적인 최종 결과를 명확하게(동사 포함) 표현
- 컴포넌트 이름에는 구현 방법도 언급 적절
- 인터페이스 이름에는 동작 결과만 언급 필요
- 컴포넌트 유형에 따른 명명 관행:

| 유형 | 이름 예시(규칙) |
|---|---|
| UI 컴포넌트 | 사용자 별 UI 컴포넌트: 사용자(즉 Actor) + UI. 사용자 주요 기능(UC) 별 UI 컴포넌트: 사용자(즉 Actor) + 이후 BL을 대표하는 이름 + UI |
| Front Controller 컴포넌트 | 이후 BL을 대표하는 이름 + FrontController |
| BL 컴포넌트 | 유스케이스 관점에서 제공 기능을 의미하는 동사 사용. Controller, Handler, Service 등 접미어 사용 자제 |
| Gateway 컴포넌트 | 하나의 외부 시스템/장치 접근 시: 접근하는 외부 시스템/장치 + Gateway. 여러 외부 시스템/장치를 동일한 방식/목적으로 접근 시: 목적 + Gateway |
| DAC 컴포넌트 | 관리되는 주요 데이터/엔티티명 + DAC |
| Wrapper 컴포넌트 | Wrapping하는 플랫폼 요소/기능 + Wrapper |
- 슬라이드 38 "컴포넌트 유형에 따른 명명 관행 적용: 예"는 그림 전용.

#### Interface 평가 기준 (슬라이드 39~41)
- Interface가 관련된 operation을 정의하고 있는가? 즉, 인터페이스 응집도가 우수한가? → Interface Segregation Principle (ISP)
- Interface의 이름이 제공되는 기능을 명확하게 표현하는가?
- Interface의 이름이 제공되는 기능의 구현이 아니라 명세를 표현하는가?
- Interface의 이름이 Client에 독립적인가?
- ISP: Fat/polluted/non-cohesive interface. 인터페이스 일부를 서로 다른 클라이언트가 배타적으로 사용하는 경우. 원칙: "Clients should not be forced to depend upon interfaces that they do not use." (Client1은 op1(), op2()만, Clientn은 opm-1(), opm()만 쓰는 경우 Interface를 분리하는 그림)
- Interface Naming: 인터페이스는 컴포넌트 구현에 독립적이어야 함. 예: IGateMonitor, ISignaeMonitor, ICameraMonitor가 정의하는 operation set이 같기 때문에 => IMonitor 하나로 통합 가능.

#### Operation 평가 기준 (슬라이드 42)
- Operation의 이름이 제공되는 기능을 명확히 나타내는가?
- Operation의 이름이 제공하는 기능의 부분이 아니라 전체를 나타내는가?
- Operation의 이름이 기능의 구현이 아니라 명세를 나타내는가? → Outcome-revealing, implementation free
- Operation의 이름이 여러 Interface에서 일관성이 있는가?
- Operation의 인자/반환 타입이 올바르게 정의되었는가?
- Operation 인자/반환 타입이 구현이 아니라 명세를 나타내는가? → Data abstraction, implementation abstraction

### 2.4 Behavior View (슬라이드 43~51)
- "Define a realization for each use case identified as an Architecture Driver": Architecture Driver로 식별한 각 Use Case마다 Sequence Diagram(UC-01, UC-02, UC-03 각각 `:C1 :C2 :C3` 상호작용)을 둔다. Use Case Model과 Static Structure Model의 연결 그림.
- Sequence Diagram: "Describe interactions among component instances of system structure model". 그림에 "Node 정보 표현"이라는 주석이 두 곳 있음 → Sequence Diagram에 Node 정보를 표시한다는 의미로 읽힘(원문 불명확: 표기 방법은 그림 전용).
- **Consistency between Structure View and Behavior View**: 대응표

| Structure View (Static Structure Model) | Behavior View (Use Case Behavior Model) |
|---|---|
| Component Diagram | Sequence Diagram |
| Component | Lifeline |
| Interface Operation | Message |
| Dependency | Message Direction |
  - 그림 주석: Node 정보(양쪽 동일), "정의된 operation"(Behavior View의 메시지는 Structure View에서 정의된 operation이어야 한다는 취지로 읽힘, 원문 불명확).
- 예시 슬라이드: "Behavior View: UC-01 Elevator 관리 예시", "UC-04 Elevator 이동", "Behavior View: 도서관 빈자리 알림 시스템 – 도서관 열람실 예약" (그림 전용).
- **Combined Fragment**: 다양한 상호작용(동작) 유형 표현. alt(2개 이상의 대안 동작), opt(1개의 선택 동작), loop(반복 동작), par(병렬 동작), break(종료) 등. 그림에 Diagram gate 표기. 
  - Operator와 Operand: Interaction Operator, Interaction Operand에 [guard condition]. Operators: alt - alternatives, opt - option, loop - iteration, break - break, par - parallel, critical - critical region.

### 2.5 Deployment View (슬라이드 52~57)
- "High-level representations of the physical infrastructure".
| Design Element | 설명 |
|---|---|
| Node | Deployment target. artifacts가 실행을 위해 배치될 수 있는 computational resource (servers, sensors, devices 등). stereotype 예: «application server», «client workstation», «mobile device», «embedded device» |
| Execution Environment | 특정 유형의 artifacts(executables)에 실행 환경을 제공하는 (software) node. stereotype 예: «OS», «workflow engine», «database system», «J2EE container», «web server», «web browser» 등 |
| Communication Path | 두 deployment target 사이의 association으로, 신호·메시지를 교환. 예: 여러 application server와 database server 사이 통신 경로, Gigabit Ethernet(application과 database server 사이), TCP/IP protocol(J2EE server와 database system 사이) |
- Properties of Node: tags로 기술 가능 (그림 전용).
- **Deployment Diagram 작성 지시** (슬라이드 57, 원문):
  - "QA에 중요한 정보 (multiplicity, 역할) 등을 기재하셔야 합니다"
  - "노드의 역할이 이름으로 표현되어야 합니다."

---

## 3. Architectural Design Techniques (슬라이드 58~70)

### 3.1 Overview of the Architecture Design Activity
- (1st Edition) 설계 활동 개요 그림(그림 전용).

### 3.2 Design Concepts
"Design concepts are the building blocks for creating structures."
| Design Concept | 설명 | 예 |
|---|---|---|
| Reference Architecture | 전체 아키텍처의 blueprint. 특정 application 유형의 logical structure. architecture style을 구체화 | Mobile applications, Rich client applications, Rich internet applications, Service applications, Web applications |
| Deployment Pattern | logical을 physical로 배치하는 방법. physical structure. 많은 QA에 필수(Performance, Security, Availability 등) | Nondistributed, Distributed, Performance, Reliability, Security |
| Architecture Style | 일반적·재사용 가능한 구조적 배치와 속성. 도메인 특화 아님 | MVC, MVP, MVVM, Layered, Client-Server, SOA, Microservices, Pipes and Filters, Blackboard |
| Tactics | architecture pattern의 구성 요소. 아키텍트가 QA를 관리하는 널리 쓰이는 기법. 빠르게 진화 | Availability, Interoperability, Modifiability, Performance, Security, Testability, Usability |
| Externally Developed Components | 일반적으로 COTS(Commercial Off-The-Shelf) software | Technical family, Products(COTS), Application framework(Hibernate, Rest, Spring, Swing 등), Platform(Java, .Net, Google Cloud 등) |

### 3.3 Design Process
- 설계는 세 하위 프로세스: Top Level Design, Component Level Design, Detailed Design.
- Top Level Design: "The first level of decomposition based on architectural drivers". 산출은 Structure View, Behavior View, Deployment View (Deployment 예: Web Client / TCP/IP / App. Server, «artifact» ClientComp.jar / ServerComp.jar, «execution environment»).

### 3.4 Architectural Design Techniques
| 수준 | 기법 |
|---|---|
| Top Level Design | Reference architecture, Deployment patterns, Architectural patterns, Tactics, Externally Developed Components |
| Component Level Design | Tactics, Design patterns |

### 3.5 ADD (Attribute-Driven Design)
- "The Attribute Driven Design (ADD) process describes how quality attributes can be used to drive recursive design of components"
  1. Choose the system/component to decompose
  2. Refine the system/component: a) Choose the architecture drivers, b) Choose or invent a suitable architecture pattern, c) Create components and allocate responsibilities, d) Define component interfaces, e) Verify functionality scenarios and QA scenarios
  3. Repeat for every component

### 3.6 ADD 3.0 with Design Concepts (Green Field + Mature Domain Case) (슬라이드 65, 원문)
- 첫(초기) Iteration의 디자인 목적은 Overall Structure를 만드는 것.
- Design Concepts 중 Reference Architecture와 Deployment Pattern을 활용하여 Big Picture를 그린다.
- Big Picture에 Primary Functionality를 가능하게 하는 디자인을 (그 다음 큰 수준인) Architecture Style/Pattern 등을 활용하여 추가.
- 보통 FR은 Architecture에 거의 영향을 미치지 않지만, Primary Functionality는 해당 Project가 시작된 동기로서, 각 Structure에 기능을 분배하고, 동작할 수 있도록 Structure들을 연결한다.
- Primary Functionality까지 잘 지원 가능한 Overall Architecture를 대상으로, 다른 AD(Architectural Driver)를 만족시킬 수 있는 Tactics를 선정하고 Architecture에 반영.
- 필요시, 기존의 Overall Architecture가 변형될 수도 있고, 다른 Design Concepts이 함께 적용될 수도 있다.
- 모든 AD가 만족되는 Architecture Design이 나올 때까지 반복.

### 3.7 Decomposition
- "A single system is partitioned into a large number of smaller elements repeatedly." (Level 0/1/2 분해 그림)
- "The decomposition should be carried out to satisfy the ADs": Each AD has been satisfied / Each AD is delegated to one of the children / Each AD is distributed among the children.
- 출처: Documenting software architecture: Views and beyond, 2nd edition(2010).

### 3.8 Decomposition Strategies
- Functionality: 기능 기준 분해가 가장 명백한 전략.
- Achievement of certain quality attributes: modifiability를 위해 각 변경의 영향 국소화. performance를 위해 병렬성 활용(협력/동기화 프로세스로 분해), interprocess·network 통신량과 data access 빈도 관리, 예상 latency·throughput 추정 가능, 잠재 병목 식별.
- Archetypes: 도메인의 핵심 타입(Contact, Advertisement, User, Email 등). 독립적 존재, 다른 타입과의 필수 연관이 적음.
- Architecture pattern: 패턴이 정의한 요소로 컴포넌트 구성(예: pipe-and-filter의 filter/pipe). 패턴 선택은 QA 달성에 매우 효과적(각 style이 촉진하는 알려진 품질, 예: pipe-and-filter의 modifiability).
- Build-versus-buy decisions: 상용 구매, 이전 프로젝트 재사용, open-source 가능.
- Product line implementation: common components와 variable components 구분 필수.
- Team allocation: 병렬 구현을 위해 팀별 할당 가능한 컴포넌트를 분리.

### 3.9 Design Principles
| Principle | Description(원문 질문) |
|---|---|
| Cohesion | 요소가 제공하는 기능이 서로 얼마나 강하게 관련되는가 |
| Coupling | 요소 간 관계가 얼마나 강한가, 한 요소의 변경이 다른 요소에 얼마나 영향을 미치는가 |
| Extensibility | 미래에 새 기능을 수행하도록 확장하기 쉬운가 |
| Functional Flexibility | 이미 제공한 기능의 변경을 얼마나 수용하는가 |
| Separation of concerns | 공통 처리가 한 곳에서만 수행되는 정도 |
| Consistency | 메커니즘과 설계 결정이 아키텍처 전반에 일관되게 적용되는가 |
- 원문 PDF의 표 열 정렬이 어긋나 Principle과 Description의 짝 일부는 순서 추정(원문 불명확).
- 출처: Software systems architecture (2012).

---

## 4. Architectural Design Decisions (슬라이드 71~81)

### 4.1 Documenting Design Decision (슬라이드 72)
- 복잡한 소프트웨어 아키텍처 개발은 수백 개의 크고 작은 결정을 포함한다. 결과는 이후 view(구조·요소·관계·속성, 인터페이스, 행동)에 반영된다.
- 설계 결정(근거, rationale)을 이해해야 설계를 인정하고 개선할 수 있다. 대부분의 결정은 복잡한 맥락에서 이루어지며 거의 항상 trade-off를 수반한다.
- 아키텍처 문서화가 설계를 돕듯, 결정 문서화가 올바른 결정을 돕는다.

### 4.2 Structure of Candidate Design and Design Decision (슬라이드 73)
- Quality Attributes(QA)에 근거한 Design Goal을 명시한다.
- Design Goal 달성을 위한 Candidate Design Approach(CDA)를 만든다.
  - 각 CDA는 적절한 Patterns와 Tactics를 바탕으로 **대상 시스템에 적용한 구체적 인스턴스화 결과**를 포함해야 한다.
  - 주: "Patterns and Tactics are generic concepts and lack domain-specific knowledge."
- 각 CDA를 QA 관점에서 적절히 비교·분석한다.
- 구조 그림: Architectural Driver(QAS-01) → Design Goal → Candidate Design Approach 1/2/3(CDA-01~03) → "Design Decision per QA".

### 4.3 Design Goal (슬라이드 74)
- "Provides a detailed goal of the design decision to achieve a specific QA"
- "Stating the architectural design issue being addressed"
- "Usually, it is a more elaborated description than the corresponding QAS"
- 예시(스마트 홈 시스템, IoT 제어 지연; 도메인 예시): 사용자는 모바일 앱·월패드로 IoT 기기를 제어하며 즉시 반응을 기대함 → 월패드는 직접 처리, 모바일은 Application → 중앙 서버 → 단지 서버 → 월 패드 → IoT Device의 다단계 경로라 지연·병목 여지 → 특정 시간대 동시 요청이 많아 과부하 없이 분산·처리하는 구조 필요 → "Edge-Based Processing을 기반으로 여러 Architecture style 및 tactic을 결합한 CDA 3가지를 제안한다."
- 예시 문단의 구성: 사용 맥락 → 구조상 문제점 → 부하 상황 → 필요한 설계 → CDA 개수 제시.

### 4.4 Design Approach List (슬라이드 75)
- "Illustrates various design alternatives that have been considered with the objective of solving the problem under consideration."
- "It is okay if some architecture problems have only one alternative and that is the one chosen as the solution (but it is rare.)"
- Design Approach 도출: 제시된 문제(Design goal) 해결을 위한 approaches 제시/비교 필요.
  - 적절한 예: Design goal이 Application process의 liveness 분석일 때, crash 탐지를 위한 방법들(ping/echo, heartbeat 등) 제시/비교
  - 부적절한 예: ping/echo(crash 탐지) vs exception handling(incorrect response 탐지) 비교
- "외부 연동될 시스템/장치 및 사용자와의 인터페이스 방식 등은 요구사항이므로 Design decision에 해당되지 않음"
- 학습한 설계 기법 위주로 설계 제시 필요: 기존 플랫폼, 프레임워크에 대한 비교 및 선택이 아니라, 학습한 패턴, 전술 등의 적용에 초점
- 아키텍처 설계 즉 component 식별, 인터페이스 식별 등과 거리가 있는 알고리즘의 선택은 다루지 않음

### 4.5 Design Approach 작성 요령 (슬라이드 76)
| 항목 | 내용 |
|---|---|
| Title | Design goal을 달성하기 위한 핵심 기법이 무엇인지? / 다른 DA와의 차별성이 명확하게 나타나도록 한다 |
| 설명 | 이 Design Approach를 적절한 View(Structure, Behavior, Deployment)를 통해 명확하게 표현 / 적용한 설계 방법 즉 패턴, Tactics 등의 적용을 명시적으로 언급 |
| 설계 구체성 | 일반적인 설명이 아니라 해당 approach를 목표하는 시스템에 적용할 때의 모습을 구체적으로 제시해야 함! / Design goal을 달성하기 위한 실질적이고 세부적인 design 제시 필요 |
| 설계 타당성 | Design goal을 달성할 수 있는 대안들 가운데 선택 / 타당한 성격과 레벨의 비교 / 설계 scope 준수 |

### 4.6 Design Approach의 구체성 예시 (슬라이드 77)
- Data replication/caching tactic 적용 시: Replication/cache의 위치(각 노드의 In-memory, 공용 DBMS) / 어떤 data를 replication/caching 할 것인지 / Data synchronization 언제·어떻게 할 것인지 / Cache의 구조(key + value), Cache Update 방법
- Increase Concurrency tactic → multi-thread 적용 시: Thread 관리(pooling 등) 방안 / Thread scheduling 방안 / Thread 간 data race에 대한 분석·해결(mutual exclusion) 방안
- Maintain multiple copies of computation tactic 적용 시: computation unit(예, process, thread 등) 관리(생성/제거) 방안 / 통신·동기화 방안 / 데이터 공유 방안 / 공유 데이터 보호(mutual exclusion) 방안

### 4.7 Design Approach의 타당성 (슬라이드 78)
- Design Goal에 대한 해결책 → Design Goal을 달성할 수 있는 설계 방안들만 비교
- 유사한 성격의 설계 방안 비교. 다음이 타당한지 검토 대상으로 제시: 목적이 상이한 설계의 비교 / 목적이 상이한 패턴의 비교 / 상이한 유형의 디자인 패턴 비교 / 상이한 Architecture View를 활용한 비교
- 시스템 내부에 대해서만 설계 수행: External Entity/External Interface는 Design scope에 해당되지 않음
- 학습한 설계 기법 위주로 설계 제시 필요: 기존 플랫폼·프레임워크 비교·선택이 아니라 학습한 패턴, 전술 등의 적용에 초점. 아키텍처 설계(node 설계, component 설계, 인터페이스 설계 등)와 거리가 있는 세부 알고리즘 선택은 다루지 않음.

### 4.8 Decision (슬라이드 79)
- "Describe any design trade-offs relevant to the design decisions in terms of ADs."
- "Describes the rationale behind choosing the solution among the various alternatives, substantiated by a list of architecture design principles that the solution complies with, along with a potential list of principles that may be in noncompliance (substantiated by an explanation for the deviations)."
- "Select one design approach for the QA."
- 표 양식: 행 = QAS ID/Title(예 QAS-01), 열 = Analysis(Pros(+, ++ 등급) / Cons(-, -- 등급)), Candidate Design Approach(CDA) #1 (Selected), #2, #3. 각 셀에 설명과 등급 기호 (+), (++), (-), (--)를 붙임.

### 4.9 Trade-off Analysis 예시표 (슬라이드 80~81)
- 형태: "[Performance] Time Behavior" 제목 아래 QAS-01(예시: 지연 없는 스마트 홈 시스템 기능 사용)에 대해 CDA #1 Edge-Based Processing + Dispatcher + Reduce Overhead, CDA #2 Edge-Based Processing + Load balancing + Prioritize events (Selected), CDA #3 Edge-Based Processing + Microservice + Broker. 각 CDA의 Pros는 (+)/(++), Cons는 (-)/(--)로 등급 표시. 내용은 스마트 홈 도메인 예시(예: Dispatcher가 단일 실패 지점, Broker가 병목 지점 등)이며 요지는 위 표 형식에 있다.
- **Trade-off Analysis 작성요령** (원문):
  - 타당하고 구체적인 장/단점 분석
    - 목표 QA를 포함한 관련 AD 관점에서 장단점 제시 필요 → 해당 AD 측면에서 분석하였는가?
    - DA가 해당 기준의 달성/실패에 어떤 이유로 어느 정도로 영향을 미치는지 서술. ex) 오버헤드 존재 ➔ 성능에 영향을 미치는지, 얼마나 영향을 미치는지?
    - DA 간의 공통점이 아니라 차이점, 즉 상대 DA와 비교할 때의 장/단점을 서술
  - 분석 결과를 바탕으로 올바른 DA를 선택하였는가?
    - 선택된 DA의 단점에 대한 대책 설계
    - 관련 위험성 분석(문제 발생 가능성, 발생 시 피해 규모)
    - 수용할 수 없는 위험성이라면 위험성 관리 방안 제시 및 설계 반영
    - 발생 가능성 낮추기, 발생 시 피해 규모 줄이기

---

## 5. Writing Final Report (슬라이드 82~99)

### 5.1 인증 과제 보고서 평가 범위 및 비중 (총점: 600) (슬라이드 83)
| Part | Chapter | Interim (30%) | Final (70%) |
|---|---|---|---|
| (배점 합계) | | 180 | 420 |
| Architectural Requirement | 1장. Project overview | 10% | (Final 열 해당 없음으로 읽힘 · 원문 불명확) |
| | 2장. System overview | 10% | |
| | 3장. Architectural Drivers | 70% | 15% |
| Architectural Design | 4장. Architecture Design Decision | | 40% |
| | 5장. Architecture Design Description | | 35% |
| Conclusion | 6장. Epilogue | | |
| | Overall Traceability | 10% | 10% |
- 5장 세부 배점(표기): Structure View [15], Behavior View [10], Deployment View [10] (합 35).
- 주의: PDF 텍스트 추출에서 표의 퍼센트 열이 어긋나 있다. 확실한 것: 총점 600, Interim 180점(30%), Final 420점(70%). Final 열에서 3장 15%, 4장 40%, 5장 35%, Overall Traceability 10%(합 100%)로 읽힘. Interim 열에서 1장 10%, 2장 10%, 3장 70%, Overall Traceability 10%(합 100%)로 읽힘. 칸별 정확한 위치는 표 그림 확인 필요(원문 불명확).

### 5.2 Final 보고서 작성가이드라인 (슬라이드 84, 원문)
- 강사가 코멘트한 화일에 Final 작업 요망
  - 단, 목차가 깨져있다면 목차 복구 필요 (ctrl-F를 눌러서 계층적 목차 표시 및 jump 동작 체크)
- Interim 리포트에 제출한 3장의 변화된 부분이 있다면
  - 메모 기능으로 변화된 내용을 요약
  - 본문에 해당하는 부분을 형광펜으로 마킹
- 그림을 가능한 해상도 높게 문서에 embed하고, 원본 화일도 제출
  - 문서 내 그림들의 해상도를 꼭 점검해주시기 바랍니다!
  - EA를 사용했을 경우: eap 혹은 qea file 함께 제출
  - 타 저작도구 사용: ppt, jpg, png 화일 등
- 슬라이드 85 "Final 보고서 작성시 Delta 표시 예시": 그림 전용(메모 + 형광펜 표시 예시 화면. 세부 표기는 원문 불명확).

### 5.3 Selecting Quality Attributes Scenarios (슬라이드 86, 원문)
- 시나리오 선정
  - 설계하고자 하는 서비스/시스템에서 정말로 중요한 시나리오인가? Top 5에 들만큼
  - 너무 협소한 시나리오는 아닌가?
- 적절한 response measure
  - 합리적인 수준인가?
  - 근거가 있는가?
  - 충분히 유용할까?
  - "False Positive Rate 만 평가 → Positive 추천을 적게 하면 달성 가능" (한 지표만으로는 의미 없는 달성이 가능하다는 예)
- 설계의 재료이자 평가지의 역할
  - 아키텍처 설계 결과가 QAS를 만족할 수 있는가?

### 5.4 Final 보고서 목차 (Where We are Now in AD) (슬라이드 87, 92)
1. Project Overview: 1.1 Project Background, 1.2 Stakeholders, 1.3 Business Goals
2. System Overview: 2.1 System Context Model, 2.2 System Features, 2.3 Assumptions about the System
3. Architectural Drivers: 3.1 Primary Functionality, 3.2 Quality Attribute Scenario
4. Architecture Design Decision: 4.1 Design Decision for QA-1, 4.2 Design Decision for QA-2, ...
5. Architectural Design Description: 5.1 Structure View, 5.2 Behavior View, 5.3 Deployment View
6. Epilogue
- 슬라이드 87은 4장 이하(4장 작성 요령), 슬라이드 92는 5장 이하(5장 작성 요령) 설명을 위한 위치 표시 슬라이드로 보임(어느 부분을 강조했는지는 그림 전용 · 원문 불명확).

### 5.5 4장 작성 방법 (슬라이드 88~91)
- 슬라이드 88~89는 그림 전용(4장 양식 예시 화면으로 추정, 원문 불명확).
- 슬라이드 90 `<작성 방법>` 원문:
  - Design goal 달성하기 위한 주요/타당한 Design approach들이 식별되었는가?
  - 각 Design approach의 설명이 목표로 하는 design goal과 일관성이 있어야 한다.
  - Title: Design goal을 달성하기 위한 핵심 기법이 무엇인지? / 다른 DA와의 차별성이 명확하게 나타나도록 한다
  - 설명: 이 Design Approach를 적절한 View(Structure, Behavior, Deployment)을 통해서 명확하게 표현한다. / 적용한 설계 방법 즉 패턴, Tactics 등의 적용을 명시적으로 언급한다.
  - 설계 구체성: 일반적인 설명이 아니라 해당 approach를 이 시스템에 적용할 때의 아키텍처 모습을 구체적으로 제시해야 한다. / Design goal을 달성하기 위한 실질적이고 세부적인 design이 제시되어야 한다.
    - Layer pattern 적용의 경우: Layer의 수 및 각 layer의 역할, Layer interface 설계 등에 대한 decision이 제시될 필요가 있음
    - Ping/echo vs Heartbeat에 대한 단순 비교보다는 Health check 수준: liveness, state consistency(invariant) 등에 대한 decision
    - Cache 적용의 경우: Cache에 보관할 데이터는? Cache Update 방법은?
    - Passive redundancy 적용의 경우: 동기화될 데이터는? 동기화 주기는? 동기화에 소요되는 비용은?
- 슬라이드 91: 그림 전용.

### 5.6 5장 작성 방법 (슬라이드 93~99)
- 슬라이드 93, 94 (Deployment Specification 대상 지시, 원문): "Deployment model에서 표시된 각 노드 중에서 SW컴포넌트가 배치되는 노드에 대하여 작성"
- 슬라이드 95 (원문): "Detailed UC 3개에 대해 작성 (QA달성과 관련이 있을수록 좋음)" → Behavior View(Sequence Diagram)를 Detailed UC 3개에 대해 작성한다는 맥락(슬라이드 자체는 이 문장만 있음. 어느 절의 지시인지는 원문 불명확).
- 슬라이드 96: 그림 전용.
- 슬라이드 97 Deployment Diagram: "QA에 중요한 정보 (multiplicity, 역할) 등을 기재하셔야 합니다" / "노드의 역할이 이름으로 표현되어야 합니다."
- 슬라이드 98 **Deployment Specification**(원문):
  - Describe each node shown in the infrastructure model
    - For each node, specify its role in terms of both functionality and quality attributes (QA).
    - If there are multiple instances, describe the role of each instance separately.
  - Deployed BL (Business Logic) Components: List the business logic components among those deployed to the node.
  - 표 양식(열): Name / Description / Deployed BL Components
  - 예시 행(다른 도메인 예시, 구조만 기록): 관리자 PC(Deployed BL Components 없음) / 관리 서버(Primary 1대의 역할, Hot Spare 1대의 역할, 왜 그와 같은 구성을 하였는지? / 배치된 BL 컴포넌트 나열) / 제어 서버(Specify its role in terms of both functionality and quality attributes, Describe the role of each instance separately / BL 컴포넌트 나열) / DB 서버(BL 컴포넌트 없음).
- 슬라이드 99: Q&A.

---

## 6. 제출·평가 관련 요약 (원문에서 직접 확인되는 항목만)

| 항목 | 원문 |
|---|---|
| 총점 / 비중 | 총점 600, Interim 30%(180), Final 70%(420) |
| Final 장별 | 3장 15%, 4장 40%, 5장 35%, Overall Traceability 10%로 읽힘(5.1 주의 참조) |
| 5장 세부 | Structure View [15], Behavior View [10], Deployment View [10] |
| 작업 파일 | 강사가 코멘트한 화일에 Final 작업. 목차가 깨졌으면 복구(ctrl-F로 계층 목차와 jump 확인) |
| 3장 변경 표시 | 메모 기능으로 변경 내용 요약 + 본문 형광펜 마킹 (Delta 표시) |
| 그림 | 고해상도로 embed, 원본 파일도 제출(EA: eap 또는 qea, 다른 도구: ppt, jpg, png 등), 해상도 점검 |
| 마감일 / 분량 / 제출처 | 원문에 기재 없음 |

## 7. 읽지 못한 부분

- 그림만 있고 텍스트가 없는 슬라이드(구조·예시 다이어그램: 8, 9, 20~23, 31~35의 예시 그림, 38, 40~41, 44, 51, 55, 80~81, 85, 88~89, 91, 96 등)의 내용은 확인하지 못했다. 위 본문에 「그림 전용」으로 표시했다.
- 5.1 평가 비중 표는 텍스트 추출에서 열이 어긋나 칸별 위치가 불확실하다.
