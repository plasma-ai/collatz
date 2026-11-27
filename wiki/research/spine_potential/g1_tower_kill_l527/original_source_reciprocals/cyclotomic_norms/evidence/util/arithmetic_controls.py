"""Small direct controls for the coherent alphabet, secant root and floor."""

from fractions import Fraction as F
from math import gcd, lcm
from functools import reduce
from pathlib import Path
import json

from util import arithmetic_lifts as c


def compute():
    c.CHECKS = 0
    alphabet=[]
    for d in range(-4,5):
        for e in range(-9,10):
            q=(F(d),F(e,3))
            if c.norm(q)>F(36,11):
                continue
            alphabet.append((d,e))
            if q!=(0,0):
                num=3*c.norm(q)
                c.require(num.denominator==1 and num in (1,3,4,5,9),
                          "complete finite alphabet has only primes 2,3,5")
    c.require(len(alphabet)==19,"entire radius-bounded correction alphabet")
    # Outside this enumerated box the positive quadratic form is too large:
    # 3d^2-de+e^2=(11d^2+(2e-d)^2)/4.
    c.require(F(11*4,4)>F(108,11),"every alphabet point has absolute d at most one")
    alpha=(F(-104440148,129140163),F(-303104000,387420489))
    beta=(F(-57385300,129140163),F(-43909120,387420489))
    D=lcm(*(z.denominator for q in (alpha,beta) for z in q))
    def raw(q):
        u,v=[int(D*z) for z in q]
        return [u*u-u*v+3*v*v,D*(2*u-v),D*D]
    A,B=raw(alpha),raw(beta)
    diff=[B[i]-A[i] for i in range(3)]
    content=reduce(gcd,(abs(z) for z in diff))
    primitive=[z//content for z in diff[:2]]
    if primitive[1]<0:
        primitive=[-z for z in primitive]
    c.require(primitive==[-28,1] and c.source.evaluate(primitive,28)==0,
              "explicit secant is a nonzero polynomial at the forbidden source root")
    c.require(c.source.evaluate(A,28)>0 and c.source.evaluate(A,28)==c.source.evaluate(B,28),
              "positive separate norm values do not prevent a root secant")
    floor_cases=0
    for C in range(2,41):
        first=(C*C-1).bit_length()
        for level in (first,first+1):
            N=2**level
            proposed=N//C+N%C
            period=N//gcd(N,C)
            actual=min(a+(-C*a)%N for a in range(1,period+1))
            actual=min(actual,N)
            c.require(proposed==actual,"exact complete positive affine minimum at large level")
            c.require(F(N,actual)<=C,"full positive completion cannot exceed original C")
            floor_cases+=1
    result=dict(checks=c.CHECKS,alphabet=alphabet,root=primitive,floor_cases=floor_cases)
    return result
