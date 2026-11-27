"""Finite-cylinder checks of the analytic squared-price bound."""
from fractions import Fraction

from .core import check


def hit(residue,B,K):
    stack=[(residue,0,0)]
    while stack:
        h,b,l=stack.pop()
        if K*2**l<3**b:
            return True
        if K*2**(l+B-b)>=3**B or h%3==1:
            continue
        modulus=3**(B-b)
        stack.append(((2*h-1)%modulus,b,l+1))
        if h%3==0 and b<B:
            stack.append(((2*h//3)%(modulus//3),b+1,l+1))
    return False


def run():
    rows = []
    for B in (5,6,7,8):
        for K in (2,4,8):
            count = sum(hit(h,B,K) for h in range(3**B))
            frequency = Fraction(count,3**B)
            check(frequency <= Fraction(1,K*K), 'finite stopped cylinders')
            rows.append((B,K,count))
    check(rows[-3:] == [(8,2,987), (8,4,159), (8,8,27)],
          'exact largest finite-cylinder counts')
    return True
