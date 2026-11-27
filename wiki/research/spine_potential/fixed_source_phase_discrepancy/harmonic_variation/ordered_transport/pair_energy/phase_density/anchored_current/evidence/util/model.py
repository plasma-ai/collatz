"""Exact positive-source centers and outward fourth-root intervals."""
from collections import Counter
from fractions import Fraction as F
from math import isqrt

B = 100
U = 1 << B

def bounds(o, n):
    q = (3**o << (4 * B)) >> n
    lo = isqrt(isqrt(q))
    exact = (lo**4 << n) == 3**o << (4*B)
    return F(lo, U), F(lo if exact else lo+1, U)

def orbit(m, n):
    x, o = m, 0
    for _ in range(n):
        odd = x % 2
        x = (3*x+1)//2 if odd else x//2
        o += odd
    return x, o, F(x*2**n, 3**o)

def cdf(n, z):
    counts = Counter()
    for m in range(2, z.numerator//z.denominator+1, 3):
        _, o, theta = orbit(m, n)
        if theta <= z:
            counts[o] += 1
    lo = sum((v*bounds(o,n)[0] for o,v in counts.items()), F(0))
    hi = sum((v*bounds(o,n)[1] for o,v in counts.items()), F(0))
    return lo, hi, dict(counts)
