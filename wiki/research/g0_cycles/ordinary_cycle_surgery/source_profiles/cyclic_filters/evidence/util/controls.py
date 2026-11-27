"""Exact nonbinary failure and the simpler geometric-filter identity."""
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import json
from .core import numerators, need

def run():
    cases=[('nonbinary',3,47,(1,1,1,4)),
           ('negative5',3,-1,(1,2)),
           ('negative17',3,-1,(1,1,1,2,1,1,4)),
           ('five13',5,1,(1,1,5)),('five17',5,1,(1,3,3))]
    out=[]
    for name,g,b,e in cases:
        K,A=len(e),sum(e);ns,D=numerators(e,g)
        xs=[Q(b*n,D) for n in ns]
        need(all(x>0 and x.denominator==1 and x.numerator%2 for x in xs),'native integer source')
        W=[];B=0
        for a in e:W.append(2**B);B+=a
        C=[w*x for w,x in zip(W,xs)]
        def Y(z):return z[1:]+[2**A*z[0]]
        def F(z):
            return [sum(Q(2**(A*((i+j)//K)),2**(j+1))*z[(i+j)%K]
                        for j in range(K)) for i in range(K)]
        E=2**(A-K)-1;H=F(W);J=F(C)
        need(all(a-2*h==E*w for a,h,w in zip(Y(H),H,W)),'geometric pole identity')
        need(all(a-g*j==b*h for a,j,h in zip(Y(J),J,H)),'complete filtered recurrence')
        need(all(min(xs)<j/h<max(xs) for j,h in zip(J,H)),'strict convex shadow bounds')
        need(all((g-2)*j==E*c-b*h for j,c,h in zip(J,C,H)),'general multiplier evaluation')
        V=[2*h-E*w for h,w in zip(H,W)]
        out.append(dict(name=name,g=g,b=b,word=e,states=[str(x) for x in xs],H=[str(x) for x in H],V=[str(x) for x in V]))
        if name=='nonbinary':
            need(xs==[65,121,205,331] and H==[2,11,36,100] and V==[-3,8,44,144],'exact nonbinary shadow failure')
            need(A<2*K and D>0,'nonbinary ordinary-count region')
    return out
