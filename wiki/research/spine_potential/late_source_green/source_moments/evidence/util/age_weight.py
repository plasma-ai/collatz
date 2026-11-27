"""Exact finite age identities, native-five rate control, and floor carry tests."""
from fractions import Fraction
from collections import defaultdict
from pathlib import Path
OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
import json,math
eta=Fraction(21,20);c=Fraction(4,5);RATIO=Fraction(33,32)**2

def theta(g):return Fraction(g+64,64)**2

def win(x,a=3,b=1):
    h=max(1,x.bit_length()-1);o=0;y=x
    for _ in range(h):
        if y&1:y=(a*y+b)//2;o+=1
        else:y//=2
    return y,h,o

for N in range(101):
    L={g:theta(g)-c*theta(g+2) for g in range(N)};R=defaultdict(Fraction)
    R[0]+=1;R[1]+=theta(1);R[N]-=theta(N);R[N+1]-=theta(N+1)
    for g in range(N):R[g+2]+=theta(g+2);R[g]-=c*theta(g+2)
    if any(L.get(k,0)!=R[k] for k in set(L)|set(R)):raise RuntimeError('finite polynomial boundary')
    for g in range(N):
        if theta(g+2)>RATIO*theta(g):raise RuntimeError('ratio guard')
        if theta(g)-c*theta(g+2)<Fraction(191,1280)*theta(g):raise RuntimeError('coercive drift')
# Native-five positive sampled fixed point with a contracting multiplier.
x,h,o=win(208,5,1)
lam=Fraction(5**o,2**h)
if (x,h,o)!=(208,7,3) or lam!=Fraction(125,128):raise RuntimeError('native-five cycle')
if not eta**10*lam**7>1:raise RuntimeError('geometric divergence witness')
# The positive 1,2 tail remains paid for geometric as well as polynomial age.
if not eta**20*Fraction(3,4)**7<1:raise RuntimeError('native-plus cycle tail')
# Floor-carry bound: on a window with all states >=m, reciprocal states are
# bounded by sum_{j>=1}1/max(m,2^j)=floor(log2(m))/m+2^-floor(log2(m)).
controls=sorted(set(range(1,65))|{703,8191,81809,63728127}|
                {2**(k+1)-1 for k in (4,8,12,20,40,80)})
checks=0;rows=[]
for x in controls:
    y=x;h=max(1,x.bit_length()-1);states=[];carry=Fraction(1);s=Fraction()
    for _ in range(h):
        states.append(y)
        if y&1:carry*=1+Fraction(1,3*y);s+=Fraction(1,3*y);y=(3*y+1)//2
        else:y//=2
    m=min(states);J=m.bit_length()-1
    bound=(Fraction(J,m)+Fraction(1,2**J))/3
    if s>bound:raise RuntimeError('floor carry sum')
    if x>=2:
        if any(a < 2**(h-i) for i,a in enumerate(states)):raise RuntimeError('dyadic floor')
    # Product bound follows from log(1+t)<=t; exact logarithmic sum bound above.
    checks+=1
    if x in (27,31,8191,81809,63728127):rows.append(dict(x=x,floor=m,sum=str(s),bound=str(bound),carry=str(carry)))
# At an integer floor >=64, log(eta)>=1/21>r*(8/(3*64)).
if not Fraction(1,21)>Fraction(7,240):raise RuntimeError('large-floor rate')
largest=0
for m in range(1,4096):
    x=m
    for g in range(1000):
        if x==1:
            largest=max(largest,g);break
        x,_,_=win(x)
    else:raise RuntimeError('unpaid finite core')
if largest!=17:raise RuntimeError('finite core regression')
rr=float(lam)**.7
poly=1/(1-rr)+rr/(32*(1-rr)**2)+rr*(1+rr)/(4096*(1-rr)**3)
result=dict(polynomial_boundary_checks=101,drift_margin='191/1280',ratio=str(RATIO),
    reciprocal_floor_checks=checks,controls=rows,
    native_five=dict(x=208,window=7,lambda_exact=str(lam),
                     geometric_ratio=1.05*rr,polynomial_energy=poly),
    finite_core_roots=4095,finite_core_max_sampled_steps=largest,
    cauchy_reciprocal_sum_bound=65)
(OUT/'age_weight.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2));print('PASS exact polynomial boundaries, native-five rate separation and finite floor-carry checks')
