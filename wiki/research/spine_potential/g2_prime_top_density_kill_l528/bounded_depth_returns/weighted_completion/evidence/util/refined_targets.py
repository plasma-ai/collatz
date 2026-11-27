"""Exact tests of singleton-jump completion, its source, and the full symbol.

These are phase columns, not refreshed or asserted Collatz realizers.
No floating-point comparison chooses a cell or verifies an equation.
"""

import math
from fractions import Fraction as F

from .common import need


def norm(x, p=3):
    while x < 1:
        x *= p
    while x >= p:
        x /= p
    return x


def H(s, p=3):
    a, b = 1, 2**s
    while a < b:
        a *= p
    return F(a, b)


def val(R, s, x, p=3):
    y = H(s, p) * x
    return math.floor(R * y) if y < p else p * math.floor(R * y / p)


def breaks(R, m, p=3):
    points = {F(1), F(p)}
    for s in range(m + 1):
        hs = H(s, p)
        threshold = p / hs
        if 1 < threshold < p:
            points.add(threshold)
        for k in range(1, math.ceil(p * p * R) + 1):
            x = F(k) / (R * hs)
            if 1 < x < p and hs * x < p:
                points.add(x)
            x = F(p * k) / (R * hs)
            if 1 < x < p and hs * x >= p:
                points.add(x)
    return sorted(points)


def construction(m, R=F(2), p=3, singleton_k=5):
    points = breaks(R, m, p)
    coeffs, phases = [], []
    target_rows = []
    jumps = []
    for s in range(m):
        x = norm(F(singleton_k) / (R * H(s, p)), p)
        ix = points.index(x)
        gap = min(x - points[ix - 1], points[ix + 1] - x)
        eps = gap / (32 * (m + 1) ** 2)
        lo, hi = x - eps, x + eps
        diff = [val(R, r, hi, p) - val(R, r, lo, p) for r in range(m + 1)]
        need(diff[s] in (1, p), 'singleton jump size')
        need(all(a == 0 for r, a in enumerate(diff) if r != s), 'isolated row')
        weight = p // diff[s]
        phases += [lo, hi]
        coeffs += [weight, -weight]
        target_rows.append([str(lo), str(hi), weight])
        jumps.append(diff[s])
    mu = p
    rows = [
        sum(g * val(R, s, x, p) for g, x in zip(coeffs, phases)) + mu
        for s in range(m + 1)
    ]
    need(rows == [0] * m + [p], 'all exact zero rows and first failure')
    source = sum((g * x for g, x in zip(coeffs, phases)), F(0))
    need(source < 0, 'nonzero source')
    need(abs(source) <= F(p * (p - 1), 16 * (m + 1)), 'small-source bound')
    common = math.gcd(*coeffs, mu)

    # Add a homogeneous equal-cell pair that changes every value row by zero.
    a, b = max(zip(points, points[1:]), key=lambda ab: ab[1] - ab[0])
    xlo, xhi = (2 * a + b) / 3, (a + 2 * b) / 3
    need(
        all(val(R, s, xlo, p) == val(R, s, xhi, p) for s in range(m + 1)),
        'equal-cell pair',
    )
    delta = xhi - xlo
    t = math.ceil((F(1) - source) / delta)
    tuned_source = source + t * delta
    need(1 <= tuned_source < 1 + delta, 'positive source repair')
    tuned_rows = [
        rows[s] + t * (val(R, s, xhi, p) - val(R, s, xlo, p)) for s in range(m + 1)
    ]
    need(tuned_rows == rows, 'all rows unchanged by source repair')
    base_cost = sum(map(abs, coeffs)) + abs(mu)
    out = dict(
        m=m,
        p=p,
        R=str(R),
        singleton=singleton_k,
        l1=base_cost,
        primitive_l1=base_cost // common,
        mu=mu,
        J=rows[-1],
        vector_content=common,
        source=str(source),
        source_float=float(source),
        source_over_mu=float(source / mu),
        jump_counts={str(d): jumps.count(d) for d in set(jumps)},
        homogeneous_pair=[str(xlo), str(xhi), t],
        tuned_source=str(tuned_source),
        tuned_source_float=float(tuned_source),
        tuned_l1=base_cost + 2 * t,
        cells=len(points) - 1,
    )
    if m == 8 and p == 3:
        out['pairs'] = target_rows
    return out


def symbol_check():
    # X shifts by log_3(2), Y by -log_3(5).
    # psi_2 = (1/2 + X + (3/4)X^-1 + (3/5)XY)g.
    def g(u):
        return 1 / norm(u)

    samples = {F(i, 97) for i in range(97, 291)} | {F(1), F(3, 2), F(2), F(5, 2)}
    for u in samples:
        lhs = F(math.floor(2 * u)) / u
        rhs = F(1, 2) * g(u) + g(2 * u) + F(3, 4) * g(u / 2) + F(3, 5) * g(2 * u / 5)
        need(lhs == rhs, 'four-jump function identity')
    return {
        'exact_rational_samples': len(samples),
        'symbol': '1/2 + X + (3/4)X^-1 + (3/5)XY',
        'base_5_over_3_symbol': 'Y^-1 * P',
        'Y_width_P': 1,
        'claim': 'No finite Laurent Q over Q has P Q equal to a nonzero constant.',
    }


def run():
    result = {'symbol': symbol_check(), 'ternary': [], 'quinary': [], 'refined': []}
    for m in (2, 8, 19, 32, 65, 128):
        result['ternary'].append(construction(m))
    for m in (2, 8, 19):
        result['quinary'].append(construction(m, p=5, singleton_k=7))
    for old_R in (F(6, 5), F(3, 2), F(2), F(5, 2), F(13, 8)):
        R = 9 * old_R
        candidates = [
            k
            for k in range(math.floor(3 * R / 2) + 1, math.ceil(3 * R))
            if math.gcd(k, 6) == 1
        ]
        need(len(candidates) >= 2, 'two coprime-six interior integers')

        def unit(x):
            a, b = x.numerator, x.denominator
            for prime in (2, 3):
                while a % prime == 0:
                    a //= prime
                while b % prime == 0:
                    b //= prime
            return a == b == 1

        k = next(k for k in candidates if not unit(F(k) / R))
        for m in (2, 8, 19):
            rec = construction(m, R=R, singleton_k=k)
            rec['canonical_R'] = str(old_R)
            result['refined'].append(rec)
    return result
