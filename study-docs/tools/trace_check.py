"""1~5장 추적(traceability) 기계 점검. 결과: study-docs/traceability-matrix.md
사용: python -X utf8 study-docs/tools/trace_check.py"""
import re, glob, os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def rd(p):
    return open(os.path.join(R, p), encoding='utf-8').read()


def rows(text):
    out = []
    for ln in text.split('\n'):
        if ln.startswith('|') and not re.match(r'^\|[-| ]+\|$', ln):
            out.append([c.strip() for c in ln.strip().strip('|').split('|')])
    return out


issues = []  # (분류, 내용)


def bad(cat, msg):
    issues.append((cat, msg))


LV = {'상': 3, '중': 2, '하': 1, 'H': 3, 'M': 2, 'L': 1}
# QA로 이어지지 않는 SF가 실현되는 UC(본문에는 적지 않고 여기서만 관리, 내용으로 확인함)
SF_UC_MANUAL = {
    'SF-05': ['UC-01', 'UC-02'],   # QR 대여(UC-02), 꽂으면 반납·결제·안내(UC-01)
    'SF-07': ['UC-01', 'UC-09'],   # 반납 때 촬영·파손 판정(UC-01 10~12, A3), 정비 대상 관리(UC-09)
    'SF-10': ['UC-12', 'UC-13'],   # 재배치 대상 추천, 재배치 기준 설정
}

# ---------- 1장 ----------
BG = {}
for r in rows(rd('01-Project_Overview/1.3-business-goal-list.md')):
    if len(r) >= 4 and re.match(r'BG-\d+', r[1]):
        m = re.match(r'\*\*(.+?)\*\*', r[2])
        BG[r[1]] = dict(sh=r[0], title=m.group(1) if m else r[2][:20], I=r[3])
SH = [r[0] for r in rows(rd('01-Project_Overview/1.2-stakeholder-list.md'))[1:]]
for b, v in BG.items():
    if v['sh'] not in SH:
        bad('A2 이해관계자-BG', f'{b}의 Stakeholder 「{v["sh"]}」가 1.2 목록에 없음')
for s in SH:
    if not any(v['sh'] == s for v in BG.values()):
        bad('A2 이해관계자-BG', f'1.2 이해관계자 「{s}」에 BG가 없음')
P = re.findall(r'\*\*(P\d+) ([^*]+)\*\*', rd('01-Project_Overview/1.1-project-background.md'))
PID = [p for p, _ in P]

# ---------- 2장 ----------
SF = {}
for r in rows(rd('02-System_Overview/2.2-system-feature-list.md')):
    if len(r) >= 5 and re.match(r'SF-\d+', r[0]):
        SF[r[0]] = dict(title=r[1], I=r[3], bg=re.findall(r'BG-\d+', r[4]))
for s, v in SF.items():
    for b in v['bg']:
        if b not in BG:
            bad('A4 BG-SF', f'{s}의 Related BG {b}가 1.3에 없음')
    if v['bg']:
        mx = max(LV.get(BG[b]['I'], 0) for b in v['bg'] if b in BG)
        if LV.get(v['I'], 0) > mx:
            bad('A4 BG-SF', f'{s} 중요도 {v["I"]}가 관련 BG의 가장 높은 중요도보다 높음({", ".join(v["bg"])})')
    else:
        bad('A4 BG-SF', f'{s}에 Related BG가 없음')
for b in BG:
    if not any(b in v['bg'] for v in SF.values()):
        bad('A4 BG-SF', f'{b}를 Related BG로 가진 SF가 없음')
EE = [r[0] for r in rows(rd('02-System_Overview/2.1.2-external-entity-list.md'))[1:] if len(r) >= 2]
ctx = rd('02-System_Overview/diagrams/system-context.mmd')
CTX = [re.sub(r'<br>.*', '', m) for m in re.findall(r'\w+\["([^"]+)"\]', ctx) if '«System»' not in m]
for e in EE:
    if e not in CTX:
        bad('A5 EE-Context', f'2.1.2 EE 「{e}」가 그림 2-1에 없음')
for c in CTX:
    if c not in EE:
        bad('A5 EE-Context', f'그림 2-1 「{c}」가 2.1.2 EE 목록에 없음')

# ---------- 3장 ----------
ucd = rd('03-Architectural_Drivers/diagrams/use-case.mmd')
UCD = dict(re.findall(r'\w+\[(UC-\d+) ([^\]]+)\]', ucd))
ACT = [m for m in re.findall(r'^\s*\w+\[([^\]]+)\]', ucd, re.M) if not m.startswith('UC-')]
ACT = [a for a in ACT if a != '공공 자전거 대여 시스템']
for e in EE:
    if e not in ACT:
        bad('A7 EE-Actor', f'EE 「{e}」가 그림 3-1 Actor에 없음')
for a in ACT:
    if a not in EE and a != 'Timer':
        bad('A7 EE-Actor', f'그림 3-1 Actor 「{a}」가 EE 목록에 없음')
UC = {}
for f in sorted(glob.glob(os.path.join(R, '03-Architectural_Drivers/3.1.*-UC-*.md'))):
    t = open(f, encoding='utf-8').read()
    uid = re.search(r'(UC-\d+)', os.path.basename(f)).group(1)
    head = re.search(r'^### [\d.]+ (UC-\d+) (.+)$', t, re.M)
    name = next((r[1] for r in rows(t) if r[0] == 'UC name'), '')
    flow = next((r[1] for r in rows(t) if r[0] == 'Flow of events'), '')
    UC[uid] = dict(name=name, labels=set(re.findall(r'\*\*([AE]\d+)\.', flow)))
    if head and head.group(2) != name:
        bad('A19 이름', f'{uid} 제목 「{head.group(2)}」와 UC name 「{name}」가 다름')
    if UCD.get(uid) != name:
        bad('A12 UC-그림', f'{uid} 이름 「{name}」가 그림 3-1 「{UCD.get(uid)}」과 다름')
QA = {}
for i, r in enumerate([r for r in rows(rd('03-Architectural_Drivers/3.2.1-qa-scenario-list.md')) if re.match(r'QA-\d+', r[0])]):
    QA[r[0]] = dict(rank=i + 1, title=r[1], type=r[2], I=re.findall(r'[HML]', r[3]), prob=re.findall(r'P\d+', r[4]),
                    uc=['UC-%02d' % int(x) for x in re.findall(r'\d+', r[5])], sf=re.findall(r'SF-\d+', r[6]))
for q, v in QA.items():
    for p in v['prob']:
        if p not in PID:
            bad('A8 QA List', f'{q}의 관련 문제 {p}가 1.1에 없음')
    for u in v['uc']:
        if u not in UCD:
            bad('A8 QA List', f'{q}의 Related UC {u}가 그림 3-1에 없음')
    for s in v['sf']:
        if s not in SF:
            bad('A8 QA List', f'{q}의 SF {s}가 2.2에 없음')
        elif v['I'] and LV[v['I'][0]] != LV.get(SF[s]['I'], 0):
            bad('A8 QA List', f'{q} I={v["I"][0]}가 출처 {s} 중요도 {SF[s]["I"]}와 다름')
for s in SF:
    if not any(s in v['sf'] for v in QA.values()):
        if s not in SF_UC_MANUAL:
            bad('A8 SF-QA', f'{s}에서 나온 QA도, SF_UC_MANUAL의 UC도 없음')
for s, ucs in SF_UC_MANUAL.items():
    for u in ucs:
        if u not in UCD:
            bad('A8 SF-UC', f'SF_UC_MANUAL {s}의 {u}가 그림 3-1에 없음')
for f in sorted(glob.glob(os.path.join(R, '03-Architectural_Drivers/3.2.[2-9]-QA-*.md'))):
    t = open(f, encoding='utf-8').read()
    m = re.search(r'^### [\d.]+ (QA-\d+) (.+?) Scenario$', t, re.M)
    q = m.group(1)
    if QA[q]['title'] != m.group(2):
        bad('A19 이름', f'{q} 시나리오 제목 「{m.group(2)}」와 3.2.1 「{QA[q]["title"]}」가 다름')
    rel = re.search(r'\(관련: ([^)]*)\)', t)
    if rel:
        sfs = re.findall(r'SF-\d+', rel.group(1))
        bgs = re.findall(r'BG-\d+', rel.group(1))
        if set(sfs) != set(QA[q]['sf']):
            bad('A8 QA List', f'{q} 시나리오의 관련 SF {sfs}가 3.2.1 {QA[q]["sf"]}와 다름')
        exp = sorted({b for s in sfs if s in SF for b in SF[s]['bg']})
        for b in bgs:
            if b not in exp:
                bad('A11 BG-QA', f'{q} 관련 {b}가 관련 SF의 Related BG {exp}에 없음')
    typ = next((r[1] for r in rows(t) if r[0] == 'QA Type'), '')
    if typ.replace(' ', '') != QA[q]['type'].replace(' ', ''):
        bad('A19 이름', f'{q} QA Type 「{typ}」와 3.2.1 「{QA[q]["type"]}」가 다름')

# ---------- 4장 ----------
top = [q for q, v in QA.items() if v['rank'] <= 5]
for i, q in enumerate(top, 1):
    fs = glob.glob(os.path.join(R, f'04-Architecture_Design_Decision/4.{i}-{q}.md'))
    if not fs:
        bad('A14 QA-4장', f'{q}의 4.{i} 절 파일이 없음')
        continue
    t = open(fs[0], encoding='utf-8').read()
    h = re.search(r'^## 4\.\d+ Design Decision for (QA-\d+) (.+)$', t, re.M)
    if not h or h.group(1) != q or h.group(2).strip() != QA[q]['title']:
        bad('A14 QA-4장', f'4.{i} 제목 「{h.group(0) if h else "없음"}」이 {q} 「{QA[q]["title"]}」와 다름')
    for sec in ('Design Goal', 'Design Approach List', 'Decision'):
        if not re.search(rf'^### 4\.{i}\.\d+ {sec}( \(DD-\d+\))?$', t, re.M):
            bad('A14 QA-4장', f'4.{i}에 「{sec}」 절이 없음')
    for r in rows(t):
        if len(r) > 2 and re.match(r'QA-\d+$', r[0]):
            if r[0] not in QA:
                bad('A19 이름', f'4.{i} 비교표 {r[0]}가 3.2.1에 없음')
            elif r[1] != QA[r[0]]['title']:
                bad('A19 이름', f'4.{i} 비교표 {r[0]} Title 「{r[1]}」가 3.2.1 「{QA[r[0]]["title"]}」와 다름')
    for m in re.finditer(r'(QA-\d+), (\d+)순위', t):
        if m.group(1) in QA and QA[m.group(1)]['rank'] != int(m.group(2)):
            bad('A19 이름', f'4.{i} 「{m.group(0)}」: 3.2.1 순위는 {QA[m.group(1)]["rank"]}')
    if '(Selected)' not in t:
        bad('A14 QA-4장', f'4.{i} Decision 표에 (Selected)가 없음')

# ---------- 전체: ID·참조 ----------
body = {}
for f in sorted(glob.glob(os.path.join(R, '0[1-5]-*/*.md'))):
    body[os.path.relpath(f, R).replace('\\', '/')] = open(f, encoding='utf-8').read()
known = set(BG) | set(SF) | set(UCD) | set(QA)
for t in body.values():
    known |= set(re.findall(r'^### 4\.\d+\.\d+ Decision \((DD-\d+)\)$', t, re.M))
captions = {}
for f, t in body.items():
    for m in re.finditer(r'^\*\*그림 (\d+-\d+) ', t, re.M):
        captions[m.group(1)] = f
for f, t in body.items():
    for m in re.finditer(r'\b(BG|SF|UC|QA|DD)-\d+\b', t):
        if m.group(0) not in known:
            bad('A19 ID', f'{f}: {m.group(0)}이(가) 정의되지 않음')
    for m in re.finditer(r'그림 (\d+-\d+)', t):
        if m.group(1) not in captions:
            bad('참조', f'{f}: 「그림 {m.group(1)}」 캡션이 없음')
    for m in re.finditer(r'(UC-\d+) ([AE]\d+)', t):
        u, lb = m.groups()
        if u in UC and lb not in UC[u]['labels']:
            bad('참조', f'{f}: 「{u} {lb}」 흐름이 {u}에 없음')
    for m in re.finditer(r'(4\.\d)(?:\.\d)? 위험 ([①-⑩])', t):
        tf = next((x for x in body if f'/{m.group(1)}-QA' in x), None)
        if not tf:
            bad('참조', f'{f}: 「{m.group(0)}」 대상 절이 없음')
        elif not re.search(rf'^\| {m.group(2)} ', body[tf], re.M):
            bad('참조', f'{f}: 「{m.group(0)}」 위험이 {tf}에 없음')
# ---------- 5장 (A16·A17) ----------
D5 = '05-Architectural_Design_Description/'
COMP, BLC, OPS = {}, {}, set()  # 컴포넌트 -> 노드, 노드 -> BL 컴포넌트, operation 이름
for f in sorted(glob.glob(os.path.join(R, D5, '5.1.*.md'))):
    t = open(f, encoding='utf-8').read()
    m = re.search(r'^### 5\.1\.\d+ (.+)$', t, re.M)
    node = m.group(1).strip() if m else os.path.basename(f)
    layer, comp = '', ''
    for r in rows(t):
        if len(r) < 5 or r[0] == 'Layer':
            continue
        layer = r[0] or layer
        comp = re.sub(r'\s*\{.*\}', '', r[1]).strip() or comp
        COMP[comp] = node
        if layer == 'business logic':
            BLC.setdefault(node, set()).add(comp)
        OPS.update(re.findall(r'(?:^|<br>)\s*([^\s<(:]+)\(', r[4]))
# A17: 5.3 Deployed BL Components ↔ 5.1 BL 컴포넌트
dep = {}
for r in rows(rd(D5 + '5.3-deployment-view.md')):
    if len(r) == 3 and r[0] != 'Name':
        nm = re.sub(r'\s*\{.*\}', '', r[0]).strip()
        if nm in BLC:
            dep[nm] = {c.strip() for c in r[2].split(',')}
for n, cs in BLC.items():
    if n not in dep:
        bad('A17 5.1-5.3', f'5.3 표에 노드 「{n}」 행이 없음')
        continue
    for c in sorted(cs - dep[n]):
        bad('A17 5.1-5.3', f'{n}: 5.1 BL 컴포넌트 「{c}」가 5.3 Deployed BL Components에 없음')
    for c in sorted(dep[n] - cs):
        bad('A17 5.1-5.3', f'{n}: 5.3의 「{c}」가 5.1 BL 컴포넌트에 없음')
# A16: 상위 UC마다 5.2 그림, lifeline = 5.1 컴포넌트, message = operation
for u in ['UC-01', 'UC-02', 'UC-03', 'UC-04', 'UC-05']:
    if not glob.glob(os.path.join(R, D5, f'5.2.*-{u}.md')):
        bad('A16 UC-5.2', f'{u}의 5.2 Sequence 절이 없음')
for f in sorted(glob.glob(os.path.join(R, D5, 'diagrams/s52-*.puml'))):
    t = open(f, encoding='utf-8').read()
    b = os.path.basename(f)
    for nm in re.findall(r'^\s*participant\s+"?:([^"\n]+?)"?\s+as\s', t, re.M):
        nm = nm.replace('\\n', ' ').strip()
        if nm not in COMP:
            bad('A16 lifeline', f'{b}: lifeline 「{nm}」가 5.1 Component List에 없음')
    for op in re.findall(r'^\s*\w+\s+-+>>?\s+\w+\s*:\s*\d+(?:\.\d+)+\s+([^\s(:]+)\(', t, re.M):
        if op not in OPS:
            bad('A16 message', f'{b}: operation 「{op}」가 5.1 Provided Interfaces 설명에 없음')

for ch in ('2', '3', '4', '5'):
    ns = sorted(int(k.split('-')[1]) for k in captions if k.startswith(ch + '-'))
    if ns and ns != list(range(1, len(ns) + 1)):
        bad('참조', f'{ch}장 그림 번호가 연속이 아님: {ns}')

# ---------- 출력 ----------
L = ['# 1~5장 추적표(기계 점검 결과, 작업 자료)', '',
     '`study-docs/tools/trace_check.py`가 만든다. 다시 만들 때는 스크립트를 실행한다.', '',
     '## 1. BG → SF → QA → 4장', '', '| BG | 중요도 | SF | QA(순위) | 4장 |', '|---|---|---|---|---|']
for b, v in BG.items():
    sfs = [s for s, x in SF.items() if b in x['bg']]
    qas = [q for q, x in QA.items() if set(x['sf']) & set(sfs)]
    dd = [f'4.{top.index(q) + 1}' for q in qas if q in top]
    qs = ', '.join(f'{q}({QA[q]["rank"]})' for q in qas) or '-'
    L.append(f'| {b} {v["title"]} | {v["I"]} | {", ".join(sfs) or "**없음**"} | {qs} | {", ".join(dd) or "-"} |')
L += ['', '## 2. SF → QA·UC', '', 'QA로 이어지지 않는 SF의 UC는 내용으로 확인해 「직접 확인한 UC」에 적었다(본문에는 SF → UC 표를 두지 않는다).', '',
      '| SF | 중요도 | Related BG | QA | QA의 Related UC | 직접 확인한 UC |', '|---|---|---|---|---|---|']
for s, v in SF.items():
    qas = [q for q, x in QA.items() if s in x['sf']]
    ucs = sorted({u for q in qas for u in QA[q]['uc']})
    man = ', '.join(SF_UC_MANUAL.get(s, [])) or '-'
    L.append(f'| {s} {v["title"]} | {v["I"]} | {", ".join(v["bg"])} | {", ".join(qas) or "-"} | {", ".join(ucs) or "-"} | {man} |')
L += ['', '## 3. QA → 문제·UC·SF·4장', '', '| 순위 | QA | (I) | 관련 문제 | UC | SF | 4장 |', '|---|---|---|---|---|---|---|']
for q, v in QA.items():
    dd = '4.' + str(top.index(q) + 1) if q in top else '-'
    L.append(f'| {v["rank"]} | {q} {v["title"]} | {",".join(v["I"])} | {", ".join(v["prob"])} | {", ".join(v["uc"])} | {", ".join(v["sf"])} | {dd} |')
L += ['', '## 4. 1.1 문제 → QA', '', '| 문제 | QA |', '|---|---|']
for p, name in P:
    L.append(f'| {p} {name} | {", ".join(q for q, v in QA.items() if p in v["prob"]) or "-"} |')
L += ['', '## 5. UC → QA', '', '| UC | QA |', '|---|---|']
for u, n in sorted(UCD.items()):
    spec = ' (명세 있음)' if u in UC else ''
    L.append(f'| {u} {n}{spec} | {", ".join(q for q, v in QA.items() if u in v["uc"]) or "-"} |')
L += ['', f'## 6. 끊긴 연결·불일치 ({len(issues)}건)', '']
if issues:
    L += ['| 분류 | 내용 |', '|---|---|'] + [f'| {c} | {m} |' for c, m in issues]
else:
    L.append('없음')
L += ['', '## 7. 기계로 보지 못한 것(2단계 의미 대조 대상)', '',
      '- A1·A3: 1.1 문제 ↔ 1.2 애로사항 ↔ 1.3 BG의 내용 대응(BG 표에 문제 ID 칸이 없음)',
      '- SF → UC: 양식의 UC 명세에 SF 칸이 없다. QA로 이어지지 않는 SF(SF-05·07·10)의 UC는 SF_UC_MANUAL에 내용으로 확인해 적었다',
      '- A6 인터페이스 방향, A9 가정 수치, A10 EE 품질 수준, A11 목표치 도출, A13 공유 데이터 이름, A14 Design Goal 내용',
      '- A15 4장 선택안·단점 대책이 5장 View에 그려졌는지, A18 2.1.1 인터페이스 ↔ 5.3 Communication Path(그림 내용)']
open(os.path.join(R, 'study-docs/traceability-matrix.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print(f'issues={len(issues)}')
for c, m in issues:
    print(c, '|', m)
