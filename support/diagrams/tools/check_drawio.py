"""draw.io 파일 점검: 40 격자와 도형 겹침.

사용: python3 check_drawio.py <파일.drawio 또는 디렉터리>
  - 격자: 도형의 x, y, 폭, 높이가 40의 배수인지. 40보다 작은 장식 도형(포트·공)은 중심만 본다.
  - 겹침: 서로를 품지 않는 두 도형(절대 좌표)이 겹치는지.
  - 선 겹침: 서로 다른 두 선이 같은 길을 겹쳐 지나는지(한 줄기로 모여 어느 선이 어디로 가는지 모르게 되는 것).
    직교선의 꺾임점이 없으면 draw.io 기본값(두 연결점의 가운데에서 꺾음)으로 어림한다.
    같은 공(ball/socket 맞물림)으로 모이는 요구 선끼리는 겹쳐도 세지 않는다(한 인터페이스를 여럿이 쓰는 표기).
  - 글자 겹침: 선 이름·multiplicity 글자끼리, 또는 글자와 도형(묶음 제외)이 겹치는지(글자 폭은 어림).
  결과가 모두 0이어야 한다.
"""
import glob
import html
import os
import re
import sys
import xml.etree.ElementTree as ET


def text_w(t):
    """글자 폭 어림(11pt): 한글 11, 그 밖 7(mmd2drawio.py와 같다)."""
    return max((sum(11 if ord(ch) > 0x2000 and ch not in '«»' else 7 for ch in ln) for ln in t.split('\n')), default=0)


def plain(v):
    return html.unescape(re.sub(r'<[^>]*>', '', re.sub(r'<br\s*/?>', '\n', html.unescape(v or '')))).strip()


def style_of(c):
    return dict(kv.split('=', 1) for kv in (c.get('style') or '').split(';') if '=' in kv)


def seg_overlap(s, t):
    """두 구간이 같은 줄 위에서 2보다 길게 겹치는가."""
    (ax0, ay0), (ax1, ay1) = s
    (bx0, by0), (bx1, by1) = t
    if abs(ay0 - ay1) < 0.5 and abs(by0 - by1) < 0.5 and abs(ay0 - by0) < 2:
        return min(max(ax0, ax1), max(bx0, bx1)) - max(min(ax0, ax1), min(bx0, bx1)) > 2
    if abs(ax0 - ax1) < 0.5 and abs(bx0 - bx1) < 0.5 and abs(ax0 - bx0) < 2:
        return min(max(ay0, ay1), max(by0, by1)) - max(min(ay0, ay1), min(by0, by1)) > 2
    return False


def along(path, f):
    """꺾인 선 위에서 전체 길이의 f(0~1)인 점과 그 구간이 가로인지."""
    segs = list(zip(path, path[1:]))
    total = sum(abs(q[0] - p[0]) + abs(q[1] - p[1]) for p, q in segs)
    d = total * f
    for p, q in segs:
        L = abs(q[0] - p[0]) + abs(q[1] - p[1])
        if d <= L or q is path[-1]:
            t = d / L if L else 0
            return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t), abs(q[1] - p[1]) < 0.5
        d -= L
    return path[-1], True


def check(path):
    cells = {c.get('id'): c for c in ET.parse(path).getroot().iter('mxCell')}
    memo = {}

    def box(cid):
        if cid in memo:
            return memo[cid]
        c = cells[cid]
        g = c.find('mxGeometry')
        x, y = float(g.get('x', 0)), float(g.get('y', 0))
        w, h = float(g.get('width', 0)), float(g.get('height', 0))
        p = c.get('parent')
        if p in cells and cells[p].get('vertex') == '1':
            px, py, _, _ = box(p)
            x, y = x + px, y + py
        memo[cid] = (x, y, w, h)
        return memo[cid]

    # 선에 붙은 글자(multiplicity 등)는 도형이 아니므로 뺀다
    verts = [cid for cid, c in cells.items() if c.get('vertex') == '1'
             and not (c.get('parent') in cells and cells[c.get('parent')].get('edge') == '1')]

    def ancestor(a, b):  # a가 b의 조상인가(포트·아이콘은 부모 경계에 걸친다)
        p = cells[b].get('parent')
        while p in cells:
            if p == a:
                return True
            p = cells[p].get('parent')
        return False
    off = []
    for cid in verts:
        g = cells[cid].find('mxGeometry')
        x, y = float(g.get('x', 0)), float(g.get('y', 0))
        w, h = float(g.get('width', 0)), float(g.get('height', 0))
        vals = [x + w / 2, y + h / 2] if (w < 40 and h < 40) else [x, y, w, h]
        if 'umlActor' in (cells[cid].get('style') or ''):
            vals = [x + w / 2, y, h]  # 액터는 중심 x만 격자에
        if any(abs(v / 40 - round(v / 40)) > 1e-6 for v in vals):
            off.append(cid)

    def contains(a, b):
        return a[0] <= b[0] and a[1] <= b[1] and b[0] + b[2] <= a[0] + a[2] and b[1] + b[3] <= a[1] + a[3]

    hits = []
    for i, a in enumerate(verts):
        for b in verts[i + 1:]:
            A, B = box(a), box(b)
            if contains(A, B) or contains(B, A) or ancestor(a, b) or ancestor(b, a):
                continue
            if A[0] < B[0] + B[2] and B[0] < A[0] + A[2] and A[1] < B[1] + B[3] and B[1] < A[1] + A[3]:
                hits.append((a, b))
    # 선의 길(절대 좌표). 직교선과 꺾임점이 있는 선만 본다(곧은 UML 선·포트 선은 도형 중심끼리라 뺀다)
    paths = {}
    for cid, c in cells.items():
        if c.get('edge') != '1' or c.get('source') not in cells or c.get('target') not in cells:
            continue
        st = style_of(c)
        g = c.find('mxGeometry')
        pts = [(float(p.get('x', 0)), float(p.get('y', 0))) for p in g.iter('mxPoint') if p.get('as') is None]
        ortho = st.get('edgeStyle') == 'orthogonalEdgeStyle'
        if not ortho and not pts:
            continue

        def end(k, ax_, ay_):
            x, y, w, h = box(k)
            if ax_ in st and ay_ in st:
                return x + float(st[ax_]) * w, y + float(st[ay_]) * h, float(st[ax_]) in (0, 1)
            return x + w / 2, y + h / 2, None
        sx, sy, sh = end(c.get('source'), 'exitX', 'exitY')
        tx, ty, th = end(c.get('target'), 'entryX', 'entryY')
        if ortho and not pts and sh is not None and th is not None:  # draw.io 기본 길 어림
            if sh and th and abs(sy - ty) > 0.5:
                pts = [((sx + tx) / 2, sy), ((sx + tx) / 2, ty)]
            elif not sh and not th and abs(sx - tx) > 0.5:
                pts = [(sx, (sy + ty) / 2), (tx, (sy + ty) / 2)]
            elif sh != th:
                pts = [(tx, sy)] if sh else [(sx, ty)]
        paths[cid] = [(sx, sy)] + pts + [(tx, ty)]
    shared = []
    ids = sorted(paths)
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            tg = cells[a].get('target')
            if tg == cells[b].get('target') and 'providedRequiredInterface' in (cells[tg].get('style') or ''):
                continue  # 같은 공(맞물림)으로 모이는 요구 선들은 한 줄기로 모여도 된다
            if any(seg_overlap(s, t) for s in zip(paths[a], paths[a][1:]) for t in zip(paths[b], paths[b][1:])):
                shared.append((a, b))

    # 글자 상자: 선 이름(선 위 위치)과 선에 붙은 글자(multiplicity 등)
    labels = []
    for cid, c in cells.items():
        if c.get('edge') == '1' and cid in paths and plain(c.get('value')):
            g = c.find('mxGeometry')
            (px, py), _ = along(paths[cid], (float(g.get('x', 0)) + 1) / 2)
            labels.append((cid, True, px, py, plain(c.get('value'))))
        par = c.get('parent')
        if c.get('vertex') == '1' and par in paths and plain(c.get('value')):
            g = c.find('mxGeometry')
            (px, py), horiz = along(paths[par], (float(g.get('x', 0)) + 1) / 2)
            off_ = g.find('mxPoint')
            exact = off_ is not None and (off_.get('x') is not None or off_.get('y') is not None)
            if off_ is not None:
                px, py = px + float(off_.get('x', 0)), py + float(off_.get('y', 0))
            gy = float(g.get('y', 0))
            px, py = (px, py + gy) if horiz else (px + gy, py)
            labels.append((cid, exact, px, py, plain(c.get('value'))))  # 옛 표기(y 어긋남)는 자리가 어림이다
    lboxes = []
    for cid, owner, px, py, t in labels:
        w, h = text_w(t) + 2, 14 * (t.count('\n') + 1)
        lboxes.append((cid, owner, (px - w / 2, py - h / 2, w, h)))

    def ov(A, B):
        return A[0] < B[0] + B[2] - 1 and B[0] < A[0] + A[2] - 1 and A[1] < B[1] + B[3] - 1 and B[1] < A[1] + A[3] - 1
    leaves = [v for v in verts if not any(cells[k].get('parent') == v and cells[k].get('vertex') == '1' for k in verts)]
    lab_hits = []
    for i, (a, oa, A) in enumerate(lboxes):
        for b, ob, B in lboxes[i + 1:]:
            if ov(A, B):
                lab_hits.append((a, b))
        for v in leaves if oa else ():  # 자리가 어림인 글자는 도형과 대조하지 않는다
            if ov(A, box(v)):
                lab_hits.append((a, v))
    print(f'{os.path.basename(path):40} 격자 벗어남 {len(off)}  겹침 {len(hits)}  '
          f'선 겹침 {len(shared)}  글자 겹침 {len(lab_hits)}')
    for x in off[:5]:
        print('   격자:', x, (cells[x].get('value') or '')[:20])
    for a, b in hits[:5]:
        print('   겹침:', a, b)
    for a, b in shared[:5]:
        print('   선 겹침:', a, plain(cells[a].get('value'))[:12], '/', b, plain(cells[b].get('value'))[:12])
    for a, b in lab_hits[:5]:
        print('   글자 겹침:', a, plain(cells[a].get('value'))[:12], '/', b, plain(cells[b].get('value'))[:12])
    return len(off) + len(hits) + len(shared) + len(lab_hits)


if __name__ == '__main__':
    t = sys.argv[1]
    files = sorted(glob.glob(os.path.join(t, '*.drawio'))) if os.path.isdir(t) else [t]
    bad = sum(check(f) for f in files)
    print('합계', bad)
    sys.exit(1 if bad else 0)
