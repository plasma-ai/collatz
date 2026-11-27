"""Exact finite replay of the specified normalized minus-five cut representation."""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd

from .exact import C, data, require, trace, valuation, values


def alpha(p,u,s):
    return F(p)*F(2)**u/F(3)**s


@lru_cache(None)
def core(p,u,s,exc,k_limit):
    k,a,n,_ = data(exc)
    z = F(-5*2**a-n,3**k)
    return trace(-5+alpha(p,u,s)*(z+5),F(-5),k_limit)


def solve(excursions):
    require(excursions[0] == (1,), 'specified initial lone-one cut')
    pieces = [e+C*2 for e in excursions]
    w = sum(pieces,())
    k_total,a_total,n,d = data(w)
    smax = valuation(n+5*d,3)
    require(smax == 5, 'declared whole-source denominator bound')
    found = []
    tried = 0
    for p in range(1,2*3**(smax+1)):
        if gcd(p,6)>1:
            continue
        for u in (-1,0,1):
            for s in range(-1,smax+1):
                if alpha(p,u,s)>=3:
                    continue
                tried += 1
                state = u,s
                target = ()
                for i,(exc,source) in enumerate(zip(excursions,pieces)):
                    ui,si = state
                    r = core(p,ui,si,exc,k_total)
                    if r is None:
                        break
                    ks,aas,ns,_ = data(source)
                    kr,ar,_,_ = data(r)
                    lower = -1 if excursions[(i+1)%len(pieces)] == (1,) else 0
                    uj = lower+(ui+aas-ar-lower)%3
                    padding = (ui+aas-ar-uj)//3
                    if padding<0:
                        break
                    sj = si+ks-kr-2*padding
                    y = r+C*padding
                    ky,ay,ny,_ = data(y)
                    ai,aj = alpha(p,ui,si),alpha(p,uj,sj)
                    require(ai*F(3**ky,2**ay) == aj*F(3**ks,2**aas), 'normalized slope')
                    require(F(3**ky,2**ay)*(5*ai-5)+F(ny,2**ay)
                            == aj*F(ns,2**aas)+5*aj-5, 'normalized intercept')
                    target += y
                    if len(target)>k_total or sum(target)>a_total:
                        break
                    state = uj,sj
                else:
                    if state == (u,s):
                        require(data(target)[:2] == (k_total,a_total), 'original full counts')
                        nt = data(target)[2]
                        al = alpha(p,u,s)
                        require(nt == al*n+(5*al-5)*d, 'complete identity')
                        found.append((p,u,s,sum(e>1 for e in w)-sum(e>1 for e in target),
                                      min(values(target))<min(values(w))))
    return tried,found


def check_normalized():
    cases = ([(1,),(2,)*7],[(1,)]+[(2,)]*13,
             [(1,)]+[(2,)]*13+[(2,2)],[(1,),(1,)]+[(2,)]*25+[(2,2)])
    expected = (((1,0,0,0,False),(43,0,3,3,True),(61,0,4,3,True)),
                ((1,0,0,0,False),(73,0,4,0,True)),
                ((1,0,0,0,False),),((1,0,0,0,False),))
    for case, want in zip(cases,expected):
        tried,found = solve(case)
        require(tried == 1275 and tuple(found) == want, 'complete specified normalized initial states')
