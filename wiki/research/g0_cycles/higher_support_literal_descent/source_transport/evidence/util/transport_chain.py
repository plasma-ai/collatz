"""Test admission after correlated transport steps, without intermediate guards."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

from fold_checks import check, phases, primitive, canon, carry, parity
from literal import compositions
from gap_transport import shift

HERE=Path(__file__).resolve().parent


def trace(w,m=3,b=1):
    K,A=len(w),sum(w);D=2**A-m**K
    C=carry(parity(w),m);g=gcd(abs(D),abs(b*C))
    ts=[m**(K-1-j)*2**sum(w[:j]) for j in range(K)]
    H=[0]*K;v=w;seen={canon(w)};steps=[]
    source=phases(w,m,b);lastmax=max(source)
    while True:
        if max(v)>=3:ss=tuple(int(e>=2) for e in v);mode='parity'
        else:ss=shift(v);mode='gap'
        u=tuple(e+ss[(j+1)%K]-ss[j] for j,e in enumerate(v))
        if canon(u)==canon(v):break
        check(canon(u) not in seen,'transport chain is acyclic up to rotation')
        seen.add(canon(u));H=[h+s for h,s in zip(H,ss)]
        check(u==tuple(e+H[(j+1)%K]-H[j] for j,e in enumerate(w)), 'cumulative literal exponents')
        Cu=carry(parity(u),m)
        R=sum(t*(2**h-1) for t,h in zip(ts,H))
        check(2**H[0]*Cu==C+R,'complete correlated defect')
        ys=phases(u,m,b)
        for j,e in enumerate(u):check(2**e*ys[(j+1)%K]==m*ys[j]+b,'all rows and seam')
        if m==3 and b>0 and 3**K<2**A<4**K:
            check(max(ys)<lastmax,'proved maximum descent at every changed step')
        steps.append(dict(mode=mode,word=u,H=H.copy(),R=R,full_zero=R%abs(D)==0,
                          Q=ys[0].denominator,admitted=ys[0].denominator==1,
                          source_conductor_transfer=source[0].denominator%ys[0].denominator==0,
                          max=str(max(ys)),lower=max(ys)<max(source)))
        v=u;lastmax=max(ys)
    return dict(w=w,m=m,b=b,D=D,C=C,source_Q=source[0].denominator,
                source_max=str(max(source)),steps=steps,terminal=v)


def theorem_check(w):
    K,A=len(w),sum(w);D=2**A-3**K;xs=phases(w)
    for mode in ('parity','gap'):
        if mode=='gap' and not all(e in (1,2) for e in w):continue
        ss=tuple(int(e>=2) for e in w) if mode=='parity' else shift(w)
        u=tuple(e+ss[(j+1)%K]-ss[j] for j,e in enumerate(w));ys=phases(u)
        h=[]
        for j in range(K):
            ww=w[j:]+w[:j];dd=ss[j:]+ss[:j]
            U=sum(3**(K-1-r)*2**sum(ww[:r])*dd[r] for r in range(K))
            h.append(F(U,D))
        for j,e in enumerate(w):
            check(2**e*h[(j+1)%K]==3*h[j]+ss[j],'inhomogeneous return')
            check(ys[j]==(xs[j]+h[j])/2**ss[j],'source-derived target formula')
            if mode=='parity':
                check(h[j]<=(xs[j]+1)/2,'parity transport supersolution')
                if max(w)>=3:check(h[j]<(xs[j]+1)/2,'strict parity supersolution')
                # Exact source-boundary expression, no unrelated source copies.
                ww=w[j:]+w[:j];dd=ss[j:]+ss[:j];xx=xs[j:]+xs[:j]
                B=(2**A*dd[-1]-3**K*dd[0])*xx[0]
                B+=sum(3**(K-r)*2**sum(ww[:r])*(dd[r-1]-dd[r])*xx[r] for r in range(1,K))
                check(h[j]==B/D,'incident source-boundary certificate')
            else:
                check(h[j]+F(ss[j],3)<=(xs[j]-1)/3,'gap transport supersolution')
                if any(w[t]==w[(t+1)%K]==1 for t in range(K)):
                    check(h[j]+F(ss[j],3)<(xs[j]-1)/3,'strict gap supersolution')
        if mode=='parity' and max(w)<=2:
            check(ys==xs[1:]+xs[:1],'gap at most two gives only source rotation')
        if mode=='gap' and all(not(w[j]==w[(j+1)%K]==1) for j in range(K)):
            check(ys==xs[-1:]+xs[:-1],'isolated one-gaps give only source rotation')


def main():
    counts=dict(sources=0,proper_native_sources=0,changed_steps=0,
                source_admission_repairs=0,full_zero_sources=0,full_zero_steps=0)
    witnesses={}
    for K in range(2,11):
        for A in range(K,2*K):
            if gcd(A,K)!=1 or 2**A<=3**K:continue
            for w in compositions(A,K):
                if canon(w)!=w:continue
                counts['sources']+=1
                theorem_check(w)
                D=2**A-3**K;C=carry(parity(w));b=D//gcd(D,C)
                if b<D:counts['proper_native_sources']+=1
                r=trace(w,3,b);steps=r['steps'];counts['changed_steps']+=len(steps)
                full=[s for s in steps if s['full_zero']]
                counts['full_zero_steps']+=len(full);counts['full_zero_sources']+=bool(full)
                if full and 'full_zero' not in witnesses:witnesses['full_zero']=r
                if steps and not steps[0]['admitted'] and any(s['admitted'] for s in steps[1:]):
                    counts['source_admission_repairs']+=1
                    if len([k for k in witnesses if k.startswith('repair')])<6:
                        witnesses['repair_'+str(counts['source_admission_repairs'])]=r
    specs=[('retained',(1,)*12+(2,3,7),3,1),
           ('eight',(1,1,3,1,1,2,1,3),3,233),
           ('minus5',(1,2),3,-1),('minus17',(1,1,1,2,1,1,4),3,-1),
           ('five13',(1,1,5),5,1),('five17',(1,3,3),5,1),('fiveleast',(1,4),5,1),
           ('negative5',(1,2),3,1),('negative17',(1,1,1,2,1,1,4),3,1),
           ('offset59raw',(1,1,1,3,1,3),3,59),
           ('offset59least',(1,2,1,2,1,3),3,59),
           ('offset59eleven',(1,3,2,1,1,2,5,1,1,4,7),3,59)]
    controls=[dict(name=name,**trace(w,m,b)) for name,w,m,b in specs]
    out=dict(counts=counts,witnesses=witnesses,controls=controls)
    return out
