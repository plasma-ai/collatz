"""Exact finite transfer supporting the ordered primitive-packing obstruction.

The full calculation uses the fixed 24-bit partition of the circle of
length six, sixteen observations, and thresholds nine through thirteen.
Memory stays below two GiB; all transition counts and sums are integers.
"""
from fractions import Fraction as F
import numpy as np
from tools import Checker, evidence_parser

def hit(W,T,b,primitive=True):
    size=1<<W; N=3*size
    if 3**(T-1)>2**32-1: raise ValueError('count overflow')
    j=np.arange(N,dtype=np.uint32)
    target=np.zeros(N,dtype=np.bool_)
    for k in range(b+1,W):
        high=j>>k
        condition=((high&1)==0)&(((j>>(k-b))&((1<<b)-1))==((1<<b)-1))
        condition &= (j&((1<<k)-1))!=((1<<k)-1)
        if primitive: condition &= high%3!=2
        target |= condition
    del j,high,condition
    counts=np.zeros(N,dtype=np.uint32); counts[size//2:size]=1
    for r in range(T):
        counts[target]=0
        if r+1<T:
            repeated=np.repeat(counts,3)
            counts=repeated[:N]+repeated[N:2*N]+repeated[2*N:]
            del repeated
    return 1-F(int(np.sum(counts,dtype=np.uint64)),(size//2)*3**(T-1))


def scalar_target(label,W,b):
    bits=[(label>>j)&1 for j in range(W)]
    at=0
    while at<W:
        if not bits[at]:
            at+=1
            continue
        lo=at
        while at<W and bits[at]:
            at+=1
        if lo>0 and at<W and at-lo>=b and ((label>>at)+1)%3:
            return True
    return False


def grid_probability(W,T,b):
    # Refine every preimage boundary. Each midpoint represents one equal cell.
    third=3**(T-1)
    denominator=(1<<(W-1))*third
    hits=0
    for j in range(denominator,2*denominator):
        for r in range(T):
            label=((2*j+1)*3**r//(2*third))%(3*(1<<W))
            if scalar_target(label,W,b):
                hits+=1
                break
    return F(hits,denominator)


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker=Checker()
    for W,T,b in ((6,3,2),(7,4,3),(8,4,4),(9,3,5)):
        checker.check(f'exact refined-grid transfer W={W}, T={T}, b={b}',
                      hit(W,T,b)==grid_probability(W,T,b))
    W,T=24,16
    checker.check('transition and sum integer widths are sufficient',
                  3**(T-1)<2**32 and 3*(1<<W)*3**(T-1)<2**64)
    probabilities=[hit(W,T,b) for b in range(9,14)]
    mean=sum(probabilities,F(0))
    expected=F(889670848183,3761479876608)
    checker.check('exact capped tile reward',mean==expected)
    rate=F(5,7)*mean/T
    checker.check('logarithmic mean reward exceeds the shared endpoint price',
                  rate==F(4448354240915,421285746180096) and rate>F(1,100))
    checker.check('leading windows separate after sixteen phases',3**T>2**W)
    print('Uniform tile mean:',mean)
    print('Certified mean reward per phase lower bound:',rate)
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
