"""Exact finite count repair, one-exchange closure, and local-range first test.

All comparison decisions use certified rational intervals for log_2(3).
Printed logarithms and suggested cutoffs are descriptive until separately
certified by integer powers. No inputs from a cached success file are used.
"""

import math
from fractions import Fraction as F

SCALE = 1 << 256


def log_series(d, n=100):
    low = sum((2 * SCALE // ((2 * j + 1) * d ** (2 * j + 1)) for j in range(n)))
    tail = F(2 * SCALE, (2 * n + 1) * d ** (2 * n + 1)) / (1 - F(1, d * d))
    return (low, low + n + (tail.numerator + tail.denominator - 1) // tail.denominator)


l2lo, l2hi = log_series(3)
l32lo, l32hi = log_series(5)
SLO = SCALE + SCALE * l32lo // l2hi
SHI = SCALE + (SCALE * l32hi + l2lo - 1) // l2lo
if not (SHI - SLO) * 10**60 < SCALE:
    raise AssertionError("exact_counts.py: obligation at source line 27")


def flr(m, off=F(0)):
    """Certified floor of m*log_2(3)+off; never rounds an ambiguity away."""
    if not m:
        return off.numerator // off.denominator
    a, b = (m * SLO, m * SHI) if m > 0 else (m * SHI, m * SLO)
    den = off.denominator * SCALE
    lo = (a * off.denominator + off.numerator * SCALE) // den
    hi = (b * off.denominator + off.numerator * SCALE) // den
    if not lo == hi:
        raise AssertionError((m, str(off), lo, hi))
    return lo


def cel(m, off=F(0)):
    return -flr(-m, -off)


def bands(n, width):
    """Sum U and maximum M at all exact endpoints for length <= n.

    A word's possible initial heights form a closed interval. Its lower
    endpoint is q-p*s for p <= word length. Thus the endpoints below suffice
    both for U and for the maximum M. Retaining upper endpoints as well
    only makes the endpoint sum U looser; M remains the exact maximum.
    """
    floors = {
        (m, off): flr(m, off) for m in range(-n, n + 1) for off in (F(0), width, -width)
    }

    def floor(m, off):
        return floors[m, off]

    def ceil(m, off):
        return -floor(-m, -off)

    starts = set()
    for p in range(n + 1):
        for z in (F(0), width):
            for q in range(ceil(p, -z), floor(p, width - z) + 1):
                starts.add((p, z + q))
    U, M = ([1] + [0] * n, [1] + [0] * n)
    for p, c in sorted(starts):
        q = c.numerator // c.denominator
        z = c - q
        if z:
            q -= width.numerator // width.denominator
            z = width
        cur = {0: 1}
        for j in range(1, n + 1):
            low, high = (q + ceil(j - p, z - width), q + floor(j - p, z))
            nxt = {
                v: sum((cn for u, cn in cur.items() if u < v))
                for v in range(low, high + 1)
            }
            cur = {v: cn for v, cn in nxt.items() if cn}
            count = sum(cur.values())
            U[j] += count
            M[j] = max(M[j], count)
    return (U, M, len(starts))


def exact_words(n, width):
    stack = [(0, 0, (0, 0), (0, 0))]
    ans = 0

    def less(a, b):
        m, off = (a[0] - b[0], F(b[1] - a[1]))
        if not m:
            return off < 0
        return cel(m, off) <= 0

    while stack:
        j, a, lo, hi = stack.pop()
        if j == n:
            ans += 1
            continue
        for digit in range(1, 6):
            v = (j + 1, a + digit)
            nlo, nhi = (v if less(v, lo) else lo, v if less(hi, v) else hi)
            m, off = (nhi[0] - nlo[0], F(nlo[1] - nhi[1]) - width)
            fits = off <= 0 if not m else cel(m, off) <= 0
            if fits:
                stack.append((j + 1, a + digit, nlo, nhi))
    return ans


def numerator(w):
    c, prefix = (0, 0)
    for j, a in enumerate(w):
        c += 3 ** (len(w) - 1 - j) << prefix
        prefix += a
    return c


def one_edit():
    pairs = []
    tested = 0
    for r in range(2, 256):
        A = cel(r)
        if not 3076**r < 2 * 3075**r:
            raise AssertionError("exact_counts.py: obligation at source line 121")
        if (1 << A) * 3075**r >= 3**r * 3076**r:
            continue
        b = A - r
        if not 0 < b < r:
            raise AssertionError("exact_counts.py: obligation at source line 124")
        w = [1 + (j + 1) * b // r - j * b // r for j in range(r)]
        D = (1 << A) - 3**r
        C = numerator(w)
        prefix = 0
        n = 0
        for p in range(r):
            q = (p + 1) % r
            if w[p] != w[q]:
                if q:
                    Cp = C + ((1 << w[q]) - (1 << w[p])) * (1 << prefix) * 3 ** (
                        r - p - 2
                    )
                else:
                    v = w.copy()
                    v[p], v[q] = (v[q], v[p])
                    Cp = numerator(v)
                if not Cp % D:
                    raise AssertionError((r, b, p))
                n += 1
            prefix += w[p]
        pairs.append([r, b, math.gcd(r, b), n])
        tested += n
    r, g = (256, 83)
    if not 3 ** (2000 * g) > 696**2000 * (1 << r) * r**28600:
        raise AssertionError("exact_counts.py: obligation at source line 147")
    if not F(109, 300) - F(7, 20000) - F(143, 10 * 256) > 0:
        raise AssertionError("exact_counts.py: obligation at source line 149")
    if not l2lo * 100 > 69 * SCALE:
        raise AssertionError("exact_counts.py: obligation at source line 152")
    if not 3075 * 69 > 200000:
        raise AssertionError("exact_counts.py: obligation at source line 153")
    return dict(admissible_pairs=pairs, tested_swaps=tested, large_r_from=256)
