"""Exact first tests of one-bit deletion and the four source-type transfer.

The all-source argument is in the L11974 author proof.
This checks guarded integer coalescences, complete small-band cycle tails,
source-type counts, finite prefix inequalities, and rational budget arithmetic.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from pathlib import Path
import json
S=1<<100
def check(p,msg):
    if not p:raise ArithmeticError(msg)
@lru_cache(None)
def root(o,t):
    num=3**o;den=2**t;r=isqrt(isqrt(num*S**4//den))
    check(r**4*den<=num*S**4<(r+1)**4*den,'root enclosure')
    return F(r,S),F(r+1,S)
def step(x):return (3*x+1)//2 if x&1 else x//2
def walk(x,n):
    o=0
    for _ in range(n):o+=x&1;x=step(x)
    return x,o
def kind(x):
    if x%4==0:return 'E0'
    if x%2==0:return 'E2'
    y=x+1;N=0
    while y%2==0:y//=2;N+=1
    return 'good' if ((3 if N%2 else 1)*y)%4==1 else 'bad'
def odd_run(x):
    N=0;y=x+1
    while y%2==0:y//=2;N+=1
    return N,y

checked=0
for x in range(1,1<<16):
    k=kind(x)
    if k=='good':
        N,v=odd_run(x);z=(x-1)//2
        check(walk(x,N+2)==walk(z,N+1),'one-bit deletion endpoint and odd count')
        check(walk(x,N+2)==((3**N*v-1)//4,N),'exact merger')
        checked+=1
    if x>1:
        z=x//2
        if x&1:
            check((k=='good')==(kind(z) in ('bad','E2')),'good-parent type rule')
        else:
            check((k=='E0')==(kind(z) in ('E0','E2')),'even-parent type rule')

# Arbitrarily large representatives of every parity/guard combination.
for N in range(1,129):
    for v in range(1,32,2):
        x=2**N*v-1
        if 3**N*v%4==1:
            check(kind(x)=='good','large guard')
            check(walk(x,N+2)==walk((x-1)//2,N+1),'large exact merger')
            if N<=24:
                z=(x-1)//2
                for n in range(2,N+6):
                    left_o=walk(x,n-1)[1];right_o=walk(z,n-2)[1]
                    check(left_o>=right_o,'finite-prefix defect is nondecreasing')
                    if n>=N+3:check(left_o==right_o,'prefix defect stops at the merger')

for K in range(2,13):
    counts={k:0 for k in ('E0','E2','good','bad')}
    charge_counts={}
    for x in range(1<<K,1<<(K+1)):
        t=kind(x);counts[t]+=1
        if t=='good':
            N,_=odd_run(x);charge_counts[N]=charge_counts.get(N,0)+1
    check(all(v==2**(K-2) for v in counts.values()),'four exact source quarters')
    expected={N:2**(K-N-2) for N in range(1,K-1)}
    expected[K-1 if K%2==0 else K+1]=1
    check(charge_counts==expected,'additive-charge multiplicities')

alo,ahi=root(0,1);blo,bhi=root(1,1);rlo,rhi=root(1,2)
check(ahi<F(27,32),'a upper bound for the typed budgets')
check(F(4,5)<alo<ahi<F(7,8),'a bounds in the additive proof')
check(F(11,10)<blo<bhi<F(9,8),'b bounds in the additive proof')
check(F(18,35)+F(2754,20480)<1,'all-K odd additive-charge bound')
ratio=F(27,64)
check(F(1,4)+ratio*(70+95)<70,'E0 budget')
check(F(1,4)+ratio*(96+128)<95,'E2 budget')
check(1+ratio*(95+128)<96,'good budget')
check(70+95+96+128==389<400,'full comparison budget')

g1hi=(1+bhi)/(1-rhi)
def green_hi(x):
    o=0;t=0;prefix=F(0)
    while x!=1:
        check(t<200,'small positive source did not reach the retained base cycle')
        prefix+=root(o,t)[1]
        o+=x&1;x=step(x);t+=1
    return prefix+root(o,t)[1]*g1hi,t

base=[]
for K in range(9):
    masses={k:F(0) for k in ('E0','E2','good','bad')};hit=0
    for x in range(1<<K,1<<(K+1)):
        g,t=green_hi(x);masses[kind(x)]+=g/F(1<<K);hit=max(hit,t)
    total=sum(masses.values())
    check(total<70,'complete finite base including every cycle tail')
    base.append({'K':K,'green_upper':str(total),'green_upper_diagnostic':float(total),
                 'bad_green_upper_diagnostic':float(masses['bad']),'max_hit_1':hit})

controls=[{'source':x,'type':kind(x),'odd_run':odd_run(x)[0] if x&1 else 0}
          for x in (13,20,27,31,63728127,81809,319804831,2**26-1,2**65-1)]
check([r['type']for r in controls]==['good','E0','bad','bad','bad','bad','bad','good','bad'],
      'retained controls remain in their exact source classes')
result={'integer_good_mergers_checked':checked,'base':base,'controls':controls,
        'scope':'finite arithmetic/base checks; uniform residual supplier is open'}
print(json.dumps(result))
