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
    9) 4·5장용 표기(추가, 기존 그림의 결과는 바뀌지 않는다)
       - 노드 사이 선 고르기: `%% route: nodes` 줄이 있으면 3D 노드 subgraph(서버·DB) 사이 선도 흑백 경로 고르기로
         꺾임점을 정한다(없으면 draw.io 자동 경로, 예전 그림은 그대로)
       - 흑백: 원본 어디엔가 `%% style: mono` 줄(첫 줄 권장)이 있으면 흰 채움·검은 선으로 그린다.
         화살촉은 열린 화살표(UML 의존·통신 경로), 이름 줄(«…»·{…}가 아닌 줄)은 굵게 쓴다.
         node subgraph는 이름 칸 아래에 가로줄을 긋는다(UML 노드의 이름 칸).
         선 양 끝 multiplicity는 선 끝 바로 옆에 쓴다(짧은 선에서도 선 이름과 겹치지 않게).
         `%% style: mono`가 없는 원본(2·3장 그림, 지금까지의 4장 그림)은 결과가 한 글자도 바뀌지 않는다
       - {…} 줄: node·exenv·ext의 라벨(또는 node·exenv subgraph 제목)의 마지막 줄이 `{…}`이면
         이름 아래에 오른쪽 맞춤으로 쓴다. 예: `AS["대여·반납 처리 서버<br>{N+1대}"]`
       - exenv: 노드로도 쓸 수 있다(안이 빈 «executionEnvironment» 3D 상자). 의존은 `A -.-> B`(점선)
       - ext: 바깥 요소(연회색 사각형). 라벨에 «external system»·«external device» 줄과 `{75만 개}` 줄을 쓴다
       - idef / enum: «interface» / «enumeration» 상자. 라벨 첫 줄은 이름, 나머지 줄은 operation
         (`이름(인자: 타입): 반환`, 앞에 + 가 없으면 붙인다) 또는 열거값. 크기는 글자에 맞춘다(40 배수).
         선 없이 늘어놓을 때는 `A ~~~ B`(보이지 않는 선)로 줄·열을 정한다
       - port 이름: `p1["p대여반납"]`처럼 라벨을 주면 포트 바깥(선 오른쪽 위·아래)에 쓴다.
         multiplicity도 같이 쓴다: `r리더기[1..75만]`. 라벨이 " "이면 이름 없이 그린다.
         오른쪽에 자리가 없으면(바깥 layer 경계를 넘으면) 선 왼쪽에 쓴다. 이름 붙은 포트를 담은
         컴포넌트는 이름이 들어갈 만큼 넓힌다
       - 흑백 그림의 맞물림("()이름"): 포트는 상대 쪽 위치에 가장 가까운 칸에 두고(선이 곧게),
         공(ball/socket)은 제공 포트 바깥 법선 위에 둔다. 요구 포트에서 공까지는 직각으로 꺾어 잇되,
         컴포넌트 상자·layer 탭 글자·앞서 그린 공과 선·포트 이름을 피하는 길을 고른다(layer 안쪽 위 여백 120)
       - socket: 요구 인터페이스(반원). port 하나에 이어 두면 그 port가 붙은 변 바깥에 곧게 둔다.
         바깥 장비와 잇는 «socket» 포트에 쓴다. 예: `p_out --- S1`, `class S1 socket`
       - layer subgraph 사이 선(`L1 -.-> L2`)은 오른쪽 끝에서 40 안쪽에 곧게 그린다(포트 선과 겹치지 않게).
         나란히 놓인 layer(같은 줄)도 둘 수 있다
       - 흑백 그림의 선 길(route_mono): 마주 보는 변으로 잇는 대각선 관계의 선은 선마다 다른 통로(40 격자)에서
         꺾는다. 같은 틈을 지나는 여러 선이 한 줄기로 모이지 않고, 한 줄 위에서 80보다 가까이 이어지지 않으며,
         다른 도형을 지나지 않는다. 선 이름은 그 선만의 구간(가로 구간 우선)에 두어 다른 선·글자·도형과 겹치지 않게
         한다. 틈이 좁아 그럴 수 없으면 그 틈을 40씩 넓혀 다시 만든다(나아지지 않으면 멈춘다)
       - port 자리 지정(빽빽한 구조도용): `%% port <portId>: top|bottom|left|right <순서>`
         지정한 port는 그 변에 둔다. 같은 변의 지정 port는 순서번호 순으로 40 간격(이름 붙은 port는
         이름이 들어갈 만큼) 칸에 놓는다. `<순서>` 대신 `@<칸>`을 쓰면 변 시작에서 칸×40 자리에 둔다
         (다른 컴포넌트의 port와 곧게 맞출 때). 컴포넌트는 지정 port가 들어갈 만큼 넓힌다.
         지정이 없는 port는 지금처럼 상대 위치로 변을 정한다
       - 자리 지정: `%% geo <id>: x y [w h]` (40 단위, 부모 기준). 한 부모의 자식이 모두 지정되면
         머메이드 배치 대신 그 자리에 둔다(w h는 subgraph 크기, 작은 도형은 x y가 중심).
         지정된 layer들은 폭 맞추기(align_layers)를 하지 않는다
       - 공 같이 쓰기(흑백 "()"·"(-)", 제공 port가 위·아래 변): 같은 제공 port에 같은 이름으로 이어진 요구 선이
         여럿이면 공을 하나만 그린다(제공 port 바로 바깥). 선은 합치지 않는다: 요구 선마다 자기 가로 구간과
         자기 칸(공 좌우 40 간격, 요구 port의 x 순서)을 지나, 공 앞 80에서 공 중심으로 비스듬히 들어간다(부채꼴).
         가로 구간은 먼 선일수록 공 가까이 둔다(서로 건너지 않게). "(-)"면 요구 port마다 반원을 두고 반원 → 공 점선 화살표.
         선이 하나뿐인 맞물림은 결과가 같다
       - 가로 구간 지정: `%% lane <요구 portId>: y` (40 단위, 그림 절대 좌표). 그 선의 가로 구간을 그 줄에 둔다
         (공 같이 쓰기 선, 세로로 마주 보는 맞물림 선 모두). 지정이 없으면 지금처럼 고른다
       - 갈라 그린 맞물림(Strict용): 선 글자 `"(-)이름"`은 요구 port 바깥에 반원(socket), 제공 port
         바깥에 공(ball)을 따로 두고 반원 → 공을 점선 화살표로 잇는다(이름은 공 옆)
"""
import copy
import html
import itertools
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
        'node': (200, 80), 'component': (200, 80), 'artifact': (200, 80), 'port': (20, 20), 'iface': (20, 20),
        'exenv': (200, 80), 'ext': (200, 80), 'idef': (200, 120), 'enum': (200, 120), 'socket': (20, 20)}
UML_SHAPES = ('actor', 'usecase', 'note')   # class 이름으로 지정하는 UML 모양
ARCH_SHAPES = ('node', 'component', 'artifact', 'port', 'iface',
               'exenv', 'ext', 'idef', 'enum', 'socket')  # 배치도·구조도 노드 모양
CLASSIFIER = ('idef', 'enum')  # «interface»·«enumeration» 상자(이름 칸 + 내용 칸)
MONO = False  # `%% style: mono`: 4·5장 흑백 그림(build에서 정한다)
ROUTE_NODES = False  # `%% route: nodes`: 3D 노드 subgraph 사이 선도 흑백 경로 고르기로 꺾는다
PORTDIR = {}  # `%% port`: n_<port> -> (side, order, absolute)
GEO = {}      # `%% geo`: <id> -> (x, y, w, h) 40 단위
LANE = {}     # `%% lane`: n_<요구 port> -> 가로 구간 y(40 단위, 그림 절대 좌표)
MONO_COLORS = {'#ECECFF': '#ffffff', '#9370DB': '#000000', '#ffffde': '#ffffff', '#aaaa33': '#000000',
               '#333333': '#000000', '#666666': '#000000', '#fff5ad': '#ffffff'}
MULTI_LINE = re.compile(r'^\{.*\}$')  # 이름 아래 오른쪽에 쓰는 {대수·역할} 줄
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
    'exenv': 'shape=cube;whiteSpace=wrap;html=1;boundedLbl=1;backgroundOutline=1;darkOpacity=0.05;darkOpacity2=0.1;size=12;fillColor=#ffffff;strokeColor=#aaaa33;',
    'ext': 'rounded=0;whiteSpace=wrap;html=1;fillColor=#f2f2f2;strokeColor=#666666;',
    'idef': 'swimlane;fontStyle=0;startSize=40;html=1;whiteSpace=wrap;collapsible=0;fillColor=#ffffff;swimlaneFillColor=#ffffff;strokeColor=#333333;',
    'enum': 'swimlane;fontStyle=0;startSize=40;html=1;whiteSpace=wrap;collapsible=0;fillColor=#ffffff;swimlaneFillColor=#ffffff;strokeColor=#333333;',
    'socket': 'shape=requiredInterface;html=1;fillColor=none;strokeColor=#333333;labelPosition=right;verticalLabelPosition=middle;align=left;verticalAlign=middle;spacingLeft=4;',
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


def node_header(lines):
    """흑백 node subgraph의 이름 칸 높이(가로줄 위치)와 안쪽 도형을 둘 위쪽 여백."""
    y = 12 + 6 + lines * 15 + 6   # 3D 윗면 12 + 여백 + 줄 높이
    return y, up40(y + 30)


def classifier_size(text):
    """«interface»·«enumeration» 상자 크기: 이름 칸 40 + 내용 줄 수만큼(40 배수), 폭은 가장 긴 줄에 맞춘다."""
    lines = text.split('\n')
    body = [op_line(t) for t in lines[1:]] or ['']
    w = max(200, up40(max(text_w(t) for t in body + [lines[0]]) + 24))
    return w, 40 + up40(len(body) * 16 + 12)


def op_line(t):
    return t if t[:1] in '+-#~' or '(' not in t else '+ ' + t


def label_html(text, bold):
    """라벨 HTML: 마지막 줄이 {…}이면 이름 아래 오른쪽 맞춤, bold면 이름 줄(«…»·{…}가 아닌 줄)을 굵게."""
    lines = text.split('\n')
    tail = ''
    if len(lines) > 1 and MULTI_LINE.match(lines[-1].strip()):
        tail = f'<div style="text-align:right">{esc(lines.pop().strip())}</div>'
    out = [f'<b>{esc(t)}</b>' if bold and t.strip() and not t.startswith('«') else esc(t) for t in lines]
    return '<br>'.join(out) + tail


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
        if shp in CLASSIFIER:
            items['n_' + nid]['size'] = classifier_size(text)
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
        w, h = it.get('size') or SIZE[it['shape']]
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
        gid = pid[2:] if pid != '1' else '1'
        if GEO and any(items[u].get('shape') != 'port' for u in units) and all((items[u].get('id') or u[2:]) in GEO for u in units
                                 if items[u].get('shape') != 'port'):
            return place_geo(pid, units)
        if pid != '1' and gkind.get(pid[2:]) == 'component' and gid in GEO and GEO[gid][2]:
            return GEO[gid][2] * G, GEO[gid][3] * G
        if pid != '1' and gkind.get(pid[2:]) == 'component' and any(u in PORTDIR for u in units) and \
                all(items[u].get('shape') == 'port' for u in units):
            w0, h0 = SIZE['component']
            for sd in ('top', 'bottom', 'left', 'right'):
                offs = dir_offsets(items, [u for u in units if PORTDIR.get(u, ('',))[0] == sd])
                if offs:
                    need = max(offs.values()) + G
                    if sd in ('top', 'bottom'):
                        w0 = max(w0, need)
                    else:
                        h0 = max(h0, need)
            return w0, h0
        if pid != '1' and gkind.get(pid[2:]) == 'component' and all(items[u].get('shape') == 'port' for u in units):
            names = [items[u]['text'].strip() for u in units]
            if any(names):  # 이름 붙은 포트: 이름이 들어갈 만큼 넓힌다
                return (max(SIZE['component'][0], up40(sum(text_w(t) + 24 for t in names) + G)), SIZE['component'][1])
            return SIZE['component']  # 포트만 담은 컴포넌트: 크기 고정, 포트는 나중에 경계로 옮긴다
        units = [u for u in units if items[u].get('shape') != 'port']
        if not units:
            return (G * 2, G * 2)
        # 제목이 두 줄 이상이면(3D 노드는 윗면만큼 더 내려온다) 안쪽 도형을 한 칸 더 내린다
        lines = items[pid]['text'].count('\n') + 1 if pid != '1' else 1
        pad_top = PAD * 2 if lines > 1 else PAD
        if MONO and pid != '1' and gkind.get(pid[2:]) == 'node':  # 이름 칸 아래에 가로줄을 긋는다
            pad_top = node_header(lines)[1]
        if MONO and pid != '1' and gkind.get(pid[2:]) == 'layer':  # 위쪽 포트 이름이 layer 경계선에 걸리지 않게
            pad_top = PAD * 3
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
        if MONO and pid != '1':  # 흑백 그림: 제목이 잘리지 않을 만큼 넓힌다
            wh = (max(wh[0], up40(max(text_w(t) for t in items[pid]['text'].split('\n')) + 40)), wh[1])
        return wh

    def place_geo(pid, units):
        for u in units:
            if items[u].get('shape') == 'port':
                continue
            x, y, w, h = GEO[items[u].get('id') or u[2:]]
            if items[u]['kind'] == 'group':
                place(u)
                result[u] = (x * G, y * G, w * G, h * G)
            else:
                sw, sh = items[u].get('size') or SIZE[items[u]['shape']]
                if sw < G:
                    result[u] = (x * G - sw / 2, y * G - sh / 2, sw, sh)
                else:
                    result[u] = (x * G, y * G, (w or sw / G) * G, (h or sh / G) * G)
        gid = pid[2:] if pid != '1' else '1'
        if gid in GEO and GEO[gid][2]:
            return GEO[gid][2] * G, GEO[gid][3] * G
        us = [u for u in units if u in result]
        return (max(result[u][0] + result[u][2] for u in us) + PAD,
                max(result[u][1] + result[u][3] for u in us) + PAD)

    place('1')
    align_layers(items, result, gkind)
    return items, result


def dir_offsets(items, ports):
    """지정 port(같은 변)의 변 시작부터 거리. @칸은 그 자리, 순서번호는 앞 port에서 40(이름이 있으면 이름 폭) 뒤."""
    out, cur = {}, 0
    for p in sorted(ports, key=lambda p: (PORTDIR[p][1], p)):
        sd, order, absolute = PORTDIR[p]
        if absolute:
            out[p] = order * G
        else:
            nm = items[p]['text'].strip()
            step = up40(text_w(nm) + SMALL + 8) if nm and MONO else G
            out[p] = cur + (G if not out else step)
        cur = out[p]
    return out


def align_layers(items, geo, gkind):
    """위아래로 쌓인 같은 부모의 layer들은 왼쪽 끝과 폭을 맞추고, 안의 도형은 가운데로 옮긴다."""
    by_parent = {}
    for k, it in items.items():
        if it['kind'] == 'group' and gkind.get(k[2:]) == 'layer' and k in geo:
            by_parent.setdefault(it['parent'], []).append(k)
    def widen(k, x, w):  # layer를 x에 두고 폭을 w로, 안의 도형은 가운데로
        x1, y, w0, h = geo[k]
        dx = r40((w - w0) / 2)
        geo[k] = (x, y, w, h)
        for c, it in items.items():
            if it['parent'] == k and c in geo:
                cx, cy, cw, ch = geo[c]
                geo[c] = (cx + dx, cy, cw, ch)

    for ks in by_parent.values():
        if len(ks) < 2 or all(k[2:] in GEO for k in ks):
            continue
        rows = []  # 높이가 겹치는 layer는 같은 줄(나란히 놓인 layer)
        for k in sorted(ks, key=lambda k: geo[k][1]):
            for row in rows:
                if any(geo[k][1] < geo[o][1] + geo[o][3] and geo[o][1] < geo[k][1] + geo[k][3] for o in row):
                    row.append(k)
                    break
            else:
                rows.append([k])
        if len(rows) < 2:
            continue
        x0 = min(geo[k][0] for k in ks)
        span = lambda row: max(geo[k][0] + geo[k][2] for k in row) - min(geo[k][0] for k in row)
        w = max(span(row) for row in rows)
        for row in rows:
            if len(row) == 1:
                widen(row[0], x0, w)
                continue
            row.sort(key=lambda k: geo[k][0])
            d = x0 - geo[row[0]][0]  # 줄 전체를 왼쪽 끝에 맞추고, 마지막 layer를 늘려 오른쪽 끝을 맞춘다
            for k in row:
                x, y, w0, h = geo[k]
                geo[k] = (x + d, y, w0, h)
            last = row[-1]
            widen(last, geo[last][0], x0 + w - geo[last][0])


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
        if p in PORTDIR:  # 원본에서 변을 지정한 port
            items[p]['side'] = PORTDIR[p][0]
            continue
        items[p]['side'] = side
        sides.setdefault((comp, side), []).append((p, tx if side in ('top', 'bottom') else ty))
    directed = {}
    for p in ports:
        if p in PORTDIR:
            directed.setdefault((items[p]['parent'], PORTDIR[p][0]), []).append(p)
    for (comp, side), lst in directed.items():
        w, h = geo[comp][2], geo[comp][3]
        half = SMALL / 2
        for p, c in dir_offsets(items, lst).items():
            geo[p] = {'top': (c - half, -half), 'bottom': (c - half, h - half),
                      'left': (-half, c - half), 'right': (w - half, c - half)}[side] + (SMALL, SMALL)
    for (comp, side), lst in sides.items():
        w, h = geo[comp][2], geo[comp][3]
        span = w if side in ('top', 'bottom') else h
        slots = list(range(G, int(span), G)) or [int(span // 2)]
        lst.sort(key=lambda t: t[1])
        n = len(lst)
        half = SMALL / 2
        origin = center(comp)[0 if side in ('top', 'bottom') else 1] - span / 2
        prev = -1
        for j, (p, t) in enumerate(lst):
            idx = min(len(slots) - 1, max(0, round((j + 1) * (len(slots) + 1) / (n + 1)) - 1))
            if MONO and len(slots) >= n:  # 흑백 그림: 상대 쪽 위치에 가장 가까운 칸(순서 유지)에 두어 선을 곧게 한다
                lo_i, hi_i = prev + 1, len(slots) - (n - j)
                idx = min(range(lo_i, hi_i + 1), key=lambda q: abs(origin + slots[q] - t))
                prev = idx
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
        if it.get('shape') not in ('iface', 'socket') or k not in geo or len(nbr.get(k, [])) != 1:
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

# ---------- 흑백 그림의 선 길: 통로를 선마다 따로 준다 ----------
# 마주 보는 변(오른쪽→왼쪽, 아래→위)으로 잇는 대각선 관계의 선은 Z 모양(꺾임 두 번)으로 그린다.
# 같은 틈을 지나는 선들이 한 줄기로 모이지 않도록 선마다 다른 통로(40 격자, 40 간격)를 고르고,
# 선 이름은 그 선만의 구간(가로 구간 우선)에 둔다. 비용(작을수록 좋다):
#   선끼리 같은 길을 겹쳐 지남 1e6 > 글자가 선·글자·도형과 겹침 1e5 > 선 교차 1e3 > 가운데에서 떨어진 정도
# 1e5 이상이 남으면 그 틈을 40 넓혀 다시 만든다(build).
R_OVERLAP, R_LABEL, R_CROSS = 10 ** 6, 10 ** 5, 10 ** 3
LAB_H = 16  # 선 이름 글자 상자 높이
MULT_OFF = {'top': (-12, -14), 'bottom': (-12, 14), 'left': (-14, -12), 'right': (14, -12)}  # 흑백 multiplicity 자리


def _lbox(cx, cy, t):
    w = text_w(t) + 4
    return (cx - w / 2, cy - LAB_H / 2, cx + w / 2, cy + LAB_H / 2)


def _hit(p, q):
    """두 상자(x0, y0, x1, y1)가 겹치는가(맞닿음은 뺀다)."""
    return p[0] < q[2] - 0.5 and q[0] < p[2] - 0.5 and p[1] < q[3] - 0.5 and q[1] < p[3] - 0.5


def _seg_box(s, q, m=0):
    """선 구간 s가 상자 q(바깥으로 m 넓힌)의 안쪽을 지나가는가."""
    (x0, y0), (x1, y1) = s
    return (min(x0, x1) < q[2] + m and max(x0, x1) > q[0] - m and
            min(y0, y1) < q[3] + m and max(y0, y1) > q[1] - m)


def _seg_pair(s, t):
    """두 선 구간: (같은 길을 겹쳐 지나는가, 교차하는가)."""
    (ax0, ay0), (ax1, ay1) = s
    (bx0, by0), (bx1, by1) = t
    sh, sv = abs(ay0 - ay1) < 0.5, abs(ax0 - ax1) < 0.5
    th, tv = abs(by0 - by1) < 0.5, abs(bx0 - bx1) < 0.5
    if (sh and sv) or (th and tv):
        return False, False
    if sh and th:  # 한 줄 위에서 2G보다 가까이 이어지면 한 줄기로 읽힌다
        return abs(ay0 - by0) < 16 and min(max(ax0, ax1), max(bx0, bx1)) - max(min(ax0, ax1), min(bx0, bx1)) > -2 * G, False
    if sv and tv:
        return abs(ax0 - bx0) < 16 and min(max(ay0, ay1), max(by0, by1)) - max(min(ay0, ay1), min(by0, by1)) > -2 * G, False
    if sh and tv:
        return False, (min(ax0, ax1) + 0.5 < bx0 < max(ax0, ax1) - 0.5 and min(by0, by1) + 0.5 < ay0 < max(by0, by1) - 0.5)
    if sv and th:
        return False, (min(bx0, bx1) + 0.5 < ax0 < max(bx0, bx1) - 0.5 and min(ay0, ay1) + 0.5 < by0 < max(ay0, ay1) - 0.5)
    return False, False


def _along(path, d):
    """꺾인 선 위에서 시작점부터 길이 d인 점."""
    for p, q in zip(path, path[1:]):
        L = abs(q[0] - p[0]) + abs(q[1] - p[1])
        if d <= L or q is path[-1]:
            t = d / L if L else 0
            return p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t
        d -= L
    return path[-1]


def route_mono(edges, frac, layer_y, items, geo, gkind, absxy, point):
    """반환: {선 번호: (꺾임점 [(x, y), (x, y)], 글자 위치 x(-1~1) 또는 None)}, 남은 비용, 넓힐 틈(축, 좌표) 또는 None."""
    def anc(k):
        out = {k}
        while k != '1':
            k = items[k]['parent']
            out.add(k)
        return out

    def bx(k):
        x, y = absxy(k)
        return x, y, x + geo[k][2], y + geo[k][3]

    def endpoint(i, k, sd, d):
        fx, fy = point(sd, frac[(i, d)])
        fy = layer_y.get((i, d), fy)
        X = bx(k)
        return X[0] + fx * geo[k][2], X[1] + fy * geo[k][3]

    solid = [k for k in geo if items[k]['kind'] == 'node' or
             (items[k]['kind'] == 'group' and gkind.get(k[2:]) in ('node', 'exenv', 'component'))]
    leaf = [bx(k) for k in geo if items[k]['kind'] == 'node']
    fixed_lab, fixed_seg, info = [], [], {}
    for i, (e, a, b, sa, sb) in enumerate(edges):
        lab = e['label'] or ''
        name, ma, mb = lab, '', ''
        mm = MULT_RE.match(lab)
        if mm and (mm.group(1) is not None or mm.group(3) is not None):
            ma, name, mb = mm.group(1) or '', mm.group(2), mm.group(3) or ''
        P0, P1 = endpoint(i, a, sa, 'out'), endpoint(i, b, sb, 'in')
        for txt, P, sd in ((ma, P0, sa), (mb, P1, sb)):
            if txt:
                ox, oy = MULT_OFF[sd]
                ox -= 2 * len(txt) if sd in ('top', 'bottom') else 0
                fixed_lab.append((i, _lbox(P[0] + ox, P[1] + oy, txt)))
        shp = {items[a].get('shape'), items[b].get('shape')}
        ax = 0 if {sa, sb} == {'left', 'right'} else (1 if {sa, sb} == {'top', 'bottom'} else None)
        sg = 1 if sa in ('right', 'bottom') else -1
        def solid_end(k):  # 노드 또는 3D 노드 subgraph(배치도의 서버·DB)
            return items[k]['kind'] == 'node' or (ROUTE_NODES and items[k]['kind'] == 'group' and gkind.get(k[2:]) == 'node')
        ok = (ax is not None and solid_end(a) and solid_end(b) and
              shp not in ({'port', 'socket'}, {'port', 'iface'}) and not shp <= set(UML_SHAPES) and
              (P1[ax] - P0[ax]) * sg >= 2 * G)
        straight = abs(P0[0] - P1[0]) < 0.5 or abs(P0[1] - P1[1]) < 0.5
        if not ok or straight:
            if straight:  # 곧은 선: 다른 선이 피해야 할 구간과 글자
                fixed_seg.append((i, (P0, P1)))
                if name:
                    fixed_lab.append((i, _lbox((P0[0] + P1[0]) / 2, (P0[1] + P1[1]) / 2, name)))
            continue
        info[i] = (a, b, P0, P1, ax, sg, name)

    cands = {}
    for i, (a, b, P0, P1, ax, sg, name) in info.items():
        ov = 1 - ax
        u0, u1, v0, v1 = P0[ax], P1[ax], P0[ov], P1[ov]
        skip = anc(a) | anc(b)
        obst = [bx(k) for k in solid if k not in skip]
        lo, hi = sorted((u0 + sg * G, u1 - sg * G))
        tw = text_w(name)
        out = []
        for c in range(up40(lo), int(hi) + 1, G):
            def P(u, v):
                return (u, v) if ax == 0 else (v, u)
            path = [P0, P(c, v0), P(c, v1), P1]
            segs = list(zip(path, path[1:]))
            if (any(_seg_box(segs[1], o, 10) for o in obst) or
                    any(_seg_box(s, o) for s in (segs[0], segs[2]) for o in obst)):
                continue  # 다른 도형을 지나간다
            s1, s2, s3 = abs(c - u0), abs(v1 - v0), abs(u1 - c)
            total = s1 + s2 + s3
            opts = []  # (시작점부터 글자 가운데까지 길이, 벌점)
            if name and ax == 0:  # 끝 구간이 가로: 나가는 구간 → 들어가는 구간 → 통로(세로) 순
                room = 24 + tw + 8
                if s1 >= room:
                    opts.append((24 + tw / 2 + 2, 0))
                if s3 >= room:
                    opts.append((total - 24 - tw / 2 - 2, 1))
                opts.append((s1 + s2 / 2, 5))
            elif name:  # 통로가 가로: 통로 → 끝 구간(세로) 순
                if s2 >= tw + 16:
                    opts.append((s1 + s2 / 2, 0))
                if s1 >= 24 + LAB_H + 8:
                    opts.append((24 + LAB_H / 2 + 2, 1))
                if s3 >= 24 + LAB_H + 8:
                    opts.append((total - 24 - LAB_H / 2 - 2, 1))
                if not opts:
                    opts.append((s1 + s2 / 2, 5))
            else:
                opts.append((None, 0))
            base = abs(c - (u0 + u1) / 2) / G
            fcost = 0
            for j, sf in fixed_seg:
                for s in segs:
                    o_, c_ = _seg_pair(s, sf)
                    fcost += R_OVERLAP * o_ + R_CROSS * c_
            for j, q in fixed_lab:
                if j != i and any(_seg_box(s, q, -1) for s in segs):
                    fcost += R_LABEL
            xs = [p[0] for p in path]
            ys = [p[1] for p in path]
            for d, pen in opts:
                lb = None
                cost = base + pen + fcost
                if d is not None:
                    lb = _lbox(*_along(path, d), name)
                    if any(_hit(lb, o) for o in leaf):
                        cost += R_LABEL
                    if any(_hit(lb, q) for _, q in fixed_lab):
                        cost += R_LABEL
                    if any(j != i and _seg_box(sf, lb, -1) for j, sf in fixed_seg):
                        cost += R_LABEL
                bb = (min(xs + ([lb[0]] if lb else [])) - G, min(ys + ([lb[1]] if lb else [])) - G,
                      max(xs + ([lb[2]] if lb else [])) + G, max(ys + ([lb[3]] if lb else [])) + G)
                rel = None if d is None else (round(2 * d / total - 1, 3) or None)  # 0(가운데)은 쓰지 않는다
                out.append((cost, c, path, segs, lb, rel, bb))
        out.sort(key=lambda t: (t[0], t[1]))
        if out:
            cands[i] = out

    pc = {}

    def pair(ci, cj):
        key_ = (id(ci), id(cj))
        if key_ in pc:
            return pc[key_]
        cost = 0
        if _hit(ci[6], cj[6]):
            for s in ci[3]:
                for t in cj[3]:
                    o_, c_ = _seg_pair(s, t)
                    cost += R_OVERLAP * o_ + R_CROSS * c_
            if ci[4] and any(_seg_box(t, ci[4], -1) for t in cj[3]):
                cost += R_LABEL
            if cj[4] and any(_seg_box(s, cj[4], -1) for s in ci[3]):
                cost += R_LABEL
            if ci[4] and cj[4] and _hit(ci[4], cj[4]):
                cost += R_LABEL
        pc[key_] = cost
        return cost

    # 서로 닿을 수 있는 선끼리 묶어(후보 길 전체를 감싼 상자가 겹치면) 묶음마다 가장 싼 조합을 찾는다
    ids = sorted(cands)
    env = {i: (min(c[6][0] for c in cands[i]), min(c[6][1] for c in cands[i]),
               max(c[6][2] for c in cands[i]), max(c[6][3] for c in cands[i])) for i in ids}
    root = {i: i for i in ids}

    def find(i):
        while root[i] != i:
            i = root[i]
        return i
    for p_, q_ in itertools.combinations(ids, 2):
        if _hit(env[p_], env[q_]):
            root[find(p_)] = find(q_)
    comps = {}
    for i in ids:
        comps.setdefault(find(i), []).append(i)

    routes, total, widen = {}, 0, None
    for comp in comps.values():
        order = sorted(comp, key=lambda i: (min(info[i][2][1 - info[i][4]], info[i][3][1 - info[i][4]]), i))
        best = [float('inf'), None]
        count = [0]

        def rec(k, acc, chosen):
            if k == len(order):
                best[0], best[1] = acc, dict(chosen)
                return
            count[0] += 1
            if count[0] > 50000 and best[1] is not None:
                return
            i = order[k]
            opts = sorted(((ci[0] + sum(pair(ci, chosen[j]) for j in chosen), n, ci)
                           for n, ci in enumerate(cands[i])), key=lambda t: (t[0], t[1]))
            for add, _, ci in opts:
                if acc + add >= best[0]:
                    break
                chosen[i] = ci
                rec(k + 1, acc + add, chosen)
                del chosen[i]
        rec(0, 0, {})
        # 찾기를 중간에 멈췄을 수 있으니, 한 선씩 바꿔 더 싼 조합이 있으면 바꾼다(나아지지 않을 때까지)
        cur = best[1]
        for _ in range(20):
            moved = False
            for i in order:
                def cost_i(ci):
                    return ci[0] + sum(pair(ci, cur[j]) for j in cur if j != i)
                now = cost_i(cur[i])
                alt = min(cands[i], key=cost_i)
                if cost_i(alt) < now - 1e-9:
                    cur[i] = alt
                    moved = True
            if not moved:
                break
        best[0] = sum(cur[i][0] for i in cur) + sum(pair(cur[p_], cur[q_]) for p_, q_ in itertools.combinations(order, 2))
        total += best[0]
        for i, ci in best[1].items():
            routes[i] = ([ci[2][1], ci[2][2]], ci[5])
        if best[0] >= R_LABEL and widen is None:
            # 넓힐 틈: 이 묶음의 선들이 가장 많이 지나는 통로 축의 격자 좌표 가운데 최상위 도형에 걸리지 않는 곳
            axc = max((0, 1), key=lambda x_: sum(info[i][4] == x_ for i in comp))
            spans = [sorted((info[i][2][axc], info[i][3][axc])) for i in comp if info[i][4] == axc]
            top = [(geo[k][axc], geo[k][axc] + geo[k][axc + 2]) for k in geo if items[k]['parent'] == '1']
            lo_ = min(s[0] for s in spans)
            hi_ = max(s[1] for s in spans)
            cuts = [u for u in range(up40(lo_), int(hi_) + 1, G)
                    if not any(t0 < u < t1 for t0, t1 in top) and any(s[0] < u < s[1] for s in spans)]
            if cuts:
                u = max(cuts, key=lambda u: (sum(s[0] < u < s[1] for s in spans), -abs(u - (lo_ + hi_) / 2)))
                widen = (axc, u)
    return routes, total, widen


def build(src, lay, title):
    """흑백 그림은 선 통로가 모자라면 그 틈을 40씩 넓혀 다시 만든다(나아지지 않으면 멈춘다).
    흑백이 아닌 그림은 한 번만 만든다(결과가 바뀌지 않는다)."""
    shifts, best = [], None
    for _ in range(16):
        xml, cost, req = _build(src, copy.deepcopy(lay), title, shifts)
        if best is not None and cost >= best[1]:
            return best[0]
        best = (xml, cost)
        if not req:
            break
        shifts = shifts + [req]
    return best[0]


def _build(src, lay, title, shifts=()):
    global MONO, ROUTE_NODES
    MONO = bool(re.search(r'^\s*%%\s*style:\s*mono\s*$', src, re.M))
    ROUTE_NODES = bool(re.search(r'^\s*%%\s*route:\s*nodes\s*$', src, re.M))
    PORTDIR.clear()
    GEO.clear()
    LANE.clear()
    for m in re.finditer(r'^\s*%%\s*lane\s+(\w+)\s*:\s*(-?\d+)\s*$', src, re.M):
        LANE['n_' + m.group(1)] = int(m.group(2)) * G
    for m in re.finditer(r'^\s*%%\s*port\s+(\w+)\s*:\s*(top|bottom|left|right)\s+(@?)(\d+)\s*$', src, re.M):
        PORTDIR['n_' + m.group(1)] = (m.group(2), int(m.group(4)), bool(m.group(3)))
    for m in re.finditer(r'^\s*%%\s*geo\s+(\w+)\s*:\s*(-?\d+)\s+(-?\d+)(?:\s+(\d+)\s+(\d+))?\s*$', src, re.M):
        GEO[m.group(1)] = (int(m.group(2)), int(m.group(3)), int(m.group(4) or 0), int(m.group(5) or 0))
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
    for ax, cut in shifts:  # 흑백: 선 통로가 모자란 틈을 넓힌다(캔버스 최상위 도형을 cut부터 40씩 민다)
        for k in geo:
            if items[k]['parent'] == '1' and geo[k][ax] >= cut:
                g_ = list(geo[k])
                g_[ax] += G
                geo[k] = tuple(g_)
    cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
    def absxy0(k):
        if k == '1':
            return 0, 0
        px, py = absxy0(items[k]['parent'])
        return px + geo[k][0], py + geo[k][1]
    for pk, it in items.items():
        if MONO and it.get('shape') == 'port' and it['text'].strip() and pk in geo and it.get('side') in ('top', 'bottom'):
            px0 = absxy0(pk)[0]
            g = items[it['parent']]['parent']
            while g != '1':
                if px0 + SMALL + text_w(it['text']) > absxy0(g)[0] + geo[g][2] - 8:
                    it['lab_left'] = True
                    break
                g = items[g]['parent']
    socket_dir = {}  # 요구 인터페이스(반원): 이어진 포트가 붙은 변 쪽을 등지게
    sock_ids = {it['id'] for it in items.values() if it['kind'] == 'node'}
    for e in lay['edges']:
        a, b = split_edge(e['id'], sock_ids)
        if not a:
            continue
        for s_, p_ in ((a, b), (b, a)):
            if items['n_' + s_].get('shape') == 'socket' and items['n_' + p_].get('side'):
                socket_dir['n_' + s_] = {'top': 'south', 'bottom': 'north', 'left': 'east',
                                         'right': 'west'}[items['n_' + p_]['side']]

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
                                                             ('' if it['shape'] in ('port', 'iface', 'exenv', 'ext', 'idef',
                                                                                    'enum', 'socket') else NODE_C))
                style += extra if 'fillColor' in extra else base + extra
        value = '&lt;br&gt;'.join(esc(t) for t in it['text'].split('\n'))  # 속성 안이므로 <br>을 이스케이프
        kind = gkind.get(k[2:]) if it['kind'] == 'group' else it['shape']
        shp = it.get('shape')
        if shp in CLASSIFIER:  # 이름 칸(«interface» + 이름)과 내용 칸(operation·열거값)
            lines = it['text'].split('\n')
            head = '«interface»' if shp == 'idef' else '«enumeration»'
            value = esc(f'{head}<br><b>{esc(lines[0])}</b>')
            body = '<br>'.join(esc(op_line(t) if shp == 'idef' else t) for t in lines[1:])
            cells.append(f'<mxCell id="{k}" value="{value}" style="{style}" vertex="1" parent="{it["parent"]}">'
                         f'<mxGeometry x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" as="geometry"/></mxCell>')
            cells.append(f'<mxCell id="{k}_body" value="{esc(body)}" style="text;html=1;align=left;verticalAlign=top;'
                         f'spacingLeft=8;spacingTop=4;whiteSpace=wrap;fillColor=none;strokeColor=none;{FONT}" '
                         f'vertex="1" parent="{k}"><mxGeometry y="40" width="{w:g}" height="{h - 40:g}" as="geometry"/></mxCell>')
            continue
        bold = MONO and (it['kind'] == 'group' and kind in ('node', 'exenv', 'component', None) or
                         shp in ('node', 'exenv', 'ext', 'component', 'artifact', 'rect', 'round', 'cylinder',
                                 'stadium', 'subroutine'))
        if bold or (kind in ('node', 'exenv', 'ext') and MULTI_LINE.match(it['text'].split('\n')[-1].strip())):
            value = esc(label_html(it['text'], bold))
        if MONO and it['kind'] == 'group' and kind == 'node':  # 이름은 가운데, 이름 칸 아래 가로줄
            style = style.replace('align=left;spacingLeft=6;', 'align=center;')
        if shp == 'port' and it.get('lab_left'):  # 오른쪽에 자리가 없으면 선 왼쪽에 쓴다
            style += ('labelPosition=left;align=right;verticalLabelPosition=' +
                      ('top;verticalAlign=bottom;' if it.get('side') == 'top' else 'bottom;verticalAlign=top;'))
        elif shp == 'port' and it['text'].strip():  # 포트 이름은 바깥(선 옆)에 쓴다
            style += {'top': 'labelPosition=right;verticalLabelPosition=top;align=left;verticalAlign=bottom;',
                      'bottom': 'labelPosition=right;verticalLabelPosition=bottom;align=left;verticalAlign=top;',
                      'left': 'labelPosition=left;verticalLabelPosition=top;align=right;verticalAlign=bottom;',
                      'right': 'labelPosition=right;verticalLabelPosition=top;align=left;verticalAlign=bottom;',
                      }.get(it.get('side'), '')
        if shp == 'socket':  # 반원이 이어진 포트 반대쪽(바깥)을 향하게
            style += f'direction={socket_dir.get(k, "south")};'
        cells.append(f'<mxCell id="{k}" value="{value}" style="{style}" vertex="1" parent="{it["parent"]}">'
                     f'<mxGeometry x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" as="geometry"/></mxCell>')
        if MONO and it['kind'] == 'group' and kind == 'node':
            hy = node_header(it['text'].count('\n') + 1)[0]
            cells.append(f'<mxCell id="{k}_hdr" value="" style="endArrow=none;html=1;{EDGE_C}" edge="1" parent="{k}">'
                         f'<mxGeometry relative="1" as="geometry"><mxPoint x="0" y="{hy}" as="sourcePoint"/>'
                         f'<mxPoint x="{w - 12:g}" y="{hy}" as="targetPoint"/></mxGeometry></mxCell>')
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
        if GEO and not same_row and all(items[k]['kind'] == 'group' and gkind.get(k[2:]) == 'layer' for k in (a, b)):
            return ('bottom', 'top') if dy > 0 else ('top', 'bottom')  # 자리 지정 그림: 위아래 layer는 위·아래 변으로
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
        if (e['label'] or '').startswith(('()', '(-)')):  # 요구 → 제공 인터페이스 맞물림: 따로 그린다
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
            if (load[(a, sa)] != 1 or load[(b, sb)] != 1) and not MONO:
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
            if not lo < c < hi:  # 격자점이 겹치는 구간 끝(도형 모서리)에 떨어지면 구간 가운데
                c = (lo + hi) / 2
            fo =round((c - A[c0]) / (A[c1] - A[c0]), 4)
            fi = round((c - B[c0]) / (B[c1] - B[c0]), 4)

            def clash(k, sd, d, f, L):
                return any(j != i and abs(frac[(j, dd)] - f) * L < 20 for j, _, dd in slots[(k, sd)])
            if clash(a, sa, 'out', fo, A[c1] - A[c0]) or clash(b, sb, 'in', fi, B[c1] - B[c0]):
                continue
            frac[(i, 'out')], frac[(i, 'in')] = fo, fi

    def point(sd, f):
        return {'left': (0, f), 'right': (1, f), 'top': (f, 0), 'bottom': (f, 1)}[sd]

    is_layer = lambda k: items[k]['kind'] == 'group' and gkind.get(k[2:]) == 'layer'
    layer_y = {}  # folder 탭이 있는 위 변은 탭 높이(20)만큼 내려 몸통에 닿게
    for i, (e, a, b, sa, sb) in enumerate(edges):
        if not (is_layer(a) and is_layer(b)) or {sa, sb} != {'top', 'bottom'}:
            continue
        A, B = box(a), box(b)
        cx = min(A[2], B[2]) - G
        if max(A[0], B[0]) < cx:
            frac[(i, 'out')] = round((cx - A[0]) / (A[2] - A[0]), 4)
            frac[(i, 'in')] = round((cx - B[0]) / (B[2] - B[0]), 4)
        for d, k_, sd in (('out', a, sa), ('in', b, sb)):
            if sd == 'top':
                layer_y[(i, d)] = round(20 / geo[k_][3], 4)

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

    routes, route_cost, widen = {}, 0, None
    if MONO:
        routes, route_cost, widen = route_mono(edges, frac, layer_y, items, geo, gkind, absxy, point)
        lanes = {i: v for i, v in lanes.items() if i not in routes}  # 고르지 못한 선은 앞의 통로 규칙을 따른다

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
        port_line = MONO and {items[a].get('shape'), items[b].get('shape')} in ({'port', 'socket'}, {'port', 'iface'})
        if port_line:  # 포트와 공·반원: 곧은 선
            st = 'edgeStyle=none;rounded=0;html=1;endArrow=none;' + EDGE_C
            cells.append(f'<mxCell id="e{i + 1}" value="" style="{st}" edge="1" parent="1" source="{a}" target="{b}">'
                         '<mxGeometry relative="1" as="geometry"/></mxCell>')
            continue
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
            ey = layer_y.get((i, 'out'), ey)
            ny = layer_y.get((i, 'in'), ny)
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
        if i in routes:  # 흑백: 선마다 따로 고른 꺾임점과 글자 자리
            bends, lpos = routes[i]
            pts = ('<Array as="points">' + ''.join(f'<mxPoint x="{px:g}" y="{py:g}"/>' for px, py in bends) +
                   '</Array>')
            if lpos is not None:
                label_pos[i] = lpos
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
            if txt and MONO and not (uml(a) and uml(b)):
                # 흑백 그림: 선 끝에서 바깥으로 14, 선 왼쪽(가로선이면 위)으로 12 떨어진 자리(짧은 선에서도 이름과 겹치지 않게)
                sd = sa if suf == 's' else sb
                ox, oy = {'top': (-12, -14), 'bottom': (-12, 14), 'left': (-14, -12), 'right': (14, -12)}[sd]
                ox -= 2 * len(txt) if sd in ('top', 'bottom') else 0
                cells.append(f'<mxCell id="e{i + 1}{suf}" value="{esc(txt)}" style="edgeLabel;html=1;resizable=0;'
                             f'align=center;verticalAlign=middle;labelBackgroundColor=none;{FONT}" vertex="1" '
                             f'connectable="0" parent="e{i + 1}">'
                             f'<mxGeometry x="{-1 if suf == "s" else 1}" relative="1" as="geometry">'
                             f'<mxPoint x="{ox}" y="{oy}" as="offset"/></mxGeometry></mxCell>')
                continue
            if txt:
                cells.append(f'<mxCell id="e{i + 1}{suf}" value="{esc(txt)}" style="edgeLabel;html=1;resizable=0;'
                             f'labelBackgroundColor=#ffffff;{FONT}" vertex="1" connectable="0" parent="e{i + 1}">'
                             f'<mxGeometry x="{x}" y="-12" relative="1" as="geometry"><mxPoint as="offset"/></mxGeometry></mxCell>')

    # 요구·제공 인터페이스 맞물림(ball/socket): 두 포트 가운데 격자 점에 그리고, 양쪽에서 곧게 잇는다
    # 흑백 맞물림 선이 피할 것: 앞서 그린 공·공 이름·선 구간, 포트 이름(글자 상자)
    asm_obst = []
    if MONO:
        for pk, it in items.items():
            if it.get('shape') == 'port' and it['text'].strip() and pk in geo:
                px0, py0 = absxy(pk)
                tw, sd = text_w(it['text']), it.get('side')
                if it.get('lab_left'):
                    y0 = py0 - 16 if sd == 'top' else py0 + SMALL
                    asm_obst.append((px0 - tw, y0, px0, y0 + 16))
                elif sd == 'left':
                    asm_obst.append((px0 - tw, py0 - 16, px0, py0))
                elif sd in ('top', 'right'):
                    asm_obst.append((px0 + SMALL, py0 - 16, px0 + SMALL + tw, py0))
                elif sd == 'bottom':
                    asm_obst.append((px0 + SMALL, py0 + SMALL, px0 + SMALL + tw, py0 + SMALL + 16))
        for g, it in items.items():
            if it['kind'] == 'group' and gkind.get(g[2:]) == 'layer' and g in geo:
                gx0, gy0 = absxy(g)
                asm_obst.append((gx0, gy0 - 8, gx0 + min(geo[g][2], up40(text_w(it['text']) + 16)) + 8, gy0 + 28))
    split_used = []   # 점선 가로 구간 (y, x0, x1)
    split_obst = []   # 컴포넌트 상자
    for g, it in items.items():
        if g in geo and it['kind'] == 'group' and gkind.get(g[2:]) == 'component':
            gx0, gy0 = absxy(g)
            split_obst.append((gx0 - 8, gy0 - 8, gx0 + geo[g][2] + 8, gy0 + geo[g][3] + 8))

    split_rims = []   # 묶음 위·아래 경계선 (y, x0, x1)
    for g, it in items.items():
        if g in geo and it['kind'] == 'group':
            gx0, gy0 = absxy(g)
            split_rims += [(gy0, gx0, gx0 + geo[g][2]), (gy0 + geo[g][3], gx0, gx0 + geo[g][2])]

    def pick_y(sx, cx, sy, cy):
        """세로로 마주 보는 두 점을 잇는 가로 구간 자리: 앞서 정한 가로 구간·컴포넌트 상자·글자·묶음 경계선과
        겹치지 않는 40 격자 줄 가운데 한가운데에 가까운 것."""
        lo, hi = sorted((sy, cy))
        x0, x1 = sorted((sx, cx))
        mid = (sy + cy) / 2
        boxes = split_obst + [b_ for b_ in asm_obst if b_[3] - b_[1] < G]  # 글자·공·가로 구간(세로 선은 건너도 된다)

        def free(y):
            if any(abs(y - uy) < G and ux0 < x1 + G and x0 - G < ux1 for uy, ux0, ux1 in split_used):
                return False
            if any(abs(y - by_) < 10 and bx0 < x1 and bx1 > x0 for by_, bx0, bx1 in split_rims):
                return False
            return not any(b_[0] < x1 and b_[2] > x0 and b_[1] < y + 2 and b_[3] > y - 2 for b_ in boxes)
        ys = sorted(range(int(lo // G) * G + G, int(hi), G), key=lambda y: abs(y - mid))
        my = next((y for y in ys if free(y)), r40(mid))
        split_used.append((my, x0, x1))
        return my

    def split_asm(e, a, b, j, ax, ay, bx, by, sa_, sb_):
        """요구 port 바깥에 반원, 제공 port 바깥에 공을 두고 반원 → 공을 점선 화살표로 잇는다."""
        nrm = {'top': (0, -1), 'bottom': (0, 1), 'left': (-1, 0), 'right': (1, 0)}
        name = e['label'][3:].strip()
        k = f'asm{j + 1}'
        (anx, any_), (bnx, bny) = nrm[sa_], nrm[sb_]
        sx, sy = ax + anx * G, ay + any_ * G   # 반원 중심
        cx, cy = bx + bnx * G, by + bny * G    # 공 중심
        dirs = {'top': 'north', 'bottom': 'south', 'left': 'west', 'right': 'east'}
        sdir = {'top': 'south', 'bottom': 'north', 'left': 'east', 'right': 'west'}[sa_]
        cells.append(f'<mxCell id="{k}s" value="" style="shape=requiredInterface;html=1;fillColor=none;'
                     f'strokeColor=#000000;direction={sdir};{FONT}" vertex="1" parent="1">'
                     f'<mxGeometry x="{sx - SMALL / 2:g}" y="{sy - SMALL / 2:g}" width="{SMALL}" height="{SMALL}" as="geometry"/></mxCell>')
        lpos = ('labelPosition=center;verticalLabelPosition=bottom;align=center;verticalAlign=top;' if sb_ in ('left', 'right')
                else 'labelPosition=right;verticalLabelPosition=middle;align=left;verticalAlign=middle;spacingLeft=4;')
        cells.append(f'<mxCell id="{k}" value="{esc(name)}" style="ellipse;html=1;fillColor=#ffffff;strokeColor=#000000;'
                     f'{lpos}'
                     f'labelBackgroundColor=#ffffff;{FONT}" vertex="1" parent="1">'
                     f'<mxGeometry x="{cx - SMALL / 2:g}" y="{cy - SMALL / 2:g}" width="{SMALL}" height="{SMALL}" as="geometry"/></mxCell>')
        for suf, s_, t_ in (('a', a, f'{k}s'), ('b', k, b)):
            cells.append(f'<mxCell id="{k}{suf}" value="" style="edgeStyle=none;rounded=0;html=1;endArrow=none;{EDGE_C}" '
                         f'edge="1" parent="1" source="{s_}" target="{t_}"><mxGeometry relative="1" as="geometry"/></mxCell>')
        # 점선: 반원 끝에서 공 앞까지. 세로로 마주 보면 가운데 줄에서 가로로 꺾는다
        p0 = (sx + anx * SMALL / 2, sy + any_ * SMALL / 2)
        pts = []
        if any_ != 0 and bny != 0 and abs(sx - cx) >= 1:
            my = LANE[a] if a in LANE else pick_y(sx, cx, sy, cy)
            pts = [(sx, my), (cx, my)]
        elif anx != 0 and bnx != 0 and abs(sy - cy) >= 1:
            mx = r40((sx + cx) / 2)
            pts = [(mx, sy), (mx, cy)]
        elif any_ != 0 and bnx != 0:
            pts = [(sx, cy)]
        elif anx != 0 and bny != 0:
            pts = [(cx, sy)]
        arr = ''.join(f'<mxPoint x="{px:g}" y="{py:g}"/>' for px, py in pts)
        cells.append(f'<mxCell id="{k}d" value="" style="edgeStyle=none;rounded=0;html=1;dashed=1;endArrow=open;endFill=0;'
                     f'{EDGE_C}" edge="1" parent="1" source="{k}s" target="{k}"><mxGeometry relative="1" as="geometry">'
                     f'<Array as="points">{arr}</Array></mxGeometry></mxCell>')
        asm_obst.append((cx - SMALL / 2 - 4, cy - SMALL / 2 - 4, cx + SMALL / 2 + 10 + text_w(name), cy + SMALL / 2 + 4))
        asm_obst.append((sx - SMALL / 2 - 4, sy - SMALL / 2 - 4, sx + SMALL / 2 + 4, sy + SMALL / 2 + 4))

    # 공 같이 쓰기: 같은 제공 port에 같은 이름("()" 또는 "(-)")으로 이어진 요구 선이 여럿이면 공 하나에 모은다.
    # 선은 합치지 않는다: 요구 선마다 자기 가로 구간(lane)과 자기 칸(slot)을 지나 공 앞 FAN_H에서 공 중심으로
    # 비스듬히 들어간다(부채꼴). 칸은 요구 port의 x 순서대로 공 좌우에 40 간격, 가로 구간은 먼 선일수록 공 가까이
    def asm_key(e):
        lb = e['label']
        return lb[3:].strip() if lb.startswith('(-)') else lb[2:].strip()
    fan_members = {}
    for j, (e, a, b) in enumerate(asm):
        if MONO and e['label'].startswith('(') and items[a].get('side') and items[b].get('side') in ('top', 'bottom'):
            fan_members.setdefault((b, asm_key(e)), []).append(j)
    fan_members = {k_: v_ for k_, v_ in fan_members.items() if len(v_) > 1}
    fan_done = {}
    FAN_H = 2 * G
    nrm4 = {'top': (0, -1), 'bottom': (0, 1), 'left': (-1, 0), 'right': (1, 0)}

    def fan_asm(sk):
        b = sk[0]
        js = fan_members[sk]
        split = asm[js[0]][0]['label'].startswith('(-)')
        bx, by = absxy(b)
        bx, by = bx + geo[b][2] / 2, by + geo[b][3] / 2
        sgn = nrm4[items[b]['side']][1]          # 공은 제공 port 바깥(위면 -1)
        cx, cy = bx, by + sgn * G
        fy = cy + sgn * FAN_H                     # 부채꼴이 시작하는 줄
        name = sk[1]
        k0 = f'asm{js[0] + 1}'
        reqs = []                                 # (j, a, 출발점 x, y, 요구 쪽 변)
        for j in js:
            e, a, _ = asm[j]
            ax, ay = absxy(a)
            ax, ay = ax + geo[a][2] / 2, ay + geo[a][3] / 2
            sa_ = items[a]['side']
            anx, any_ = nrm4[sa_]
            if split:                             # 반원(socket)을 요구 port 바깥에 두고 그 끝에서 출발
                sx, sy = ax + anx * G, ay + any_ * G
                reqs.append((j, a, sx + anx * SMALL / 2, sy + any_ * SMALL / 2, sa_, sx, sy))
            else:
                reqs.append((j, a, ax + anx * SMALL / 2, ay + any_ * SMALL / 2, sa_, None, None))
        reqs.sort(key=lambda r_: (r_[2], r_[3]))
        n = len(reqs)
        offs = list(range(-(n // 2), n // 2 + 1)) if n % 2 else [o for o in range(-(n // 2), n // 2 + 1) if o]
        slot = {r_[0]: cx + o * G for r_, o in zip(reqs, offs)}
        lane = {}
        for side in (-1, 1):                      # 공 왼쪽·오른쪽 선을 따로: 먼 선부터 공에 가까운 줄
            grp = [r_ for r_ in reqs if nrm4[r_[4]][1] != 0 and (r_[2] - slot[r_[0]]) * side > 0.5]
            grp.sort(key=lambda r_: -abs(r_[2] - slot[r_[0]]))
            lim = fy
            for r_ in grp:
                j, a, px, py = r_[:4]
                x0, x1 = sorted((px, slot[j]))
                if a in LANE:
                    y = LANE[a]
                else:
                    y = lim + sgn * G
                    def free(y_):
                        if any(abs(y_ - uy) < G and ux0 < x1 + G and x0 - G < ux1 for uy, ux0, ux1 in split_used):
                            return False
                        return not any(o[0] < x1 and o[2] > x0 and o[1] < y_ + 2 and o[3] > y_ - 2 for o in split_obst)
                    while (py - y) * sgn > G and not free(y):
                        y += sgn * G
                lane[j] = y
                lim = y
                split_used.append((y, x0, x1))
        if split:
            cells.append(f'<mxCell id="{k0}" value="{esc(name)}" style="ellipse;html=1;fillColor=#ffffff;strokeColor=#000000;'
                         f'labelPosition=right;verticalLabelPosition=middle;align=left;verticalAlign=middle;spacingLeft=4;'
                         f'labelBackgroundColor=#ffffff;{FONT}" vertex="1" parent="1">'
                         f'<mxGeometry x="{cx - SMALL / 2:g}" y="{cy - SMALL / 2:g}" width="{SMALL}" height="{SMALL}" as="geometry"/></mxCell>')
        else:
            d = {'top': 'north', 'bottom': 'south'}[items[b]['side']]
            cells.append(f'<mxCell id="{k0}" value="{esc(name)}" style="shape=providedRequiredInterface;html=1;direction={d};'
                         f'perimeter=ellipsePerimeter;fillColor=#ffffff;strokeColor=#000000;labelPosition=right;'
                         f'verticalLabelPosition=middle;align=left;verticalAlign=middle;spacingLeft=6;'
                         f'labelBackgroundColor=#ffffff;{FONT}" vertex="1" parent="1">'
                         f'<mxGeometry x="{cx - SMALL / 2:g}" y="{cy - SMALL / 2:g}" width="{SMALL}" height="{SMALL}" as="geometry"/></mxCell>')
        cells.append(f'<mxCell id="{k0}b" value="" style="edgeStyle=none;rounded=0;html=1;endArrow=none;{EDGE_C}" '
                     f'edge="1" parent="1" source="{k0}" target="{b}"><mxGeometry relative="1" as="geometry"/></mxCell>')
        asm_obst.append((cx - SMALL / 2 - 4, cy - SMALL / 2 - 4, cx + SMALL / 2 + 10 + text_w(name), cy + SMALL / 2 + 4))
        asm_obst.append((min(bx, cx) - 8, min(by, cy) - 8, max(bx, cx) + 8, max(by, cy) + 8))
        for j, a, px, py, sa_, sx, sy in reqs:
            k = f'asm{j + 1}'
            sl = slot[j]
            if nrm4[sa_][1] == 0:                 # 옆으로 나가는 port: 그 높이로 칸까지 간 뒤 공 쪽으로
                pts = [(sl, py), (sl, fy)]
            elif abs(px - sl) < 1:
                pts = [(sl, fy)]
            else:
                pts = [(px, lane[j]), (sl, lane[j]), (sl, fy)]
            arr = ''.join(f'<mxPoint x="{x_:g}" y="{y_:g}"/>' for x_, y_ in pts)
            line = [(px, py)] + pts + [(cx, cy)]
            for q in range(len(line) - 2):
                (x0, y0), (x1, y1) = line[q], line[q + 1]
                asm_obst.append((min(x0, x1) - 8, min(y0, y1) - 8, max(x0, x1) + 8, max(y0, y1) + 8))
            if split:
                sdir = {'top': 'south', 'bottom': 'north', 'left': 'east', 'right': 'west'}[sa_]
                cells.append(f'<mxCell id="{k}s" value="" style="shape=requiredInterface;html=1;fillColor=none;'
                             f'strokeColor=#000000;direction={sdir};{FONT}" vertex="1" parent="1">'
                             f'<mxGeometry x="{sx - SMALL / 2:g}" y="{sy - SMALL / 2:g}" width="{SMALL}" height="{SMALL}" as="geometry"/></mxCell>')
                cells.append(f'<mxCell id="{k}a" value="" style="edgeStyle=none;rounded=0;html=1;endArrow=none;{EDGE_C}" '
                             f'edge="1" parent="1" source="{a}" target="{k}s"><mxGeometry relative="1" as="geometry"/></mxCell>')
                asm_obst.append((sx - SMALL / 2 - 4, sy - SMALL / 2 - 4, sx + SMALL / 2 + 4, sy + SMALL / 2 + 4))
                cells.append(f'<mxCell id="{k}d" value="" style="edgeStyle=none;rounded=0;html=1;dashed=1;endArrow=open;'
                             f'endFill=0;{EDGE_C}" edge="1" parent="1" source="{k}s" target="{k0}">'
                             f'<mxGeometry relative="1" as="geometry"><Array as="points">{arr}</Array></mxGeometry></mxCell>')
            else:
                ex_, ey_ = {'top': (0.5, 0), 'bottom': (0.5, 1), 'left': (0, 0.5), 'right': (1, 0.5)}[sa_]
                cells.append(f'<mxCell id="{k}a" value="" style="edgeStyle=none;rounded=0;html=1;endArrow=none;'
                             f'exitX={ex_};exitY={ey_};exitPerimeter=0;{EDGE_C}" edge="1" parent="1" source="{a}" '
                             f'target="{k0}"><mxGeometry relative="1" as="geometry"><Array as="points">{arr}</Array>'
                             f'</mxGeometry></mxCell>')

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
        if not (MONO and items[a].get('side') and items[b].get('side')):  # 흑백 그림은 아래에서 따로 그린다
            cells.append(f'<mxCell id="{k}" value="{esc(name)}" style="shape=providedRequiredInterface;html=1;direction={d};'
                         f'fillColor=#ffffff;strokeColor=#333333;labelPosition=right;verticalLabelPosition=middle;align=left;'
                         f'verticalAlign=middle;spacingLeft=6;labelBackgroundColor=#ffffff;{FONT}" vertex="1" parent="1">'
                         f'<mxGeometry x="{cx - SMALL / 2:g}" y="{cy - SMALL / 2:g}" width="{SMALL}" height="{SMALL}" as="geometry"/></mxCell>')
        nrm = {'top': (0, -1), 'bottom': (0, 1), 'left': (-1, 0), 'right': (1, 0)}
        sb_, sa_ = items[b].get('side'), items[a].get('side')
        if (b, asm_key(e)) in fan_members and MONO and e['label'].startswith('('):
            if (b, asm_key(e)) not in fan_done:
                fan_done[(b, asm_key(e))] = True
                fan_asm((b, asm_key(e)))
            continue
        if MONO and sb_ in nrm and sa_ in nrm and e['label'].startswith('(-)'):
            split_asm(e, a, b, j, ax, ay, bx, by, sa_, sb_)
            continue
        if MONO and sb_ in nrm and sa_ in nrm:
            nx_, ny_ = nrm[sb_]
            dist = abs(by - ay) if nx_ == 0 else abs(bx - ax)
            # 공 자리: 포트 바깥 법선 위 40 배수 거리 가운데, 묶음(layer·컴포넌트) 경계선에서 가장 먼 곳
            def border_gap(px, py):
                best = 1e9
                for g, it in items.items():
                    if it['kind'] != 'group' or g not in geo:
                        continue
                    gx0, gy0 = absxy(g)
                    gx1, gy1 = gx0 + geo[g][2], gy0 + geo[g][3]
                    if nx_ == 0 and gx0 <= px <= gx1:
                        best = min(best, abs(py - gy0), abs(py - gy1))
                    if ny_ == 0 and gy0 <= py <= gy1:
                        best = min(best, abs(px - gx0), abs(px - gx1))
                return best
            # 컴포넌트 상자(선이 지나가면 안 되는 것). 경계에 붙어 지나가지 않게 8씩 넓혀 본다
            obst = []
            for g, it in items.items():
                if g in geo and ((it['kind'] == 'group' and gkind.get(g[2:]) == 'component') or
                                 it.get('shape') in ('component', 'node', 'rect', 'idef', 'enum')):
                    gx0, gy0 = absxy(g)
                    obst.append((gx0 - 8, gy0 - 8, gx0 + geo[g][2] + 8, gy0 + geo[g][3] + 8))

            def seg_hits(x0, y0, x1, y1):
                lx, hx, ly, hy = min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1)
                n = sum(1 for o in obst + asm_obst if lx < o[2] and hx > o[0] and ly < o[3] and hy > o[1])
                for g, it in items.items():  # 묶음(layer 등) 경계선을 따라 달리지 않게
                    if it['kind'] != 'group' or g not in geo:
                        continue
                    gx0, gy0 = absxy(g)
                    gx1, gy1 = gx0 + geo[g][2], gy0 + geo[g][3]
                    if ly == hy and lx < gx1 and hx > gx0 and min(abs(ly - gy0), abs(ly - gy1)) < 10:
                        n += 1
                    if lx == hx and ly < gy1 and hy > gy0 and min(abs(lx - gx0), abs(lx - gx1)) < 10:
                        n += 1
                return n
            cands = list(range(G, max(G, int(dist) - G) + 1, G))
            if a in LANE:  # 가로 구간을 정해 준 선: 공은 제공 port 바로 바깥
                cands = [G]
            off = max(cands, key=lambda o: (-seg_hits(bx + nx_ * (SMALL / 2 + 9), by + ny_ * (SMALL / 2 + 9),
                                                     bx + nx_ * o, by + ny_ * o),
                                            min(border_gap(bx + nx_ * o, by + ny_ * o), 60), -o))
            cx, cy = bx + nx_ * off, by + ny_ * off
            d = {'top': 'north', 'bottom': 'south', 'left': 'west', 'right': 'east'}[sb_]
            name = e['label'][2:].strip()
            k = f'asm{j + 1}'
            lpos = ('labelPosition=right;verticalLabelPosition=middle;align=left;verticalAlign=middle;spacingLeft=6;'
                    if not (sb_ in ('left', 'right') and (a in PORTDIR or b in PORTDIR)) else
                    'labelPosition=center;verticalLabelPosition=top;align=center;verticalAlign=bottom;')  # 가로 선: 이름은 공 위
            cells.append(f'<mxCell id="{k}" value="{esc(name)}" style="shape=providedRequiredInterface;html=1;direction={d};'
                         f'fillColor=#ffffff;strokeColor=#000000;{lpos}labelBackgroundColor=#ffffff;{FONT}" vertex="1" parent="1">'
                         f'<mxGeometry x="{cx - SMALL / 2:g}" y="{cy - SMALL / 2:g}" width="{SMALL}" height="{SMALL}" as="geometry"/></mxCell>')
            # 요구 포트 → 공: 포트 변에서 수직으로 나가 직각으로 꺾는다(꺾임점을 직접 준다)
            pax, pay = ax + nrm[sa_][0] * SMALL / 2, ay + nrm[sa_][1] * SMALL / 2
            ex_, ey_ = {'top': (0.5, 0), 'bottom': (0.5, 1), 'left': (0, 0.5), 'right': (1, 0.5)}[sa_]
            pts = []
            if ny_ != 0 and nrm[sa_][1] != 0:      # 둘 다 세로: 컴포넌트를 피하는 길을 찾는다
                sy = nrm[sa_][1]
                ey = cy - ny_ * SMALL / 2           # 공에 닿는 점
                tail = abs(pax - cx) < 1 and not seg_hits(pax, pay + sy * 9, pax, ey)
                if not tail and (a in PORTDIR or b in PORTDIR):  # 자리 지정 그림: 가로 구간 한 번만
                    pts = [(pax, LANE[a] if a in LANE else pick_y(pax, cx, pay + sy * G, ey - sy * G / 2)), (cx, None)]
                    pts[1] = (cx, pts[0][1])
                elif not tail:
                    best = None
                    lo_x = min(pax, cx) - 6 * G
                    xs = [pax, cx] + [x for x in range(int(lo_x // G) * G, int(max(pax, cx) + 6 * G), G)]
                    ys = sorted({y for y in range(int(min(pay, ey) // G) * G, int(max(pay, ey)) + G, G)
                                 if (y - pay) * sy >= G and (ey - y) * sy >= G / 2})
                    for y1 in [y for y in ys if (y - pay) * sy <= 3 * G] or [(pay + ey) / 2]:
                        for xc in xs:
                            for y2 in [y for y in ys if (y - y1) * sy >= 0] or [y1]:
                                path = [(pax, pay), (pax, y1), (xc, y1), (xc, y2), (cx, y2), (cx, ey)]
                                hit = sum(seg_hits(path[q][0], path[q][1] + (sy * 9 if q == 0 else 0),
                                                   path[q + 1][0], path[q + 1][1]) for q in range(5))
                                ln = sum(abs(path[q][0] - path[q + 1][0]) + abs(path[q][1] - path[q + 1][1])
                                         for q in range(5))
                                bends = (xc != pax) + (xc != cx) + (y1 != y2)
                                score = (hit, ln + 20 * bends)
                                if best is None or score < best[0]:
                                    best = (score, path)
                    path = []
                    for pt in best[1]:  # 같은 점을 빼고
                        if not path or pt != path[-1]:
                            path.append(pt)
                    pts = [path[q] for q in range(1, len(path) - 1)  # 일직선 위의 점을 뺀다
                           if not (path[q - 1][0] == path[q][0] == path[q + 1][0] or
                                   path[q - 1][1] == path[q][1] == path[q + 1][1])]
            elif nx_ != 0 and nrm[sa_][0] != 0:    # 둘 다 가로: 가운데 x에서 세로로
                if abs(pay - cy) >= 1:
                    mx = (pax + cx - nx_ * SMALL / 2) / 2
                    pts = [(mx, pay), (mx, cy)]
            elif nrm[sa_][1] != 0:                 # 포트는 세로, 공은 가로로 받음
                pts = [(pax, cy)]
            else:
                pts = [(cx, pay)]
            arr = ''.join(f'<mxPoint x="{px:g}" y="{py:g}"/>' for px, py in pts)
            # 그린 공(이름 포함)과 선 구간을 다음 선이 피하게 기록한다
            asm_obst.append((cx - SMALL / 2 - 4, cy - SMALL / 2 - 4, cx + SMALL / 2 + 10 + text_w(name), cy + SMALL / 2 + 4))
            line = [(pax, pay)] + list(pts) + [(cx, cy)]
            for q in range(len(line) - 1):
                (x0, y0), (x1, y1) = line[q], line[q + 1]
                asm_obst.append((min(x0, x1) - 8, min(y0, y1) - 8, max(x0, x1) + 8, max(y0, y1) + 8))
            asm_obst.append((min(bx, cx) - 8, min(by, cy) - 8, max(bx, cx) + 8, max(by, cy) + 8))
            cells.append(f'<mxCell id="{k}a" value="" style="edgeStyle=none;rounded=0;html=1;endArrow=none;'
                         f'exitX={ex_};exitY={ey_};exitPerimeter=0;{EDGE_C}" edge="1" parent="1" source="{a}" target="{k}">'
                         f'<mxGeometry relative="1" as="geometry"><Array as="points">{arr}</Array></mxGeometry></mxCell>')
            cells.append(f'<mxCell id="{k}b" value="" style="edgeStyle=none;rounded=0;html=1;endArrow=none;{EDGE_C}" '
                         f'edge="1" parent="1" source="{k}" target="{b}"><mxGeometry relative="1" as="geometry"/></mxCell>')
            continue
        straight = abs(ax - bx) < 1 or abs(ay - by) < 1
        for suf, src_, dst in (('a', a, k), ('b', k, b)):
            st = (('edgeStyle=none;' if straight else 'edgeStyle=orthogonalEdgeStyle;') +
                  'rounded=0;html=1;endArrow=none;' + EDGE_C)
            cells.append(f'<mxCell id="{k}{suf}" value="" style="{st}" edge="1" parent="1" source="{src_}" target="{dst}">'
                         '<mxGeometry relative="1" as="geometry"/></mxCell>')

    if MONO:  # 흑백: 머메이드 기본 색을 흰 채움·검은 선으로, 화살촉은 열린 화살표(UML)
        body = ''.join(cells)
        for c0, c1 in MONO_COLORS.items():
            body = body.replace(c0, c1)
        body = body.replace('Arrow=block;', 'Arrow=open;').replace('endFill=1;', 'endFill=0;').replace('startFill=1;', 'startFill=0;')
        cells = [body]
    return (f'<mxfile host="drawio" type="device"><diagram id="d1" name="{esc(title)}">'
            '<mxGraphModel grid="1" gridSize="40" guides="1" tooltips="1" connect="1" arrows="1" fold="1" '
            'page="1" pageScale="1" pageWidth="1600" pageHeight="1200" math="0" shadow="0">'
            f'<root>{"".join(cells)}</root></mxGraphModel></diagram></mxfile>\n'), route_cost, widen


if __name__ == '__main__':
    mmd, js, out = sys.argv[1:4]
    title = sys.argv[4] if len(sys.argv) > 4 else out.rsplit('/', 1)[-1].replace('.drawio', '')
    xml = build(open(mmd, encoding='utf-8').read(), json.load(open(js, encoding='utf-8')), title)
    if '/' in out:
        os.makedirs(out.rsplit('/', 1)[0], exist_ok=True)
    open(out, 'w', encoding='utf-8').write(xml)
    print('wrote', out)
