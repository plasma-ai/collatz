"""Exact ingredient and finite-prefix tests for L6000.

Run from repository root with uv run --no-sync python <this file>.
Full: compression for every n<=2^k, k<=14; distinct trajectory samples
from 1..1000 plus the ten named stress starts; at most 5000 states each.
Quick: k<=10, starts 1..100 plus the same ten stresses. Exact integers
and Fractions only. A cap truncates a sampled finite segment, never
asserts infinite behavior. The proof establishes the universal theorem.
Dependencies: Python standard library, tools harness. Typically seconds.
"""
import sys
from fractions import Fraction as F
from math import comb
from tools import Checker, evidence_parser


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def step(x):
    return (3*x+1)//2 if x & 1 else x//2


def main():
    args=evidence_parser('Verify exact ingredients and finite segments of L6000.').parse_args()
    check=Checker()
    check.check('exact compression, binomial, and terminal constants',
                3**24 < 2**39 and 5**40 < 2**55*3**24 and 3**40 < 2**79)
    kmax=10 if args.quick else 14
    for k in range(1,kmax+1):
        tail=sum(comb(k,a) for a in range(k+1) if 5*a>3*k)
        require(tail**40<2**(39*k),'exceptional word count')
        for m in range(1,2**k+1):
            x,a=m,0
            for _ in range(k):
                a+=x&1
                x=step(x)
            require(F(x)<=3**a+F(3,2)**a-1,'affine compression')
    check.check(f'exact compression and binomial checks through k={kmax}',True)
    starts=list(range(1,(100 if args.quick else 1000)+1))
    starts += [27,31,47,251,63728127,156977263]+[2**k-1 for k in (12,24,48,96)]
    for m in starts:
        xs,seen,x=[],set(),m
        for _ in range(5000):
            if x in seen:
                break
            seen.add(x);xs.append(x);x=step(x)
        for k in range(min(max(xs).bit_length(),32)+1):
            count=sum(x<=2**k for x in xs)
            tail=sum(comb(k,a) for a in range(k+1) if 5*a>3*k)
            require(count<=k+2*3**(3*k//5)+tail,'terminal-segment census')
            require(count**40<=4**40*2**(39*k),'uniform dyadic census')
    check.check(f'finite distinct segments from {len(starts)} selected starts',True)
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
