# 수치 근거 찾기 목록 (작업 자료)

- 목적: 본문에 쓰는 수치마다 실제 문서·링크 근거를 찾는다(멘토 M19, Interim 피드백 P3·P11). 사용자와 함께 찾는다.
- 상태: **미확인** = 근거 없음(후보만) / **확인** = 출처를 읽고 값 확인 / **대체** = 근거가 없어 값을 바꾸거나 지움
- 확인한 출처는 본문 근거에 링크로 넣고, 이 표에도 URL·확인일을 적는다.
- 「찾을 곳·검색어」는 후보일 뿐이다. 실제로 그 값이 있는지 읽어서 확인한다.
- **주의(12-03 03:00)**: 본문 반영은 모두 취소되었다(Interim 제출본으로 복귀). 아래 「수치(안)」 중 BG-01·02·13, QA-01 3초, QA-04 10분, QA-05 1분·5분 등은 취소된 안(案) 기준이다. P 항목을 차례로 처리할 때 이 메모의 검색 결과만 참고로 꺼내 쓴다.

## 1. 2.1.2 External Entity 품질 수준 (P3)

| # | 수치(안) | 쓰이는 곳 | 찾을 곳·검색어 | 상태 |
|---|---|---|---|---|
| E1 | 결제대행 월 가용성 99.9%(월 약 43분 중단 가능) | 2.1.2, QA-02 Environment | 국내 PG사(토스페이먼츠, NICE페이먼츠, KG이니시스) 서비스 수준 협약(SLA)·이용약관의 「가용성」「서비스 수준」, 전자금융감독규정의 전자금융 시스템 가용성·장애 기준, 금융감독원 전자금융 장애 통계 | 못 찾음(12-03 1차) |
| E2 | 결제 승인 응답 대부분 1초 이내, 지연 시 수 초 | 2.1.2, QA-02 | PG사 개발자 문서의 타임아웃 권장값(예: 「read timeout」 권장 초), 카드 승인 평균 응답 시간 자료 | 후보 찾음(1차) |
| E3 | 푸시: 전달 보장 없음(best effort), 대부분 수 초 안에 전달 | 2.1.2, UC 예외 흐름 | Firebase Cloud Messaging 문서(메시지 전달·우선순위·「delivery is not guaranteed」), Apple APNs 문서(Quality of Service, 저장 후 전달 1건) | 후보 찾음(1차) |
| E4 | 이용자 앱: 모바일망에서 요청 중 통신이 끊김 | 2.1.2, QA-02·03 Stimulus | 과학기술정보통신부 「통신서비스 품질평가」 결과(LTE·5G 전송 성공률, 지연, 끊김), 지하철·지하 구간 통신 품질 | 후보 찾음(1차) |
| E5 | 관리자 앱: 관제센터 유선망, 동시 사용 = 관제 인원 규모 | 2.1.2 | 서울시설공단 따릉이 관제센터 운영 인원·운영 시간 보도자료 | 미확인 |

## 2. 1장 Business Goal 목표치 (P2, 사용자 지시: Stakeholder 관점)

| # | 수치(안) | 쓰이는 곳 | 찾을 곳·검색어 | 상태 |
|---|---|---|---|---|
| E6 | BG-01 「이용 100회 중 1회 이하」, BG-02 「한 번에 끝나는 대여·반납 99% 이상」(BG-03·04의 0건은 목표 성격이라 근거 불필요) | 1.3, QA 근거 | 서울시 「따릉이 이용자 만족도 조사」, 서울시 공공자전거 이용 실태 조사, 서울연구원 공공자전거 보고서(대여 실패·반납 실패 경험 비율) | 못 찾음(1차) |
| E7 | BG-01 「민원 월 50건」 등 기존 숫자 | 1.3 | 120다산콜재단·서울시 응답소의 따릉이 민원 통계, 서울시 정보공개포털 「따릉이 민원 현황」, 국민신문고 | 미확인 |
| E17 | BG-13 연간 이용 건수 전년 대비 10% 증가 | 1.3 | 서울시 따릉이 연도별 이용 건수 통계(서울 열린데이터광장 「공공자전거 이용정보」), 지자체 공공자전거 사업 계획의 이용 목표 | 후보 찾음(1차) |

## 3. 문제 순위와 QA 정렬 (P11)

| # | 수치(안) | 쓰이는 곳 | 찾을 곳·검색어 | 상태 |
|---|---|---|---|---|
| E8 | 1.1 문제 P1~P5의 순위(영향이 큰 순서)를 정할 실제 자료 | 1.1, 3.2.1 정렬 근거 | 따릉이 민원 **유형별** 건수(고장, 반납 미처리, 결제 오류, 대여 불가), 서울시 국정감사·시의회 행정사무감사 자료(따릉이 고장·민원), 언론 보도(따릉이 반납 오류·이중 결제·고장률) | 반대 자료(1차) |
| E9 | (H, H) QA 사이 순서를 정할 세분 기준 | 3.2.1 | E8 결과로 P 순위를 근거화. 필요하면 D 요인 수(F1~F4, QA-02는 4개, QA-01·03·04는 3개)를 정렬 기준에 추가 | 미확인 |

## 4. 3장 QA Response Measure

| # | 수치 | 쓰이는 곳 | 찾을 곳·검색어 | 상태 |
|---|---|---|---|---|
| E10 | QA-01 95% 1초 | QA-01 | [NN/g Response Times](https://www.nngroup.com/articles/response-times-3-important-limits/)(이미 인용, 0.1초·1초·10초 한계) | 확인(기존) |
| E11 | QA-01 모든 건 3초 이내 | QA-01 | 응답 지연과 재시도·이탈 연구(예: Google 「53% of mobile users abandon sites that take longer than 3 seconds」), 무인 단말(키오스크·ATM) 응답 시간 기준 | 미확인 |
| E12 | QA-04 모든 건 10분 이내 | QA-04 | 대여소당 약 10분에 1회 이용(서울시 실적에서 계산, 기존 근거). 대량 단절 때 판정 지연은 4장 설계로 보임 | 계산 근거만 있음 |
| E13 | QA-04 Stimulus의 장비 고장 빈도(규모·빈도, P13 원칙) | QA-04 | 따릉이 고장 신고 건수, 서울시설공단 정비 실적, 거치대·단말기 고장률 보도 | 후보 찾음(1차) |
| E14 | QA-02 결제 대상 월 약 1억 3천만 건 | QA-02 근거 | 반납 약 6,700만 건(2.3 A-01 서울시 실적에서 계산)과 같은 수의 수수료·선결제 → 계산 과정과 출처를 본문 근거에 명시 | 계산 근거만 있음(M19) |
| E15 | QA-05 일부 중단 95% 1분, 지역 전체 5분 | QA-05 | BG-11(월 20분·5분 재개)에서 도출. 클라우드 장애 조치 시간 자료(예: 관리형 DB 장애 조치 소요 시간 문서) | 미확인(M19) |
| E16 | QA-05 피크 1분 중단 시 약 9,600건 | QA-05 | 초당 80건 × 2(대여·반납) × 60초 = 9,600 → 계산식 명시 | 계산 근거만 있음 |

## 5. 1차 검색 결과 (12-03, 웹 검색 요약 기준, 원문을 열어 문장 확인 필요)

| # | 찾은 내용 | 출처 후보 | 판단 |
|---|---|---|---|
| E1 | PG 가용성 수치나 PG 장애 통계는 찾지 못함. 금융권 전산장애 5년 약 1,700여 건(언론). 전자금융감독규정에서 가동률 조항은 검색으로 확인 안 됨(2025 개정으로 원칙 중심 전환) | [SBS Biz](https://biz.sbs.co.kr/amp/article/20000235545), [뉴시스](https://www.newsis.com/view/NISX20260314_0003548335), [전자금융감독규정(law.go.kr)](https://www.law.go.kr/LSW/flDownload.do?flSeq=167118077) | 99.9%는 근거 없음 → 가용성 % 대신 「장애가 실제로 일어남」 수준으로 쓰거나 규정 원문에서 가동률을 직접 찾기 |
| E2 | PayPal은 API 타임아웃을 최소 30초로 권장(실제 응답은 훨씬 빠름). Afterpay는 은행망 의존 리소스에 더 긴 타임아웃 권장. 토스페이먼츠 권장값은 못 찾음 | [PayPal API timeout](https://www.paypal.com/ie/cshelp/article/how-do-i-resolve-api-timeout-problems-ts1403), [Afterpay timeouts](https://developers-beta.afterpay.com/afterpay-online-developer/v-1/api-reference/online-api/timeouts) | 「지연 시 수 초」를 「최대 30초까지 기다려야 할 수 있음」으로 바꿀 근거 |
| E3 | FCM은 message ID가 「접수」일 뿐 단말 전달을 뜻하지 않음. 백그라운드 앱은 지연될 수 있음. 오프라인 단말은 최대 4주 저장. 송신 API 응답 SLO는 30일간 95%가 350ms 미만, SLA는 없음 | [About FCM messages](https://firebase.google.com/docs/cloud-messaging/concept-options), [FCM at scale](https://firebase.google.com/docs/cloud-messaging/scale-fcm), [메시지 수명](https://firebase.google.com/docs/cloud-messaging/customize-messages/setting-message-lifespan) | 「전달 보장 없음, 접수 응답 95% 0.35초」로 쓸 수 있음 |
| E4 | 2025 통신서비스 품질평가(과기정통부·NIA, 2025-12-30): LTE 품질 미흡 지역 58곳이 지하철·고속철도에 집중. 웹검색 요구속도 충족률 99.81% | [뉴시스](https://www.newsis.com/view/NISX20251230_0003459183), [뉴스토마토](https://newstomato.com/ReadNews.aspx?no=1311816) | 「요청의 약 0.2%는 통신 품질 미달 구간에서 일어남」 근거 후보 |
| E6 | 대여 실패 경험 비율 자료는 못 찾음. 만족도 조사는 2016년(이용자 86% 만족), 2019년뿐 | [서울시 2016 인식조사](https://news.seoul.go.kr/traffic/archives/31821) | 1%·99% 근거 없음 → 다른 방법 필요 |
| E8 | 따릉이 민원 2,615건(5년, 2021 무렵): 방치 신고 34%, 기타 건의 23%, 대여소 설치·이전 16%, 연결거치 통행불편 9%. 시의회: 불편신고 1,694건(3년) 중 과다거치 통행불편 32%, 방치 17%. **결제·반납 오류 항목은 없음** | [천지일보(문진석 의원 국감)](https://www.newscj.com/news/articleView.html?idxno=912921), [서울신문](https://go.seoul.co.kr/news/newsView.php?id=20261118500077) | 민원 통계로는 P1~P5 순위를 받칠 수 없음(유형이 시스템 문제와 다름). 순위 근거는 다른 방식이 필요 |
| E13 | 따릉이 고장 접수 2024년 16만 2,058건 → 2025년 11만 2,970건(서울시설공단 자료, 언론). 매년 10만 대 이상 고장, 약 2,000대 폐기. 서울 열린데이터광장에 고장신고 내역 공개 | [헤럴드경제](https://www.heraldk.com/article/2026091814451482547), [네이트 뉴스](https://news.nate.com/view/20260919n02114), [열린데이터광장 고장신고](https://data.seoul.go.kr/dataList/OA-15644/S/1/datasetView.do) | 자전거 고장 규모(하루 약 300~440건) 근거. 거치대 장비 고장 빈도는 따로 없음 |
| E17 | 2024년 이용 4,385만여 건(서울시). 10년 누적 2억 5,017만 건. 2025년 이용량 15% 감소 보도(오마이뉴스 2026-01-17)와 서울시 해명(2026-01-19) | [서울시 10년 보도](https://mediahub.seoul.go.kr/archives/2016177), [서울시 해명자료](https://mediahub.seoul.go.kr/archives/2016837), [열린데이터광장 대여이력](https://data.seoul.go.kr/dataList/OA-15182/F/1/datasetView.do) | 지자체 애로사항(이용 감소)의 근거. 「10% 증가」 목표는 감소 추세에서 「전년 수준 회복 + α」로 다시 정할 필요 |

## 6. 원문 확인 결과 (12-03 04:40, 원문을 열어 문장 확인)

| # | 결과 | 출처 | 본문 반영 |
|---|---|---|---|
| E1·E2 | 토스페이먼츠: 「멱등키 헤더를 사용하면 같은 요청이 두 번 일어나도 실제로 요청이 이루어지지 않고 첫 번째 요청 응답과 같은 응답을 보내줍니다」, 「처음 요청에 사용한 날부터 15일간 유효」, 「첫 번째 요청이 처리 중일 때 같은 요청을 다시 보내면 HTTP 409 - IDEMPOTENT_REQUEST_PROCESSING」. 가용성·응답 시간 수치는 없음 | [토스페이먼츠 멱등키](https://docs.tosspayments.com/reference/using-api/idempotency-key) | 2.1.2 결제대행(사용자 결정: 링크·「멱등키」 표기 없이 사실만) |
| E2 | PayPal 30초 페이지는 403으로 원문 확인 불가 → 쓰지 않음 | — | — |
| E3 | FCM concept-options 페이지 404. scale-fcm: 「Set at least a 10 second timeout on send requests before retrying.」 송신 API SLO(95% 350ms)와 SLA는 원문에서 확인 안 됨(1차 요약 오류) | [FCM at scale](https://firebase.google.com/docs/cloud-messaging/scale-fcm) | 푸시 차례에 판단 |
| E3 | FCM 메시지 수명 문서: message ID는 전달이 아니라 「accepted for delivery」, 기본 보관 4주(최대 2,419,200초), 「typically delivers messages immediately … might not always be possible」, 배터리 보호로 지연 가능. APNs 문서는 본문 로드 실패 | [FCM 메시지 수명](https://firebase.google.com/docs/cloud-messaging/customize-messages/setting-message-lifespan), [FCM delivery](https://firebase.google.com/docs/cloud-messaging/understand-delivery) | 2.1.2 푸시(링크 없이 긍정 문장) |

## 7. 4.1 QA-01 요청 경로 전환 시간 (12-09, 웹 검색 요약 — 원문 정독 전)

| # | 결과 | 출처 | 본문 반영 |
|---|---|---|---|
| N1 | BGP 기본 타이머만 쓰면 장애 감지 60~90초(hold 90초). BFD를 쓰면 AWS Direct Connect 최소 설정 약 0.9초(3×300ms), Google Cloud Router 기본 BFD 약 5초 | [AWS Direct Connect failover](https://aws.amazon.com/blogs/networking-and-content-delivery/best-practices-to-optimize-failover-times-for-overlay-tunnels-on-aws-direct-connect), [Google Cloud BFD](https://docs.cloud.google.com/network-connectivity/docs/router/concepts/bfd) | 숫자는 본문에 쓰지 않음. 위험 ③ 대응 「연결이 끊긴 것을 1초 안팎에 감지하는 망 구성」 근거 |
| N2 | 전환 시간 = BFD 타이머 + BGP 상태 전파. 여러 DC 구성에서 공격적 BFD 설정 때 실제 끊김 약 3.5초 사례. Azure ExpressRoute는 BFD를 써도 전체 수렴 최대 1분 | [ipSpace](https://blog.ipspace.net/kb/BGPHighAvailability/30-Controlling-BGP-Convergence/), [Fortinet](https://community.fortinet.com/fortigate-3/technical-tip-unexpected-3-4-second-outage-during-ha-failover-when-using-bgp-with-bfd-in-multi-dc-fortigate-clusters-226106), [Azure ExpressRoute BFD](https://learn.microsoft.com/azure/expressroute/expressroute-bfd) | 7초는 가능하나 보장 안 됨 → 위험 ③ 가능성 「중간」, 시험으로 확인 |
| N3 | AWS Global Accelerator 상태 검사 간격 10초 또는 30초(기본 30), 연속 실패 횟수 기준 → 7초 안 전환 불가. DNS 전환은 캐시 때문에 더 느림 | [AWS Global Accelerator health check](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-endpoint-groups-health-check-options.html) | 상태 검사형 전역 부하 분산·DNS는 조건 미달 |

## 8. QA-01 가용률 목표와 거점 장애 복구 (12-10, 웹 검색·기사 확인 — 고시 원문 정독 전)

| # | 결과 | 출처 | 본문 반영 |
|---|---|---|---|
| V1 | 행안부 「행정기관 및 공공기관 정보 시스템 안정성 고시」 제정안(2026-03-16 행정예고). 등급 A1~A4, 산정 기준을 「국민 생활에 미치는 영향」 중심으로. A1은 재난 시 1시간 이내 복구 목표로 재해복구시스템(DR) 의무 구축, A2 3~12시간, A3 1~5일, A4 3주 이내 복구 목표로 DR 마련. 전 시스템 주기적 백업·원거리 소산, 연 1회 이상 실전환 훈련. DR 구성 방식·시행일·지자체 적용 범위는 기사에 없음 | [뉴시스](https://mobile.newsis.com/view/NISX20260315_0003548604), [보안뉴스](https://www.boannews.com/news/articleView.html?idxno=142641) | 검토 중 |
| V2 | 공공 SLA 표준안: 1등급 시스템 가용률 99.92% 이상(장애 건수·조치 시간 등 22개 지표, 미달 시 위약금). 「내년부터」 의무화 보도, 가용률 기준 일부 조정. 2등급 이하 수치 미확인 | [디지털데일리](https://www.ddaily.co.kr/page/view/2026040314370320208) | 사용: 3.2.2 QA-01 근거(12-11 되돌린 판 1분 → 같은 날 저녁 2분, 월 한도의 약 6%) |
| V3 | Google Cloud 신뢰성 가이드: 단일 zone 99.9%(30일 43.2분), 한 리전의 여러 zone 99.99%(4.3분), 여러 리전 99.999%(26초). Compute Engine SLA: 단일 인스턴스 99.9%, 여러 zone 인스턴스 99.99% | [GCP building blocks](https://docs.cloud.google.com/architecture/infra-reliability-guide/building-blocks), [Compute Engine SLA](https://cloud.google.com/compute/sla) | 검토 중 |
| V4 | 99.9% = 연 약 8시간 45분, 월 약 43분 중단 허용(계산값) | 계산 | 검토 중 |

## 9. 장비 상태 DB 쓰기 초당 약 5만 번의 부담 (12-10, QA-02 위험 ⑤ 근거, 12-11 밤 W4·W5 추가, 검토 중)

| No | 근거 | 수치 | 출처 |
|---|---|---|---|
| W1 | PostgresBench HA(ClickHouse 측정, 벤더 자료), 16 vCPU, 약 500GB | 단일 노드 약 26,328 TPS, 동기 standby 2대 quorum 약 20,720 TPS(약 79%, p99 13.2→33.5ms). Crunchy Bridge 단일 약 11,113 TPS, RDS 단일 약 4,399 TPS, RDS Multi-AZ(동기 1대) 약 4,461 TPS | https://clickhouse.com/blog/postgresbench-ha.md |
| W2 | 단일 Primary 쓰기 한계는 저장 장치가 좌우(로컬 NVMe vs 네트워크 저장소) | 정성 | https://clickhouse.com/resources/engineering/scale-postgres-increase-tps-without-sharding |
| W3 | Percona InnoDB vs MyRocks, sysbench write-only, 64 threads | 16 vCPU/32GB 약 26,225 TPS, 32 vCPU/64GB 약 36,219 TPS (날짜 미확인) | https://www.percona.com/?p=43332 |
| W4 | 내구성 유지(commit마다 WAL flush) 단건 쓰기, 16코어·NVMe, PostgreSQL 18(개인 블로그) | 현실적인 트랜잭션 쓰기 약 1,875건/초. 「초당 5만 쓰기」 측정은 synchronous_commit을 끈 결과라는 지적 | https://dev.to/haikasatryan/postgresql-write-performance-what-the-benchmarks-wont-tell-you-mm7 |
| W5 | CYBERTEC, 노트북 로컬 NVMe, pgbench | 기본 약 1,576 TPS, commit_delay 10µs 약 1,703 TPS. synchronous_commit off가 commit_delay 조정보다 효과 큼(대신 장애 때 최근 commit 일부 잃음) | https://www.cybertec-postgresql.com/en/?p=127586 |
| 해석 | 위 TPS는 트랜잭션 하나에 쓰기 여러 건(pgbench 4건, sysbench write-only 4건 안팎). 응답마다 한 번씩 쓰면 초당 약 5만 트랜잭션 → 일반 단일 인스턴스 측정치(약 4천~3.6만 TPS)를 넘거나 상단. 대여소 단위로 모으면 초당 약 830 트랜잭션 → 여유 | | |

## 10. 처리 서버 공유 vs 분리의 근거 (12-10, QA-02 비교 축, 검토 중)

| No | 근거 | 내용 | 출처 |
|---|---|---|---|
| S1 | Bulkhead pattern (Azure Architecture Center) | 요소를 풀로 나눠 하나가 실패·과부하여도 나머지가 계속 동작. 중요한 소비자와 일반 소비자를 분리하는 용도 | https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead |
| S2 | Noisy Neighbor antipattern | 공유 시스템에서 한 쪽의 활동이 다른 쪽 사용에 나쁜 영향. 전용 자원으로 완화 | https://learn.microsoft.com/en-us/azure/architecture/antipatterns/noisy-neighbor |
| 판단 | 「서버가 초당 5만 건을 감당 못 한다」는 근거는 약함([N+1] 묶음은 대수로 늘림). 근거가 서는 논리는 「공유하면 반납의 기다리는 시간이 장비 쪽 부하(평소 5만 + 무응답 재시도·대량 재접속 같은 예측 못 한 증가)에 따라 흔들린다 → 분리(bulkhead) vs 공유+몫 제한」 | | |

## 11. QA-05 개인정보 보호의 법적 근거 (12-10, 확인 전 메모)
- 본문(1.1 P8, 3.2.6 근거)은 조항 번호 없이 「개인정보 보호법에 따라 안전조치 의무」로만 씀.
- 확인할 것(법령 원문 대조 전): 개인정보 보호법 제29조(안전조치의무), 개인정보의 안전성 확보조치 기준(개인정보보호위원회 고시)의 암호화 조항, 가명정보 처리(제28조의2 이하). 4.5 Approach 비교(암호화 vs 식별 정보 분리)의 근거로 쓸지 판단.

## 12. 두 데이터센터(리전) 사이 원격 동기 복제 시간 (12-11, 웹 검색 요약 — 원문 표 정독 전)
| 항목 | 내용 | 출처 | 사용 |
|---|---|---|---|
| R1 | Azure Korea Central(서울) ↔ Korea South(부산) 왕복 약 8ms(P50, Microsoft 공개 표를 옮긴 사이트). Korea Central ↔ Japan West 약 19ms | [azurespeed](https://www.azurespeed.com/Azure/RegionToRegionLatency/KoreaCentral), 원본 [Microsoft Learn](https://learn.microsoft.com/en-us/azure/networking/azure-network-latency) | 4.1 CDA-1 평소 처리(약 10ms 안팎), 위험 ① |
| R2 | 같은 리전 안 가용 영역(AZ) 사이 왕복 2ms 미만 | [Microsoft 한국](https://news.microsoft.com/ko-kr/?p=34352) | 참고(공통 기반 DB 동기 복제 「수 ms」) |
| R3 | AWS 국내 리전은 서울 하나(AZ 4개). 다른 리전은 일본(국외 이전 문제) | [AWS 블로그](https://aws.amazon.com/blogs/aws/now-open-fourth-availability-zone-in-the-aws-asia-pacific-seoul-region) | 4.1 「국내의 서로 다른 두 리전」 조건 |
| R4 | 광섬유 지연 약 5µs/km(편도) → 100km당 왕복 약 1ms. 서울-부산 약 400km → 약 4ms + 장비 지연 | 계산 | R1 검산 |

## 13. 메모리 저장소 한 대의 쓰기 처리량 (12-12, 4.4 CDA-2 근거, 웹 검색 요약)
| 항목 | 내용 | 출처 | 사용 |
|---|---|---|---|
| M1 | Redis 공식 redis-benchmark 예시: 단일 인스턴스 SET 약 18만 건/초(파이프라인 없음). 파이프라인 16이면 약 154만 건/초 | [Redis benchmark](https://redis.io/docs/latest/operate/oss_and_stack/management/optimization/benchmarks/) | 4.4 CDA-2 「초당 약 7만~18만 건」 상한 |
| M2 | DigitalOcean 기본 설정 `redis-benchmark -q`: SET 약 7.2만 건/초, 파이프라인 8이면 약 65만 건/초 | [DigitalOcean](https://www.digitalocean.com/community/tutorials/how-to-perform-redis-benchmark-tests) | 4.4 CDA-2 하한 |
| M3 | Arm 클라우드 인스턴스 `-t set -c 50`: 약 15만 건/초 | [Arm Learning Path](https://learn.arm.com/learning-paths/servers-and-cloud-computing/redis-data-searching/benchmarking/) | 참고 |
| 판단 | 하드웨어마다 다르지만 파이프라인 없이도 초당 5만 건 쓰기를 한 대가 받음. 매 건 디스크 확정을 하지 않으므로 W1·W4·W5(DB 매 건 확정 수천~2만여 건)와 차이가 남 | | |
