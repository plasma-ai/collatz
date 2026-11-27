"""Finite perturbations of the periodic spanning obstruction.

Each mutated long word is realized once at a native positive original; all
listed horizons use that same original. LLL gives certificates/upper bounds,
not exact short-span dimensions or an infinite-source estimate.
"""
from pathlib import Path
from math import gcd, log2
import json
import random
import sys
import time

from flint import fmpz_mat

HERE = Path(__file__).resolve().parents[1] / "output"
from common import realized,require


def assess(word,ys,N,R,k):
    started=time.monotonic()
    H=fmpz_mat([[word[r+i] for i in range(k)] for r in range(R+1)])
    T,U=H.hnf(transform=True)
    require(T==U*H,'HNF transform')
    basis=fmpz_mat([[int(U[r,j]) for j in range(R+1)] for r in range(R+1)
                    if all(T[r,j]==0 for j in range(k))]).lll()
    require(basis*H==fmpz_mat(basis.nrows(),k),'exact annihilation')
    require(basis.rank()==basis.nrows(),'independent spanning rows')
    threshold=4**k
    cheap=[]
    robust=[]
    useful=[]
    max_norm=0
    p,q=243,128
    weights=[p**r*q**(R-r) for r in range(R+1)]
    for row in basis.tolist():
        row=list(map(int,row))
        mass=sum(map(abs,row))
        max_norm=max(max_norm,mass)
        phi=sum(v*ys[r] for r,v in enumerate(row))
        require(phi%q**k==0,'same-source integer divisor')
        if mass>threshold:
            continue
        cheap.append(row)
        alpha=sum(v*w for v,w in zip(row,weights))
        # Strong criterion valid for every positive y>=1 realizing the word.
        certified=p**k*abs(alpha)>q**(R+k)*mass
        if certified:robust.append((mass,row,alpha,phi))
        if phi:useful.append((mass,row,alpha,phi))
    chosen=min(robust or useful,default=None)
    cert=None
    if chosen:
        mass,row,alpha,phi=chosen
        price=sum(abs(v)*ys[r] for r,v in enumerate(row))
        carry=sum(row[r]*(q**r*ys[r]-p**r*ys[0])*q**(R-r) for r in range(R+1))
        ao,bo=115*alpha,251*alpha+36*carry
        refund=gcd(ao,bo)
        require(ao*N+bo==36*q**R*phi,'complete original pair')
        require(refund>0,'nonzero form content')
        v=(ao*N+bo)//refund
        cert=dict(row=row,mass=mass,robust_for_y_ge_1=bool(robust),
                  alpha=alpha,phi=phi,full_pair=[ao,bo],full_gcd=refund,
                  primitive_pair=[ao//refund,bo//refund],primitive_value=v,
                  primitive_v2=(abs(v)&-abs(v)).bit_length()-1,
                  log2_raw_price_over_qk=log2(price)-7*k)
    return dict(R=R,k=k,dimension=basis.nrows(),max_lll_l1=max_norm,
                known_cheap_rank=len(cheap),full_spanning_certified=len(cheap)==basis.nrows(),
                robust_rows=len(robust),useful_at_original=len(useful),selected=cert,
                elapsed=round(time.monotonic()-started,3))


def main():
    prior=json.loads((HERE/'periodic_quotients.json').read_text())
    out=[]
    for k in [96,128]:
        base=list(map(int,next(r['base'] for r in prior if r['k']==k)))
        d=len(base)
        length=5*k
        mutations=[('periodic',[]),('left',[0]),('middle',[3*k//2]),
                   ('last_first_window',[k-1]),('last',[3*k-1]),
                   ('two',[k//2,5*k//2]),('four',[(2*i+1)*3*k//8 for i in range(4)]),
                   ('eight',[(2*i+1)*3*k//16 for i in range(8)])]
        for name,flips in mutations:
            word=[base[i%d] for i in range(length)]
            for i in flips:word[i]^=1
            ys=realized(243,128,word,(115,251,36))
            N=(36*ys[0]-251)//115
            require(all(y%115==106 for y in ys),'native class on complete path')
            records=[]
            horizons=[2*k]
            if name in ['middle','two','eight']:horizons+=[2*k+1,3*k,4*k]
            for R in horizons:
                result=assess(word,ys,N,R,k)
                records.append(result)
                print(json.dumps(dict(k=k,name=name,R=R,
                                      full=result['full_spanning_certified'],
                                      cheap=result['known_cheap_rank'],dim=result['dimension'],
                                      robust=result['robust_rows'],
                                      best_mass=result['selected']['mass'] if result['selected'] else None,
                                      seconds=result['elapsed'])),flush=True)
            out.append(dict(k=k,period=d,name=name,flips=flips,word=''.join(map(str,word)),
                            original_y0=ys[0],original_N=N,records=records))
            (HERE/'perturbations.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Completed',sum(len(r['records']) for r in out),'horizons',flush=True)


if __name__=='__main__':main()
