"""Search norm-preserving binomial units around an exact false positive.

This is a bounded first test, not an orbit exhaustion. A returned word is
reconstructed from all coefficient powers of two and checked literally.
"""
import sys
from itertools import product
from math import gcd
from collections import deque
import json,time
import flint
from common import word_data,cycle_values
from member_tests import norm,canonical
from norm_divisibility_branch import mul,best_division
from full_selector import fast_omega


def decode(v,k,e):
    if any(x<=0 or x&(x-1) for x in v):return None
    es=[r+k*(x.bit_length()-1) for r,x in enumerate(v)];M=max(es)
    ds=[M-es[(M-j*e)%k] for j in range(k)]+[0]
    ss=[(j*e-d)//k for j,d in enumerate(ds)]
    if any((j*e-d)%k for j,d in enumerate(ds)):raise RuntimeError('slots')
    w=tuple(ss[j+1]-ss[j] for j in range(k))
    return w if min(w)>=1 else None


def normalized(v):
    g=0
    for a in v:g=gcd(g,a)
    while g and g%2==0:
        v=tuple(a//2 for a in v);g//=2
    if v[0]<0:v=tuple(-a for a in v)
    return tuple(v)


def run(w,depth=3):
    k,e,_,D,C=word_data(w);f=flint.fmpz_poly([-2]+[0]*(k-1)+[1])
    v=fast_omega(w,k,e);N=norm(v,f);units=[]
    for d in range(1,k):
        if k%d:continue
        n=k//d
        for sign in [-1,1]:
            if sign==1 and n%2:continue
            u=[0]*k;u[0]=sign;u[d]=1
            inv=[0]*k
            for j in range(n):inv[j*d]=(-sign)**(n-1-j)
            if mul(u,inv,k)!=[1]+[0]*(k-1):raise RuntimeError('unit inverse')
            units.extend([(f'alpha^{d}{sign:+d}',u),(f'inverse(alpha^{d}{sign:+d})',inv)])
    seen={normalized(v)};queue=deque([(normalized(v),[])])
    words={};start=time.monotonic()
    while queue:
        v,path=queue.popleft()
        ww=decode(v,k,e)
        if ww is not None and ww not in words:
            nn=norm(v,f)
            if nn!=N:raise RuntimeError('unit norm')
            xs=cycle_values(ww)
            words[ww]=dict(word=ww,minimum=str(min(xs)),path=path,
                           best=best_division(canonical(ww),k,e,D,f))
        if len(path)==depth:continue
        for name,u in units:
            z=normalized(mul(v,u,k))
            if z not in seen:
                seen.add(z);queue.append((z,path+[name]))
    return dict(input=w,K=k,E=e,D=D,norm=N,depth=depth,states=len(seen),
                words=list(words.values()),seconds=round(time.monotonic()-start,3))


if __name__=='__main__':
    w=(1,2,1,1,2,2,1,1,1,2,2,1,2,2,3,1,1,2,1,4)
    print(json.dumps(run(w)),flush=True)
