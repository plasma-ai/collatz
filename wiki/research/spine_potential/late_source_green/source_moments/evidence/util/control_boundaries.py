"""Finite actual-head tokens for every named control; outgoing terms retained."""
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
import json,math
eta=Fraction(21,20);c=Fraction(4,5)

def win(x,a=3,b=1):
    h=max(1,x.bit_length()-1);o=0
    for _ in range(h):
        if x&1:x=(a*x+b)//2;o+=1
        else:x//=2
    if x<=0:raise RuntimeError('nonpositive state')
    return x,h,o

def head(z,N=64,a=3,b=1):
    x=z;t=o=0;data=[]
    for g in range(N+2):
        if g and x<=z//2:return data,g
        data.append((z,t,o,x))
        x,h,j=win(x,a,b);t+=h;o+=j
    return data,None

def check(z,N,a=3,b=1):
    data,gamma=head(z,N,a,b)
    def token(g):return data[g][:3] if g<len(data) else None
    L=defaultdict(Fraction);R=defaultdict(Fraction)
    def add(C,g,k):
        key=token(g)
        if key is not None:C[key]+=k
    for g in range(N):add(L,g,(1-c*eta**2)*eta**g)
    add(R,0,1);add(R,1,eta);add(R,N,-eta**N);add(R,N+1,-eta**(N+1))
    for g in range(N):add(R,g+2,eta**(g+2));add(R,g,-c*eta**(g+2))
    if any(L[k]!=R[k] for k in set(L)|set(R)):raise RuntimeError('actual boundary inventory')
    return gamma

sources=sorted({1,2,13,20,27,31,703,2047,8191,81809,63728127}|
               {2**(H+1)-1 for H in (4,8,12,20,40,80)}|
               {3**k-1 for k in (3,5,9,13,21,31)})
checks=0
for z in sources:
    for N in (0,1,2,3,5,8,13,21,34,55):check(z,N);checks+=1
out=[]
for z in (13,20,27,31,63728127):
    pp,gamma=head(z,64)
    if gamma is None:raise RuntimeError('named diagnostic incomplete')
    V=[math.exp(.7*(o*math.log(3)-t*math.log(2))) for m,t,o,x in pp]+[0,0]
    p=[math.sqrt(v) for v in V[:-2]]
    Q=sum(float(eta)**g*max(0,V[g+2]-.8*V[g]) for g in range(len(pp)))
    out.append(dict(z=z,gamma=gamma,A=sum(p),a=sum(p[3:]),
                    Q_singleton_over_w=Q,age_energy_over_w=sum(float(eta)**g*v for g,v in enumerate(V))))
for N in (1,2,3,5,8,13):check(10,N,3,-1)
x,h,o=win(10,3,-1)
if (x,h,o)!=(10,3,2):raise RuntimeError('native minus fixed point')
report=dict(finite_control_inventories=checks,sources=len(sources),controls=out,
            minus_cycle_multiplier='9/8',five_phi_r07=(2**(-.7)+2.5**.7)/2)
(OUT/'control_boundaries.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2));print('PASS original-labelled control boundaries with outgoing and cycle tokens')
