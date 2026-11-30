# support 폴더 검토 리포트

> 검토일: 2026-11-30 · 작업 자료이며 보고서 본문이 아님

## 1. 구성과 상태

| 항목 | 상태 |
|---|---|
| `취약계층돌봄-Interim-Report-Feedback-요약.pdf` (237p) | 1~3장 검토 자료. **51쪽은 그림 위주라 텍스트로 추출되지 않아** 이미지로 따로 확인했다. |
| `취약계층돌봄-Final-Report-Feedback-요약-1.pdf` (296p) | 4~5장 검토 자료. 그림 위주 쪽이 95쪽이다. Final 단계에서 이미지까지 확인할 예정이다. |
| `diagrams/` | 변환 도구 최소판, README, 예제 |
| `diagrams_handoff_mail.zip` | `diagrams/`와 내용이 같다. 차이는 `.js`가 `.js.txt`로 되어 있다는 것뿐이다(Gmail 차단을 피하려고 바꾼 이름). **중복이므로 무시해도 된다.** |

- 두 PDF는 원래 슬라이드 묶음에서 일부를 뽑은 요약본이다. 쪽 아래 번호가 79, 290, 626처럼 원본 쪽 번호로 붙어 있다.
- 그림 위주 쪽은 대부분 장 구분 표지이거나 다른 팀 다이어그램에 빨간 박스로 표시한 예다. 텍스트 추출로 얻은 지적 내용과 겹친다.

## 2. PDF 그림에서 새로 확인한 표기 관례

텍스트 추출만으로는 보이지 않던 내용이다.

### System Context Diagram
- 가운데에 `«System» 시스템명` 상자를 하나 둔다. 내부 구조는 그리지 않는다.
- External Entity는 사각형으로 그린다. **Multiplicity는 점선으로 연결한 Note**(예: "OO 명", "OO 개")로 붙인다.
- 화살표 하나가 인터페이스 하나다. 화살표에는 **인터페이스 이름과 stereotype**(사용자에게는 `«ui»`, 시스템·장치에는 `«https»` 같은 Protocol)을 붙인다.
- 화살표 방향은 최초 요청 방향이다. 예: 시스템이 먼저 호출하는 대상이면 시스템 → 외부.

### Use Case Diagram
- Actor는 stick figure, UC는 타원으로 그린다. **Timer**도 Actor로 그린다.
- 화살표는 Actor에서 UC로 가는 최초 요청 방향이다. 시스템이 외부 시스템을 호출하면 UC에서 외부 Actor로 향한다.
- `«include»`, `«extend»`는 점선 화살표로 그린다. extend를 쓰면 Base UC 타원 안에 **Extension Points** 칸을 둔다.
- Actor Generalization은 속이 빈 삼각형 화살표로 그린다.
- 보충 설명은 파란 Note로 붙인다.

## 3. 다이어그램 도구 실행 검증 (이 환경)

| 단계 | 결과 |
|---|---|
| mermaid-cli 11.4.2 (`npx`) | 정상 동작. Chromium 경로를 설정 파일(`PUPPETEER_CFG`)로 지정해야 한다. |
| `extract_layout.js` (Playwright) | 정상 동작 |
| `mmd2drawio.py` | 정상 동작. 예제 결과가 저장소의 `sample.drawio`와 **같다**. 단, 단독으로 실행하면 출력 폴더를 만들지 않으므로 미리 만들어야 한다(`convert.sh`로 실행하면 문제없다). |
| `check_drawio.py` | 격자 벗어남 0, 겹침 0 |
| `render_drawio_png.js` | 정상 동작. `viewer-static.min.js`는 저장소 전체를 clone하지 않고 그 파일 하나만 받아도 된다(약 5MB). |
| 한글 글꼴 | 이 환경에는 Malgun Gothic이 없어서 다른 글꼴로 대체되지만 한글은 정상 출력된다. Windows의 draw.io 앱에서 열면 Malgun Gothic으로 보인다. |

**결론**: 머메이드 flowchart를 draw.io와 PNG로 바꾸는 과정은 이 환경에서 바로 쓸 수 있다.

## 4. 도구의 한계와 대응

| 한계 | 영향 | 대응 |
|---|---|---|
| flowchart만 지원한다 | Sequence Diagram(5장)은 변환할 수 없다 | 머메이드 `sequenceDiagram`의 SVG·PNG를 그대로 쓰거나, draw.io로 직접 작성한다 |
| 머메이드 소스에서 **Actor(stick figure)로 지정하는 방법이 없다**. 코드에 스타일은 있지만 연결되어 있지 않다 | UC Diagram을 2절 관례대로 그릴 수 없다 | `mmd2drawio.py`를 조금 고친다. `classDef actor` 같은 클래스로 Actor와 UC 타원을 지정할 수 있게 하면 된다 |
| Note, stereotype 화살표 라벨, 시스템 경계 상자 | Context Diagram과 UC Diagram 표기 | 화살표 라벨에 `«https» 이름`을 쓰고, 시스템 경계는 subgraph로 그린다. Note는 사각형과 점선으로 흉내 낸다 |
| UML Component(포트, ball/socket), 배치도 cube | 5장 | README가 말하는 전체 생성기는 이 저장소에 **없다**. Final 단계에서 따로 준비해야 한다 |
| 같은 통로를 나란히 지나는 선 | 그림이 어수선해진다 | draw.io에서 직접 꺾임점을 옮긴다 |

## 5. 권고

1. Interim(오늘)에 필요한 그림은 **Context Diagram**과 **UC Diagram** 두 장뿐이다.
   - 두 그림 모두 md 안에 머메이드로 원본을 두고, 도구로 draw.io와 PNG를 만든다.
   - UC Diagram을 그리려면 먼저 4절의 Actor·타원 지원을 추가한다.
2. `diagrams_handoff_mail.zip`은 중복이므로 참고하지 않는다.
3. Final 준비 단계에서는 다음을 한다.
   - Final PDF의 그림 위주 쪽 95쪽을 확인한다.
   - Component, Sequence, Deployment 그림을 그릴 방법을 정한다.
