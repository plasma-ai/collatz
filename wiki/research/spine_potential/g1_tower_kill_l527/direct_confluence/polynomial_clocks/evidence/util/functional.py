"""Finite polynomial checks of the exact defect-series identities."""
from math import comb

def series(N,kind):
    out={}
    for n in range(N):
        c=1 if kind=='theta' else (n.bit_count()%2 if kind=='tm'
                                  else int(n>0 and n&(n-1)==0))
        if c: out[(n,comb(n,2))]=c
    return out

def substitute(poly,twist,xshift=0):
    return {(2*a+xshift,twist*a+4*b):c for (a,b),c in poly.items()}

def add(*parts):
    out={}
    for scale,poly in parts:
        for key,c in poly.items(): out[key]=out.get(key,0)+scale*c
    return {key:c for key,c in out.items() if c}


def run():
    rows=[]
    for N in (2,4,8,16,32,64):
        S=series(N,'powers'); H=series(N,'tm')
        rhs_S=add((1,{(1,0):1}),(1,substitute(series(N//2,'powers'),1)))
        rhs_H=add((1,substitute(series(N//2,'tm'),1)),
                  (1,substitute(series(N//2,'theta'),3,1)),
                  (-1,substitute(series(N//2,'tm'),3,1)))
        if S!=rhs_S or H!=rhs_H: raise ArithmeticError('functional identity')
        rows.append(dict(N=N,power_terms=len(S),tm_terms=len(H)))
    N=16
    bad_S=add((1,{(1,0):1}),(1,substitute(series(N//2,'powers'),0)))
    bad_H=add((1,substitute(series(N//2,'tm'),1)),
              (1,substitute(series(N//2,'theta'),2,1)),
              (-1,substitute(series(N//2,'tm'),2,1)))
    if bad_S==series(N,'powers') or bad_H==series(N,'tm'):
        raise ArithmeticError('wrong twist was not detected')
    return dict(identities=rows,wrong_twists_rejected=2)
