"""Checks the splice/primitive-period corrections and a complete conductor bound.

The (17,27) minimum is enumerated at its unique upper-section rotation.
All assertions are explicit exceptions and remain active with Python -O.
"""

from fractions import Fraction as F
from math import gcd, isqrt

from util.changed import carry, cycle, need


def splice_and_period():
    wn = (1, 1, 1, 2, 1, 1, 4)
    xn = cycle(wn)
    need(xn[2] == -37 and xn[4] == -41, "negative unit arc endpoints")
    need(
        xn[2] + F(8) * (xn[4] - xn[2]) / (-1) == -5,
        "unit forcing single-arc integer descent",
    )
    print("UNIT_SPLICE", "-37 -> -41 along (1,2); fixed point -5", flush=True)
    w, u, m, d = (1, 1, 2, 2, 1, 3), (1, 1, 3), 3, 295
    x, y = cycle(w, m, d), cycle(u, m, d)
    delta = x[2] - x[5]
    du = 2 ** sum(u) - m ** len(u)
    correction = 2**2 * m * delta / du
    need((delta, du, correction) == (60, 5, 144), "splice exact correction")
    need(x[0] + correction == y[0] == 1121, "integral spliced target")
    need(len(set(x)) == 6 and len(set(y)) == 3, "actual primitive periods")
    f_c, g_c = d * carry(w, m), d * carry(u * 2, m)
    need(
        g_c - f_c == (2 ** sum(w) - m ** len(w)) * 144,
        "Phi(z)=z+144 conjugates the two full block maps",
    )
    print(
        "SPLICE",
        "delta=60",
        "D_target=5",
        "correction=144",
        "target_values",
        tuple(map(str, y)),
        flush=True,
    )
    print(
        "POLYNOMIAL",
        "presented counts (6,10) stay fixed;",
        "primitive period 6 -> 3",
        flush=True,
    )


def orphan():
    b, kmax = 14303, 17
    need(all(b % p for p in range(2, isqrt(b) + 1)), "14303 prime")
    need(3 + b < 2**14, "uniform exponent bound")
    # A positive denominator-b target has each phase >=1/b, hence
    # 2^A=product(3+1/y_j)<2^(14K), with no upper bound on A assumed.
    cells = [
        (k, a)
        for k in range(1, kmax + 1)
        for a in range(1, 14 * k)
        if 2**a > 3**k and (pow(2, a, b) - pow(3, k, b)) % b == 0
    ]
    need(cells == [(17, 27)], "all possible cells of primitive rank <=17")
    w0 = (2, 2, 1, 3, 1, 1, 2, 2, 1, 1, 3, 1, 1, 2, 1, 2, 1)
    x0 = cycle(w0)
    need(x0[0].denominator == b, "orphan reduced conductor")
    k, a, den = 17, 27, 2**27 - 3**17
    total, count, minimum, winner = 0, 0, None, None

    def rec(prefix, s):
        nonlocal total, count, minimum, winner
        j = len(prefix)
        if j == k - 1:
            e = a - s
            if e < 1:
                return
            w = prefix + (e,)
            total += 1
            c = carry(w)
            if den // gcd(den, c) != b:
                return
            count += 1
            v, maximum = c, c
            for e in w[:-1]:
                numerator = 3 * v + den
                need(numerator % 2**e == 0, "rotated numerator integral")
                v = numerator // 2**e
                maximum = max(maximum, v)
            if minimum is None or maximum < minimum:
                minimum, winner = maximum, w
            return
        for e in range(1, a - s - (k - 1 - j) + 1):
            if k * (s + e) < a * (j + 1):
                continue
            rec(prefix + (e,), s + e)

    rec((), 0)
    need(total == 312455 and count == 843, "complete cell census counts")
    need(F(minimum, den) == max(x0), "orphan is least maximum in its class")
    need(winner == w0, "saved minimum word")
    print(
        "ORPHAN",
        "possible cells",
        cells,
        "upper-section words",
        total,
        "denominator-14303 words",
        count,
        "least maximum",
        str(max(x0)),
        flush=True,
    )
    print(
        "ORPHAN THEOREM: no lower-rank positive rational cycle with",
        "exact reduced denominator 14303 exists for this source.",
        flush=True,
    )
