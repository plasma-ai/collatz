"""Test short native resets against the universal full-period recipe.

One unchanged source, q0/payment71 and constants. This is a finite test
of defect-one versus variable-defect resets, not an AF supplier.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path
import json
import sys

ROOT=Path(__file__).resolve().parents[6]
HERE=Path(__file__).resolve().parent
OUT=HERE.parent/"output"
OUT.mkdir(exist_ok=True)
EV=ROOT/'wiki/theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence'
sys.path.insert(0,str(EV/'util'))
import support_bank as sb


def need(p,s):
    if not p:
        raise ArithmeticError(s)


def core(z):
    need(z!=0,'nonzero core')
    return sb.unit(z)


def val(p,z):
    z=abs(z)
    e=0
    while z%p==0:
        z//=p
        e+=1
    return e


hs=sb.history(sb.N0,149)
cuts={t:sb.Cut(hs[t]) for t in range(150)}
A,B=sb.INIT
q0=F(A*sb.N0+B,A)
qA=q0*F(8388603,8388608)
qB=qA*F(1487503360,1487503359)
qC=qB*F(3**16-1,3**16)
U0=core(q0.numerator)


@lru_cache(None)
def supported(z,t):
    z=core(z)
    while (g:=gcd(z,U0))>1:
        z//=g
    for j in range(1,t+1):
        for i in range(j):
            while (g:=gcd(z,hs[j]['x']-hs[i]['x']))>1:
                z//=g
        if z==1:
            return True
    return z==1


Xmin=min(cuts[t].X for t in range(72,149))
Hmax=max(2*cuts[t].cap**2*cuts[t].X for t in range(72,149))
cap=isqrt((Hmax+2*Xmin-1)//(2*Xmin))+1
need(2*cap**2*Xmin>=Hmax,'complete union cap')
triples=sb.triples(Xmin,cap)
idx=sb.index(triples)
print('complete reset bank',len(triples),flush=True)
cases=[]
for label,q,begin in [('qA',qA,72),('qB',qB,105),('qB_then_unit16',qC,108)]:
    records=[]
    for t in range(begin,149):
        if not cuts[t].body(q):
            continue
        for e in sb.outgoing(cuts[t],q,idx,('exchange','plant'),large=True):
            qp=e['q']
            ratio=qp/q
            R,S=ratio.numerator,ratio.denominator
            di=val(2,R)-val(2,S)
            dj=val(3,S)-val(3,R)
            if di<=0 or dj<=0 or not cuts[t+1].body(qp):
                continue
            # Restrict to the comparable 2-on-top, 3-on-bottom orientation.
            if R%2 or S%3 or gcd(R//2**di,S//3**dj)!=1:
                continue
            u,d=R//2**di,S//3**dj
            if gcd(u*d,6)!=1:
                continue
            D=R-S
            need(gcd(D,6)==1,'primitive near defect is a native unit')
            need(core(q.numerator)%d==0,'same incoming divisor')
            if not supported(qp.numerator,t) or not supported(D,t) or not supported(S,t):
                continue
            y=cuts[t].P*q
            exact=y*u*abs(D)/3**dj
            need(e['J']==exact==y*d*abs(D)*ratio/2**di,'coupled reset price')
            lam=2*(1-ratio)
            need(qp==q+lam*(q/2-q),'adaptive coefficient')
            need(supported(lam.numerator,t) and supported(lam.denominator,t),
                 'adaptive causal coefficient support')
            records.append(dict(t=t,terminal=t+1,ratio=str(ratio),q_out=str(qp),
                                i=di,j=dj,u=u,d=d,D=D,J=str(exact),
                                leading=[y.denominator,(cuts[t].P*qp).denominator],
                                terminal_leading=(cuts[t+1].P*qp).denominator))
    unit=[r for r in records if abs(r['D'])==1]
    positive=[r for r in records if F(r['ratio'])>1]
    new_core=[r for r in records if core(qB.numerator)%r['d']!=0]
    summary=dict(label=label,occurrences=len(records),distinct_outputs=len({r['q_out'] for r in records}),
                 defect_one_occurrences=len(unit),defect_one_outputs=len({r['q_out'] for r in unit}),
                 upward_occurrences=len(positive),unit_divisor_occurrences=sum(r['d']==1 for r in records),
                 consumes_divisor_absent_from_qB=len(new_core))
    cases.append(dict(summary=summary,defect_one=unit,samples=records[:8],
                      upward_samples=positive[:4],new_core_samples=new_core[:6]))
    print(summary,flush=True)

# A full-period lift always produces an exact reset, but pays only a
# logarithmic price saving. All displayed inequalities are integer checks.
periods=[]
for i in range(3,15):
    j=2**(i-2)
    H=3**j
    u=(H-1)//2**i
    need(u*2**i==H-1 and gcd(u,6)==1,'exact full-period solution')
    need(F(1,8*j)<F(u,H)<F(1,4*j),'inverse-logarithmic price bracket')
    X=isqrt(isqrt(H))
    if X**4<H:
        X+=1
    need(H<=X**4,'polynomial prototype height')
    eligible=X*u**16<=2**16*H**16
    periods.append(dict(i=i,j=j,height_bits=H.bit_length(),X_bits=X.bit_length(),
                        necessary_price_passes=eligible))
need(all(not r['necessary_price_passes'] for r in periods if r['i']>=11),
     'full-period recipe fails the tested large-scale prices')
print('full-period prices',periods,flush=True)
(OUT/'reset_probe.json').write_text(json.dumps(dict(bank=len(triples),cases=cases,periods=periods),indent=2)+'\n')
