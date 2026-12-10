"""머메이드 흐름도(flowchart)를 편집 가능한 draw.io 파일로 바꾼다 (범용 최소판).

사용:
  python3 mmd2drawio.py <원본.mmd> <배치.json> <출력.drawio> [제목]
  - 배치.json: extract_layout.js가 머메이드 SVG에서 뽑은 좌표
  - 머메이드가 계산한 배치(줄·열 순서)를 그대로 가져오고, 다음 규칙으로 정리한다.
    1) 도형 크기 통일: 사각형·DB 200x80, 원 160x160, 액터 40x80
    2) 40 격자: 위치·크기는 40의 배수. 중심이 60 안쪽으로 어긋난 도형은 같은 줄·열로 맞춘다
    3) 순서 유지: 원래의 좌우·상하 순서를 지키고, 커진 크기로 겹치면 40 간격을 두고 민다
    4) subgraph는 안쪽부터 내용에 맞추고 안쪽 여백 40
    5) 선은 draw.io 직교선(orthogonalEdgeStyle) + 교차 이음 표시(jumpStyle=arc).
       상대 위치로 나가는 변·들어가는 변을 정해 선이 도형 뒤로 돌아가지 않게 한다
    6) 색은 머메이드 기본 테마, classDef 색은 그대로
    7) UML 표기(추가): `class <노드> actor|usecase|note`로 모양을 지정한다
       - actor: stick figure(40x80). 라벨 앞에 «actor»를 붙여도 된다
       - usecase: 타원(200x80)
       - note: 접힌 귀퉁이 메모(200x80, 노랑)
       - actor·usecase·note끼리 잇는 선은 UML 관례대로 직선으로 그린다. 점선(include/extend)은 열린 화살표
    8) 배치도·구조도 표기(추가): `class <id> <이름>`
       - subgraph: node(3D 노드), exenv(«executionEnvironment», 3D), component(«component», 포트를 담는 상자), layer(«layer» 패키지)
       - 노드: node(3D 노드, 안이 빈 노드), component(«component» 상자), artifact(«artifact»), port(포트), iface(제공 인터페이스 ball)
       - port는 component subgraph 안에 둔다. 생성기가 이어진 상대 쪽 경계로 옮긴다(20x20, 중심이 격자 위)
       - 선 글자 "()이름": 요구(시작 쪽)·제공(끝 쪽) 인터페이스를 ball/socket으로 맞물려 가운데에 그린다
       - 선 글자 "[a] 이름 [b]": 양 끝 multiplicity(a는 시작 쪽, b는 끝 쪽). 이름은 가운데
"""
import html
import json
import os
import re
import sys

G = 40          # 격자
ALIGN_TOL = 60  # 이 안쪽으로 어긋난 중심은 같은 줄·열로 맞춘다
GAP = 40        # 밀어낼 때 도형 사이 최소 간격
PAD = 40        # subgraph 안쪽 여백(제목도 이 안에 들어간다)

SIZE = {'rect': (200, 80), 'round': (200, 80), 'stadium': (200, 80), 'subroutine': (200, 80),
        'cylinder': (200, 80), 'circle': (160, 160), 'actor': (40, 80),
        'usecase': (200, 80), 'note': (200, 80),
        'node': (200, 80), 'component': (200, 80), 'artifact': (200, 80), 'port': (20, 20), 'iface': (20, 20)}
UML_SHAPES = ('actor', 'usecase', 'note')   # class 이름으로 지정하는 UML 모양
ARCH_SHAPES = ('node', 'component', 'artifact', 'port', 'iface')  # 배치도·구조도 노드 모양
GROUP_KINDS = ('node', 'exenv', 'component', 'layer')             # 배치도·구조도 subgraph 모양
SMALL = 20  # 포트·인터페이스 크기(중심을 격자에 둔다)
HUB = 'hub'  # class hub: 이어진 도형들의 범위만큼 흐름 교차 방향으로 늘린다(선이 곧게 나가도록)
NOTE_C = 'fillColor=#fff5ad;strokeColor=#aaaa33;'

FONT = 'fontFamily=Malgun Gothic;fontSize=11;'
NODE_C = 'fillColor=#ECECFF;strokeColor=#9370DB;'   # 머메이드 기본: 노드 연보라
GROUP_C = 'fillColor=#ffffde;strokeColor=#aaaa33;'  # 머메이드 기본: subgraph 연노랑
EDGE_C = 'strokeColor=#333333;strokeWidth=1;'       # 선은 모두 1pt

STYLE = {
    'rect': 'rounded=0;whiteSpace=wrap;html=1;',
    'round': 'rounded=1;whiteSpace=wrap;html=1;',
    'stadium': 'rounded=1;arcSize=50;whiteSpace=wrap;html=1;',
    'subroutine': 'shape=process;whiteSpace=wrap;html=1;backgroundOutline=1;size=0.06;',
    'cylinder': 'shape=cylinder3;whiteSpace=wrap;html=1;boundedLbl=1;backgroundOutline=1;size=8;',
    'circle': 'ellipse;whiteSpace=wrap;html=1;aspect=fixed;',
    'actor': 'shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;html=1;outlineConnect=0;',
    'usecase': 'ellipse;whiteSpace=wrap;html=1;',
    'note': 'shape=note;whiteSpace=wrap;html=1;size=14;',
    'node': 'shape=cube;whiteSpace=wrap;html=1;boundedLbl=1;backgroundOutline=1;darkOpacity=0.05;darkOpacity2=0.1;size=12;',
    'component': 'rounded=0;whiteSpace=wrap;html=1;',
    'artifact': 'rounded=0;whiteSpace=wrap;html=1;',
    'port': 'rounded=0;html=1;fillColor=#ffffff;strokeColor=#333333;',
    'iface': 'ellipse;html=1;fillColor=#ffffff;strokeColor=#333333;labelPosition=right;verticalLabelPosition=middle;align=left;verticalAlign=middle;spacingLeft=4;',
}
GROUP_STYLE = {
    'node': 'shape=cube;whiteSpace=wrap;html=1;boundedLbl=1;backgroundOutline=1;darkOpacity=0.05;darkOpacity2=0.1;size=12;verticalAlign=top;align=left;spacingLeft=6;spacingTop=4;',
    'exenv': 'shape=cube;whiteSpace=wrap;html=1;boundedLbl=1;backgroundOutline=1;darkOpacity=0.05;darkOpacity2=0.1;size=12;verticalAlign=top;align=left;spacingLeft=6;spacingTop=4;fillColor=#ffffff;strokeColor=#aaaa33;',
    'component': 'rounded=0;whiteSpace=wrap;html=1;verticalAlign=top;align=center;spacingTop=6;' + NODE_C,
    'layer': 'shape=folder;tabWidth=120;tabHeight=20;tabPosition=left;whiteSpace=wrap;html=1;verticalAlign=top;align=left;spacingLeft=6;spacingTop=0;fillColor=#ffffff;strokeColor=#666666;',
}


def r40(v):
    return int(round(v / G)) * G


def up40(v):
    return int(-(-v // G)) * G


def text_w(t):
    """글자 폭 어림(11pt): 한글 11, 그 밖 7."""
    return max((sum(11 if ord(ch) > 0x2000 and ch not in '«»' else 7 for ch in ln) for ln in t.split('\n')), default=0)


def esc(s):
    return html.escape(s, quote=True)


# ---------- 머메이드 원본 해석: 도형 모양, classDef ----------

SHAPE_RE = re.compile(r'(?<![\w-])([A-Za-z_]\w*)\s*(\[\(|\(\(|\(\[|\[\[|\[|\()')
BRACKET = {'[(': 'cylinder', '((': 'circle', '([': 'stadium', '[[': 'subroutine', '[': 'rect', '(': 'round'}


def parse_source(src):
    shapes, defs, assign = {}, {}, {}
    for line in src.split('\n'):
        s = line.strip()
        m = re.match(r'classDef (\w+) (.+)', s)
        if m:
            defs[m.group(1)] = dict(kv.split(':', 1) for kv in m.group(2).split(',') if ':' in kv)
            continue
        m = re.match(r'class ([\w,]+) (\w+)', s)
        if m:
            for nid in m.group(1).split(','):
                assign.setdefault(nid, []).append(m.group(2))  # 한 노드에 class를 여러 번 줄 수 있다(모양 + 색)
            continue
        if s.startswith(('subgraph', 'linkStyle', '%%', 'flowchart', 'graph', 'direction', 'end')):
            continue
        for m in SHAPE_RE.finditer(s):
            shapes.setdefault(m.group(1), BRACKET[m.group(2)])
    gkind = {}
    for nid, c in ((n, c) for n, cs in assign.items() for c in cs):  # class 이름이 UML 모양이면 모양을 바꾼다
        if c in UML_SHAPES or c in ARCH_SHAPES:
            shapes[nid] = c
        if c in GROUP_KINDS:
            gkind[nid] = c
        if c == HUB:
            shapes.setdefault('__hubs__', set()).add(nid)
    styles = {}
    for nid, cs in assign.items():
        st = {}
        for c in cs:
            st.update({k.strip(): v.strip() for k, v in defs.get(c, {}).items()})
        out = ''
        if 'fill' in st:
            out += f'fillColor={st["fill"]};'
        if 'stroke' in st:
            out += f'strokeColor={st["stroke"]};'
        if 'stroke-width' in st:
            out += f'strokeWidth={st["stroke-width"].replace("px", "")};'
        if 'color' in st:
            out += f'fontColor={st["color"]};'
        if st.get('font-weight') == 'bold':
            out += 'fontStyle=1;'
        styles[nid] = out
    shapes['__gkind__'] = gkind
    return shapes, styles


# ---------- 머메이드 SVG 좌표(extract_layout.js 결과) 해석 ----------

def short_id(svgid):
    # mmdc 기본 svgId(my-svg) 기준: "my-svg-flowchart-NODE-3" → "NODE"
    p = 'my-svg-flowchart-'
    return svgid[len(p):].rsplit('-', 1)[0] if svgid.startswith(p) else svgid.replace('my-svg-', '')


def split_edge(eid, ids):
    # "L_A_B_0" → ("A", "B"). 노드 이름에 _가 있어도 알려진 id로 나눈다
    parts = eid[2:].rsplit('_', 1)[0].split('_')
    for i in range(1, len(parts)):
        a, b = '_'.join(parts[:i]), '_'.join(parts[i:])
        if a in ids and b in ids:
            return a, b
    return None, None


def label_text(n):
    h = re.sub(r'<br\s*/?>', '\n', n.get('html') or '')
    return html.unescape(re.sub(r'<[^>]+>', '', h)).strip() or n.get('label', '')


# ---------- 배치 정리: 머메이드 위치 유지 + 크기 통일 + 40 격자 ----------

class Box:
    def __init__(self, x, y, w, h):
        self.x, self.y, self.w, self.h = x, y, w, h
        self.r, self.b, self.cx, self.cy = x + w, y + h, x + w / 2, y + h / 2


def snap_layout(units, orig, size_of, pad_top=PAD, gap_of=lambda a, b: GAP):
    """한 부모(캔버스 또는 subgraph) 안의 도형 위치를 정한다.
    1) 크기를 통일한 뒤 머메이드의 중심 위치에 두고 40 격자로 반올림한다.
    2) 원래 중심이 ALIGN_TOL 안쪽이던 도형들은 같은 줄·열로 맞춘다.
    3) 원래의 좌우·상하 순서를 지키며, 겹치게 된 도형은 40 간격을 두고 민다(밀린 줄·열은 함께 민다).
    반환: {id: [x, y]}(부모 기준, 여백 40), 부모 크기(w, h)"""
    size = {u: list(size_of(u)) for u in units}
    pos = {u: [r40(orig[u].cx - size[u][0] / 2), r40(orig[u].cy - size[u][1] / 2)] for u in units}
    groups = []
    for ax, cen in ((1, lambda u: orig[u].cy), (0, lambda u: orig[u].cx)):
        done = set()
        for u in sorted(units, key=cen):
            if u in done:
                continue
            grp = [v for v in units if v not in done and abs(cen(v) - cen(u)) < ALIGN_TOL]
            c = r40(cen(u) * 2) / 2  # 그룹 공통 중심(20 단위)
            for v in grp:
                pos[v][ax] = r40(c - size[v][ax] / 2)
                done.add(v)
            if len(grp) > 1:
                groups.append((ax, grp))

    def ov(a0, a1, b0, b1):
        return a0 < b1 - 2 and b0 < a1 - 2

    for _ in range(12):
        before = {u: tuple(pos[u]) for u in units}
        for ax in (0, 1):
            o = 1 - ax
            lo = (lambda u: orig[u].x) if ax == 0 else (lambda u: orig[u].y)
            hi = (lambda u: orig[u].r) if ax == 0 else (lambda u: orig[u].b)
            olo = (lambda u: orig[u].y) if ax == 0 else (lambda u: orig[u].x)
            ohi = (lambda u: orig[u].b) if ax == 0 else (lambda u: orig[u].r)
            for u in sorted(units, key=lo):
                for q in units:
                    if q == u or hi(q) > lo(u) + 2:
                        continue  # q가 원래 u의 앞(왼쪽·위)에 있던 도형만 본다
                    if (ov(olo(q), ohi(q), olo(u), ohi(u)) or
                            ov(pos[q][o], pos[q][o] + size[q][o], pos[u][o], pos[u][o] + size[u][o])):
                        pos[u][ax] = max(pos[u][ax], pos[q][ax] + size[q][ax] + gap_of(q, u))
        for ax, grp in groups:  # 밀린 도형이 있으면 같은 줄·열 전체를 함께 민다
            c = max(pos[v][ax] + size[v][ax] / 2 for v in grp)
            for v in grp:
                pos[v][ax] = max(pos[v][ax], r40(c - size[v][ax] / 2))
        if all(tuple(pos[u]) == before[u] for u in units):
            break
    mx = min(p[0] for p in pos.values())
    my = min(p[1] for p in pos.values())
    for u in units:
        pos[u][0] -= mx - PAD
        pos[u][1] -= my - pad_top
    w = max(pos[u][0] + size[u][0] for u in units) + PAD
    h = max(pos[u][1] + size[u][1] for u in units) + PAD
    return pos, size, (w, h)


def layout(lay, shapes):
    """도형과 subgraph의 부모 관계를 정하고, 안쪽 subgraph부터 배치한다."""
    items, orig = {}, {}
    for c in lay['clusters']:
        cid = 'g_' + short_id(c['id'])
        b = c['box']
        items[cid] = {'kind': 'group', 'text': label_text(c)}
        orig[cid] = Box(b['x'], b['y'], b['w'], b['h'])
    cluster_ids = {short_id(c['id']) for c in lay['clusters']}
    for n in lay['nodes']:
        nid = short_id(n['id'])
        if nid in cluster_ids:  # 선이 subgraph에 이어지면 머메이드가 같은 이름의 노드를 하나 더 그린다: 뺀다
            continue
        text = label_text(n)
        shp = shapes.get(nid, 'rect')
        if text.startswith('«actor»'):
            shp, text = 'actor', text.replace('«actor»', '').strip()
        b = n['box']
        items['n_' + nid] = {'kind': 'node', 'id': nid, 'text': text, 'shape': shp}
        orig['n_' + nid] = Box(b['x'], b['y'], b['w'], b['h'])

    def inside(a, g):
        A, B = orig[a], orig[g]
        return a != g and B.x - 1 <= A.x and B.y - 1 <= A.y and A.r <= B.r + 1 and A.b <= B.b + 1

    groups = [g for g in items if items[g]['kind'] == 'group']
    for k in items:  # 부모 = 감싸는 subgraph 중 가장 작은 것
        cand = [g for g in groups if inside(k, g)]
        items[k]['parent'] = min(cand, key=lambda g: orig[g].w * orig[g].h) if cand else '1'
    kids = {}
    for k, it in items.items():
        kids.setdefault(it['parent'], []).append(k)
    result = {}

    def size_of(k):
        it = items[k]
        if it['kind'] == 'group':
            return place(k)
        w, h = SIZE[it['shape']]
        return (G, G) if w < G and h < G else (w, h)  # 작은 도형은 한 칸(40)을 차지한다고 보고 배치한다

    gkind = shapes.get('__gkind__', {})
    # 글자가 붙은 선으로 이어진 두 도형 사이는 글자가 들어갈 만큼 띄운다
    ids_all = {it['id'] for it in items.values() if it['kind'] == 'node'} | {g[2:] for g in groups}
    key = lambda x: ('n_' + x) if 'n_' + x in items else ('g_' + x)
    label_gap = {}
    for e in lay['edges']:
        a, b = split_edge(e['id'], ids_all)
        if a and e.get('label'):
            pr = frozenset((key(a), key(b)))
            mm = MULT_RE.match(e['label'])  # 가운데 이름 + 양 끝 multiplicity가 들어갈 폭
            need = text_w(mm.group(2)) + sum(text_w(t) + 16 for t in (mm.group(1), mm.group(3)) if t)
            label_gap[pr] = max(label_gap.get(pr, GAP), up40(need + G))

    def place(pid):
        units = kids.get(pid, [])
        if pid != '1' and gkind.get(pid[2:]) == 'component' and all(items[u].get('shape') == 'port' for u in units):
            return SIZE['component']  # 포트만 담은 컴포넌트: 크기 고정, 포트는 나중에 경계로 옮긴다
        units = [u for u in units if items[u].get('shape') != 'port']
        if not units:
            return (G * 2, G * 2)
        # 제목이 두 줄 이상이면(3D 노드는 윗면만큼 더 내려온다) 안쪽 도형을 한 칸 더 내린다
        lines = items[pid]['text'].count('\n') + 1 if pid != '1' else 1
        pad_top = PAD * 2 if lines > 1 else PAD
        is_layer = lambda k: gkind.get(k[2:]) == 'layer' and items[k]['kind'] == 'group'
        # layer 사이는 두 칸을 띄워 맞물림(ball/socket)이 경계선에 걸리지 않게 한다
        gap_of = lambda a, b: max(G * 2 if is_layer(a) and is_layer(b) else GAP,
                                  label_gap.get(frozenset((a, b)), GAP))
        pos, size, wh = snap_layout(units, orig, size_of, pad_top, gap_of)
        for u in units:
            x, y, w, h = pos[u][0], pos[u][1], size[u][0], size[u][1]
            if items[u]['kind'] == 'node' and SIZE[items[u]['shape']][0] < G:  # 작은 도형: 칸 모서리(격자점)에 중심을 둔다
                w, h = SIZE[items[u]['shape']]
                x, y = x - w / 2, y - h / 2
            result[u] = (x, y, w, h)
        return wh

    place('1')
    align_layers(items, result, gkind)
    return items, result


def align_layers(items, geo, gkind):
    """위아래로 쌓인 같은 부모의 layer들은 왼쪽 끝과 폭을 맞추고, 안의 도형은 가운데로 옮긴다."""
    by_parent = {}
    for k, it in items.items():
        if it['kind'] == 'group' and gkind.get(k[2:]) == 'layer' and k in geo:
            by_parent.setdefault(it['parent'], []).append(k)
    for ks in by_parent.values():
        if len(ks) < 2:
            continue
        x0 = min(geo[k][0] for k in ks)
        w = max(geo[k][2] for k in ks)
        for k in ks:
            x, y, w0, h = geo[k]
            dx = r40((w - w0) / 2)
            geo[k] = (x0, y, w, h)
            for c, it in items.items():
                if it['parent'] == k and c in geo:
                    cx, cy, cw, ch = geo[c]
                    geo[c] = (cx + dx, cy, cw, ch)


# ---------- Use Case Diagram 전용 배치 ----------

def uc_layout(items, geo, lay, src):
    """도형이 actor·usecase뿐이고 시스템 경계(subgraph) 하나가 있으면 UML 관례 배치로 바꾼다.
    - 왼쪽: UC를 시작하는 actor(actor → UC 선이 있는 actor). 담당 UC들의 가운데 높이에 둔다.
    - 경계 안 1열: actor가 시작하는 UC. 시작 actor 순서(선이 처음 나온 순서)대로 위에서 아래로 쌓는다.
    - 경계 안 2열: 시작 actor가 없는 UC(include 대상 등). 이어진 1열 UC들의 가운데 높이에 둔다.
    - 오른쪽: UC가 호출하는 actor. 이어진 UC들의 가운데 높이에 둔다.
    겹치면 아래로 밀고 모두 40 격자에 맞춘다."""
    nodes = {k: it for k, it in items.items() if it['kind'] == 'node'}
    groups = [k for k, it in items.items() if it['kind'] == 'group']
    if not nodes or len(groups) != 1 or any(it['shape'] not in ('actor', 'usecase') for it in nodes.values()):
        return
    g = groups[0]
    ids = {it['id'] for it in nodes.values()}
    order = [m.group(1) for m in re.finditer(r'^\s*([A-Za-z_]\w*)\s*[\[(]', src, re.M)]
    rank = {('n_' + n): i for i, n in enumerate(order)}
    edges = []
    for e in lay['edges']:
        a, b = split_edge(e['id'], ids)
        if a:
            edges.append(('n_' + a, 'n_' + b))
    actor = lambda k: nodes[k]['shape'] == 'actor'
    prim_of, prim_order = {}, []
    for a, b in edges:
        if actor(a) and not actor(b):
            prim_of.setdefault(b, a)
            if a not in prim_order:
                prim_order.append(a)
    ucs = [k for k in nodes if not actor(k)]
    col1 = sorted([k for k in ucs if k in prim_of], key=lambda k: (prim_order.index(prim_of[k]), rank.get(k, 0)))
    col2 = sorted([k for k in ucs if k not in prim_of], key=lambda k: rank.get(k, 0))
    W, H, STEP, GAPX = 200, 80, 120, 120
    gx, gy = 200, 40
    c1x, c2x = 40, 40 + W + GAPX  # 경계 기준 상대 좌표
    pos = {}
    for i, k in enumerate(col1):
        pos[k] = (c1x, 40 + i * STEP)

    def mean_y(ks):
        ys = [pos[k][1] for k in ks if k in pos]
        return sum(ys) / len(ys) if ys else 40

    def place_column(keys, x, want, step):
        out, last = {}, None
        for k in sorted(keys, key=lambda k: want[k]):
            y = r40(want[k])
            if last is not None and y < last + step:
                y = last + step
            out[k] = (x, y)
            last = y
        return out

    nb = lambda k: [b for a, b in edges if a == k] + [a for a, b in edges if b == k]
    pos.update(place_column(col2, c2x, {k: mean_y([n for n in nb(k) if n in col1]) for k in col2}, STEP))
    gw = (c2x + W + 40) if col2 else (c1x + W + 40)
    gh = max(y for _, y in pos.values()) + H + 40
    for k, (x, y) in pos.items():
        geo[k] = (x, y, W, H)
        items[k]['parent'] = g
    geo[g] = (gx, gy, gw, gh)
    left = [k for k in nodes if actor(k) and k in prim_order]
    right = [k for k in nodes if actor(k) and k not in prim_order]
    ay = lambda ks: gy + mean_y(ks) + H / 2 - 40  # 액터(높이 80) 중심을 UC 중심에 맞춘다
    lp = place_column(left, 80, {k: ay([u for u in col1 if prim_of.get(u) == k]) for k in left}, 160)
    rp = place_column(right, gx + gw + (160 if col2 else 400), {k: ay([u for u in nb(k) if u in pos]) for k in right}, 160)
    for k, (x, y) in list(lp.items()) + list(rp.items()):
        geo[k] = (x + 20, y, 40, 80)  # 중심 x를 격자에 둔다
        items[k]['parent'] = '1'
    # 1열 UC → 오른쪽 actor 선이 2열 UC 타원을 지나가면, 그 2열 UC를 비어 있는 아래 칸으로 내린다
    def line_hits(a, b, k):
        ax, ay = gx + geo[a][0] + W, gy + geo[a][1] + H / 2
        bx, by = geo[b][0] + 20, geo[b][1] + 40
        cx0, cy0 = gx + geo[k][0], gy + geo[k][1]
        for t in [i / 20 for i in range(21)]:
            x, y = ax + (bx - ax) * t, ay + (by - ay) * t
            if cx0 < x < cx0 + W and cy0 + 8 < y < cy0 + H - 8:
                return True
        return False
    def hits(k):
        return any(line_hits(a, b, k) for a, b in edges if a in col1 and b in right)

    for k in col2:
        if not hits(k):
            continue
        y0 = geo[k][1]
        taken = {geo[o][1] for o in col2 if o != k}
        for d in range(1, len(col1) + 1):  # 가장 가까운 칸부터 위·아래로 찾는다
            for ny in (y0 - d * STEP, y0 + d * STEP):
                if ny < 40 or ny in taken:
                    continue
                geo[k] = (geo[k][0], ny, W, H)
                if not hits(k):
                    break
            else:
                continue
            break
        else:
            geo[k] = (geo[k][0], y0, W, H)
    gh2 = max(geo[k][1] for k in pos) + H + 40
    if gh2 > geo[g][3]:
        geo[g] = (gx, gy, gw, gh2)


# ---------- 포트: 컴포넌트 경계로 옮기기 ----------

def place_ports(items, geo, lay):
    """component subgraph 안의 port를, 이어진 상대가 있는 쪽 경계 위에 둔다.
    한 변에 여러 포트가 붙으면 상대 위치 순서대로 40 간격 칸에 고르게 나눈다. 포트 중심은 경계선 위·격자 위."""
    ports = [k for k, it in items.items() if it.get('shape') == 'port']
    if not ports:
        return
    ids = {it['id'] for it in items.values() if it['kind'] == 'node'}

    def absxy(k):
        if k == '1':
            return 0, 0
        px, py = absxy(items[k]['parent'])
        return px + geo[k][0], py + geo[k][1]

    def center(k):
        if k not in geo:  # 아직 자리가 없는 포트: 그 컴포넌트의 중심
            k = items[k]['parent']
        x, y = absxy(k)
        return x + geo[k][2] / 2, y + geo[k][3] / 2

    nbr = {p: [] for p in ports}
    for e in lay['edges']:
        a, b = split_edge(e['id'], ids)
        if not a:
            continue
        if 'n_' + a in nbr:
            nbr['n_' + a].append('n_' + b)
        if 'n_' + b in nbr:
            nbr['n_' + b].append('n_' + a)
    sides = {}
    for p in ports:
        comp = items[p]['parent']
        cx, cy = center(comp)
        if nbr[p]:
            tx = sum(center(n)[0] for n in nbr[p]) / len(nbr[p])
            ty = sum(center(n)[1] for n in nbr[p]) / len(nbr[p])
        else:
            tx, ty = cx, cy + 1
        dx, dy = tx - cx, ty - cy
        side = ('right' if dx > 0 else 'left') if abs(dx) > abs(dy) else ('bottom' if dy > 0 else 'top')
        items[p]['side'] = side
        sides.setdefault((comp, side), []).append((p, tx if side in ('top', 'bottom') else ty))
    for (comp, side), lst in sides.items():
        w, h = geo[comp][2], geo[comp][3]
        span = w if side in ('top', 'bottom') else h
        slots = list(range(G, int(span), G)) or [int(span // 2)]
        lst.sort(key=lambda t: t[1])
        n = len(lst)
        half = SMALL / 2
        for j, (p, _) in enumerate(lst):
            idx = min(len(slots) - 1, max(0, round((j + 1) * (len(slots) + 1) / (n + 1)) - 1))
            c = slots[idx]
            if side == 'top':
                geo[p] = (c - half, -half, SMALL, SMALL)
            elif side == 'bottom':
                geo[p] = (c - half, h - half, SMALL, SMALL)
            elif side == 'left':
                geo[p] = (-half, c - half, SMALL, SMALL)
            else:
                geo[p] = (w - half, c - half, SMALL, SMALL)


def align_ifaces(items, geo, lay):
    """제공 인터페이스(iface)가 포트 하나에만 이어져 있으면, 포트가 붙은 변에 맞춰 곧게 마주 보게 옮긴다."""
    ids = {it['id'] for it in items.values() if it['kind'] == 'node'}

    def absxy(k):
        if k == '1':
            return 0, 0
        px, py = absxy(items[k]['parent'])
        return px + geo[k][0], py + geo[k][1]
    nbr = {}
    for e in lay['edges']:
        a, b = split_edge(e['id'], ids)
        if a:
            nbr.setdefault('n_' + a, []).append('n_' + b)
            nbr.setdefault('n_' + b, []).append('n_' + a)
    for k, it in items.items():
        if it.get('shape') != 'iface' or k not in geo or len(nbr.get(k, [])) != 1:
            continue
        p = nbr[k][0]
        if items[p].get('shape') != 'port':
            continue
        px, py = absxy(p)
        ox, oy = absxy(items[k]['parent'])
        x, y, w, h = geo[k]
        if items[p].get('side') in ('top', 'bottom'):
            geo[k] = (px + geo[p][2] / 2 - w / 2 - ox, y, w, h)
        else:
            geo[k] = (x, py + geo[p][3] / 2 - h / 2 - oy, w, h)


MULT_RE = re.compile(r'^(?:\[([^\]]*)\])?\s*(.*?)\s*(?:\[([^\]]*)\])?$')


# ---------- draw.io XML ----------

def build(src, lay, title):
    shapes, cstyles = parse_source(src)
    items, geo = layout(lay, {k: v for k, v in shapes.items() if k != '__hubs__'})
    gkind = shapes.get('__gkind__', {})
    place_ports(items, geo, lay)
    align_ifaces(items, geo, lay)
    for k, (x, y, w, h) in list(geo.items()):  # 액터(폭 40)는 중심 x를 40 격자에 둔다
        if items[k]['kind'] == 'node' and items[k]['shape'] == 'actor':
            geo[k] = (x + 20, y, w, h)
    uc_layout(items, geo, lay, src)
    # hub: 이어진 도형들이 차지하는 범위만큼 흐름 교차 방향으로 늘린다(캔버스 최상위 도형만)
    mflow = re.search(r'^\s*(?:flowchart|graph)\s+(TB|TD|BT|LR|RL)', src, re.M)
    lr = bool(mflow) and mflow.group(1) in ('LR', 'RL')
    node_ids = {it['id'] for it in items.values() if it['kind'] == 'node'}
    for hid in shapes.get('__hubs__', ()):
        k = 'n_' + hid
        if k not in geo or items[k]['parent'] != '1':
            continue
        nb = set()
        for e in lay['edges']:
            a, b = split_edge(e['id'], node_ids)
            if a == hid and b:
                nb.add('n_' + b)
            elif b == hid and a:
                nb.add('n_' + a)
        nb = [n for n in nb if items[n]['parent'] == '1']
        if not nb:
            continue
        x, y, w, h = geo[k]
        if lr:
            y0 = min(geo[n][1] for n in nb)
            y1 = max(geo[n][1] + geo[n][3] for n in nb)
            geo[k] = (x, y0, w, y1 - y0)
        else:
            x0 = min(geo[n][0] for n in nb)
            x1 = max(geo[n][0] + geo[n][2] for n in nb)
            geo[k] = (x0, y, x1 - x0, h)
    cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']

    def absxy(k):
        if k == '1':
            return 0, 0
        px, py = absxy(items[k]['parent'])
        return px + geo[k][0], py + geo[k][1]

    def depth(k):
        return 0 if k == '1' else 1 + depth(items[k]['parent'])

    for k in sorted(geo, key=lambda k: (items[k]['kind'] != 'group', depth(k))):  # 부모(바깥 subgraph)부터
        it = items[k]
        x, y, w, h = geo[k]
        if it['kind'] == 'group' and gkind.get(k[2:]) in GROUP_STYLE:
            style = GROUP_STYLE[gkind[k[2:]]]
            if gkind[k[2:]] == 'layer':  # 탭 폭을 제목에 맞춘다(한글 11, 그 밖 7 정도)
                tw = text_w(it['text'])
                style = style.replace('tabWidth=120;', f'tabWidth={min(w, up40(tw + 16))};')
            style += (cstyles.get(k[2:]) or ('' if gkind[k[2:]] in ('exenv', 'component', 'layer') else GROUP_C)) + FONT
        elif it['kind'] == 'group':
            style = ('rounded=0;whiteSpace=wrap;html=1;verticalAlign=top;align=left;spacingLeft=6;' +
                     (cstyles.get(k[2:]) or GROUP_C) + FONT)
        else:
            style = STYLE[it['shape']] + FONT
            if it['shape'] != 'actor':
                extra = cstyles.get(it['id'], '')
                base = NOTE_C if it['shape'] == 'note' else (GROUP_C if it['shape'] == 'node' else
                                                             ('' if it['shape'] in ('port', 'iface') else NODE_C))
                style += extra if 'fillColor' in extra else base + extra
        value = '&lt;br&gt;'.join(esc(t) for t in it['text'].split('\n'))  # 속성 안이므로 <br>을 이스케이프
        cells.append(f'<mxCell id="{k}" value="{value}" style="{style}" vertex="1" parent="{it["parent"]}">'
                     f'<mxGeometry x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" as="geometry"/></mxCell>')
        if (it['kind'] == 'group' and gkind.get(k[2:]) == 'component') or it.get('shape') == 'component':
            # UML 컴포넌트 아이콘(오른쪽 위, 중심이 격자 위)
            cells.append(f'<mxCell id="{k}_icon" value="" style="shape=module;jettyWidth=6;jettyHeight=3;html=1;'
                         f'fillColor=#ffffff;strokeColor=#333333;" vertex="1" parent="{k}">'
                         f'<mxGeometry x="{w - 40 - 8:g}" y="30" width="16" height="20" as="geometry"/></mxCell>')

    nodes = [k for k in geo if items[k]['kind'] == 'node']
    m = re.search(r'^\s*(?:flowchart|graph)\s+(TB|TD|BT|LR|RL)', src, re.M)
    vertical_flow = bool(m) and m.group(1) in ('TB', 'TD', 'BT')
    # 좌→우 흐름의 통로 배정은 hub가 있는 그림에만 쓴다(일반 흐름도는 머메이드 배치를 그대로 따른다)
    horizontal_flow = bool(m) and m.group(1) in ('LR', 'RL') and bool(shapes.get('__hubs__'))
    # 흐름 방향 축: 주축(줄이 쌓이는 방향)의 좌표 인덱스, 교차축 인덱스, 앞·뒤 변 이름
    if vertical_flow:
        MA, CA, FWD, BWD = (1, 3), (0, 2), 'bottom', 'top'
    elif horizontal_flow:
        MA, CA, FWD, BWD = (0, 2), (1, 3), 'right', 'left'
    else:
        MA = None

    def box(k):
        x, y = absxy(k)
        return x, y, x + geo[k][2], y + geo[k][3]

    def blocked(a, b, horizontal):
        """a와 b를 곧게(가로 또는 세로로) 이을 때 그 사이 띠를 다른 도형이 막는지."""
        A, B = box(a), box(b)
        if horizontal:
            x0, x1 = min(A[2], B[2]), max(A[0], B[0])
            y = (max(A[1], B[1]) + min(A[3], B[3])) / 2 if max(A[1], B[1]) < min(A[3], B[3]) else (A[1] + A[3]) / 2
            return any(box(k)[0] < x1 and box(k)[2] > x0 and box(k)[1] - 10 < y < box(k)[3] + 10
                       for k in nodes if k not in (a, b))
        y0, y1 = min(A[3], B[3]), max(A[1], B[1])
        x = (A[0] + A[2]) / 2
        return any(box(k)[1] < y1 and box(k)[3] > y0 and box(k)[0] - 10 < x < box(k)[2] + 10
                   for k in nodes if k not in (a, b))

    def sides(a, b):
        """나가는 변과 들어가는 변. 상대 위치로 정하고, 곧은 길이 막혀 있으면 아래(또는 오른쪽)로 돌린다."""
        A, B = box(a), box(b)
        dx = (B[0] + B[2]) / 2 - (A[0] + A[2]) / 2
        dy = (B[1] + B[3]) / 2 - (A[1] + A[3]) / 2
        same_row = A[1] < B[3] and B[1] < A[3]
        same_col = A[0] < B[2] and B[0] < A[2]
        if MA and not same_row and not same_col:
            # 흐름도에서 대각선 관계는 흐름 방향의 앞·뒤 변으로 잇는다(옆으로 돌면 같은 줄 도형을 지나간다)
            d = dy if vertical_flow else dx
            return (FWD, BWD) if d > 0 else (BWD, FWD)
        if abs(dx) >= abs(dy):
            if blocked(a, b, True):
                return 'bottom', 'bottom'
            return ('right', 'left') if dx > 0 else ('left', 'right')
        if blocked(a, b, False):
            return 'right', 'right'
        return ('bottom', 'top') if dy > 0 else ('top', 'bottom')

    ids = {it['id'] for it in items.values() if it['kind'] == 'node'}
    gids = {k[2:] for k, it in items.items() if it['kind'] == 'group'}
    key = lambda x: ('n_' + x) if x in ids else ('g_' + x)
    edges, asm = [], []
    for e in lay['edges']:
        if 'invisible' in (e['cls'] or ''):
            continue
        a, b = split_edge(e['id'], ids | gids)
        if not a:
            continue
        a, b = key(a), key(b)
        if (e['label'] or '').startswith('()'):  # 요구 → 제공 인터페이스 맞물림: 따로 그린다
            asm.append((e, a, b))
            continue
        sa, sb = sides(a, b)
        edges.append((e, a, b, items[a].get('side', sa), items[b].get('side', sb)))

    # 한 변에 여러 선이 붙으면 상대 쪽 위치 순으로 변 위에 같은 간격으로 나눠 둔다(선이 한 점에 겹치지 않게)
    slots = {}
    for i, (e, a, b, sa, sb) in enumerate(edges):
        slots.setdefault((a, sa), []).append((i, b, 'out'))
        slots.setdefault((b, sb), []).append((i, a, 'in'))
    frac = {}
    for (k, sd), lst in slots.items():
        horiz_side = sd in ('top', 'bottom')  # 위·아래 변이면 x 순서로 나눈다
        lst.sort(key=lambda t: (box(t[1])[0] + box(t[1])[2]) / 2 if horiz_side else (box(t[1])[1] + box(t[1])[3]) / 2)
        for j, (i, _, d) in enumerate(lst):
            frac[(i, d)] = round((j + 1) / (len(lst) + 1), 3)

    # 위→아래 흐름도에서 같은 열(가로로 겹침)인 두 도형 사이 선은 곧게 세운다:
    # 선이 더 많이 붙은 쪽의 연결점 x에 반대쪽 연결점을 맞춘다.
    def span(k):  # 교차축 방향 길이
        return geo[k][2] if CA[0] == 0 else geo[k][3]

    if MA:
        load = {k: len(v) for k, v in slots.items()}
        for i, (e, a, b, sa, sb) in enumerate(edges):
            if {sa, sb} != {FWD, BWD}:
                continue
            A, B = box(a), box(b)
            if not (A[CA[0]] < B[CA[1]] and B[CA[0]] < A[CA[1]]):
                continue
            xa = A[CA[0]] + frac[(i, 'out')] * span(a)
            xb = B[CA[0]] + frac[(i, 'in')] * span(b)
            hubs = {'n_' + h for h in shapes.get('__hubs__', ())}
            if a in hubs and b not in hubs:  # hub 쪽 연결점을 상대 도형의 연결점에 맞춘다
                frac[(i, 'out')] = round((xb - A[CA[0]]) / span(a), 3)
                continue
            if b in hubs and a not in hubs:
                frac[(i, 'in')] = round((xa - B[CA[0]]) / span(b), 3)
                continue
            if load[(a, sa)] >= load[(b, sb)]:
                f = (xa - B[CA[0]]) / span(b)
                if 0.05 <= f <= 0.95:
                    frac[(i, 'in')] = round(f, 3)
            else:
                f = (xb - A[CA[0]]) / span(a)
                if 0.05 <= f <= 0.95:
                    frac[(i, 'out')] = round(f, 3)

    # 흐름 방향 규칙이 없는 그림: 같은 줄(열)에서 마주 보는 두 도형 사이 선은 곧게 잇는다.
    # 연결점은 작은 쪽 도형의 가운데(겹치는 구간 안일 때), 아니면 겹치는 구간 가운데 격자점
    if not MA:
        load = {k: len(v) for k, v in slots.items()}
        for i, (e, a, b, sa, sb) in enumerate(edges):
            if items[a].get('shape') in UML_SHAPES and items[b].get('shape') in UML_SHAPES:
                continue
            if {sa, sb} not in ({'left', 'right'}, {'top', 'bottom'}):
                continue
            if load[(a, sa)] != 1 or load[(b, sb)] != 1:
                continue
            c0, c1 = (1, 3) if sa in ('left', 'right') else (0, 2)
            A, B = box(a), box(b)
            lo, hi = max(A[c0], B[c0]), min(A[c1], B[c1])
            if hi - lo < 1:
                continue
            small = A if A[c1] - A[c0] <= B[c1] - B[c0] else B
            c = (small[c0] + small[c1]) / 2
            if not lo < c < hi:
                c = r40((lo + hi) / 2)
            frac[(i, 'out')] = round((c - A[c0]) / (A[c1] - A[c0]), 4)
            frac[(i, 'in')] = round((c - B[c0]) / (B[c1] - B[c0]), 4)

    def point(sd, f):
        return {'left': (0, f), 'right': (1, f), 'top': (f, 0), 'bottom': (f, 1)}[sd]

    # 위→아래 흐름도: 대각선으로 잇는 선마다 서로 다른 가로 통로(lane)를 준다.
    # 위쪽 도형 기준으로 묶어, 왼쪽으로 가는 선은 왼쪽 연결점부터, 오른쪽으로 가는 선은 오른쪽 연결점부터
    # 위쪽 도형에 가까운 통로를 쓴다. 그러면 통로끼리 겹치지 않고 서로 교차하지 않는다.
    lanes = {}
    if MA:
        groups = {}
        for i, (e, a, b, sa, sb) in enumerate(edges):
            if {sa, sb} != {FWD, BWD} or (items[a].get('shape') in UML_SHAPES and items[b].get('shape') in UML_SHAPES):
                continue  # UML 직선은 통로를 쓰지 않는다
            A, B = box(a), box(b)
            if A[CA[0]] < B[CA[1]] and B[CA[0]] < A[CA[1]]:
                continue  # 같은 열(줄): 곧게 잇는다
            up, lo, d_up = (a, b, 'out') if sa == FWD else (b, a, 'in')
            ux = box(up)[CA[0]] + frac[(i, d_up)] * span(up)
            d_lo = 'in' if d_up == 'out' else 'out'
            lx = box(lo)[CA[0]] + frac[(i, d_lo)] * span(lo)
            groups.setdefault(up, []).append((i, ux, lx, lo))
        for up, lst in groups.items():
            top = box(up)[MA[1]]
            bottom = min(box(lo)[MA[0]] for _, _, _, lo in lst)
            left = sorted([t for t in lst if t[2] < t[1]], key=lambda t: t[1])
            right = sorted([t for t in lst if t[2] >= t[1]], key=lambda t: -t[1])
            n = max(len(left), len(right))
            step = (bottom - top) / (n + 1)
            for side in (left, right):
                for j, (i, ux, lx, lo) in enumerate(side):
                    lanes[i] = (ux, lx, r40(top + step * (j + 1)) if step >= 40 else top + step * (j + 1))

    pair_edges, label_pos = {}, {}
    for i, (e, a, b, sa, sb) in enumerate(edges):
        if e['label']:
            pair_edges.setdefault(frozenset((a, b)), []).append(i)

    def uml(k):
        return items[k].get('shape') in UML_SHAPES

    # 바깥 도형에서 subgraph 안의 도형으로 들어가는 선은, 글자를 경계 바깥 구간의 가운데에 둔다.
    # 선 가운데에 두면 글자가 경계선이나 묶음 제목 위에 놓이기 쉽다.
    def ancestors(k):
        out = []
        while k != '1':
            k = items[k]['parent']
            if k != '1':
                out.append(k)
        return out

    for i, (e, a, b, sa, sb) in enumerate(edges):
        if not e['label'] or i in label_pos or uml(a) or uml(b):
            continue
        ga, gb = ancestors(a), ancestors(b)
        for out_end, side, in_groups, sign in ((a, sa, [g for g in gb if g not in ga], 1),):  # 바깥 → 묶음 안으로 들어가는 선만
            # 바깥 끝이 다른 묶음 안에 있지 않을 때만(묶음 → 다른 묶음 선은 그대로 가운데)
            if not in_groups or not set(ancestors(out_end)) <= set(ga) & set(gb):
                continue
            g = in_groups[-1]  # 가장 바깥 묶음
            A = box(a)
            B = box(b)
            ex, ey = A[0] + point(sa, frac[(i, 'out')])[0] * geo[a][2], A[1] + point(sa, frac[(i, 'out')])[1] * geo[a][3]
            nx, ny = B[0] + point(sb, frac[(i, 'in')])[0] * geo[b][2], B[1] + point(sb, frac[(i, 'in')])[1] * geo[b][3]
            total = abs(ex - nx) + abs(ey - ny)
            G_ = box(g)
            px, py = (ex, ey) if out_end == a else (nx, ny)
            border = {'bottom': G_[1], 'top': G_[3], 'right': G_[0], 'left': G_[2]}[side]
            d = abs(border - (py if side in ('top', 'bottom') else px))
            need = (text_w(e['label']) + 16) if side in ('left', 'right') else G  # 바깥 구간에 글자가 들어갈 만큼일 때만
            if total > 0 and need <= d < total:
                label_pos[i] = round(sign * (-1 + d / total), 3)
            break

    for i, (e, a, b, sa, sb) in enumerate(edges):
        dashed = 'dotted' in e['cls'] or 'dashed' in e['cls']
        if uml(a) and uml(b):  # Use Case Diagram: 직선, 도형 경계에서 시작·끝
            st = 'edgeStyle=none;rounded=0;html=1;labelBackgroundColor=#ffffff;' + FONT + EDGE_C
            if dashed:
                st += 'dashed=1;'
            st += ('endArrow=open;endFill=0;' if dashed else 'endArrow=block;endFill=1;') if e['end'] else 'endArrow=none;'
        else:
            st = ('edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;jumpStyle=arc;jumpSize=8;'
                  'labelBackgroundColor=#ffffff;' + FONT + EDGE_C)
            if dashed:
                st += 'dashed=1;'
            st += 'endArrow=block;endFill=1;' if e['end'] else 'endArrow=none;'
            ex, ey = point(sa, frac[(i, 'out')])
            nx, ny = point(sb, frac[(i, 'in')])
            st += f'exitX={ex};exitY={ey};exitPerimeter=0;entryX={nx};entryY={ny};entryPerimeter=0;'
        if e['start']:
            st += 'startArrow=block;startFill=1;'
        pts = ''
        pair = pair_edges.get(frozenset((a, b)), [])
        if len(pair) > 1:  # 같은 두 도형 사이의 선이 여럿이면 글자 위치를 선 위에서 엇갈리게 둔다
            k = pair.index(i)
            p = round(-0.3 + 0.6 * k / (len(pair) - 1), 2)
            first = edges[pair[0]][1]  # 위치는 첫 선의 방향 기준으로 잰다(반대 방향 선은 부호를 뒤집는다)
            label_pos[i] = p if a == first else -p
        if i in lanes:
            ux, lx, ly = lanes[i]
            p1, p2 = (ux, lx) if sa == FWD else (lx, ux)
            if vertical_flow:
                pts = (f'<Array as="points"><mxPoint x="{p1:g}" y="{ly:g}"/><mxPoint x="{p2:g}" y="{ly:g}"/></Array>')
            else:  # 좌→우: 통로는 세로선, 교차축은 y
                pts = (f'<Array as="points"><mxPoint x="{ly:g}" y="{p1:g}"/><mxPoint x="{ly:g}" y="{p2:g}"/></Array>')
        pos = f' x="{label_pos[i]:g}"' if i in label_pos else ''
        lab, m_a, m_b = e['label'] or '', '', ''
        mm = MULT_RE.match(lab)
        if mm and (mm.group(1) is not None or mm.group(3) is not None):
            m_a, lab, m_b = mm.group(1) or '', mm.group(2), mm.group(3) or ''
        cells.append(f'<mxCell id="e{i + 1}" value="{esc(lab)}" style="{st}" edge="1" parent="1" '
                     f'source="{a}" target="{b}">' +
                     (f'<mxGeometry{pos} relative="1" as="geometry">{pts}</mxGeometry>' if pts
                      else f'<mxGeometry{pos} relative="1" as="geometry"/>') + '</mxCell>')
        for suf, txt, x in (('s', m_a, -0.85), ('t', m_b, 0.85)):  # 양 끝 multiplicity
            if txt:
                cells.append(f'<mxCell id="e{i + 1}{suf}" value="{esc(txt)}" style="edgeLabel;html=1;resizable=0;'
                             f'labelBackgroundColor=#ffffff;{FONT}" vertex="1" connectable="0" parent="e{i + 1}">'
                             f'<mxGeometry x="{x}" y="-12" relative="1" as="geometry"><mxPoint as="offset"/></mxGeometry></mxCell>')

    # 요구·제공 인터페이스 맞물림(ball/socket): 두 포트 가운데 격자 점에 그리고, 양쪽에서 곧게 잇는다
    for j, (e, a, b) in enumerate(asm):
        ax, ay = absxy(a)
        bx, by = absxy(b)
        ax, ay = ax + geo[a][2] / 2, ay + geo[a][3] / 2
        bx, by = bx + geo[b][2] / 2, by + geo[b][3] / 2
        cx = ax if abs(ax - bx) < 1 else r40((ax + bx) / 2)
        cy = ay if abs(ay - by) < 1 else r40((ay + by) / 2)
        if abs(ax - bx) >= abs(ay - by):  # 소켓이 요구하는 쪽(a)을 향하게
            d = 'west' if ax < cx else 'east'
        else:
            d = 'north' if ay < cy else 'south'
        name = e['label'][2:].strip()
        k = f'asm{j + 1}'
        cells.append(f'<mxCell id="{k}" value="{esc(name)}" style="shape=providedRequiredInterface;html=1;direction={d};'
                     f'fillColor=#ffffff;strokeColor=#333333;labelPosition=right;verticalLabelPosition=middle;align=left;'
                     f'verticalAlign=middle;spacingLeft=6;labelBackgroundColor=#ffffff;{FONT}" vertex="1" parent="1">'
                     f'<mxGeometry x="{cx - SMALL / 2:g}" y="{cy - SMALL / 2:g}" width="{SMALL}" height="{SMALL}" as="geometry"/></mxCell>')
        straight = abs(ax - bx) < 1 or abs(ay - by) < 1
        for suf, src_, dst in (('a', a, k), ('b', k, b)):
            st = (('edgeStyle=none;' if straight else 'edgeStyle=orthogonalEdgeStyle;') +
                  'rounded=0;html=1;endArrow=none;' + EDGE_C)
            cells.append(f'<mxCell id="{k}{suf}" value="" style="{st}" edge="1" parent="1" source="{src_}" target="{dst}">'
                         '<mxGeometry relative="1" as="geometry"/></mxCell>')

    return (f'<mxfile host="drawio" type="device"><diagram id="d1" name="{esc(title)}">'
            '<mxGraphModel grid="1" gridSize="40" guides="1" tooltips="1" connect="1" arrows="1" fold="1" '
            'page="1" pageScale="1" pageWidth="1600" pageHeight="1200" math="0" shadow="0">'
            f'<root>{"".join(cells)}</root></mxGraphModel></diagram></mxfile>\n')


if __name__ == '__main__':
    mmd, js, out = sys.argv[1:4]
    title = sys.argv[4] if len(sys.argv) > 4 else out.rsplit('/', 1)[-1].replace('.drawio', '')
    xml = build(open(mmd, encoding='utf-8').read(), json.load(open(js, encoding='utf-8')), title)
    if '/' in out:
        os.makedirs(out.rsplit('/', 1)[0], exist_ok=True)
    open(out, 'w', encoding='utf-8').write(xml)
    print('wrote', out)
