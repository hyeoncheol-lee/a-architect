# md → 보고서 양식(docx) 변환

장별 폴더의 md를 `study-docs/2026 AA 인증과제-보고서-양식-v4.2.docx` 양식에 채워 `report/`에 저장합니다.

## 실행

```bash
python3 support/docx/md2docx.py --chapters 1
```

```bash
python3 support/docx/md2docx.py --chapters 1 --chapters 2 --chapters 3
```

- 결과 파일: `report/공공 자전거 대여 시스템 소프트웨어 아키텍처 명세.docx`
- 지정한 장만 바꿉니다. 지정하지 않은 장은 양식 내용(작성 방법, 예시)이 그대로 남습니다.
- 매번 양식 원본에서 새로 만듭니다. docx를 손으로 고쳤다면, 다시 실행할 때 그 수정은 사라집니다. 수정은 md에서 합니다.
- Word로 열면 목차를 갱신할지 묻습니다. "예"를 누르면 쪽 번호와 절 제목이 반영됩니다.

## md 작성 규칙

| md | docx |
|---|---|
| `# 1. 제목` | 장 제목(Heading 1). 양식의 "(2페이지 이내)" 같은 안내 문구는 지운다 |
| `## 1.2 제목`, `### 2.1.1 제목` | 양식에서 같은 번호인 절(Heading 2/3)의 제목을 바꾸고, 그 아래 양식 내용을 md 내용으로 바꾼다 |
| `### 제목` (번호 없음) | 굵은 문단 |
| `- 항목`, `  - 항목` | 양식 글머리표 ●, ■ |
| `**굵게**` | 굵게 |
| 표 | 테두리 표. 머리글 행은 회색 바탕에 굵게. 셀 안 `<br>`은 줄바꿈이다. 첫 열이 `Stakeholder`이고 같은 값이 이어지면 세로로 병합한다 |
| `![그림 2-1 제목](diagrams/png/x.png)` | 본문 폭에 맞춘 그림과 캡션 |
| `<details>…</details>`, `**그림 …**` 줄 | 건너뜀 (머메이드 원본, md 미리보기용 캡션) |

## 확인 방법

```bash
soffice --headless --convert-to pdf "report/공공 자전거 대여 시스템 소프트웨어 아키텍처 명세.docx" --outdir /tmp/out
```
