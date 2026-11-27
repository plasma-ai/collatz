"""Test an elementary polynomial cone for the integrated residue supplier."""
from collections import defaultdict
from fractions import Fraction as F
from math import comb
from .laplace import state
from .checks import need


def run():
    for n in range(1,13):
        cutoff=256
        events=defaultdict(lambda:[F(0)]*(n+1))
        for m in range(2,cutoff+1,3):
            o,theta=state(m,n)
            if theta<=cutoff:
                events[theta][o]-=1
        for o in range(n+1):
            step=F(2**n,3**o)
            for k in range(1,int(cutoff//step)+1):
                events[k*step][o]+=F(comb(n,o),3**(o+1))
        events[F(cutoff)]
        slope=[F(0)]*(n+1)
        value=[F(0)]*(n+1)
        old=F(0)
        failed=None
        for t,jump in sorted(events.items()):
            value=[v+s*(t-old) for v,s in zip(value,slope)]
            shifted=[sum(value[j]*comb(j,k)*F(5,4)**(j-k) for j in range(k,n+1)) for k in range(n+1)]
            if any(v<0 for v in shifted) and failed is None:
                failed=t,value,shifted
            slope=[s+j for s,j in zip(slope,jump)]
            old=t
        need(failed is None, ('shifted residue cone',n,failed))
        # The discrepancy has period 3*2^n in its second derivative. Its
        # linear drift must also have nonnegative shifted coefficients.
        drift=[F(0)]*(n+1)
        for m in range(2,3*2**n,3):
            o,theta=state(m,n)
            drift[o]-=F(1,2)-theta/(3*2**n)
        for o in range(n+1):
            drift[o]-=F(comb(n,o),6*3**o)
        shifted=[sum(drift[j]*comb(j,k)*F(5,4)**(j-k) for j in range(k,n+1)) for k in range(n+1)]
        need(all(v>=0 for v in shifted), ('shifted normalized period increment',n,shifted))
    print('Rational cone: n=1..12, all real t in [0,256], and period increments passed; whole periods only through n=6')
