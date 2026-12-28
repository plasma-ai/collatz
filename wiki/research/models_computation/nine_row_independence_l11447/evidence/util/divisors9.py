from itertools import combinations_with_replacement,combinations
from math import gcd,lcm,isqrt
import json
from six_cert import tri
from pathlib import Path
assert __debug__
D={int(n):v for n,v in json.loads(Path('means9.json').read_text()).items()}
def omega(n):
    p=2;k=0
    while p*p<=n:
        if n%p==0:
            k+=1
            while n%p==0:n//=p
        p+=1
    return k+int(n>1)
def divisors(n):
    for i in range(1,isqrt(n)+1):
        if n%i==0:
            if i!=1:yield i
            if n//i!=i:yield n//i
for h in (0,1,2,3):
    p=h*h
    C={n:((100-p)*x+p*y+99)//100 for n,(x,y) in D.items()}
    T=748000
    assert 610*(T-702000)>28000000
    bad=[n for n in C if 36*C[n]>=28000000]
    first=[n for n in bad if omega(n)>=3]
    high=[n for n in C if C[n]>T and not any(n%v==0 for v in first)]
    assert (max(map(C.get,high))+2*T)*3<7000000
    extra=set()
    for i,j in combinations_with_replacement(high,2):
        L=lcm(i,j)
        if any(L%v==0 for v in first):continue
        for k in divisors(L):
            if tri(i,j,k) and (C[i]+C[j]+C.get(k,T))*3>=7000000:
                extra.add(L);break
    S=sorted(set(first)|extra)
    M=[d for d in S if not any(d%v==0 for v in S if v<d)]
    print('degree times drift',h,'initial',len(bad),'extra',len(extra),'minimal',len(M),M)
    assert all(omega(d)>=3 for d in M)
