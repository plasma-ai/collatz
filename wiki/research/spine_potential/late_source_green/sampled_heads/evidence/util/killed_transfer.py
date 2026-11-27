"""Exact transfer/half-reset cone controls, with finite floating pairing checks.
No claim that a truncated incoming law is the complete b.
"""
from collections import Counter
from fractions import Fraction
from math import exp, log, log1p, expm1
from pathlib import Path
import json

OUT=Path(__file__).resolve().parents[1] / 'output'
SG=0.35

def win(x,a=3,c=1):
    h=max(1,x.bit_length()-1);o=0;y=x
    for _ in range(h):
        before=y
        if y&1:
            y=(a*y+c)//2;o+=1
            if a==3 and c==1 and (y%3!=2 or (2*y-1)//3!=before):
                raise RuntimeError('odd predecessor guard')
        else:
            y//=2
            if 2*y!=before:raise RuntimeError('even predecessor')
    return y,h,o

def path(m,n):
    x=m;t=o=0;out=[]
    for _ in range(n+1):
        out.append((x,t,o))
        x,h,q=win(x);t+=h;o+=q
    return out

def seed(m):
    n=m+1;j=0
    while n%3==0:n//=3;j+=1
    return exp((1.4*j)*log(2)-1.75*log(m+1))

def roots(m):
    z=m;x=m;t=o=0;out=[(m,z,x,t,o)]
    for g in range(1000):
        if x==1:return out
        x,h,q=win(x);t+=h;o+=q
        if x<=z//2:
            z=x;out.append((m,z,x,t,o))
    raise RuntimeError('unpaid source in finite diagnostic')

def push(C):
    D=Counter()
    for (m,z,x,t,o),n in C.items():
        y,h,q=win(x)
        if y>z//2:D[(m,z,y,t+h,o+q)]+=n
    return D

def value(C,weighted=False):
    return sum(n*seed(m)*exp(SG*(o*log(3)-t*log(2)))*(x**(-SG) if weighted else 1)
               for (m,z,x,t,o),n in C.items())

# Exact no-multiple-of-three image, including the unique all-even case.
for m in range(1,65536):
    y,h,o=win(m)
    if y%3==0:raise RuntimeError('R image divisible by three')
    if o==0 and (m!=2**h or y!=1):raise RuntimeError('all-even window')
# Exact even conjugation after the first sampled step.
even_checks=0
for m in (*range(2,65),703,8191,81809,63728127):
    pp=path(m,8)
    for k in range(1,13):
        qq=path(m*2**k,8)
        for g in range(1,9):
            if qq[g]!=(pp[g][0],pp[g][1]+k,pp[g][2]):
                raise RuntimeError('even ray failed')
        even_checks+=1
# Actual half reset sends a completely killed head to an expanding head.
m=81809;y,h,o=win(m)
if (y,h,o)!=(8191,16,8) or y>m//2:
    raise RuntimeError('half-reset cone witness')
z=y;yy,hh,oo=win(z)
if (yy,hh,oo)!=(1062881,12,12) or yy<=z//2:
    raise RuntimeError('outgoing all-odd head')
cone=dict(source=m,source_window=[y,h,o],source_lambda=str(Fraction(3**o,2**h)),
          reset_root=z,next_window=[yy,hh,oo],reset_lambda=str(Fraction(3**oo,2**hh)),
          reset_head_ratio=exp(SG*(oo*log(3)-hh*log(2))))
# Finite killed transfer, outgoing boundary retained at each horizon.
originals=sorted(set(range(1,65))|{703,2047,8191,81809,63728127})
f0=Counter(atom for m in originals for atom in roots(m))
fg=f0.copy();A=Counter();pair_errors=[]
for N in range(1,25):
    A.update(fg);fg=push(fg)
    residual=push(A)
    residual.subtract(A);residual.update(f0);residual.subtract(fg)
    if any(residual.values()):raise RuntimeError('finite killed boundary identity')
    paid=0.0
    for (m,z,x,t,o),n in A.items():
        y,h,q=win(x)
        keep=y>z//2
        carry=Fraction(y*2**h,x*3**q)
        if carry<1:raise RuntimeError('positive carry sign')
        kappa=exp(-SG*log(float(carry))) if keep else 0.0
        paid+=n*seed(m)*exp(SG*(o*log(3)-t*log(2)))*x**(-SG)*(1-kappa)
    rhs=value(f0,True)-value(fg,True)
    err=abs(paid-rhs)/max(1,abs(rhs));pair_errors.append(err)
    if err>2e-12:raise RuntimeError('positive carry pairing')
# Exact native-minus loss of sign.
y,h,o=win(10,3,-1)
cm=Fraction(y*2**h,10*3**o)
if y!=10 or cm!=Fraction(8,9):raise RuntimeError('native minus sign loss')
# An actual all-odd head defeats coercivity of the carry charge.
coercivity=[]
for H in (4,8,12,20,40,80):
    x=2**(H+1)-1;y,h,o=win(x)
    C=Fraction(y*2**h,x*3**o)
    increment=Fraction(3**H-2**H,3**H*x)
    if C!=1+increment or y<=x:raise RuntimeError('all-odd carry formula')
    gap=-expm1(-SG*log1p(float(increment)))
    coercivity.append(dict(H=H,carry=str(C),normalized_charge=gap,
                           head_gain=exp(SG*H*log(1.5))))
report=dict(image_checks=65535,even_ray_checks=even_checks,
            finite_boundary_horizons=24,originals=len(originals),heads=sum(f0.values()),
            max_pairing_error=max(pair_errors),cone_witness=cone,
            native_minus_carry=str(cm),coercivity=coercivity)
(OUT/'killed_transfer.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
print('PASS exact image, even conjugation, native half-reset cone counterexample and finite boundaries')
