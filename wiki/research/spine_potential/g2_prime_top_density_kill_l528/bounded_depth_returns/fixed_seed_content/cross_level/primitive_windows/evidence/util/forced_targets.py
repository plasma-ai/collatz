"""Exact first failure after simultaneous source cancellation.

The chosen normalized value is exposed. Its full content and both primitive
coordinates are checked, so a small source circuit is not counted as gain.
"""
from pathlib import Path
from evidence_paths import output_path
from math import gcd
import json
from sympy import Matrix
import repeated_words as rs
al,ad,ker,ar,pm=rs.al,rs.ad,rs.ker,rs.ar,rs.pm


def check(z,H,T,n,rec,p=3,beta=1):
    # rec was constructed with n+1 imposed rows. Do not divide its raw gcd.
    S=rec['S'];rho=[2**(S-t) for t in range(S+1)];D=Matrix(rec['period_matrix'])
    delta=rec['delta'];G=rec['unnormalized'];circuits=[]
    for u,v in zip(rec['U'],rec['V']):
        w=[0]*(S+1);w[u]=H[T+v][1]//H[T+u][1];w[v]=-2**(v-u);circuits.append(w)
    target=Matrix([int(j==n) for j in range(n+1)])
    coeff=[int(v) for v in delta*D.inv()*target]
    U=[sum(c*K[t] for c,K in zip(coeff,circuits)) for t in range(S+1)]
    rr=lambda j:[tuple(rho[t]*a for a in H[T+t+j][1:3]) for t in range(S+1)]
    L=T+S+n;aL=H[L][1]
    al.need(ker.mix(U,rr(n))==(0,delta*2**L),'source-null unit target is a constant pair')
    al.need(ker.mix(G,rr(n))==(delta*aL,-delta*aL*z),'complete original source root at first failure')
    out=[]
    nearest=(aL*z//2**L)|1
    for m in sorted(set((1,3,5,p,p*p,max(1,nearest),aL))):
        w=[g+m*u for g,u in zip(G,U)]
        F=ker.mix(w,rr(n));h=gcd(aL,m);g=gcd(*F)
        expected=(delta*aL,delta*(m*2**L-aL*z))
        al.need(F==expected and g==abs(delta)*h,'entire content is scalar determinant times exact p-primary target factor')
        al.need(all(ker.val(ker.mix(w,rr(j)),z)==0 for j in range(n)),'every prescribed earlier zero')
        al.need(ker.val(F,z)==delta*m*2**L and ar.v2(ker.val(F,z)//g)==L,
                'exact genuine first failure and primitive precision')
        primitive=tuple((1 if delta>0 else -1)*v//g for v in F)
        al.need(primitive==(aL//h,2**L*(m//h)-(aL//h)*z),'both primitive coordinates')
        out.append(dict(m=m,price=sum(r*abs(v) for r,v in zip(rho,w)),content=g,
                        primitive=primitive,Q=ar.Qfrac(F,z)))
    return dict(z=z,T=T,n=n,p=p,beta=beta,S=S,L=L,delta=delta,source=aL,targets=out)


def main():
    records=[]
    for z,p,beta in ((28,3,1),(704,3,1),(63728128,3,1),(22,5,1),(4,3,-1)):
        H=ker.generalized_history(z,2000,p,beta,False)
        for n in (1,2,3):
            count=0
            for T in range(100):
                rec=rs.construct(z,H,T,n+1,p,beta)
                if rec is not None:
                    r=check(z,H,T,n,rec,p,beta);records.append(r);count+=1
                    if count==2:
                        break
    output_path(Path(__file__).stem + '.json').write_text(json.dumps(records,indent=2,default=str)+'\n')
    for r in records:
        print(json.dumps(dict(**{k:r[k] for k in ('z','T','n','p','beta','S','L')},
                              targets=[dict(m=t['m'],price=t['price'],Q=t['Q']) for t in r['targets']]),default=str),flush=True)
    print('banks',len(records),'full_target_checks',sum(len(r['targets']) for r in records),flush=True)


if __name__=='__main__':
    main()
