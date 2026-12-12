"""5.1 구조도 spec -> mmd (Simplified·Strict 두 판).
좌표는 모두 40 단위 절대값(캔버스 기준). 생성기가 부모 기준 `%% geo`와 port `%% port <id>: <변> @<칸>`으로 바꾼다.
spec:
  layers = [(id, 제목, x, y, w, h)]
  comps  = {id: (이름, layer, x, y, w, h)}
  ports  = [(id, comp, 변, 절대 칸(위·아래 변은 x, 옆 변은 y), Strict 이름)]
  ifaces = [(id, 이름, port, y)]     노드 밖 상대가 쓰는 제공 인터페이스(공), port와 같은 x
  sockets= [(id, port, y)]           노드 밖 상대에 대한 요구 인터페이스(반원)
  edges  = [(요구 port, 제공 port, 인터페이스)]
  ldeps  = [(layer, layer)]
  mult   = {comp: '{…}'}               Strict판에만 쓰는 컴포넌트 multiplicity
"""
import sys, importlib.util


def build(sp, strict):
    o = ['%% style: mono', 'flowchart TB']
    L = {l[0]: l for l in sp['layers']}
    C = sp['comps']
    P = {p[0]: p for p in sp['ports']}
    for iid, name, port, y in sp['ifaces']:
        o.append(f'  {iid}(({name}))')
    for lid, title, *_ in sp['layers']:
        o.append(f'  subgraph {lid}["«layer» {title}"]')
        for cid, (name, lay, *_r) in C.items():
            if lay != lid:
                continue
            if strict and cid in sp.get('mult', {}):  # Strict: 컴포넌트 multiplicity
                name = f'{name}<br>{sp["mult"][cid]}'
            o.append(f'    subgraph {cid}["{name}"]')
            for pid, comp, side, at, lab in sp['ports']:
                if comp == cid:
                    o.append(f'      {pid}["{lab if strict else " "}"]')
            o.append('    end')
        o.append('  end')
    for sid, port, y in sp['sockets']:
        o.append(f'  {sid}[" "]')
    for iid, name, port, y in sp['ifaces']:
        o.append(f'  {iid} --- {port}')
    for a, b, n in sp['edges']:
        o.append(f'  {a} -->|"{"(-)" if strict else "()"}{n}"| {b}')
    for sid, port, y in sp['sockets']:
        o.append(f'  {port} --- {sid}')
    for a, b in sp['ldeps']:
        o.append(f'  {a} -.-> {b}')
    o.append('  class ' + ','.join(L) + ' layer')
    o.append('  class ' + ','.join(C) + ' component')
    o.append('  class ' + ','.join(P) + ' port')
    if sp['ifaces']:
        o.append('  class ' + ','.join(i[0] for i in sp['ifaces']) + ' iface')
    if sp['sockets']:
        o.append('  class ' + ','.join(s[0] for s in sp['sockets']) + ' socket')
    # 자리 지정
    for lid, title, x, y, w, h in sp['layers']:
        o.append(f'%% geo {lid}: {x} {y} {w} {h}')
    for cid, (name, lay, x, y, w, h) in C.items():
        o.append(f'%% geo {cid}: {x - L[lay][2]} {y - L[lay][3]} {w} {h}')
    for pid, comp, side, at, lab in sp['ports']:
        _, _, x, y, w, h = C[comp]
        o.append(f'%% port {pid}: {side} @{at - (x if side in ("top", "bottom") else y)}')
    def pabs(pid):
        _, comp, side, at, _ = P[pid]
        _, _, x, y, w, h = C[comp]
        return at if side in ('top', 'bottom') else (x if side == 'left' else x + w)
    for iid, name, port, y in sp['ifaces']:
        o.append(f'%% geo {iid}: {pabs(port)} {y}')
    for sid, port, y in sp['sockets']:
        o.append(f'%% geo {sid}: {pabs(port)} {y}')
    return '\n'.join(o) + '\n'


if __name__ == '__main__':
    sp_ = importlib.util.spec_from_file_location('s', sys.argv[1])
    m = importlib.util.module_from_spec(sp_)
    sp_.loader.exec_module(m)
    for strict, suf in ((False, 'simplified'), (True, 'strict')):
        open(f'{sys.argv[2]}/{m.SLUG}-{suf}.mmd', 'w', encoding='utf-8').write(build(m.SPEC, strict))
