"""Exact integer helpers; all failures survive optimized Python."""
from fractions import Fraction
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

def state(a,r):
    A=a+1
    z=3**A*r-1
    e=v2(z)+1
    w=z+(1<<(e-1))
    be=v2(w)
    b=be-e
    vp=w>>be
    check(b>=0,'nonnegative next ascent count')
    if b==0:
        return None
    z2=3**(b+1)*vp-1
    f=v2(z2)+1
    ff=z2+(1<<(f-1))
    cf=v2(ff)
    ell=cf-f
    check(ell>=0,'nonnegative terminal ascent count')
    W=ff>>f
    check(3**A*r+(1<<(e-1))-1==(1<<(b+e))*vp,'first literal descent')
    check(3**(b+1)*vp+(1<<(f-1))-1==(1<<f)*W,'second literal descent')
    B=1<<(b+e+f)
    d=b+ell-2*a
    ratio=Fraction(3**d,2**d*r*r) if d>0 else Fraction(1,1)
    return dict(a=a,r=r,b=b,e=e,f=f,ell=ell,vp=vp,W=W,
                B=B,d=d,ratio=ratio,canonical=(r<B),small=(16*r<B))
