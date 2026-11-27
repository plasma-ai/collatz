"""Full original-price delayed kernels built from disjoint shallow-pd digits."""
from pathlib import Path
from evidence_paths import output_path
from math import gcd
import json
import digit_roots as dg
al,ad,ker,ar=dg.al,dg.ad,dg.ker,dg.ar


def test(z,R,include_carries=False):
    H=ker.generalized_history(z,1800,3,1,False)
    seen=set();end=len(H)
    for t,(y,*_) in enumerate(H):
        if y in seen:
            end=t;break
        seen.add(y)
    al.need(any(y==2 for y,*_ in H),'certified eventual main-map cycle')
    suffix=-10**9;pds=[]
    for t in range(len(H)-1,-1,-1):
        e=ar.v2(H[t][0]);score=3*e-2*t;suffix=max(suffix,score)
        if score==suffix and 1<=e<=3 and t<end-30:
            pds.append(t)
    pds.sort();banks=[];last=-1
    for T in pds:
        if T<=last:
            continue
        d=dg.construct(z,H,T);d['T']=T;banks.append(d);last=T+d['h']
        if len(banks)>=R+4:
            break
    n=len(banks);start=banks[0]['T'];end=max(d['T']+d['h'] for d in banks)
    roots=[]
    for d in banks:
        for raw in (d['K'] if include_carries else [d['root']]):
            root=[0]*(end-start+1)
            root[d['T']-start:d['T']-start+d['h']+1]=raw;roots.append(root)
    n=len(roots)
    rows=lambda j:[tuple(r[1:3]) for r in H[start+j:end+j+1]]
    C=[[ker.val(ker.mix(w,rows(j)),z) for w in roots] for j in range(1,R+1)]
    weights=ad.saturated(C,n)
    K=[tuple(sum(c*w[t] for c,w in zip(v,roots)) for t in range(end-start+1)) for v in weights]
    aa=[r[1] for r in H[start:end+1]]
    J=R+1
    while not any(ker.val(ker.mix(w,rows(J)),z) for w in K):
        J+=1;al.need(J<R+40,'finite first-failure horizon')
    RR=rows(J);ee=[ker.val(F,z) for F in RR]
    cap=5000 if include_carries else 20000
    q=ad.search(K,[1]*len(aa),aa,ee,RR,z,cap=cap)
    out=dict(z=z,R=R,J=J,include_carries=include_carries,times=[d['T'] for d in banks],
             root_prices=[sum(map(abs,w)) for w in roots],span=end-start,minimum=q)
    if 'weights' in q:
        out['quality']=ad.search(K,[1]*len(aa),aa,ee,RR,z,budget=2*q['price'],cap=cap)
    for rec in (q,out.get('quality',{})):
        if 'weights' not in rec:
            continue
        w=rec['weights'];F=ker.mix(w,RR)
        for j in range(J):
            al.need(ker.val(ker.mix(w,rows(j)),z)==0,'all earlier zeros')
        al.need(ker.mix(w,rows(0))[0]%2,'odd genuine source root')
        al.need(F[0]%2 and gcd(*F)%2,'odd full content at actual first failure')
        al.need(ar.v2(ker.val(F,z))>=start+J,'full pulled-back precision')
    return out


if __name__=='__main__':
    out=[test(z,R) for z in (28,704,63728128) for R in (1,2)]
    out += [test(28,R,True) for R in (1,2)]
    output_path(Path(__file__).stem + '.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    for r in out:
        print(json.dumps({k:v for k,v in r.items() if k not in ('minimum','quality')} |
                         {n:{k:r[n].get(k) for k in ('verdict','price','Q','nodes','rank')}
                          for n in ('minimum','quality') if n in r},default=str))
