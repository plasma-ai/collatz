"""Exact full-price test of source 871's first balanced quartic circuit.

All Haar integrals are coefficient sums.  Both ends and the complete orbit
prefix are included; no group is sampled or reduced modulo a modulus.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import factorial
from pathlib import Path
import json
from sympy import Matrix, Rational, factorint

OUT = Path(__file__).resolve().parents[1] / 'output'

def require(test, message):
    if not test:
        raise RuntimeError(message)

def orbit(n, N, a=3, c=1):
    xs = [n]
    for _ in range(N):
        x = xs[-1]
        xs.append((a*x+c)//2 if x % 2 else x//2)
    return xs

def mul(p, q):
    out = defaultdict(Q)
    for (t,v,e), z in p.items():
        for (s,w,f), y in q.items():
            out[t+s,v*w,e+f] += z*y
    return {k:v for k,v in out.items() if v}

def corr(p):
    out = defaultdict(Q)
    for (t,v,e), z in p.items():
        for (s,w,f), y in p.items():
            out[t-s,v/w,e-f] += z*y
    return {k:v for k,v in out.items() if v}

def dot(p,q):
    return sum((v*q.get(k,0) for k,v in p.items()),Q(0))

def add(p,q):
    out = defaultdict(Q, p)
    for k,v in q.items(): out[k] += v
    return {k:v for k,v in out.items() if v}

def qsym(q):
    return Q(int(q.p),int(q.q))

ORIGIN = (0,Q(1),0)
ONE = {ORIGIN:Q(1)}
A = {ORIGIN:Q(1),(1,Q(3,2),0):Q(-1)}
XS = orbit(871,113)

# Pair (18,46,46,54) with (5,38,45,76), in order.  The first
# three edges have positive time; the fourth returns to the origin.
POS = [18,46,46,54]
NEG = [5,38,45,76]
vertices = [ORIGIN]
for p,n in zip(POS,NEG):
    t,v,e = vertices[-1]
    vertices.append((t+p-n,v*Q(XS[p]+1,XS[n]+1),0))
require(vertices[-1] == ORIGIN, "quartic circuit must close exactly")
SUPPORT = vertices[:-1]
require(all(t>0 for t,_,_ in SUPPORT[1:]), "entire constant row stays one")
require(len(set(SUPPORT))==4,"four distinct vertices")

def graph(N, free=False):
    # The whole deep run and its complete following halving return [76,84).
    return {(t,Q(XS[t]+1),int(free and 76<=t<84)):Q(1) for t in range(N)}

def solve(N, seed, support=SUPPORT, free=False, fixed=None):
    Z = graph(N,free)
    images = []
    for p in support:
        h = mul(seed,{p:Q(1)})
        images.append((h,mul(h,Z)))
    G = Matrix([[Rational(dot(h,k)+dot(hz,kz)) for k,kz in images] for h,hz in images])
    alpha = [Q(1)]+[qsym(z) for z in -G[1:,1:].inv()*G[1:,0]] if fixed is None else fixed
    h = {}
    for b,(q,_) in zip(alpha,images): h=add(h,{k:b*v for k,v in q.items()})
    hZ = mul(h,Z)
    E = dot(h,h)+dot(hZ,hZ)
    require(h.get(ORIGIN)==1 and all(t>0 or k==ORIGIN for k in h for t in [k[0]]),"normalization")
    require(E==qsym((Matrix(alpha).T*G*Matrix(alpha))[0]),"expanded full Gram energy")
    if fixed is None:
        require(all(z==0 for z in G[1:,:]*Matrix(alpha)),"stationarity")
    return dict(N=N,free=free,gram=[list(map(str,row)) for row in G.tolist()],
                alpha=list(map(str,alpha)),energy=str(E),energy_decimal=float(E),
                multiplier_norm=str(dot(h,h)),product_norm=str(dot(hZ,hZ)),
                terminal_time=max(k[0] for k in hZ),support=len(support)),alpha

def poly_product(p,q):
    out = [0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q): out[i+j] += x*y
    return out

def colored_moment(N,k,residual=False):
    # Compress each odd run to eta_j D_length(w).  A head tuple contributes
    # one short polynomial in w.  Only tuples with the same invariant
    # (part coprime to six, v2+head_time, v3-head_time) can collide.
    starts = [0]+[t+1 for t in range(N-1) if XS[t]%2==0]
    heads=[]
    for j,t in enumerate(starts):
        a=(starts[j+1] if j+1<len(starts) else N)-t
        v=XS[t]+1; f=factorint(v); e2=int(f.get(2,0)); e3=int(f.get(3,0))
        heads.append((t,a,v//(2**e2*3**e3),e2,e3,int(76<=t<84)))
    table={}
    for inds in combinations_with_replacement(range(len(heads)),k):
        time=e2=e3=color=0; core=1; poly=[1]; mult=factorial(k)
        counts=defaultdict(int)
        for j in inds:
            counts[j]+=1
            t,a,v,b,c,mark=heads[j]
            time+=t; e2+=b; e3+=c; color+=mark; core*=v
            poly=poly_product(poly,[1]+[0]*(a-1)+[-1] if residual else [1]*a)
        for count in counts.values(): mult//=factorial(count)
        key=(core,e2+time,e3-time)
        table.setdefault(key,[]).append((time,color,[mult*z for z in poly],inds))
    actual=free=0; witnesses=[]
    for entries in table.values():
        if len(entries)==1:
            part=sum(z*z for z in entries[0][2]); actual+=part; free+=part
            continue
        by_time=defaultdict(int); by_color=defaultdict(int)
        for t,color,poly,inds in entries:
            for i,z in enumerate(poly): by_time[t+i]+=z; by_color[t+i,color]+=z
        ma=sum(z*z for z in by_time.values()); mf=sum(z*z for z in by_color.values())
        actual+=ma; free+=mf
        if ma!=mf:
            witnesses.append(dict(delta=ma-mf,head_tuples=[[starts[i] for i in row[3]] for row in entries]))
    if not residual: require(actual>=free,"nonnegative colored moment defect")
    return dict(N=N,power=2*k,residual=residual,actual=actual,free=free,delta=actual-free,witnesses=witnesses)

def periodic_control(a,c,n,p):
    xs=orbit(n,2*p,a,c)
    Z={(t,Q((a-2)*x+c),0):Q(1) for t,x in enumerate(xs[:-1])}
    h={ORIGIN:Q(1),(p,Q(1),0):Q(-1)}
    E=dot(h,h)+dot(mul(h,Z),mul(h,Z))
    require(E==2+2*p,"complete periodic control")
    return dict(a=a,c=c,n=n,period=p,energy=str(E))
