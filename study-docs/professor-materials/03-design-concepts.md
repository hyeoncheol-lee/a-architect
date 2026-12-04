# Design Concepts (교수 제공 PDF, 원문 요약)

원문: study-docs/not-markdown/2026 AA 11월 Design Concepts.pdf (작업 자료, 보고서 본문 아님)

- 제목: Software Architecture Design Concepts (총 67쪽 슬라이드). 쪽 번호는 슬라이드 번호(p.N)이다.
- 슬라이드 중 그림만 있는 쪽(p.7~11 참조 아키텍처 그림, p.19 Multi-Tiers, p.66 Big Data 기술군, p.67 Spring)은 텍스트가 추출되지 않아 제목과 한 줄 설명만 있다.
- 보고서 본문에 무엇을 써야 하는지/어떻게 표현해야 하는지를 직접 지시하는 문장은 이 자료에 없다. (자료는 설계 개념 설명 위주이다.)

## 0. Design Concepts 개요 (p.2~3)

- "Design concepts are the building blocks for creating structures." (설계 개념은 구조를 만드는 구성 요소)
- 흔히 쓰는 Design Concepts 5가지:
  1. Reference architectures
  2. Architectural design patterns
  3. Deployment patterns
  4. Tactics
  5. Externally developed components
- 원문 장 구성 순서: Reference Architecture -> Deployment Patterns -> Architecture Styles/Patterns -> Tactics -> Externally Developed Components.

## 1. Reference Architectures (p.4~13)

### 1.1 정의와 대상 (p.5)
- Blueprints that provide an overall logical structure for particular types of applications (특정 유형의 애플리케이션에 대한 전체 논리 구조를 주는 청사진).
- 대상 유형: Web applications, Rich client applications, Rich internet applications, Mobile applications, Service applications.

### 1.2 Reference architecture와 architectural style의 차이 (p.5)
- Architectural styles (예: "Pipe and Filter", "Client Server"): 지정된 topology에서 component와 connector의 유형을 정의하여, 애플리케이션을 논리적 또는 물리적으로 구조화하는 데 유용하다. 이런 style은 technology and domain independent(기술·도메인 독립)이다.
- Reference architectures: 특정 domain의 애플리케이션을 위한 구조를 제공하며, 서로 다른 style을 포함(embody)할 수 있다.
- 학계에서는 architectural style이, 실무자는 reference architecture가 더 선호되는 경향이 있다.

### 1.3 애플리케이션 유형 요약 (p.6)
- Mobile applications: thin client 또는 rich client로 개발 가능. Rich client mobile은 disconnected / occasionally connected 시나리오를 지원할 수 있다. Web 또는 thin client는 connected 시나리오만 지원한다. 장치 자원(device resources)이 설계 시 제약이 될 수 있다.
- Rich Client applications: 보통 stand-alone 애플리케이션이며 다양한 컨트롤로 데이터를 표시하는 GUI를 가진다. 클라이언트 머신에서 실행되므로 disconnected, occasionally connected 시나리오 설계가 가능하다.
- Rich Internet applications (RIA): 여러 플랫폼과 브라우저를 지원하고 rich media/그래픽 콘텐츠를 표시한다. 브라우저 sandbox에서 실행되므로 클라이언트의 일부 장치 접근이 제한된다.
- Service applications: 복잡한 기능을 서비스로 노출하여 로컬 또는 원격 클라이언트가 접근한다. 서비스 연산은 XML schema 기반 메시지를 transport channel로 전달해 호출한다. 목표는 client와 server 간 loose coupling이다.
- Web applications: 일반적으로 connected 시나리오를 지원하고, 다양한 OS/플랫폼의 여러 브라우저를 지원한다.

### 1.4 유형별 Reference Architecture (p.7~11)
- Mobile (p.7): 보통 user experience, business, data layer로 이루어진 multilayered 구조.
- Rich Client (p.8): 높은 성능, 향상된 상호작용, 풍부한 사용자 경험. stand-alone, connected, occasionally connected, disconnected 시나리오에서 동작해야 하는 앱에 적합.
- RIA (p.9): 브라우저 sandbox에서 실행. 기존 Web app 대비 장점은 richer user experience, 향상된 응답성, 향상된 network efficiency.
- Service (p.10): 이 맥락에서 service는 "기능 단위에 대한 접근을 제공하는 public interface"이며, 호출자(consumer)에게 프로그램적 '서비스'를 제공한다.
- Web (p.11): 핵심은 server-side logic. Web application layer 자체도 여러 layer로 구성될 수 있으며, 전형적 예는 presentation, business, data의 three-layered architecture.
- p.12: "Web Application Reference Architecture in a Nutshell" 그림. 주석: "Common Category where mistakes are most often made."(가장 실수가 잦은 공통 범주)

### 1.5 Web 애플리케이션 배포 고려사항 (p.13)
- 배포 시 layer와 component의 위치가 performance, scalability, security에 미치는 영향을 고려하고, 설계 trade-off도 고려한다. business requirements와 infrastructure constraints에 따라 distributed 또는 non-distributed 배포 방식을 선택한다.
- 지침:
  - 성능을 최대화하려면 non-distributed deployment 고려.
  - 더 나은 scalability와 각 layer를 따로 보호(secure)하려면 distributed deployment 고려.

## 2. Deployment Patterns (p.14~21)

### 2.1 개념 (p.15)
- Deployment patterns는 시스템을 배포하기 위해 물리적으로 구조화하는 방법을 모델링한다(물리적 관점의 구조화 지침).
- 초기 시스템 구조는 reference architecture(및 다른 pattern)에서 얻은 logical elements를 deployment pattern이 정의하는 physical elements로 mapping하여 얻는다.
- 배포에 관한 좋은 결정은 performance, usability, availability, security 같은 중요한 quality attribute 달성에 필수적이다.
- Deployment patterns 종류: Nondistributed, Distributed, Performance, Reliability, Security.

### 2.2 Scale Up vs. Scale Out (p.16)
- 확장 방식은 핵심 설계 고려사항이다. Web farm, load-balanced middle tier, partitioned database 등으로 scale out하려면 설계가 이를 지원해야 한다. 두 선택을 택하거나 조합할 수 있다.
- Scale up: "Get a bigger box". 기존 서버에 processor, RAM, NIC 등을 추가해 비용 효율적으로 용량을 늘린다. 효과적으로 scale up하려면 기반 framework, runtime, computer architecture도 함께 scale up되어야 한다.
- Scale out: "Get more boxes". 서버를 추가하고 load-balancing과 clustering 솔루션을 쓴다. 추가 부하 처리뿐 아니라 하드웨어 장애에 대한 보호도 제공한다. 일반적으로 scale out 가능 여부는 하부 infrastructure보다 애플리케이션 architecture에 더 의존한다.

### 2.3 Nondistributed Deployment Pattern (p.17)
- 데이터 저장 기능을 제외한 모든 기능과 layer가 단일 서버에 위치한다.
- 장점: component가 로컬로 통신하므로 네트워크 지연이 없어 성능이 좋아질 수 있다.
- 단점/유의: resource contention 등 다른 요인으로 성능이 영향받을 수 있다. 시스템 자원을 가장 많이 쓰는 소비자의 peak usage를 지원해야 한다. 모든 component가 같은 물리 하드웨어를 공유하므로 scalability와 maintainability에 부정적 영향이 있을 수 있다.

### 2.4 Distributed Deployment Pattern (p.18~19)
- Component가 서로 다른 물리적 tier에 위치한다. 보통 특정 layer의 component를 서로 다른 tier에 배포한다.
- Tier마다 호스팅하는 component의 요구에 맞게 다르게 구성할 수 있다.
- scalability를 촉진하지만, tier 추가는 비용, network latency, 복잡성, 배포 노력을 증가시킨다.
- Security를 높이려고 tier를 더 추가할 수 있다. tier별로 다른 security policy를 적용하고 tier 사이에 firewall을 둘 수 있다.
- 다양한 distributed 배포 대안을 reference architecture와 함께 쓸 수 있다.
- p.19: Multi-Tiers 그림.

### 2.5 Performance Deployment Pattern (p.20)
- 공통 성능 문제에 대해 검증된 설계 해법.
- Scaling up: 이미 쓰는 하드웨어를 개선.
- Scaling out: 여러 물리 서버에 애플리케이션을 분산해 부하 분산. 예: Web Farms, Load-balancing Cluster.

### 2.6 Reliability Deployment Pattern (p.21)
- 공통 신뢰성 문제에 대해 검증된 설계 해법. 서버가 장애여도 애플리케이션 가용성을 보장.
- Failover Cluster: 한 서버가 사용 불가가 되면 다른 서버가 자동으로 장애 서버를 대신해 처리를 이어 가도록 구성된 서버 집합. 애플리케이션/서비스를 여러 서버에 설치해 장애 시 서로 인계받게 구성한다.

## 3. Architecture Styles / Patterns (p.22~43)

### 3.1 스타일 분류 (p.23)
- Structure: Component-based, Monolithic application, Layered, Pipes and Filters
- Shared Memory: Data-centric, Blackboard, Rule-based
- Messaging: Event-driven, Publish-Subscribe, Asynchronous messaging
- Adaptive Systems: Plug-ins, Microkernel, Reflection, Domain specific language
- Distributed systems: Client-Server (2-tier, 3-tier, n-tier), Peer-to-Peer, Object request broker, REST (Representational State Transfer), Service-Oriented, Microservice, Cloud computing patterns

### 3.2 Batch Sequential (p.24)
- 별도의 프로그램(filter)이 순서대로 실행된다. 데이터는 aggregate로 한 프로그램에서 다음으로 전달되며, 한 번에 전체 데이터셋을 전송한다.
- 대상 시스템 기능을 데이터셋을 다루는 독립 component로 분해한다. component들이 순차적, batch 방식으로 일련의 데이터 변환을 수행한다.
- 한 component가 완료되어 전체 출력을 전송한 후에야 다음 component가 시작한다.
- 실행 중 사용자는 시스템과 상호작용하지 않는다.

### 3.3 Pipe and Filter (p.25~27)
- 연속된 component에 의한 데이터의 incremental transformation을 강조한다. 데이터 흐름이 데이터에 의해 구동된다(data-driven).
- 구성: data source, filters, pipes, data sinks.
  - Filter: 데이터셋을 조작하는 component.
  - Pipe: filter 사이에서 데이터셋을 stream 모드로 전달하는 data bus.
- 구조: Data Source - Pipe - Filter - Pipe - Filter - Pipe - Data Sink.
- Dynamic Behavior Scenario 1 (p.26): Passive Source / Passive Filter / Active Sink. 싱크가 읽기를 요청하면 filter가 pull 방식으로 상류에서 read data -> Transform(data) -> data를 거슬러 가져온다.
- Dynamic Behavior Scenario 2 (p.27): Passive Source / Multiple Active Filters / Passive Sink. Filter 사이에 Buffering Pipe를 두고, 각 active filter가 Read data -> Transform(data) -> Write(data)를 독립적으로 반복한다(병행 동작).

### 3.4 Repository (p.28)
- Data store(shared repository)는 passive, data store의 client(data accessor)는 active.
- Data Accessor 애플리케이션이 중앙 repository로 데이터셋을 공유한다. 각 애플리케이션은 중간 layer나 agent 없이 shared repository에 직접 접근하며, 변경 여부를 data store에서 확인한다.
- 변형: Active repository. Data store는 애플리케이션이 수동적으로 접근하되, subscriber registry를 유지하고 repository 갱신 시 event로 subscriber에게 능동적으로 알린다(Inform of Change). Client는 Read & Write를 수행.

### 3.5 Blackboard (p.29)
- 중앙 data structure와 그 중앙 data store에서 동작하는 component 집합이 특징.
  - Knowledge Sources (KS): 문제 해결에 필요한 지식을 담은 독립 module.
  - Blackboard: 입력 데이터와 부분 해(partial solutions)를 담는 global repository.
  - Controller: 문제 해결 과정을 관리(여러 KS를 조정).
- Knowledge source가 동적으로 갱신하며, 문제를 게시(posting)하는 것으로 시작해 점진적으로 만족스러운 해를 구성하는 것으로 끝난다.

### 3.6 Layered (p.30)
- 시스템 기능을 여러 layer로 분해하고 layer를 수직으로 조직한다.
  - 각 layer는 시스템에서 고유한 역할을 가지며 바로 아래(immediate lower) layer가 제공하는 서비스를 호출한다.
  - 각 layer는 상위 layer에 virtual machine을 제공한다.
- 그림 예(6개 층): User Interface(브라우저에 렌더링된 views) / Presentation(Views, View Models, Input Controllers) / Application(App. Controllers, App. Services, Event Listeners) / Domain Model(Entities, Objects, Domain Services, Domain Events) / Persistence(Repositories, Query Objects) / Data(Database Server, Search Server, 3rd Party APIs). 위 layer가 아래를 invokes, 아래가 Responses 반환.

### 3.7 Model-View-Controller (MVC) (p.31)
- 상호작용형 애플리케이션을 세 component로 나눈다.
  - Model: 핵심 기능과 데이터.
  - View: 사용자에게 정보 표시.
  - Controller: 사용자 입력 처리.
- 그림의 흐름: Users가 Controller에 Event(Alert)를 보냄 -> Controller가 Model의 state 변경(Update) 및 View Selection -> Model이 View에 Notify Change -> View가 Model에 Query State(Update).

### 3.8 Presentation-Abstraction-Control (PAC) (p.32)
- 상호작용형 시스템을 위해 협력하는 agent의 tree-like hierarchy를 정의한다.
  - top-level agent, intermediate-level agents, bottom-level agents로 구성. 각 level이 고유한 역할을 가진다.
  - 각 agent는 presentation, abstraction, control로 이루어진 특정 기능을 제공한다.

### 3.9 Broker (p.33)
- broker node 하나와 여러 server node로 구성. broker가 client와 server 사이에 놓여, client의 모든 서비스 요청을 높은 QoS의 server에 위임(delegate)한다.
- client와 server는 broker node를 통해 간접적으로 상호작용한다.

### 3.10 Client-Server (p.34)
- client tier와 server tier의 두 tier만 있다. server tier가 client tier에 공통 서비스를 제공하고, client tier는 사용자와 상호작용한다.
- 여러 client 애플리케이션 component가 server tier의 기능을 공유할 수 있다.

### 3.11 Peer to Peer (p.35)
- 각자 응집된 기능/역할을 제공하는 독립적인 peer node로 구성.
- peer 간 협력은 controller나 mediator가 통제하지 않으며, peer가 자기 의지로 다른 peer의 서비스를 호출한다.
- 컴퓨팅 패러다임은 choreography(orchestration과 대비). 중앙 통제 없는 choreography 설계는 상당히 어렵다.
- Directory server가 peer node의 meta-information을 유지하는 데 자주 쓰인다(Look up).

### 3.12 N-Tier (p.36)
- tier는 네트워크로 다른 tier와 연결된 개별 컴퓨터 시스템. 여러 tier가 네트워크로 연결되고, chain 또는 더 유연한 graph로 구성할 수 있다.
- 그림: Client-Server (2-Tier), 3-Tier, 4-Tier.

### 3.13 Dispatcher (p.37)
- dispatcher node(들)와 server node로 구성. 최초 서비스 호출 시 dispatcher가 높은 QoS의 server를 찾아 선택된 server 정보를 client에 제공한다(Server Directory 사용).
- 이후 client는 중개자 없이 server를 직접 호출한다. Broker 스타일보다 높은 성능을 얻는다.

### 3.14 Master Slave (p.38)
- Master node 하나와 Slave node 하나 이상. Master가 Slave에 작업 지시(work order)를 보내고, Slave는 지시를 받아 요청 task를 수행한다.
- client 애플리케이션/component는 Master에 서비스 호출을 보내고, Master가 Slave(들)를 선택해 서비스를 호출한다.
- Master가 여러 Slave에 서로 다른 task를 동시에 할당해 병렬 처리의 이점을 얻을 수 있다.

### 3.15 Service-Oriented Architecture (SOA) (p.39)
- 서비스 제공자가 server node에 배포한 여러 service로 시스템을 개발하고 실행한다. service 재사용으로 개발 노력을 줄이고 품질을 높일 수 있다.
- SOA 기술은 ESB, UDDI, WSDL 등 여러 표준을 포함한다. 그림: Client들 - ESB (Enterprise Service Bus) - Service들, Service Registry.

### 3.16 Microservice (p.40)
- Microservice는 보통 특정하고 비교적 작은 기능을 제공하는 service 형태로 배포된다. 시스템은 microservice의 interface를 통해 기능을 호출한다.
- SOA와 달리 공통 REST 기반 web interface 외에는 표준이 없다.

### 3.17 Publish-Subscribe (p.41)
- publisher와 subscriber로 구성. publisher의 상태가 바뀌면 상태 변경 알림이 subscriber에게 전파되고, 각 subscriber는 publisher에서 새 상태를 가져올 수도(fetch), 가져오지 않을 수도 있다.
- publisher와 subscriber는 loosely coupled. 둘 간 상호작용은 asynchronous일 수 있다.
- 그림: Publisher - Message - Messaging Service (Broker) - Subscriber.

### 3.18 Event-driven (p.42)
- event-driven programming 패러다임으로 동작. event source인 component가 event를 알린다(announce).
  - event 예: 수신 메시지, 네트워크로 들어오는 데이터, 하드웨어 interrupt, 센서 측정값 등.
- event sink가 event를 받아 event별 기능을 실행한다.
- 런타임 동작은 event 생성 -> event 감지 -> event 소비 -> event-handling 메서드 실행의 순서로 특징지어진다.

### 3.19 Microkernel (p.43)
- core system과 plug-in component로 구성. core system은 plug-in component와 통합·협력하는 데 필요한 최소 핵심 기능을 제공한다.
- plug-in component는 시스템 기능의 특정 부분을 제공. 이 스타일은 extensibility, flexibility, configurability를 제공한다.
- microkernel은 외부와 내부 server 사이 client 요청 전달을 가능하게 하는 adapter/plug-in의 자리 역할을 한다.

## 4. Tactics (p.44~62)

### 4.1 개념 (p.45)
- Tactics는 설계의 building block이며, pattern, framework, style을 구성하는 raw material이다.
  - 아키텍트가 오랫동안 quality attribute response goal을 관리하려고 써 온 기법.
  - quality attribute response의 제어에 영향을 주는 design decision.
  - architectural pattern의 building block.
- 아키텍트가 어떤 quality attribute를 위해 tactic을 쓰기로 하면, 그에 상응하는 architecture가 수반되어야 한다.
- 다루는 quality attribute: Availability, Interoperability, Modifiability, Performance, Security, Testability, Usability.

### 4.2 Availability (p.46~49)
**Detect Faults (p.47)**
- Ping/echo: 노드 간 비동기 request/response 메시지 쌍으로 reachability와 네트워크 경로의 round-trip delay를 판단.
- Monitor: 시스템 다른 부분의 health 상태를 감시하는 component. 네트워크나 공유 자원의 failure/congestion(예: denial-of-service)을 탐지.
- Heartbeat: system monitor와 감시 대상 process 사이의 주기적 메시지 교환.
- Timestamp: 주로 distributed message-passing 시스템에서 잘못된 event 순서를 탐지.
- Sanity checking: component의 동작이나 출력의 타당성/합리성을 검사(내부 설계, 시스템 상태, 정보의 성격에 대한 지식 기반).
- Condition monitoring: process나 device의 조건을 검사하거나 설계 시 가정을 검증.
- Voting: 복제된 component가 같은 결과를 내는지 검사. replication, functional redundancy, analytic redundancy 등 변형.
- Exception detection: 정상 실행 흐름을 바꾸는 시스템 조건 탐지(system exception, parameter fence, parameter typing, timeout).
- Self-test: component가 스스로 올바른 동작을 테스트하는 절차.

**Recover from Faults - Preparation and Repair (p.48)**
- Active redundancy (hot spare): protection group의 모든 노드가 동일한 입력을 병렬로 받아 처리하여, 중복 spare가 active 노드와 동기 상태를 유지.
- Passive redundancy (warm spare): active 구성원만 입력을 처리하고, 그 임무 중 하나로 redundant spare에 주기적 상태 갱신을 제공.
- Spare (cold spare): protection group의 redundant spare가 failover 전까지 out of service 상태이고, failover 시 power-on-reset 절차 후 투입.
- Exception handling: 예외를 보고하거나 처리. 예외 원인을 수정하고 재시도하여 fault를 가릴(masking) 수 있다.
- Rollback: 이전의 known good state("rollback line")로 되돌린다.
- Software upgrade: 서비스에 영향을 주지 않는 방식으로 실행 코드 이미지를 in-service 업그레이드.
- Retry: failure가 일시적(transient)이면 재시도가 성공할 수 있다.
- Ignore faulty behavior: 출처가 허위(spurious)로 판단되면 그 메시지를 무시.
- Degradation: component 장애 상황에서 가장 중요한 시스템 기능은 유지하고 덜 중요한 기능은 포기.
- Reconfiguration: 계속 동작하는 자원에 책임을 재할당하여 가능한 한 많은 기능을 유지.

**Recover from Faults - Reintroduction (p.49)**
- Shadow: 이전에 장애였거나 in-service 업그레이드된 component를 active 역할로 되돌리기 전에 정해진 시간 동안 "shadow mode"로 운영.
- State resynchronization: passive redundancy에서 상태 정보를 active에서 standby로 보냄(active redundancy의 짝 tactic).
- Escalating restart: 재시작하는 component의 granularity를 달리하여 영향받는 서비스 수준을 최소화하며 복구.
- Non-stop forwarding: 기능을 supervisory와 data로 분리. supervisor가 실패해도 router가 protocol 정보를 복구·검증하는 동안 알려진 경로로 패킷을 계속 전달.

**Prevent Faults (p.49)**
- Removal from service: 잠재 장애를 완화하려고 component를 일시적으로 out-of-service 상태로 둔다.
- Transactions: 상태 갱신을 묶어 분산 component 간 비동기 메시지 교환이 atomic, consistent, isolated, durable(ACID)하도록 한다.
- Predictive model: process의 health 상태를 감시해 nominal parameter 안에서 동작하는지 확인하고, 미래 fault를 예측하는 조건이 탐지되면 시정 조치.
- Exception prevention: fault를 masking하거나 smart pointer, abstract data type, wrapper 등으로 system exception 발생 자체를 방지.
- Increase competence set: component가 더 많은 경우(즉 fault도 정상 동작의 일부로) 처리하도록 설계.

### 4.3 Modifiability (p.50~51)
- Reduce Size of a Module
  - Split module: 수정 대상 module에 기능이 많으면 수정 비용이 높다. 여러 작은 module로 세분하면 향후 변경의 평균 비용이 줄어든다.
- Increase Cohesion
  - Increase semantic coherence: module 내 책임 A와 B가 같은 목적에 기여하지 않으면 다른 module에 둔다(새 module 생성 또는 기존 module로 책임 이동).
- Reduce Coupling
  - Encapsulate: module에 명시적 interface(API와 관련 책임, 예: 입력 파라미터를 내부 표현으로 syntactic transformation)를 도입.
  - Use an intermediary: 책임 A와 B 사이 의존(A를 하려면 먼저 B 필요)을 intermediary로 끊는다.
  - Restrict dependencies: 주어진 module이 상호작용/의존할 수 있는 module을 제한.
  - Refactor: 두 module이 (적어도 부분적) 중복이라 같은 변경에 영향받을 때 수행.
  - Abstract common services: 두 module이 완전히 같지는 않지만 비슷한 서비스를 제공할 때, 더 일반적(추상적) 형태로 한 번만 구현하면 비용 효율적일 수 있다.
- Defer Binding
  - Defer binding: 결정을 개발 시점 이후에 바인딩할 수 있도록 한다.

### 4.4 Performance (p.52~53)
**Control Resource Demand**
- Manage sampling rate: 데이터 스트림 캡처 빈도를 줄일 수 있으면 수요가 줄지만 보통 fidelity 손실이 있다.
- Limit event response: event를 설정된 최대 속도까지만 처리하여 처리 예측 가능성을 높인다.
- Prioritize events: event 중요도가 다르면 서비스 중요도 순으로 순위를 매기는 priority scheme을 적용.
- Reduce overhead: 중개자(modifiability에 중요)는 event 스트림 처리에 쓰이는 자원을 늘리므로, 제거하면 latency가 개선된다.
- Bound execution times: event에 응답하는 데 쓸 수 있는 실행 시간에 한도를 둔다.
- Increase resource efficiency: 핵심 영역의 알고리즘을 개선하면 latency가 줄어든다.

**Manage Resources**
- Increase resources: 더 빠른/추가 processor, 추가 memory, 더 빠른 network가 latency를 줄일 수 있다.
- Increase concurrency: 요청을 병렬 처리하면 blocked time이 줄어든다. 서로 다른 event stream을 다른 thread에서 처리하거나 추가 thread를 만들어 활동 집합을 나눠 처리해 도입.
- Maintain multiple copies of computations: 복제본의 목적은 모든 계산이 단일 서버에서 일어날 때의 contention을 줄이는 것.
- Maintain multiple copies of data: 데이터 사본(하나가 다른 것의 부분집합일 수 있음)을 접근 속도가 다른 저장소에 유지.
- Bound queue sizes: 대기 도착 건수의 최대치를 제어하여 처리에 쓰는 자원을 제한.
- Schedule resources: 자원에 contention이 있으면 자원을 스케줄링해야 한다.

### 4.5 Interoperability (p.54~55)
- Locate
  - Discover service: 알려진 directory service를 검색해 서비스를 찾는다. 위치 탐색에 여러 단계의 indirection이 있을 수 있다(알려진 위치가 다른 위치를 가리키고, 그곳에서 서비스를 검색).
- Manage Interfaces
  - Orchestrate: 제어 메커니즘으로 서비스 호출을 조정·관리·순서화. 시스템이 복잡한 작업을 위해 복잡하게 상호작용해야 할 때 사용.
  - Tailor interface: interface에 번역(translation), 버퍼링(buffering), data smoothing 같은 기능을 추가/제거.

### 4.6 Security (p.56~58)
**Detect Attacks (p.57)**
- Detect intrusion: 네트워크 트래픽이나 서비스 요청 패턴을 DB에 저장된 악성 행동의 signature/known pattern과 비교.
- Detect service denial: 들어오는 트래픽의 pattern/signature를 알려진 DoS 공격의 historic profile과 비교.
- Verify message integrity: checksum, hash 값 등으로 메시지, resource file, deployment file, configuration file의 무결성 검증.
- Detect message delay: 메시지 전달 시간을 확인해 의심스러운 타이밍 행동 탐지.

**React to Attacks (p.57)**
- Revoke access: 공격이 의심되면 정상 사용자와 용도에도 민감 자원에 대한 접근을 제한.
- Lock computer: 접근 시도가 반복적으로 실패하면 해당 자원 접근을 제한.
- Inform actors: 공격이 의심/탐지될 때 운영자, 다른 인력, 협력 시스템에 알림.

**Resist Attacks (p.58)**
- Identify actors: 시스템 외부 입력의 출처를 식별.
- Authenticate actors: actor(사용자 또는 원격 컴퓨터)가 주장하는 실체가 맞는지 확인.
- Authorize actors: 인증된 actor가 데이터나 서비스에 접근·수정할 권한이 있는지 확인.
- Limit access: processor, memory, network connection 같은 시스템 부분에 누가/무엇이 접근할 수 있는지 통제.
- Limit exposure: 공격 성공 확률을 낮추거나 잠재 피해량을 제한(예: 시스템 정보 은닉 "security by obscurity", 핵심 자원 분할·분산 "don't put all your eggs in one basket").
- Encrypt data: 데이터와 통신에 암호화 적용.
- Validate input: 사용자나 외부 시스템의 입력을 시스템이 받기 전에 검증.
- Separate entities: 서로 다른 네트워크에 연결된 서버, virtual machine, "air gap" 등 물리적 분리.
- Change default settings: 기본 할당 설정을 사용자가 변경하도록 강제.

**Recover from Attacks (p.58)**
- 장애 자원 복구를 위한 Availability tactics에 더해 Audit으로 공격에서 복구할 수 있다.
- Maintain Audit Trail: 사용자와 시스템 행동 및 그 효과의 기록을 유지하여 공격자의 행동을 추적하고 식별하는 데 도움.

### 4.7 Testability (p.59~60)
- Control and Observe System State
  - Specialized interfaces: test harness 또는 정상 실행을 통해 component의 변수 값을 제어하거나 캡처.
  - Record/playback: interface를 지나는 정보를 캡처해 추가 테스트의 입력으로 사용.
  - Localize state storage: 시스템/subsystem/module을 임의 상태로 시작하려면 상태가 한 곳에 저장되어 있는 것이 가장 편리.
  - Abstract data sources: interface를 추상화하면 테스트 데이터를 쉽게 대체.
  - Sandbox: 시스템을 실제 세계와 격리하여 결과를 되돌릴 걱정 없이 실험.
  - Executable assertions: (보통 수작업으로) 원하는 위치에 assertion을 넣어 프로그램이 언제 어디서 오류 상태인지 표시.
- Limit Complexity
  - Limit structural complexity: component 간 순환 의존 회피/해소, 외부 환경 의존의 격리·캡슐화, component 간 의존 전반 감소.
  - Limit nondeterminism: 무제한 병렬성 같은 비결정성 원천을 모두 찾아 가능한 한 제거.

### 4.8 Usability (p.61~62)
- Support User Initiative
  - Cancel: 시스템이 cancel 요청을 listen해야 하고, 취소되는 명령은 종료되어야 하며, 쓰던 자원은 해제되어야 하고, 협력 component에 알려야 한다.
  - Pause/resume: 자원을 일시 해제하여 다른 task에 재할당할 수 있게 한다.
  - Undo: 사용자 요청 시 이전 상태를 복원할 수 있도록 충분한 시스템 상태 정보를 유지.
  - Aggregate: 하위 객체를 그룹으로 묶어 사용자 조작을 그룹에 적용, 반복 노동을 덜어 줌.
- Support System Initiative
  - Maintain task model: 사용자가 하려는 일을 시스템이 파악하도록 context를 결정, 도움을 제공.
  - Maintain user model: 사용자의 시스템 지식, 예상 응답 시간 관점의 행동, 기타 특성을 명시적으로 표현.
  - Maintain system model: 시스템이 자신에 대한 명시적 모델을 유지. 예상 시스템 동작을 판단해 적절한 feedback을 줄 수 있다.

## 5. Externally Developed Components (COTS) (p.63~67)

### 5.1 개념과 선정 고려사항 (p.64)
- Patterns와 tactics는 본질적으로 추상적(abstract)이다.
- 외부 개발 component의 유형(framework 포함): Technology families, Application frameworks(특정 technology family, pattern, tactic과 연관), Platforms, Products.
- 외부 개발 component 선정 시 고려사항: 해결하는 문제(Problem that it addresses), Cost, Type of license, Support, Learning curve, Maturity, Popularity, Compatibility, Ease of integration, Support for critical quality attributes, Size.

### 5.2 유형별 정의와 예 (p.65)
- Technology families: 공통 기능 목적을 가진 특정 기술의 그룹. 예: RDBMS, ORM(Object-oriented to Relational Mapper).
- Products (software package): 설계 중인 시스템에 통합할 수 있는 독립적(self-contained) 기능 소프트웨어. 최소한의 설정이나 코딩만 필요(COTS). 예: Oracle, MS SQL Server, MySQL.
- Application frameworks (framework): pattern과 tactic으로 구성된 재사용 가능한 소프트웨어 요소로, 광범위한 애플리케이션에 걸쳐 반복되는 domain 및 quality attribute 관심사를 다루는 일반 기능을 제공. 예: Hibernate.
- Platforms: 애플리케이션을 구축·실행하기 위한 완전한 infrastructure 제공. 예: Java, .Net, Google Cloud.
- p.66: "Technology Family: Big Data Domain" (그림 슬라이드, 텍스트 없음). p.67: "Framework: Spring" (그림 슬라이드, 텍스트 없음).
