"""Exact integer helpers; all failures survive optimized Python."""
from pathlib import Path

ROOT=next(p for p in Path(__file__).resolve().parents
          if (p/'pyproject.toml').is_file() and (p/'wiki').is_dir())

def check(ok,message):
    if not ok:
        raise ValueError(message)

def v2(n):
    check(n!=0,'valuation of a nonzero integer')
    return (n & -n).bit_length()-1

def odd_cycle(m,c,n,cap=1000000):
    ys=[];es=[];y=n
    for _ in range(cap):
        check(y>0 and y%2==1,'positive odd vertex')
        ys.append(y);z=m*y+c
        check(z>0,'positive affine image')
        e=v2(z);es.append(e);y=z >> e
        if y==n:
            return ys,es
    raise ValueError('control did not close within its explicit cap')

def paths(es):
    k=len(es);answer=[]
    for i in range(k):
        s=0;p=[0]
        for j in range(k-1):
            s+=es[(i+j)%k];p.append(s)
        answer.append(p)
    return answer

def core(n):
    n=abs(n);check(n>0,'nonzero core input')
    n >>= v2(n)
    while n%3==0:
        n//=3
    return n
