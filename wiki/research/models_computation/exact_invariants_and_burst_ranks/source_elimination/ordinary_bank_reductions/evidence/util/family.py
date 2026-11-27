"""Exact modular coordinates of the positive exponential source family."""
from functools import lru_cache

def need(ok,why):
    if not ok:raise RuntimeError(why)

def T(x,m=3,c=1):return (m*x+c)//2 if x&1 else x//2

def vt(x):
    need(x!=0,'nonzero binary valuation input')
    return (abs(x)&-abs(x)).bit_length()-1

@lru_cache(None)
def base(K):return pow(3,243*(1<<3940),1<<(3942+K))

def rv(t,K):
    mod=1<<K
    return pow(3,2479,mod)*((pow(base(K),t,1<<(3942+K))-1)>>3942)%mod
