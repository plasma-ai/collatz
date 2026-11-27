"""Unbounded native affine sums recover all allowed rational originals.

This is an exact algebraic saturation test, not an AF supplier: the final
row's complete price and deadline are separate obligations.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sys

ROOT=Path(__file__).resolve().parents[6]
OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
EV=ROOT/'wiki/theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence'
sys.path.insert(0,str(EV/'util'))
from arithmetic_checks import core, need, orbit
from support_bank import N0, INIT

data=json.loads((OUT/'affine_weights.json').read_text())
qa,qb=F(data['module_basis']['low']),F(data['module_basis']['high'])
records=[]
hs=orbit(N0,149)
A0,B0=INIT
q0=F(A0*N0+B0,A0)
weighted=[]
for r in data['module']:
    q,lam=F(r['q']),F(r['weight'])
    L,K=lam.numerator,lam.denominator
    sign=1 if L>0 else -1
    parts=[F(sign*2**j,K) for j in range(abs(L).bit_length()) if (abs(L)>>j)&1]
    need(all(core(z.numerator)==1 and core(z.denominator) in (1,11) for z in parts),
         'each summand is a signed native weight, allowing denominator 11')
    need(sum(parts,F(0))==lam and qa+sum(parts,F(0))*(qb-qa)==q,
         'exact multi-weight reconstruction')
    records.append(dict(t=r['t'],R0=r['R0'],S0=r['S0'],binary_summands=len(parts)))
    mu=q/q0
    num,den=core(mu.numerator),core(mu.denominator)
    need(den==1,'no initial-core activation in this finite family')
    remainder=num
    for j in range(r['t']+1):
        for i in range(j):
            while (g:=gcd(remainder,abs(hs[j]['x']-hs[i]['x'])))>1:
                remainder//=g
    while (g:=gcd(remainder,core(q0.numerator)))>1:
        remainder//=g
    need(remainder==1,'multiplicative coefficient uses actual source support')
    weighted.append(dict(t=r['t'],R0=r['R0'],S0=r['S0'],multiplier=str(mu),
                         coefficient_numerator_core=num,coefficient_denominator_core=den))

controls=[]
for p,sign,n,end in ((3,1,N0,8),(3,-1,5,6),(5,1,7,8)):
    hs=orbit(n,end,p=p,sign=sign)
    d=next(j for j,z in enumerate(hs) if z['x']%2==0)
    P=[F(p**z['s'],2**z['t']) for z in hs]
    high=F(n)+F(sign,p-2)
    low=F(hs[d]['x'])/P[d]
    gap=F(sign,p-2)*F(2,p)**d
    need(high-low==gap,'native-map affine basis identity')
    need(high==F(hs[1]['x']-hs[0]['x'])/(P[1]-P[0]),'odd return basis')
    need(low==F(hs[d+1]['x']-hs[d]['x'])/(P[d+1]-P[d]),'even return basis')
    count=0
    for j in range(1,end+1):
        for i in range(j):
            L,O=j-i,hs[j]['s']-hs[i]['s']
            Delta=p**O-2**L
            C=2**L*hs[j]['x']-p**O*hs[i]['x']
            q=F(hs[j]['x']-hs[i]['x'])/(P[j]-P[i])
            need(P[i]*q==hs[i]['x']+F(C,Delta),'local return-center identity')
            count+=1
    controls.append(dict(p=p,sign=sign,n=n,odd_depth=d,high=str(high),low=str(low),
                         gap=str(gap),return_identities=count,
                         repeats_at=[j for j in range(1,end+1) if hs[j]['x']==n]))
out=dict(targets=len(records),records=records,multiplicative_coefficients=weighted,controls=controls)
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='multiplicative_coefficients'},indent=2))
