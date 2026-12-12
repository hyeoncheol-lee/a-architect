"""spec -> mmd. spec: dict(layers=[(id,title,[comp...])], comps={id:(title,[ (port, strictlabel) ])}, ifaces=[(id,name,port)], sockets=[(id,port)], edges=[(req,prov,iface)], ldeps=[(a,b)])"""
import sys, importlib.util
Z='\u200b'
def build(spec, strict, zw=6):
    o=['%% style: mono','flowchart TB']
    ifl=[]; 
    for i,(iid,name,port) in enumerate(spec['ifaces']):
        o.append(f'  {iid}(({name}))')
    for lid,title,comps in spec['layers']:
        o.append(f'  subgraph {lid}["«layer» {title}"]')
        for c in comps:
            t,ports=spec['comps'][c]
            if strict and len(t)>0 and c in spec.get('mult',{}): t=t+'<br>'+spec['mult'][c]
            o.append(f'    subgraph {c}["{t}"]')
            for p,lab in ports:
                if strict: l=lab
                else: l=Z*spec.get('zw',{}).get(c,zw) if spec.get('zw',{}).get(c,zw) else ' '
                o.append(f'      {p}["{l}"]')
            o.append('    end')
        o.append('  end')
    for sid,_ in spec['sockets']:
        o.append(f'  {sid}[" "]')
    for iid,name,port in spec['ifaces']:
        o.append(f'  {iid} --- {port}')
    for a,b,n in spec['edges']:
        L=spec.get('len',{}).get((a,b),'-->')
        o.append(f'  {a} {L}|"(){n}"| {b}')
    for sid,p in spec['sockets']:
        o.append(f'  {p} --- {sid}')
    for a,b in spec['ldeps']:
        o.append(f'  {a} -.-> {b}')
    o.append('  class '+','.join(l[0] for l in spec['layers'])+' layer')
    o.append('  class '+','.join(spec['comps'])+' component')
    o.append('  class '+','.join(p for c in spec['comps'].values() for p,_ in c[1])+' port')
    if spec['ifaces']: o.append('  class '+','.join(i[0] for i in spec['ifaces'])+' iface')
    if spec['sockets']: o.append('  class '+','.join(s[0] for s in spec['sockets'])+' socket')
    return '\n'.join(o)+'\n'
if __name__=='__main__':
    sp=importlib.util.spec_from_file_location('s',sys.argv[1]); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    out=sys.argv[2]
    for strict,suf in ((False,'simplified'),(True,'strict')):
        open(f'{out}/{m.SLUG}-{suf}.mmd','w',encoding='utf-8').write(build(m.SPEC,strict))
