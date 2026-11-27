"""Full weighted kernels at the first logarithmic-window source period bank."""
from pathlib import Path
from evidence_paths import output_path
import json
import height_windows as hw
import repeated_words as rs
al,ad,ker,ar,pm=rs.al,rs.ad,rs.ker,rs.ar,rs.pm


def case(z,T,n):
    H=ker.generalized_history(z,2000,3,1,False);y=H[T][0]
    scan=hw.scan(y,n)
    if scan['verdict']!='full_odd_period_image':
        return dict(z=z,T=T,n=n,scan=scan)
    U,V=zip(*scan['pairs']);S=scan['S'];rho=[2**(S-t) for t in range(S+1)]
    explicit=rs.construct(z,H,T,n,offsets=V,early=U)
    al.need(explicit is not None,'same actual integer bank as local occurrence test')
    C=[[H[T+t+j][0] for t in range(S+1)] for j in range(n)]
    K=ad.saturated(C,S+1)
    rr=lambda j:[tuple(rho[t]*v for v in H[T+t+j][1:3]) for t in range(S+1)]
    J=n
    while J<n+40 and not any(ker.val(ker.mix(w,rr(J)),z) for w in K):
        J+=1
    if J==n+40:
        return dict(z=z,T=T,n=n,scan=scan,explicit=explicit,verdict='full_bank_zero_in_finite_horizon')
    rows=rr(J);aa=[rho[t]*H[T+t][1] for t in range(S+1)]
    ev=[ker.val(F,z) for F in rows]
    mn=ad.search(K,rho,aa,ev,rows,z,cap=2000)
    zk=ad.saturated(C+[[H[T+t+J][0] for t in range(S+1)]],S+1)
    zero=ad.search(zk,rho,aa,cap=2000) if zk else dict(verdict='empty_kernel')
    out=dict(z=z,T=T,y=y,n=n,S=S,J=J,rank=len(K),scan=scan,explicit=explicit,
             minimum=mn,zero=zero,verdict='finite_first_failure')
    if 'weights' in mn:
        out['quality']=ad.search(K,rho,aa,ev,rows,z,budget=2*mn['price'],cap=2000)
    for kind in ('minimum','quality'):
        r=out.get(kind,{})
        if 'weights' in r:
            w=r['weights'];raw=[a*b for a,b in zip(rho,w)]
            al.need(ad.dot(w,aa)%2 and all(ker.val(ker.mix(w,rr(j)),z)==0 for j in range(J)),
                    'full prescribed zero rows and original odd source')
            al.need(ker.val(ker.mix(w,rows),z)!=0,'actual nonzero direction')
            r['pullback']=pm.content_check(z,H,T,raw,J)
    return out


def main():
    rows=[]
    for z,T in ((28,5),(28,23),(704,69),(63728128,233)):
        for n in (1,2,3):
            r=case(z,T,n);rows.append(r)
            print(json.dumps(dict(**{k:r.get(k) for k in ('z','T','n','S','J','rank','verdict')},
                                  minimum=r.get('minimum'),zero=r.get('zero'),quality=r.get('quality')),default=str),flush=True)
    output_path(Path(__file__).stem + '.json').write_text(json.dumps(rows,indent=2,default=str)+'\n')


if __name__=='__main__':
    main()
