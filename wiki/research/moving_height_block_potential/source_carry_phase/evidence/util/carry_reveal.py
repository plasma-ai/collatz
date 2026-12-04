"""Native tests for the carried p-moment ledger, retaining the original x.

V=R^(1/32)+6000 Z^(1/32), R=C/3^T, Z=2^A/3^T.
Y_r=M_(p,r) V after the forced second odd bit and r proper reveals.
The positive part is taken only after summing a whole tested population.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import json

from moment_norm import OUT, a, cinv, lam, mul, power_bounds, uniform_constants, weight
from source_norm import EPS, need, raw_block

@lru_cache(None)
def rr(T,A):
    return power_bounds(F(1<<A,3**T),1,32)

def vbound(C,T,A):
    R=power_bounds(F(C,3**T),1,32);Z=rr(T,A)
    return R[0]+6000*Z[0],R[1]+6000*Z[1]

def census(h,xs=None,label=None,sign=1):
    if xs is None:
        xs=range((1<<h)+1,1<<(h+1),2)
    totals=defaultdict(lambda:[F(0),F(0)])
    initial=[F(0),F(0)];N=0;witness=None
    for x in xs:
        y,t,A,last=raw_block(x,h,3,sign);k=t-int(last==h)
        if not(100*k<99*h and (EPS+1)*3**(k+1)>1<<(h+45)):
            continue
        if (EPS+1)*3**t<EPS*(1<<A):
            continue
        H=(3**t*x).bit_length()-1-A
        if H<h:
            continue
        N+=1
        C=sign*((y<<A)-3**t*x)
        # Enter the second proper word from the same original source.
        C=3*C+(1<<A);T=t+1;AA=A+1;n=(3*y+sign)//2;w=0
        need((n<<AA)==3**T*x+sign*C,'full original carry at second forced odd bit')
        prev=mul(mul(a,weight(t,A,H)),vbound(C,T,AA))
        initial[0]+=prev[0];initial[1]+=prev[1]
        for depth in range(1,H+1):
            bit=n&1
            if bit:
                C=3*C+(1<<AA);T+=1;w+=1;n=(3*n+sign)//2
            else:
                n//=2
            AA+=1
            need((n<<AA)==3**T*x+sign*C,'unchanged-source carry through actual reveal')
            cur=mul(mul(a,weight(t+w,A+depth,H-depth)),vbound(C,T,AA))
            lower,upper=cur[0]-prev[1],cur[1]-prev[0]
            totals[depth][0]+=lower;totals[depth][1]+=upper
            if witness is None and lower>0:
                witness=dict(x=str(x),depth=depth,increment_lower=str(lower),relative_lower=str(lower/prev[1]))
            prev=cur
    debt=(sum(max(0,x[0]) for x in totals.values()),sum(max(0,x[1]) for x in totals.values()))
    base=((1<<(h-1))*lam[0]**(2*h),(1<<(h-1))*lam[1]**(2*h))
    need(initial[1]<18002*base[0],'tested uniform carried initial normalization')
    output=dict(h=h,sign=sign,label=label,admitted=N,initial_bounds=list(map(str,initial)),
        debt_bounds=list(map(str,debt)),debt_over_initial=[float(debt[0]/initial[1]),float(debt[1]/initial[0])] if N else None,
        debt_over_uniform_allowance=[float(debt[0]/(18002*base[1])),float(debt[1]/(18002*base[0]))],
        increments={r:list(map(str,v)) for r,v in sorted(totals.items())},first_positive_source=witness)
    if h==4 and sign==1 and label is None:
        need(N==1 and witness['x']=='27' and F(witness['relative_lower'])>F(1,4),
             'exact failure of automatic native carry contraction')
        need(F(witness['relative_lower'])>F('0.2598360762887824'),
             'displayed carried first-increment lower bound')
        need(debt[0]>F('1.17683119')*initial[1],'actual initial norm does not pay all variation')
    if sign==1 and label is None and h in (8,12):
        need(debt[1]<F({8:'0.157532',12:'0.130207'}[h])*initial[0],
             'displayed complete finite carried ratio')
    if sign==1 and label is not None and h in (75,90):
        need(debt[0]>F({75:'8.91650',90:'34.84127'}[h])*initial[1],
             'displayed conditional carried failure')
    print(json.dumps({k:output[k] for k in ['h','sign','label','admitted','debt_over_initial','debt_over_uniform_allowance']}),flush=True)
    return output

def original_control_checks():
    originals=[1723519,1224961663,2081751768559,6852539645233079741799,
               7219136416377236271195,(1<<3000)-1,4934522710657]
    rows=[]
    for multiplier,sign,xs in [(3,1,originals),(3,-1,[5,17]),(5,1,[13,17,27])]:
        for x in xs:
            h=x.bit_length()-1;y,t,A,_=raw_block(x,h,multiplier,sign)
            H=max(0,(multiplier**t*x).bit_length()-1-A)
            z,u,D,_=raw_block(y,H,multiplier,sign)
            # p=2 has rational multipliers; the identity is algebraic for all p.
            lam2=F(1+multiplier,4);ap=F(multiplier,3);cp=F(2,3)
            M=F(multiplier**t,1<<A)*ap*lam2**H
            n=(multiplier*y+sign)//2;ones=1
            for _ in range(H):
                bit=n&1;M*=F(2*multiplier**bit,1+multiplier);ones+=bit
                n=(multiplier*n+sign)//2 if bit else n//2
            need(ones==u,'native raw proper-bit count')
            need(M/cp==F(multiplier**(t+u),1<<(A+H+1)),'terminal moment identity')
            need(F(multiplier**(t+u),1<<(A+D))<=M/cp,'actual terminal domination')
            rows.append(dict(a=multiplier,sign=sign,source='2^3000-1' if x==(1<<3000)-1 else str(x),h=h,H=H,t=t,A=A,u=u,D=D))
    return rows

if __name__=='__main__':
    uniform_constants()
    rows=[]
    for h in (4,8,12):
        rows.append(census(h))
    for h,m,r in [(75,73,3558041424740990114919),(90,88,8261535110399321114279479)]:
        xs=[r+(1<<m)*q for q in range(4,8)]
        rows.append(census(h,xs,'retained conditional cell, not whole height'))
    rows.append(census(8,sign=-1,label='complete minus-sign algebra check'))
    out=dict(census=rows,originals_controls=original_control_checks(),
             standing='Initial carry norm proved; uniform native signed carry-debt estimate open.')
    (OUT/'carry_reveal.json').write_text(json.dumps(out,indent=2))
    print('PASS original/control identities, exact local failure and finite carried ledgers; no uniform native debt bound')
