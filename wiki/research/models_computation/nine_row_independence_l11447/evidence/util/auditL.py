"""Second-pass arithmetic on the worst constraints, every listed gap and finite vectors."""
from pathlib import Path
from math import gcd
from itertools import combinations
import struct
from collections import Counter
from signK import A
assert __debug__
def cost(h,n):
    h%=n
    return 28000000 if not h else A[80000*min(h,n-h)//n]
def load(b,m,s):
    w=list(map(int,Path(f'law-{b}-{m}-{s}.txt').read_text().split()))
    assert len(w)==b//8 and min(w)>=0 and sum(w)>0
    assert all(gcd(k,m)==1 for k,x in zip(range(s,b,8),w) if x)
    return w
def check(b,m,s,u,n):
    w=load(b,m,s)
    t=n//gcd(n,b)
    v=sum(x*sum(cost((k+i*b)*u,n) for i in range(t)) for k,x in zip(range(s,b,8),w))
    return -(-v//(sum(w)*t))
def read(name):
    return [tuple(map(int,z.split())) for z in Path(name).read_text().splitlines() if not z.startswith("PASS")]
R=read('checksL.log')
P=[3,5,7,11,13,17,19,23]
expected={(4,64*(9 if i==3 else 25 if i==5 else i)*(25 if j==5 else j),s)
          for i,j in combinations(P,2) for s in (1,3)}
expected.update((12,288*j,s) for j in P[1:] for s in (1,3))
assert len(R)==70 and expected=={r[:3] for r in R}
for m,b,s,count,c,t,j in R:
    assert gcd(j,t)==1 and 2*m*j<=b*t
    assert c*9<7000000 and check(b,m,s,j,b*t)==c
print('law count, tested representatives, peak',len(R),sum(r[3] for r in R),max(r[4] for r in R),flush=True)
G=read('gapsL.txt')
for m,s,u,n,c,t in G:
    b=1440 if m==12 else 14400
    assert n//gcd(b,n)==t and gcd(u,n)==1 and 2*m*u<=n
    assert check(b,m,s,u,n)==c and c*9>=7000000
assert len(set(row[:4] for row in G))==len(G)==164
print('gap counts',sorted(Counter(g[:2] for g in G).items()),flush=True)
# Regenerate the finite case list from a factor sieve, without reading the C# search.
need=set([48,72,80,88,96,104,112,120,128,136,144,152,160,168,176,192,200,216,240,264,360])
T=[0]*10081
for p in P:
    for n in range(p,10081,p):T[n]+=1
ds=sorted({n for t in need for n in range(t,10081,t) if T[n]>=3})
rows=read("finiteL.log")
assert [(d,m,s) for d,m,s,c in rows]==[(d,m,s) for d in ds for m in (4,12) if d%m==0 for s in (1,3)]
with open('finiteL.bin','rb') as f:
    for d,m,s,c in rows:
        w=struct.unpack('<'+'i'*(d//8),f.read(d//2))
        assert min(w)>=0 and sum(w)>0 and c*9<7000000
        assert all(gcd(k,m)==1 for k,x in zip(range(s,d,8),w) if x)
        # Several direct gap checks per case. Full enumeration is in FiniteL.cs.
        for j in {1,d//(2*m),d//(4*m),d//(8*m)}:
            assert sum(x*cost(k*j,d) for k,x in zip(range(s,d,8),w))<=c*sum(w)
    assert f.read()==b''
print('finite grid sizes, vectors, peak',len(ds),len(rows),max(r[-1] for r in rows))
print('PASS')
