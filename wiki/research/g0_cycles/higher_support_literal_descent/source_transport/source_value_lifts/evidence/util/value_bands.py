"""Actual-value dyadic upper bands and exact integer-forcing transport.
All controls are literal cycles; sign-normalize negative controls and retain
the resulting forcing sign. No assertion of ordinary transfer is assumed.
"""
from fractions import Fraction as F
from pathlib import Path
from math import gcd
import json

from span_search import cd, phases, canon, ck

HERE=Path(__file__).resolve().parents[1] / "output"
HERE.mkdir(parents=True, exist_ok=True)


def ceil_log2(q):
    h=0
    while F(2)**h<q:
        h+=1
    while F(2)**(h-1)>=q:
        h-=1
    return h


def band_step(w,m,b):
    xs=phases(w,m,b)
    ck(min(xs)>0,'positive source for upper-band construction')
    M=max(xs)
    H=[ceil_log2(x/M) for x in xs]
    ck(max(H)==0,'anchored dyadic heights')
    v=tuple(w[i]+H[(i+1)%len(w)]-H[i] for i in range(len(w)))
    ck(min(v)>=1,'target exponent positivity')
    ys=phases(v,m,b)
    a=[F(2)**h*y/x for h,y,x in zip(H,ys,xs)]
    z=[F(2)**h*y-x for h,y,x in zip(H,ys,xs)]
    for i,e in enumerate(w):
        j=(i+1)%len(w)
        ck(2**e*z[j]-m*z[i]==b*(F(2)**H[i]-1),'integer forcing operator equation')
        ck(2**e*xs[j]*a[j]-m*xs[i]*a[i]==b*F(2)**H[i], 'relative positive-kernel equation')
    C,D=cd(w,m)
    Cv,_=cd(v,m)
    s=0
    R=F(0)
    for i,e in enumerate(w):
        R+=m**(len(w)-1-i)*2**s*(F(2)**H[i]-1)
        s+=e
    ck(F(2)**H[0]*Cv==C+R,'whole forcing defect')
    if b>0:
        ck(D>0,'positive offset and source imply positive determinant')
        ck(all(min(F(2)**h for h in H)<=x<=1 for x in a),'positive inverse bounds')
        ck((max(ys)<M)==(len(set(H))>1),'strict upper-band maximum descent')
        if m==3 and min(xs)>=b:
            ck(set(v)<={1,2},'unit-size forcing yields only exponents one and two')
    hmin=min(H)
    Z=[F(2)**(h-hmin)*y-x for h,y,x in zip(H,ys,xs)]
    # Shift heights to be nonnegative. This changes the forcing solution,
    # not the target word; exact row checks retain that distinction.
    for i,e in enumerate(w):
        j=(i+1)%len(w)
        ck(2**e*Z[j]-m*Z[i]==b*(F(2)**(H[i]-hmin)-1),'nonnegative-height forcing')
    if all(x.denominator==1 for x in xs):
        ck(all(x.denominator==1 for x in Z)==all(y.denominator==1 for y in ys),
           'integer forcing solution equivalent to target admission')
    return dict(source=w,target=v,m=m,b=b,D=D,C=C,target_C=Cv,
                source_phases=list(map(str,xs)),target_phases=list(map(str,ys)),
                source_max=str(M),target_max=str(max(ys)),H=H,relative=list(map(str,a)),
                full_defect=str(R),native_defect_zero=(b*R).numerator%abs(D)==0,
                full_D_zero=R.numerator%abs(D)==0,
                source_Q=xs[0].denominator,target_Q=ys[0].denominator,
                lower=max(ys)<M,changed=canon(w)!=canon(v),Z=list(map(str,Z)))


def main():
    controls=[
        ('retained',(1,)*12+(2,3,7),3,1),
        ('offset59',(1,2,1,2,1,3),3,59),
        ('c281',(5,1,2,3),3,281),
        ('c233',(1,2,1,2,1,2,2,2),3,233),
        ('minus5',(1,2),3,-1),
        ('minus17',(1,1,1,2,1,1,4),3,-1),
        ('five13',(1,1,5),5,1),
        ('five17',(1,3,3),5,1),
        ('unit_trivial',(2,),3,1),
    ]
    out={}
    for name,w,m,b in controls:
        seq=[]
        seen={canon(w)}
        for step in range(100):
            r=band_step(w,m,b)
            seq.append(r)
            if not r['changed']:
                break
            w=tuple(r['target'])
            if canon(w) in seen:
                break
            seen.add(canon(w))
        else:
            raise ArithmeticError('unexpected nontermination in declared bounded control test')
        out[name]=seq
        print(name,[(r['H'],r['target_Q'],r['target_max'],r['lower']) for r in seq],flush=True)
    # Negative 3x+1 controls are exactly the negatives of the minus controls.
    for w in ((1,2),(1,1,1,2,1,1,4)):
        ck(phases(w,3,1)==[-x for x in phases(w,3,-1)],'negative-control conjugacy')
    ck(out['offset59'][0]['source_Q']==1 and out['offset59'][0]['target_Q']!=1,
       'ordinary native upper-band admission counterexample')
    ck(out['five13'][0]['source_Q']==1 and out['five13'][0]['target_Q']!=1,
       'positive unit-forcing multiplier-five admission counterexample')
    census=dict(words=0,changed_steps=0,max_steps=0)
    def compositions(A,K):
        if K==1:
            yield (A,)
        else:
            for e in range(1,A-K+2):
                for tail in compositions(A-e,K-1):
                    yield (e,)+tail
    for K in range(2,9):
        for A in range(K,2*K):
            if 2**A<=3**K:
                continue
            balanced=canon(tuple(((j+1)*A)//K-(j*A)//K for j in range(K)))
            for w0 in compositions(A,K):
                if canon(w0)!=w0:
                    continue
                census['words']+=1
                w=w0
                steps=0
                seen={w}
                while True:
                    r=band_step(w,3,1)
                    if not r['changed']:
                        break
                    steps+=1
                    w=canon(tuple(r['target']))
                    ck(w not in seen,'strict descent prevents cyclic repetition')
                    seen.add(w)
                ck(canon(w)==balanced,'upper-band endpoint is balanced')
                census['changed_steps']+=steps
                census['max_steps']=max(census['max_steps'],steps)
    out['positive_census']=census
    print('positive census',census,flush=True)
    (HERE/'value_bands.json').write_text(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
