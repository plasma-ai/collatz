"""Exact finite remainder for two different simple-pair powers.

The owning proof first reduces all six positive
parameters to K < 194.  This driver checks a slightly larger K < 198 box,
with no parity, primitivity, sign, or slope-family sampling.
"""

from dataclasses import dataclass
from fractions import Fraction


from closure_calculus import require


def count_separation():
    # At each S, increase R to the last contracting count cell.  The
    # contraction defect decreases as R increases, so this is complete.
    m = d = 1
    r = 0
    last = None
    needed = 0
    increases = []
    for s in range(1, 43691):
        m *= 27
        d *= 32
        while 9 * m < 8 * d:
            m *= 9
            d *= 8
            r += 1
        require(m < d and 9 * m > 8 * d, "adjacent count bracketing")
        require((d - m) << 32 >= d, "2^-32 separation failed")
        b = max(0, d.bit_length() - (d - m).bit_length())
        while (d - m) << b < d:
            b += 1
        if b > needed:
            needed = b
            increases.append({"R": r, "S": s, "binary_bound": b})
        last = {"R": r, "S": s, "K": 2 * r + 3 * s, "A": 3 * r + 5 * s}
    return {"S_max": 43690, "verified_binary_bound": 32,
            "maximum_needed_binary_bound": needed,
            "bound_increases": increases, "last_cell": last}


@dataclass(frozen=True)
class Segment:
    p: int
    q: int
    j: int
    k: int
    a: int
    m: int
    d: int
    c: int
    xcarry: int


def segments(kmax):
    values = []
    # The second segment contributes at least five odd steps.
    for p in range(1, (kmax - 5) // 2 + 1):
        for q in range(1, (kmax - 5 - 2 * p) // 3 + 1):
            k, a = 2 * p + 3 * q, 3 * p + 5 * q
            m, d = 3**k, 2**a
            c = 11 * 8**p * (32**q - 27**q) // 5
            require(5 * c == 11 * 8**p * (32**q - 27**q), "pair carry")
            # Independently multiply original literal shortcut rows.
            n, kk, aa = 0, 0, 0
            for bit in "110" * p + "11100" * q:
                e = int(bit)
                n = 3**e * n + e * 2**aa
                kk += e
                aa += 1
            require((kk, aa) == (k, a), "literal pair counts")
            require(n == 5 * m + 4 * c - 5 * d, "coordinate conjugacy")
            mj, dj, cj, nj = 1, 1, 0, 0
            for j in range(1, (kmax - 5) // k + 1):
                cj = m * cj + c * dj
                nj = m * nj + n * dj
                mj *= m
                dj *= d
                require(nj == 5 * mj + 4 * cj - 5 * dj, "power carry")
                values.append(Segment(p, q, j, k * j, a * j, mj, dj, cj, nj))
    return values


def census(kmax=197):
    by_k = {}
    all_segments = segments(kmax)
    for item in all_segments:
        by_k.setdefault(item.k, []).append(item)
    tested = positive = integer_u = integer_x = 0
    repeated_positive = both_repeated_positive = 0
    sample_checks = 0
    for k1, first in sorted(by_k.items()):
        for k2, second in sorted(by_k.items()):
            if k1 + k2 > kmax:
                continue
            for c in first:
                for e in second:
                    tested += 1
                    delta = c.d * e.d - c.m * e.m
                    if delta <= 0:
                        continue
                    positive += 1
                    if c.j > 1 or e.j > 1:
                        repeated_positive += 1
                    if c.j > 1 and e.j > 1:
                        both_repeated_positive += 1
                    carry = e.m * c.c + c.d * e.c
                    n = e.m * c.xcarry + c.d * e.xcarry
                    require(n == 4 * carry - 5 * delta, "whole literal numerator")
                    if carry % delta == 0:
                        integer_u += 1
                    if n % delta == 0:
                        integer_x += 1
                    if positive % 10007 == 0:
                        u = Fraction(carry, delta)
                        v = Fraction(c.m * u + c.c, c.d)
                        require(Fraction(e.m * v + e.c, e.d) == u, "periodic closure")
                        umin = min(u, v)
                        # Both pair iterates are monotone.  Checking every
                        # simple-pair boundary also checks minimum location.
                        all_boundaries = []
                        point = u
                        for block in (c, e):
                            for _ in range(block.j):
                                all_boundaries.append(point)
                                point *= Fraction(9, 8) ** block.p
                                all_boundaries.append(point)
                                point = Fraction(27, 32) ** block.q * point + Fraction(11, 5) * (1 - Fraction(27, 32) ** block.q)
                        require(point == u, "macro sample closure")
                        require(min(all_boundaries) == umin, "two-segment minimum")
                        sample_checks += 1
    require(integer_u == 0 and integer_x == 0, "unexpected ordinary candidate")
    return {"K_max": kmax, "segments": len(all_segments), "presentations": tested,
            "positive_conductor_presentations": positive,
            "positive_with_a_repeated_segment": repeated_positive,
            "positive_with_both_segments_repeated": both_repeated_positive,
            "integer_U": integer_u, "integer_x": integer_x,
            "full_rational_sample_checks": sample_checks}
