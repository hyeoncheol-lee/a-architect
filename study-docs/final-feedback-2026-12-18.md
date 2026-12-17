# Final Report 공통 피드백 정리 (2026-12-18 수령)

- 원본: `study-docs/not-markdown/AA Final-Report-Feedback updated.pdf`(136쪽, 수강생 공통 슬라이드. 개인별 메모 아님)
- 그림만 있는 쪽(다른 보고서 사례: p7, 11~12, 19, 21~22, 27~31 「문제점은?」, 48, 52, 61, 64, 66, 105~106, 109, 120)은 제목만 적었다.
- 이 문서는 작업 자료다. 보고서 본문에 옮겨 적지 않는다(규칙 2).

## 0. 배점 (p2, 총점 600 = Interim 180 + Final 420)

| 장 | Interim | Final |
|---|---|---|
| 1장 Project overview | 10% | – |
| 2장 System overview | 10% | – |
| 3장 Architectural Drivers | 70% | 15% |
| 4장 Design Decision | – | **40%** |
| 5장 Design Description | – | **35%** (Structure 15, Behavior 10, Deployment 10) |
| Overall Traceability | 10% | 10% |

## 1. QAS (p3~8)

- Availability Response Measure: 목표 가용률, 탐지 시간, 복구 시간. Availability = MTTF/(MTTF+MTTR).
- Fault(원인) / Error(중간 상태) / Failure(밖에서 보이는 이탈) 구분. 복구 시간 = failure가 더 보이지 않을 때까지.
- 좋은 QAS: Top 5에 들 만큼 중요, 너무 좁지 않음, 설계의 시작점이자 평가지, Response Measure는 합리적·근거 있음·유용함(한쪽 지표만 재면 꼼수로 달성 가능). Stimulus는 Source가 만든다.

## 2. Context Diagram과 설계 범위 (p9~13)

- p10: 구축 범위 = System Server(내/외 인터페이스 포함). 이용자 앱·관리자 앱·결제대행·대여소 장비(카메라·키오스크·잠금장치)는 바깥. 서버 경계에 장비 쪽 인터페이스 부분(파란 상자)을 표시.
- p11~12: 다른 보고서의 「대여소 Gateway 노드 / Station Controller 노드」 사례를 파란 표시로 짚음(장비와 서버 사이 연동 노드).
- p13: EE multiplicity는 실 사용자 아닌 계정 관점. 최대 누적 사용자 수(데이터 용량) vs 동시 접속 수(처리 성능)를 구분.

## 3. Structure View (p18~57)

- Deployment 노드 중 SW 컴포넌트가 배치되는 노드마다 작성.
- 평가: UC·QA를 충족할 모든 컴포넌트 식별, Responsibility 명확, 응집도(기능 하나·변경 요인 하나), 결합도(필수 의존만), 이름이 기능을 나타냄.
- 동작 trigger: Required → Provided. local call이 아니면 protocol 표시(«REST», «socket», «RMI» 등, 주로 노드 간 port).
- Component multiplicity(인스턴스 수), Port multiplicity(동시 interaction point 수, 상대보다 적으면 연결 해제·재연결 필요).
- Layer: UI / SI(외부 시스템·장치 요청 공통 처리) / Business logic / Data access / External system access / External device access / «sidecar» Platform access.
- 같은 구현이면 노드가 달라도 같은 컴포넌트(공통 package, artifact는 노드마다 배치). 같은 외부 시스템이라도 목적이 다르면 Gateway를 나눔.
- 규모: 의미 있는 UC/QA 단위(너무 작으면 Scattered functionality·Shotgun surgery, 너무 크면 낮은 응집). REP·CCP·CRP.
- 본연의 기능과 Health checking을 섞지 않음 → 외부 시스템·장치 모니터링은 별도 모니터링 컴포넌트.
- 결합도: 순환 의존·High fan-out·High fan-in 방지(분할, 병합, Façade). 클라이언트 독립성(이름에서 호출자가 드러나지 않게).
- 명명: 컴포넌트는 역할·최종 결과(동사 포함), 구현 방법 언급 가능. UI = Actor+UI, FC = BL 대표 이름+FrontController, BL은 동사(Controller·Handler·Service 접미어 자제), Gateway = 외부 대상+Gateway 또는 목적+Gateway, DAC = 데이터명+DAC, Wrapper = 플랫폼 요소+Wrapper.
- Interface: 응집도, ISP, 구현이 아닌 명세, 같은 operation 집합이면 하나로 통합(IMonitor), **요청이 아니라 수행·제공 관점**(IWashAnalyzeRequest → IWashAnalyze, IReceiveAnalysisReq → IContactAnalysis). ISendData·IRequestData 같은 이름은 나쁨.
- Operation: outcome-revealing·implementation free, 인터페이스 사이 일관된 이름, 인자·반환 타입은 데이터 추상화.

## 4. Behavior View (p58~64)

- UC별 Sequence 3개 이상. Structure View와 일관(Component=Lifeline, Interface operation=Message), 관련 모든 노드의 관련 모든 컴포넌트, UC 시나리오와 일치, include/extend.
- 아키텍처적으로 중요한 시나리오: QA·DD 반영(cache, 고장 진단·대응). 가용성이면 정상만이 아니라 이상 발생 → 진단 → 복구·통보, 성능이면 cache hit·miss.
- break 프레임 활용(p64).

## 5. Deployment View (p65~77)

- 노드 간 통신은 실선. Node = artifact가 수행될 HW.
- Communication Path 유무·방향(서버 간, data sync에서 특히), Structure View와 일치(프로토콜 표기 일치).
- DD 반영: load balancer, DB 이중화, 서버 이름, 서버 multiplicity와 인스턴스별 역할(Hot/Warm/Cold 명시), Path multiplicity. 상대가 N개면 보낼 상대를 정하는 동작 설계.
- 노드 이름 = 역할(「웹애플리케이션」은 기술이라 안 됨). Artifact Definition 모델.

## 6. Design Decision (p78~128)

- **Design Problem**: QA 달성의 핵심 위험 요인(특정 설계를 가정한 문제가 아님). 성능=병목(EE 수·EI 빈도·규모 → 처리 과정 → 부족한 HW/SW 자원), 가용성=빠르고 정확한 탐지·복구가 어려운 이유(QAS Source·Stimulus·Response·Measure 기준), 변경용이성=변경 항목·반영 시점(run-time vs dev-time).
- **Design Goal**: QAS 반복이 아니라 설계 문제를 이슈와 함께.
- **Design Approach**:
  - Problem과 일관: 탐지와 복구는 따로 DD, 노드 수준 vs 프로세스 수준 fault 구분(프로세스 crash에 노드 heartbeat는 안 맞음), run-time vs dev-time 변경용이성.
  - 목표 QA를 달성할 수 있는 안만 비교(Pros 없는 Cold spare 같은 안은 넣지 않음).
  - 유지보수성은 Structure View(컴포넌트·인터페이스)로, 성능·가용성은 Infrastructure View(노드·Path)로. 서로 다른 View끼리 비교하지 않음.
  - 목적이 다른 패턴끼리 비교하지 않음(Gateway vs Adapter, Adapter vs Abstract factory). 시스템 내부만 설계(EE/EI는 DD 대상 아님). 플랫폼·제품·알고리즘 선택보다 학습한 패턴·tactic.
  - 구체적으로: 복제·cache 위치·대상·동기화 시점, thread pool·스케줄링·data race, 모니터링 주기·장치별 특성·health check 수준(liveness vs state consistency), App 서버·DB·연계 시스템 가용성.
  - 장애 탐지: 대상(노드/컴포넌트)·유형(Crash→Ping/echo·Heartbeat, Omission→Timeout·Sequence number, Incorrect timing→Timestamp, Incorrect response→Condition monitoring·Sanity checking·Exception detection·Voting).
  - Hot spare(즉시·현 시점 상태·같은 사양) / Warm spare(다소·최근 동기화 시점) / Cold spare(많이·상태 복구 없음).
  - 텍스트보다 그림, 일반론이 아닌 자전거 시스템 관점.
- **Decision and Rationale**: 분석의 완전성(목표 QA + 관련 QA + 구축·운영 비용 + 제약), 타당성, 구체성(「오버헤드가 있다」가 아니라 얼마나·QA에 영향이 있는지), 공통점이 아닌 차이점, 선택한 DA가 실제 설계에 반영, 선택한 DA 단점의 위험성(가능성·피해 규모)과 대책 설계.

## 7. Common Mistakes (p129~135)

- 앞선 DD를 뒤 DD에서 번복.
- DD만으로 QAS 달성을 보장 못 함(redundancy만으로 진단·통보 안 됨).
- 패턴·tactic 채택 뒤 후속 고민(MSA 저장소 분리·조정, 데이터 중복 동기화·복구, cache key·hit ratio·크기·위치·일관성).
- 1안 vs 2안 vs hybrid(비교를 위한 비교), 둘 다 선택, 불공정 비교(다중 노드 vs 단일 노드).
- DA 제목과 Selected 표시 명확히.
- 용어: Extensibility vs Scalability, Ping/echo(감시 주체가 보냄) vs Heartbeat(대상이 주기적으로 보냄), **가용성을 위한 여러 곳 보관은 Maintain multiple copies of data가 아니라 Redundancy**, Voting(출력 비교) vs Quorum(과반 동의).

## 8. 우리 보고서 빠른 대조 (12-18, 일부 용어만 grep으로 확인)

| 항목 | 확인 결과 |
|---|---|
| Maintain multiple copies of data | 4.2(QA-02 반납 처리 시간)·4.4(QA-04 수집 처리 용량)에서 성능 tactic으로만 씀 → 문제 없음 |
| Ping/echo·Heartbeat | 4.1 load balancer 상태 점검 = Ping/echo, spare가 Active heartbeat 감시, 4.4 서버 상태 표 = Heartbeat → 정의와 맞음 |
| Hybrid 안·둘 다 선택 | 없음 |
| 인터페이스 이름 「요청」 | **5.1.1 `I대여반납요청`, `I원격잠금요청`** → p55~56 「요청이 아니라 수행·제공 관점」과 어긋날 수 있음(예: `I대여반납`, `I원격잠금`) |
| BL 이름 Handler·Service | 없음 |
| 대여소 Gateway/Controller 노드(p11~12) | 우리 설계는 서버 쪽 장비 연동 부분(4.5, 5장)에 둠. 대여소 쪽 노드는 없음 → 의도가 「있어야 한다」인지 사례 소개인지 불명확 |
| 나머지(Design Problem 구체성, 탐지·복구 분리, 단점 위험성 분석, Behavior View 이상 흐름 등) | 아직 대조 안 함 |
