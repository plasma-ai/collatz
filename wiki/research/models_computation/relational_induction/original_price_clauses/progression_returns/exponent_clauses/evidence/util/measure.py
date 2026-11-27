"""Exact rational certificate bounds for strict asymptotic payment.
Equality-slope clauses are checked separately.
"""

from fractions import Fraction as F
from functools import lru_cache

TH = F(1024, 729)


@lru_cache(None)
def rho(a, c):
    return F(2) ** a * F(3) ** c


# p known ternary digits, normalized relative size r.
# Both are supersolutions. The minimum of them bounds the same union event.
def crude(p, r):
    return min(F(1), F(2) ** p * TH / r, F(12, 5) ** p * (TH / r) ** 2)


nodes = 0


def bound(x, p, a, c, cut):
    global nodes
    nodes += 1
    r = rho(a, c)
    if r < TH:
        return F(1)
    if p == 0:
        return crude(0, r)
    B = crude(p, r)
    if B <= cut:
        return B
    res = x % 3
    if res == 0:
        return F(0)
    mod = 3**p
    if res == 1:
        return bound(2 * x % mod, p, a + 1, c, cut)
    total = F(0)
    m = 0
    xm = x
    while True:
        tail = crude(p, rho(a + 2 * m, c))
        if tail <= cut:
            return min(B, total + tail)
        total += bound((2 * xm - 1) // 3 % (mod // 3), p - 1, a + 2 * m + 1, c - 1, cut)
        if total >= B:
            return B
        xm = 4 * xm % mod
        m += 1


def certificate(b0, I=6, J=9, cut=100000):
    if b0 not in (40, 278) or J < 6 or I < 0 or cut <= 0:
        raise ValueError('unsupported certificate domain')
    mod = 3 ** (J + I)
    den = 3 ** (J - 6)
    total = F(0)
    for t in range(den):
        b = b0 + 486 * t
        x = (pow(2, b + 1, mod) * pow(2, -I, mod) * 3**I - 1) % mod
        total += bound(x, J + I, 1 - I, I, F(1, cut))
    return total / den
