"""Reconstruct the prescribed original without reading a search-output cache."""
from functools import lru_cache


@lru_cache(None)
def target_parameter():
    h=3500
    K=h+1
    M=1<<K
    wide=1<<(3942+K)
    base=pow(3,243*(1<<3940),wide)
    unit=pow(3,2479,M)*((base-1)>>3942)%M
    if unit%2!=1:raise RuntimeError('the binary exponential unit must be odd')
    root=((-3+(1<<h))*pow(unit,-1,M))%M
    t=root+M*((8-root)*pow(M,-1,9)%9)
    if t<=0 or t%9!=8:raise RuntimeError('wrong fixed original')
    v=pow(3,2479,M)*((pow(base,t,wide)-1)>>3942)%M
    if v!=(-3+(1<<h))%M:raise RuntimeError('wrong exact first shadow exit')
    return t
