"""Complete all-scalar direction prices in the same adaptive kernel.

The target primitive direction is supplied by paid_completion. Its linear
determinant equation is added to the full original constraints. Enumerating
that saturated integer kernel permits every output scalar and all zero-image
directions; no particular Bezout representation is assumed optimal.
"""
from pathlib import Path
from evidence_paths import output_path
import json
import linear_exits as al
import adaptive_kernels as ad
ker,ar=al.ker,al.ar


def test(z,R,N,square,target):
    H=ker.generalized_history(z,1500,3,1,False)
    seen=set(); end=len(H)
    for t,(y,*_) in enumerate(H):
        if y in seen:
            end=t;break
        seen.add(y)
    bank=[e for e in ker.generalized_exits(z,H) if e['T']+40<end][:N]
    al.need(len(bank)==N,'same adaptive bank')
    if square:
        ns=[e['a']*z+e['b'] for e in bank]
        C=[[n*n for n in ns],[e['a']*n for e,n in zip(bank,ns)]]
        rr=lambda j:ker.rows(z,bank,H,j)
        aa=[e['a']**2 for e in bank]
        rho=[sum(map(abs,ker.coeff(e,z))) for e in bank]
    else:
        C=[];rr=lambda j:al.rows(bank,H,j)
        aa=[e['a'] for e in bank]
        rho=[sum(map(abs,al.coeff(e))) for e in bank]
    C += [[ker.val(F,z) for F in rr(j)] for j in range(1,R+1)]
    K=ad.saturated(C,N);J=R+1
    while not any(ker.val(ker.mix(w,rr(J)),z) for w in K):
        J+=1
        al.need(J<R+20,'same finite first failure')
    RR=rr(J); a,b=target
    C += [[u*b-v*a for u,v in RR]]
    K=ad.saturated(C,N)
    ee=[ker.val(F,z) for F in RR]
    rec=ad.search(K,rho,aa,ee,RR,z)
    if 'row' in rec:
        u,v=rec['row'];al.need(u*b-v*a==0,'complete output direction retained')
        al.need(rec['Q']==ar.Qfrac(target,z),'content scale-invariance checked')
        for j in range(J):
            al.need(ker.val(ker.mix(rec['weights'],rr(j)),z)==0,'all delayed zeros retained')
    rec.update(z=z,R=R,N=N,J=J,square=square,target=target)
    return rec


if __name__=='__main__':
    data=json.loads(output_path('paid_completion.json').read_text())
    out=[]
    for row in data:
        seen=set()
        for choice in ('cheapest_zero','least_image'):
            target=tuple(row[choice]['primitive'])
            if target in seen:
                continue
            seen.add(target)
            rec=test(row['z'],row['R'],row['N'],row['square'],target)
            rec['displayed_construction_price']=row[choice]['price']
            out.append(rec)
    output_path(Path(__file__).stem + '.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    for r in out:
        print(json.dumps({k:r.get(k) for k in ('z','R','N','square','target','verdict','rank','nodes',
                                               'price','Q','displayed_construction_price')},default=str))
