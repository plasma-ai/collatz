"""Test the complementary arc after the minimum's outgoing edge.

The positive 3x+b bound is proved in the mathematical account. The test also runs the same
literal operation on signed and 5x+1 controls without extending that bound.
"""
from fractions import Fraction as F
from math import gcd
import json

from word_order import numerators
from neighbor_refinement import neighbors
from harmonic import refine_graph


def test_case(w,m,b):
    D,N=numerators(w,m)
    xs=[F(b*n,D) for n in N]
    i=xs.index(min(xs));n=xs[i]
    v=tuple(w[(i+t)%len(w)] for t in range(1,len(w)))
    dv,nv=numerators(v,m);z=F(b*nv[0],dv)
    q=xs[0].denominator;g=gcd(q,abs(dv))
    out=dict(word=w,m=m,b=b,minimum=str(n),minimum_phase=i,deleted=w[i],
             complementary_word=v,root=str(z),native_q=g)
    if m==3 and b>0:
        if not 0<z<n or not z<b*(len(w)-1):
            raise AssertionError('minimum complementary root bound')
        if w[i]==1 and g!=1:
            raise AssertionError('minimum arc conductor cancellation')
    if z<=0:
        out['result']='wrong_sign_root'
        return out
    starts={x:dict(arc=v,root=str(z),seed=str(x)) for x in neighbors(z,g)}
    out['result']=refine_graph(starts,len(w)-1,m,b,(len(w),max(xs)))
    return out
