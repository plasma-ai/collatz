"""Correlate one start rank, one start level, and one integer at both native ends."""

from __future__ import annotations

import math
from fractions import Fraction as F

from util import end_numerator as full
from util.core import numerators, require as req
from util.residue_cubes import sums


def phase_join(r, A):
    z = full.data(r, A)
    low, high = z['lo'], 3 * z['hi'] + 1
    M = high.bit_length()
    Q2 = 1 << M
    n = 0
    Q3 = 1
    while Q3 <= high:
        n += 1
        Q3 *= 3
    N = ((M + 1) * r + A - 1) // A
    t = A - r
    cuts = {0}
    for i in range(-n, N + 1):
        cuts.update(((-i * A) % r, (1 - i * A) % r, (t - i * A) % r))

    def key(q):
        return tuple(
            ((q + i * A) // r, int(0 < (q + i * A) % r < t)) for i in range(-n, N + 1)
        )

    signatures = {key(q): q for q in cuts}
    if r < 1000:
        req(
            set(signatures) == {key(q) for q in range(r)},
            'all signed-time rank classes',
        )
    surviving = set()
    left_union = set()
    right_union = set()
    sum_intersections = 0
    rows = []
    left_tags = {}
    right_tags = {}
    for sig, q in signatures.items():
        # Identical q and identical s0 are used for both directions.
        for s0 in range(1 + int(0 < q < t)):
            b2 = -pow(3, -1, Q2)
            d2 = []
            for i in range(1, N):
                p = (q + i * A) // r + s0
                b2 -= pow(3, -i - 1, Q2) * (1 << p)
                if 0 < (q + i * A) % r < t and p - 1 < M:
                    d2.append((pow(3, -i - 1, Q2) * (1 << (p - 1))) % Q2)
            b3 = 0
            d3 = []
            for j in range(1, n + 1):
                p = -((q - j * A) // r) - s0
                co = 3 ** (j - 1) * pow(2, -p, Q3) % Q3
                b3 += co
                if 0 < (q - j * A) % r < t:
                    d3.append((-co * pow(2, -1, Q3)) % Q3)
            b2 %= Q2
            b3 %= Q3
            L = {(b2 + x) % Q2 for x in sums(d2, Q2)}
            R = {(b3 + x) % Q3 for x in sums(d3, Q3)}
            L = {x for x in L if low <= x <= high and x % 2}
            R = {x for x in R if low <= x <= high and x % 2}
            joint = L & R
            if r < 100:
                for x in L:
                    left_tags.setdefault(x, []).append((q, s0))
                for x in R:
                    right_tags.setdefault(x, []).append((q, s0))
            surviving.update(joint)
            left_union.update(L)
            right_union.update(R)
            sum_intersections += len(joint)
            if joint:
                rows.append(
                    dict(rank=q, s0=s0, E2=len(d2), E3=len(d3), points=sorted(joint))
                )
    ans = dict(
        r=r,
        A=A,
        low=low,
        high=high,
        M=M,
        n=n,
        N=N,
        signatures=len(signatures),
        disjoint_native_ends=N + n < r,
        left_union=len(left_union),
        right_union=len(right_union),
        uncorrelated_join=len(left_union & right_union),
        correlated_join=len(surviving),
        sum_intersections=sum_intersections,
        excludes=len(surviving) < r,
        points=sorted(surviving),
        nonempty_classes=rows,
    )
    if r < 100:
        ans['uncorrelated_points'] = [
            dict(x=x, left=left_tags[x], right=right_tags[x])
            for x in sorted(left_union & right_union)
        ]
    return ans


def native_both(w, m, c):
    D, C = numerators(w, m)
    X = [F(c * z, D) for z in C]
    h, H = min(X), max(X)
    Q2 = 2
    M = 1
    while Q2 <= H:
        Q2 *= 2
        M += 1
    Qm = m
    n = 1
    while Qm <= H:
        Qm *= m
        n += 1
    bad = 0
    ordinary = True
    for off, x in enumerate(X):
        S = i = 0
        left = 0
        while S < M:
            left -= c * pow(m, -i - 1, Q2) * (1 << S)
            S += w[(off + i) % len(w)]
            i += 1
        left %= Q2
        T = 0
        right = 0
        for j in range(1, n + 1):
            T += w[(off - j) % len(w)]
            right += c * m ** (j - 1) * pow(2, -T, Qm)
        right %= Qm
        req(
            (left * x.denominator - x.numerator) % Q2 == 0,
            'forward exact rational phase',
        )
        req(
            (right * x.denominator - x.numerator) % Qm == 0,
            'backward exact rational phase',
        )
        lift = left + Q2 * ((right - left) * pow(Q2, -1, Qm) % Qm)
        if not h <= lift <= H:
            bad += 1
        if x.denominator == 1:
            req(lift == x, 'all ordinary native phases preserved')
        else:
            ordinary = False
    return dict(
        r=len(w),
        m=m,
        c=c,
        h=str(h),
        maximum=str(H),
        D=str(D),
        gcd=math.gcd(abs(D), C[0]),
        M=M,
        n=n,
        phase_lifts_outside=bad,
        ordinary=ordinary,
    )
