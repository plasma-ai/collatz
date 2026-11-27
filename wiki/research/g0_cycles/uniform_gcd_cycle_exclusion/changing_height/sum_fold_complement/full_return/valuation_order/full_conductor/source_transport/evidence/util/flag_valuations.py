"""Exact first/last differing flag identities on saturated source returns."""
from pathlib import Path
from math import lcm
import json
import random
import sys

from paired import build,period,need


def val(x,p):
    x=abs(x);need(x!=0,'nonzero difference');e=0
    while x%p==0:x//=p;e+=1
    return e


def main():
    rng=random.Random(234408)
    counts=dict(patterns=0,primitive=0,pairs=0,first_two=0,last_three=0)
    for _ in range(400):
        H=rng.randrange(1,6);n=rng.randrange(4,22);k=rng.randrange(2,6)
        gamma=[rng.randrange(1,H+3) for _ in range(n)]
        gamma[-1]=H+1
        if (1<<sum(gamma))<=3**n or period(gamma)!=n:continue
        choices=[i for i,e in enumerate(gamma*k) if e>H]
        rr=rng.randrange(1,len(choices)+1,2)
        rev=set(rng.sample(choices[:-1],rr-1))|{k*n-1}
        phases,word=build(H,gamma*k,rev)
        clearing=lcm(*(x.denominator for pair in phases for x in pair))
        phases=[(x*clearing,y*clearing) for x,y in phases]
        need(all(x.denominator==y.denominator==1 for x,y in phases),'ordinary saturation')
        WW=[int(x-(1<<H)*y) for x,y in phases]
        counts['patterns']+=1;counts['primitive']+=period(word)==len(word)
        for cut in range(n):
            for i in range(k):
                for j in range(i+1,k):
                    flags_i=[(i*n+cut+q)%(k*n) in rev for q in range(n)]
                    flags_j=[(j*n+cut+q)%(k*n) in rev for q in range(n)]
                    differences=[q for q in range(n) if flags_i[q]!=flags_j[q]]
                    if not differences:continue
                    start_i,start_j=(i*n+cut)%(k*n),(j*n+cut)%(k*n)
                    first,last=differences[0],differences[-1]
                    total=sum(gamma[(cut+q)%n] for q in range(first+1))
                    d0=WW[start_i]-WW[start_j]
                    d1=WW[(start_i+n)%(k*n)]-WW[(start_j+n)%(k*n)]
                    need(val(d0,2)==total+1,'first differing flag exact v2')
                    rho=val(clearing*((1<<H)-1),3)
                    need(val(d1,3)==rho+n-1-last,'last differing flag exact v3')
                    counts['pairs']+=1;counts['first_two']+=1;counts['last_three']+=1
    need(counts['pairs']>1000,'nonvacuous sample')
    return counts
