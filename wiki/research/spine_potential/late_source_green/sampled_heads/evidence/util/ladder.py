"""Finite-horizon half-ladder inventories and controls; exact integers.
The root's price stays attached to each token (source, elapsed time, odd count).
All complete diagnostics require observed entry into {1,2}; they do not
assume that an unobserved source does so. Numeric sums are diagnostic only.
"""
from collections import Counter, deque
from fractions import Fraction
import math
import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'output'
SIGMA=0.35

def win(x, a=3, b=1):
    h=max(1,x.bit_length()-1);o=0
    for _ in range(h):
        if x%2:
            x=(a*x+b)//2;o+=1
        else:
            x//=2
        if x<=0:
            raise RuntimeError('nonpositive control')
    return x,h,o

def path(m,n=64,a=3,b=1):
    x=m;t=o=0;out=[]
    for g in range(n+1):
        out.append((x,t,o))
        x,h,q=win(x,a,b);t+=h;o+=q
    return out

def check_finite(m,n):
    pp=path(m,n)
    direct=Counter((m,t,o) for x,t,o in pp[:n])
    segmented=Counter();g=0;roots=[]
    while g<n:
        z,t0,o0=pp[g];roots.append((g,z,t0,o0))
        if Fraction(3**o0,2**t0)>Fraction(z,m):
            raise RuntimeError('lost original-source carry')
        local=path(z,n-g)
        j=0
        while g+j<n:
            y,t,o=local[j]
            if j>0 and y<=z//2:
                break
            if (y,t0+t,o0+o)!=pp[g+j]:
                raise RuntimeError('restart not exact')
            segmented[(m,t0+t,o0+o)]+=1;j+=1
        if j==0:raise RuntimeError('empty segment')
        if g+j<=n and local[j][0]<=z//2:
            y,t,o=local[j]
            lam=Fraction(3**o,2**t)
            if lam>Fraction(y,z) or lam>Fraction(1,2):
                raise RuntimeError('positive carry/contraction')
        g+=j
    if direct!=segmented:
        raise RuntimeError('inventory mismatch')
    bands=[z.bit_length()-1 for g,z,t,o in roots]
    if len(set(bands))!=len(bands):
        raise RuntimeError('same band at two geometric roots')
    # The outgoing global time-n token is explicitly kept, not absorbed.
    boundary=(m,pp[n][1],pp[n][2])
    return len(roots),boundary

def complete_diag(m):
    x=m;t=o=0;pp=[]
    for g in range(1000):
        pp.append((x,t,o))
        if x==1:break
        x,h,q=win(x);t+=h;o+=q
    else:raise RuntimeError(f'unpaid diagnostic source {m}')
    A1=(1+1.5**SIGMA)/(1-.75**SIGMA)
    vals=[math.exp(SIGMA*(q*math.log(3)-h*math.log(2))) for x,h,q in pp]
    direct=sum(vals[:-1])+vals[-1]*A1
    roots=[];g=0;segment_sum=0.
    while g<len(pp)-1:
        z,t0,o0=pp[g];j=g+1
        while j<len(pp) and pp[j][0]>z//2:j+=1
        if j==len(pp):raise RuntimeError('missing descent')
        segment_sum+=sum(vals[g:j]);roots.append(z);g=j
    segment_sum+=vals[-1]*A1;roots.append(1)
    if abs(direct-segment_sum)>1e-12*direct:raise RuntimeError('numeric identity')
    stop=next((j for j,(x,t,o) in enumerate(pp[1:],1) if x<=m//2),None)
    head=A1 if m==1 else sum(vals[:stop])
    return dict(m=m,windows_to_1=len(pp)-1,half_gamma=stop,half_A=head,S=direct,roots=roots)

def inverse_first_test(root,depth):
    # Exact set reached by at most depth inverse ordinary steps; no size cutoff.
    seen={root};front={root}
    for _ in range(depth):
        nxt=set()
        for y in front:
            nxt.add(2*y)
            if y%3==2:
                x=(2*y-1)//3
                if x>0 and x%2==1:nxt.add(x)
        front=nxt-seen;seen|=nxt
    by={}
    for z in seen:
        H=z.bit_length()-1
        row=by.setdefault(H,[0,0])
        row[0]+=1;row[1]+=win(z)[0]>=z
    return dict(root=root,depth=depth,size=len(seen),bands=by)

sources=set(range(1,65))|{13,20,27,31,703,2047,81809,63728127}
sources|={2**j-1 for j in range(2,81)}
sources|={3**j-1 for j in (3,5,9,13,21,31)}
checks=0
for m in sorted(sources):
    for n in (0,1,2,3,5,8,13,21,34,55):
        check_finite(m,n);checks+=1
# Exact failed independence: two survivors in B4 remain through nine samples?
N=[];witnesses=[]
for k in range(1,11):
    survivors=[m for m in range(16,32) if all(x>=m for x,t,o in path(m,k)[1:])]
    N.append(len(survivors));witnesses.append(survivors)
if not (N[0]==5 and N[1]==2 and N[1]*16>N[0]**2):
    raise RuntimeError('independence obstruction missing')
# The age-five cohort is exactly {27,31}, and both age-six terms expand.
for m,expected in ((27,Fraction(2187,256)),(31,Fraction(2187,1024))):
    pp=path(m,6)
    lam=Fraction(3**(pp[6][2]-pp[5][2]),2**(pp[6][1]-pp[5][1]))
    if lam!=expected or lam<=1:
        raise RuntimeError('weighted survival obstruction missing')
half5=[m for m in range(16,32) if all(x>m//2 for x,t,o in path(m,5)[1:])]
half6=[m for m in range(16,32) if all(x>m//2 for x,t,o in path(m,6)[1:])]
if half5!=[27,31] or half6!=[27,31]:
    raise RuntimeError('half-head cohort changed')
for H in range(1,81):
    m=2**(H+1)-1;x,t,o=win(m)
    if (x,t,o)!=(2*3**H-1,H,H) or x<=m:
        raise RuntimeError('moving all-odd source formula')
# Native minus half head 5->10->10... under R, 10 fixed, lambda=9/8.
x,t,o=win(10,3,-1)
if x!=10 or Fraction(3**o,2**t)!=Fraction(9,8):raise RuntimeError('minus control')
# For each exact bounded inverse sample, show actual first-window exceptional fraction.
report=dict(finite_inventories=checks,sources=len(sources),
    B4_survival_counts=N,B4_survival_sources=witnesses,
    controls=[complete_diag(m) for m in (1,2,13,20,27,31,703,2047,81809,63728127)],
    inverse=[inverse_first_test(m,18) for m in (27,703,63728127)])
(OUT/'ladder.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='inverse'},indent=2))
for r in report['inverse']:
    print('inverse',r['root'],'members',r['size'],'exceptional',sum(v[1] for v in r['bands'].values()))
print('PASS exact finite inventories, positive carry, single-band occupancy, native minus and diagnostic controls')
