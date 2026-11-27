"""Complete rank-two state-Hankel kernels with charged original dyadic weights.

A nonsingular binary block of order R+2 gives an odd genuine zero direction
and a genuine row first failing exactly at R+1, within R+3 original prefixes.
"""
from pathlib import Path
from evidence_paths import output_path
from math import gcd
from functools import reduce
from itertools import combinations
import json
from sympy import Matrix
import hankel_banks as mb
al,ad,ker,ar=mb.al,mb.ad,mb.ker,mb.ar


def divisor(rows):
    k=len(rows);n=len(rows[0]);g=0
    for cols in combinations(range(n),k):
        g=gcd(g,int(Matrix([[row[c] for c in cols] for row in rows]).det()))
    return abs(g)


def case(z,H,T,R,p=3,beta=1):
    n=R+1;S=n+1
    Z=Matrix([[H[T+t+j][0] for t in range(S)] for j in range(S)])
    delta=int(Z.det())
    if delta%2==0:
        return None
    last=Matrix([H[T+S+j][0] for j in range(S)])
    cc=[int(t) for t in delta*Z.inv()*last]
    G=[-t for t in cc]+[delta]
    U=[int(t) for t in Z.adjugate()[:,n]]+[0]
    al.need(Z*Matrix(U[:-1])==Matrix([0]*n+[delta]),'exact nonzero innovation column')
    F=[a+b for a,b in zip(G,U)]
    rho=[2**(S-t) for t in range(S+1)]
    rows=lambda j:[tuple(r*x for x in H[T+t+j][1:3]) for t,r in enumerate(rho)]
    rr=rows(n);rawF=ker.mix(F,rr);rawG=ker.mix(G,rr);L=T+S+n
    al.need(G[-1]%2 and F[-1]%2,'both prescribed rows genuine odd')
    al.need(ker.val(rawG,z)==0 and ker.val(rawF,z)==2**L*delta,'actual exact first mismatch and zero direction')
    al.need(rawG[0]%2 and rawF[0]%2 and ar.v2(ker.val(rawF,z))==L,'exact dyadic content and precision')
    C=[[H[T+t+j][0] for t in range(S+1)] for j in range(n)]
    K=ad.saturated(C,S+1);al.need(len(K)==2,'complete rank-two integer kernel')
    aa=[rho[t]*H[T+t][1] for t in range(S+1)];ee=[ker.val(row,z) for row in rr]
    zeroK=ad.saturated(C+[[H[T+t+n][0] for t in range(S+1)]],S+1)
    al.need(len(zeroK)==1 and zeroK[0][-1]%2,'primitive genuine source-zero line')
    zeroRow=ker.mix(zeroK[0],rr);lam=abs(zeroRow[0]);al.need(lam%2,'odd source-zero image multiplier')
    eta=reduce(gcd,(sum(w[t]*H[T+t+n][0] for t in range(S+1)) for w in K),0)
    eta=abs(eta);al.need(eta%2,'odd complete evaluation quotient')
    augmented=C+[[H[T+t+n][0] for t in range(S+1)]]
    al.need(eta==divisor(augmented)//divisor(C),'exact determinant-divisor quotient')
    images=[ker.mix(w,rr) for w in K]
    index=abs(int(Matrix(images).det()))
    al.need(index==2**L*eta*lam,'complete two-coordinate image index')
    minimum=ad.search(K,rho,aa,ee,rr,z)
    zero=ad.search(zeroK,rho,aa)
    quality=ad.search(K,rho,aa,ee,rr,z,budget=2*minimum['price'])
    for rec in (minimum,quality):
        w=rec['weights']
        al.need(w[-1]%2,'exact genuine class')
        al.need(all(ker.val(ker.mix(w,rows(j)),z)==0 for j in range(n)),'all prescribed earlier zeros')
        al.need(ker.val(ker.mix(w,rr),z)!=0,'first failure at the prescribed shift')
        al.need(rec['precision']>=L,'full-span primitive precision')
    return dict(z=z,T=T,R=R,S=S,J=n,p=p,beta=beta,determinant=delta,
                constructed_nonzero=F,constructed_zero=G,raw_prices=[ad.lt.weight_price(w,rho) for w in (F,G)],
                evaluation_quotient=eta,zero_multiplier=lam,image_index=index,
                minimum=minimum,zero=zero,quality=quality)


if __name__=='__main__':
    out=[]
    for z,p,beta in ((28,3,1),(704,3,1),(63728128,3,1),(22,5,1),(4,3,-1),(2,3,1)):
        H=ker.generalized_history(z,1000,p,beta,False)
        for R in range(4):
            found=0
            for T in range(70):
                r=case(z,H,T,R,p,beta)
                if r is None:
                    continue
                out.append(r);found+=1
                print(json.dumps({k:r[k] for k in ('z','T','R','S','J','p','beta','evaluation_quotient','zero_multiplier')} |
                                 {n:{k:r[n].get(k) for k in ('verdict','price','Q','precision','nodes')}
                                  for n in ('minimum','zero','quality')},default=str),flush=True)
                if found==3:
                    break
    output_path(Path(__file__).stem + '.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
