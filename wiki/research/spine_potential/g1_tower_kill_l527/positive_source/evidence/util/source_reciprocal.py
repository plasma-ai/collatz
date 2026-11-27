"""Full-content and degree-release test for same-source reciprocal powers."""
from fractions import Fraction as Q
from math import comb, gcd, lcm
from pathlib import Path
import json
from source_moments import CHECKER, OUTPUT, orbit_nodes, val, check


def convolution(a,b,N):
    return [sum((a[i]*b[k-i] for i in range(k+1)),Q(0)) for k in range(N+1)]


records=[]
for seed,p,eta in [(7,3,1),(27,3,1),(97,3,1),(63728127,3,1),(5,3,-1),(7,5,1),(1,3,1)]:
    Y=(p-2)*seed+eta
    N=32
    rows=orbit_nodes(seed,100,p,eta)
    f=[Q(0)]*(N+1)
    for s,e,c in rows:
        if s<=N:
            f[s]+=eta*c
    A=f.copy(); A[0]+=Y
    k=val(A[0],2)
    check(A[0]!=0 and k>=1,'nonzero original Newton face')
    check(all(not A[j] or val(A[j],2)+j>=k for j in range(N+1)), 'all actual source coefficients remain above first Newton face')
    h=[Q(0)]*(N+1); h[0]=1/A[0]
    for j in range(1,N+1):
        h[j]=-sum((A[i]*h[j-i] for i in range(1,j+1)),Q(0))/A[0]
    powers=[[Q(1)]+[Q(0)]*N,h]
    for ell in range(2,5):
        powers.append(convolution(powers[-1],h,N))
    for ell in range(1,5):
        check(all(not v or val(v,2)+j>=-ell*k for j,v in enumerate(powers[ell])), 'every reciprocal power pays its Newton valuation')
    for n in range(N+1):
        theta=Q(2,p)
        hs=[sum((v*theta**j for j,v in enumerate(row[:n+1])),Q(0)) for row in powers]
        for r in range(1,5):
            coeff=[sum((Q(comb(r,ell)*comb(ell,j))*(-Y)**(ell-j)*hs[ell] for ell in range(j,r+1)),Q(0)) for j in range(r+1)]
            while len(coeff)>1 and coeff[-1]==0:
                coeff.pop()
            degree=len(coeff)-1
            L=lcm(*(v.denominator for v in coeff))
            P=[int(v*L) for v in coeff]
            content=gcd(*P)
            P=[v//content for v in P]
            value=sum(v*Y**j for j,v in enumerate(P))
            check(value==Q(L,content) and value!=0,'constant source value survives clearing and full content')
            order=val(value,2)
            check(order<=k*degree,'actual degree, including release, pays primitive precision')
            records.append(dict(seed=seed,multiplier=p,sign=eta,n=n,r=r,degree=degree,source_face=k,primitive_order=order,image=[str(v) for v in P]))
    print('source',seed,p,eta,'k',k,'PASS',flush=True)
(OUTPUT / (Path(__file__).stem + '.json')).write_text(json.dumps(records,indent=2)+'\n')
print('PASS:',len(records),'full-content reciprocal sections; degree drops',sum(r['degree']<r['r'] for r in records))

if __name__ == '__main__':
    raise SystemExit(CHECKER.finish())
