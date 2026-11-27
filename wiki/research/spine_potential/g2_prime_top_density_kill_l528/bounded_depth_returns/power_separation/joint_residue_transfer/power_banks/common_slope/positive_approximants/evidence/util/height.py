"""Exact L-infinity minimum in a dyadic cylinder, with odd denominator.

A Gauss-reduced basis is only used to bound the coefficient of the longer
basis vector by one. The coefficient of the shorter vector is optimized
exactly, not restricted to a small box.
"""

from __future__ import annotations

import math
from fractions import Fraction

from .arithmetic import gauss, rho, words_of_time
from .checking import require
from .scalar import exact_height_bruteforce, zres


def exact_min_height(r, t):
    b1, b2 = gauss((2**t, 0), (r, 1))
    a, b = b1
    best = None
    witness = None
    for j in (-1, 0, 1):
        c, d = j * b2[0], j * b2[1]
        if b % 2:
            parity = (1 - d) % 2
            step = 2
        elif d % 2:
            parity, step = 0, 1
        else:
            continue
        # Breakpoints of max(|a*i+c|, |b*i+d|). Between them the
        # objective is affine, so an integer minimizer in a parity class
        # is beside one of these points (including a flat interval end).
        breaks = {Fraction(0)}
        for numerator, denominator in (
            (-c, a),
            (-d, b),
            (d - c, a - b),
            (-d - c, a + b),
        ):
            if denominator:
                breaks.add(Fraction(numerator, denominator))
        for x in breaks:
            k = (x - parity) // step
            for s in (-1, 0, 1, 2):
                i = parity + step * (k + s)
                p, q = a * i + c, b * i + d
                require(q % 2 == 1, 'odd-denominator coset')
                require((p - r * q) % 2**t == 0, 'cylinder membership')
                g = math.gcd(p, q)
                p, q = p // g, q // g
                if q < 0:
                    p, q = -p, -q
                h = max(abs(p), q)
                if best is None or h < best:
                    best, witness = h, (p, q)
    require(best is not None, 'nonempty lattice coset')
    return best, witness


def run():
    brute_checks = 0
    for t in range(6, 25):
        for w in words_of_time(t):
            r, _ = rho(w)
            h, witness = exact_min_height(r, t)
            brute_h, _ = exact_height_bruteforce(r, t, h)
            require(h == brute_h, 'brute-force height check')
            brute_checks += 1
    require(
        exact_min_height(*rho('2223')) == (411, (404, 411)), 'exact repaired witness'
    )
    rows = []
    for t in range(12, 45):
        words = words_of_time(t)
        hs = [exact_min_height(*rho(w))[0] for w in words]
        lg = sorted(math.log2(h) for h in hs)
        row = dict(
            T=t, words=len(words), median_log2h=lg[len(lg) // 2], max_log2h=lg[-1]
        )
        # Use integer powers for the cutoffs, avoiding an unproved
        # floating-point inequality at a possible boundary.
        for numerator, denominator in ((3, 10), (2, 5)):
            count = sum(h**denominator <= 2 ** (numerator * t) for h in hs)
            row[f'count_{numerator}_{denominator}'] = count
        rows.append(row)
    fixtures = []
    for N, w in ((122420, '3232'), (5334230, '2232232'), (1215047510, '2223322223222')):
        for k in range(1, len(w) + 1):
            p = w[:k]
            r, t = rho(p)
            require(zres(N, t) == r, 'original source')
            h, (a, b) = exact_min_height(r, t)
            fixtures.append(
                dict(N=N, word=p, T=t, height=h, target=[a, b], log2height=math.log2(h))
            )
    return dict(brute_checked_words=brute_checks, rows=rows, fixtures=fixtures)
