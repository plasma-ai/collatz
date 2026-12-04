"""Finite first test of a source-normalized carry partition majorant.

Exact native sources and carry membership supply each state's multiplicity.
The potential is the maximum exact two-block radicand in that state. This is
the cheapest majorant constant on the tested partition. It tests the required
initial mass, not an eigenvalue. It is not an all-height certificate: both
state counts and maxima are exhaustively computed at each listed height.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import comb, isqrt
from pathlib import Path
import json
import sys

OUT=Path(__file__).resolve().parents[1]/'output'
EPS=1 << 44
BITS=64
SCALE=1 << BITS
PARAMS=[(ell,m) for ell in (2,3,4) for m in (4,6,8)]

def need(b,why):
    if not b:
        raise AssertionError(why)

def raw_block(x,H,a,s):
    n=x; t=A=C=last=0
    while A<=H:
        value=a*n+s
        v=(value&-value).bit_length()-1
        last=A
        C=a*C+s*(1 << A)
        A+=v; t+=1; n=value>>v
    need((n << A)==a**t*x+C,'exact original affine word')
    return n,t,A,last

@lru_cache(None)
def dmax(t,A,u,a):
    return (((EPS+1)**2*a**(t+u))//(EPS**2*(1 << A))).bit_length()-1

@lru_cache(None)
def root(rad):
    if not rad:
        return F(0),F(0)
    lo=isqrt((rad.numerator << (2*BITS))//rad.denominator)
    return F(lo,SCALE),F(lo+1,SCALE)

@lru_cache(None)
def model(t,A,H,a):
    lo=hi=F(0)
    for j in range(H+1):
        for D in range(H+1,dmax(t,A,1+j,a)+1):
            p=F(comb(H,j),1 << D)
            l,r=root(F(a**(t+1+j),1 << (A+D)))
            lo+=p*l; hi+=p*r
    return lo,hi

def add_counter(total,rad,count):
    l,r=root(rad)
    total[0]+=count*l; total[1]+=count*r

def test(h,a=3,s=1,xs=None,label=None):
    if xs is None:
        xs=range((1 << h)+1,1 << (h+1),2)
    counts=Counter(); native=Counter(); partitions={p:{} for p in PARAMS}
    admitted=0; fam=Counter(); mixed_example=None
    for x in xs:
        y,t,A,last=raw_block(x,h,a,s)
        k=t-int(last==h)
        if not(100*k<99*h and (EPS+1)*a**(k+1)>1 << (h+45)):
            continue
        if (EPS+1)*a**t<EPS*(1 << A):
            continue
        H=(a**t*x).bit_length()-1-A
        if H<h:
            continue
        admitted+=1; fam[t-k]+=1; counts[t,A,H]+=1
        z,u,D,_=raw_block(y,H,a,s)
        rad=F(a**(t+u),1 << (A+D)) if D<=dmax(t,A,u,a) else F(0)
        native[rad]+=1
        n=x; C=k0=0; prefixes=[0]; bits=[]
        for i in range(h):
            b=n&1; bits.append(b)
            if b:
                C=a*C+(1 << i); k0+=1
            n=(a*n+s)//2 if b else n//2
            prefixes.append(C)
        need(k0==k,'native first-h count')
        need(n*(1 << h)==a**k*x+s*C,'native prefix carry')
        for ell,m in PARAMS:
            if ell>h:
                continue
            Cs=0
            for j,b in enumerate(bits[-ell:]):
                if b:
                    Cs=a*Cs+(1 << j)
            M=h-ell
            bucket=(prefixes[M] << m)//(1 << M)
            key=(k,t,A,H,Cs%(a**ell),bucket)
            cell=partitions[ell,m].get(key)
            if cell is None:
                partitions[ell,m][key]=[1,rad,rad,x,x]
            else:
                cell[0]+=1
                if rad>cell[1]:
                    cell[1]=rad; cell[3]=x
                if rad<cell[2]:
                    cell[2]=rad; cell[4]=x
    q=[F(0),F(0)]
    for rad,count in native.items():
        add_counter(q,rad,count)
    ref=[F(0),F(0)]
    for (t,A,H),count in counts.items():
        lo,hi=model(t,A,H,a)
        ref[0]+=count*lo; ref[1]+=count*hi
    budget=F(6,5)*(1 << (h-1))*F(29,30)**(2*h)
    rows=[]
    for p,cells in partitions.items():
        cost=[F(0),F(0)]; varying=0
        for key,(count,mx,mn,xmax,xmin) in cells.items():
            add_counter(cost,mx,count)
            if mx!=mn:
                varying+=1
                if mixed_example is None:
                    mixed_example=dict(ell=p[0],m=p[1],state=key,xmax=str(xmax),xmin=str(xmin),maxrad=str(mx),minrad=str(mn))
        need(cost[1]>=q[0],'source-normalized terminal domination')
        rows.append(dict(ell=p[0],m=p[1],states=len(cells),varying_payoff_states=varying,
            upper_cost=str(cost[1]),residual_over_HIGH_upper=float((cost[1]-ref[0])/budget),
            inflation_upper=float(cost[1]/q[0]) if q[0]>0 else None,
            passes_HIGH_at_this_height=(cost[1]-ref[0]<=budget) if a==3 else None))
    out=dict(h=h,a=a,s=s,label=label,admitted=admitted,first_families=dict(fam),
        native_lower=str(q[0]),native_upper=str(q[1]),reference_lower=str(ref[0]),reference_upper=str(ref[1]),
        native_residual_over_HIGH_upper=float((q[1]-ref[0])/budget),partitions=rows,mixed_example=mixed_example)
    print(json.dumps(dict(h=h,a=a,s=s,label=label,admitted=admitted,
        residual=out['native_residual_over_HIGH_upper'],
        partitions=[(r['ell'],r['m'],r['states'],r['varying_payoff_states'],round(r['residual_over_HIGH_upper'],6)) for r in rows])),flush=True)
    return out

def boundary_check():
    global PARAMS
    PARAMS=[(2,4),(4,8)]
    row=test(22)
    need(row['admitted']==207193 and row['first_families']=={1:141054,0:66139},
         'complete original core, with both first-word families')
    budget=F(6,5)*(1 << 21)*F(29,30)**44
    coarse,fine=row['partitions']
    coarse_lower=F(coarse['upper_cost'])-F(row['admitted'],SCALE)
    ratio=(coarse_lower-F(row['reference_upper']))/budget
    need(ratio>F('1.2021828681'),'exact coarse initial-norm failure')
    need(F(fine['upper_cost'])-F(row['reference_lower'])<F('0.062879')*budget,
         'exact finer-partition payment at the tested height only')
    coarse['exact_failure_lower_ratio']=str(ratio)
    (OUT/'source_norm_boundary.json').write_text(json.dumps([row],indent=2))
    print('PASS exact h22 coarse failure and finer payment; h>=71 remains open')

if __name__=='__main__' and '--boundary' in sys.argv:
    boundary_check()
elif __name__=='__main__':
    rows=[]
    for a,s,hs in [(3,1,(4,8,12,16,20)),(3,-1,(4,8,12,16)),(5,1,(4,8,12))]:
        for h in hs:
            rows.append(test(h,a,s))
            (OUT/'source_norm.json').write_text(json.dumps(rows,indent=2))
    for h,m,r in [(75,73,3558041424740990114919),(90,88,8261535110399321114279479)]:
        xs=[r+(1 << m)*q for q in range(4,8)]
        rows.append(test(h,3,1,xs,'retained conditional cell; not whole population'))
    (OUT/'source_norm.json').write_text(json.dumps(rows,indent=2))
    print('PASS finite source-normalized majorants; no uniform population bound asserted')
