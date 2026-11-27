"""Actual shifted source-null circuits, without importing aligned-clock bounds."""
from pathlib import Path
from evidence_paths import output_path
from itertools import combinations,product
from math import gcd
from functools import reduce
import json
from sympy import Matrix
import prefix_module as pm
import hankel_banks as mb
al,ad,ker,ar=pm.al,pm.ad,pm.ker,pm.ar


def analyze(z,H,T,n,S=None,p=3,beta=1,construct=True):
    S=2*n if S is None else S;rho=[2**(S-t) for t in range(S+1)]
    local=[pm.local_rows(H,T,S,j) for j in range(n)]
    A=[[rho[t]*local[j][t][0] for t in range(S+1)] for j in range(n)]
    C=[[H[T+t+j][0] for t in range(S+1)] for j in range(n)]
    K=ad.saturated(A,S+1)
    periods=[[ad.dot(w,row) for w in K] for row in C]
    rank,piv=mb.binary_rank(periods)
    arank=int(Matrix(A).rank());prank=int(Matrix(periods).rank()) if K else 0
    rec=dict(z=z,T=T,n=n,S=S,p=p,beta=beta,source_rank=arank,
             source_kernel_rank=len(K),period_rank=prank,binary_period_rank=rank)
    al.need(all(w[-1]%2==0 for w in K),'source-null circuits preserve the odd last-coordinate class')
    # Check actual source cancellation and independence of the current seed.
    for i,w in enumerate(K):
        for j in range(n):
            source=ad.dot(w,A[j]);local_const=sum(rho[t]*w[t]*local[j][t][1] for t in range(S+1))
            al.need(source==0 and local_const==2**(S+j)*periods[j][i],
                    'complete period row independent of the current y')
    if rank<n or not construct:
        return rec
    D=Matrix([[row[i] for i in piv] for row in periods]);delta=int(D.det());al.need(delta%2,'odd period image minor')
    b=Matrix([H[T+S+j][0] for j in range(n)])
    coeff=[int(v) for v in delta*D.inv()*b]
    v=[-sum(c*K[i][t] for c,i in zip(coeff,piv)) for t in range(S+1)];v[S]+=delta
    g=reduce(gcd,v,0);al.need(g%2,'odd genuine removable coefficient factor');v=[x//g for x in v]
    aa=[rho[t]*H[T+t][1] for t in range(S+1)]
    rows=lambda j:[tuple(rho[t]*x for x in H[T+t+j][1:3]) for t in range(S+1)]
    al.need(v[S]%2 and ad.dot(v,aa)%2,'genuine source after actual preconditioning')
    al.need(all(ad.dot(v,row)==0 for row in C),'all complete original delayed rows')
    J=n
    while J<n+40 and ker.val(ker.mix(v,rows(J)),z)==0:
        J+=1
    rec.update(delta=delta,weights=v,price=sum(r*abs(x) for r,x in zip(rho,v)),
               circuit_prices=[sum(r*abs(x) for r,x in zip(rho,K[i])) for i in piv],
               period_matrix=D.tolist())
    if J==n+40:
        rec['verdict']='no_failure_in_finite_horizon'
    else:
        F=ker.mix(v,rows(J));gg=gcd(*F)
        rec.update(verdict='nonzero',J=J,row=F,content=gg,Q=ar.Qfrac(F,z),
                   precision=ar.v2(ker.val(F,z)//gg))
        al.need(rec['precision']>=T+S+J,'all original dyadic payments retained')
    return rec


def realizer(bits,p=3,beta=1):
    r=0
    for t,b in enumerate(bits):
        v=r
        for _ in range(t):
            v=p*v//2 if v%2==0 else (v+beta)//2
        if v%2!=b:
            r+=2**t
    k=1
    if p==5 and beta==1:
        while (r+k*2**len(bits))%3!=1:
            k+=1
    return r+k*2**len(bits)


def main():
    survey=[]
    for p in (3,5):
        for n in (1,2,3):
            L=3*n-1;counts={};examples={}
            for bits in product(range(2),repeat=L):
                z=realizer(bits,p);H=ker.generalized_history(z,100,p,1,False)
                al.need([row[0]%2 for row in H[:L]]==list(bits),'exact original-integer word realizer')
                r=analyze(z,H,0,n,p=p,construct=False)
                key=(r['source_rank'],r['period_rank'],r['binary_period_rank'])
                counts[key]=counts.get(key,0)+1;examples.setdefault(key,(bits,z))
            survey.append(dict(p=p,n=n,counts=[dict(ranks=k,count=v,example=examples[k]) for k,v in counts.items()]))
    cases=[]
    for z,p,beta in ((28,3,1),(704,3,1),(63728128,3,1),(22,5,1),(4,3,-1)):
        H=ker.generalized_history(z,1000,p,beta,False)
        for n in (1,2,3,4):
            found=0
            for T in range(50):
                r=analyze(z,H,T,n,p=p,beta=beta)
                if r['binary_period_rank']==n:
                    cases.append(r);found+=1
                    if found==3:
                        break
    out=dict(survey=survey,cases=cases)
    output_path(Path(__file__).stem + '.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps(survey,default=str),flush=True)
    for r in cases:
        print(json.dumps({k:r.get(k) for k in ('z','T','p','beta','n','S','source_rank','period_rank',
                                               'binary_period_rank','delta','price','J','Q','verdict')},default=str),flush=True)


if __name__=='__main__':
    main()
