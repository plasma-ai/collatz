"""Exact asymmetric approximation forms and directed rational square-root bounds."""

from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt, lcm
from .operations import check, det3, kernel_one, series


@lru_cache(maxsize=None)
def forms(degrees, c, g, s=1, r=1):
    d0, d1, d2 = degrees
    order = sum(degrees) + 2
    f = (
        series(F(1, 3 * g ** (s - 1)), order + 1),
        series(F(-1, c * g ** (r - 1)), order + 1),
    )
    rows = [
        [
            fs[n - k] if n >= k else F(0)
            for d, fs in zip((d1, d2), f)
            for k in range(d + 1)
        ]
        for n in range(d0 + 1, order)
    ]
    v = kernel_one(rows)
    ps = [v[: d1 + 1], v[d1 + 1 :]]
    p0 = [
        -sum(
            (
                p[k] * fs[n - k]
                for p, fs in zip(ps, f)
                for k in range(min(n, len(p) - 1) + 1)
            )
        )
        for n in range(d0 + 1)
    ]
    polys = [p0] + ps
    scale = lcm(*(z.denominator for p in polys for z in p))
    ints = [[int(scale * z) for z in p] for p in polys]
    content = gcd(*(abs(z) for p in ints for z in p))
    ints = [[z // content for z in p] for p in ints]
    for n in range(order):
        value = F(ints[0][n]) if n <= d0 else F(0)
        value += sum(
            (
                p[k] * fs[n - k]
                for p, fs in zip(ints[1:], f)
                for k in range(min(n, len(p) - 1) + 1)
            )
        )
        check(value == 0, 'exact asymmetric Padé order')
    M = max(degrees)
    row = [sum((z * g ** (M - k) for k, z in enumerate(p))) for p in ints]
    common = gcd(*(abs(z) for z in row))
    row = tuple((z // common for z in row))
    return (row, common)


def sqrt_interval(q, digits=250):
    Q = 10**digits
    v = isqrt(q.numerator * Q * Q // q.denominator)
    check(
        v * v * q.denominator <= q.numerator * Q * Q < (v + 1) ** 2 * q.denominator,
        'directed square-root interval',
    )
    return (F(v, Q), F(v + 1, Q))


def error_interval(row, f):
    lo = hi = F(row[0])
    for z, (u, v) in zip(row[1:], f):
        lo += z * (u if z >= 0 else v)
        hi += z * (v if z >= 0 else u)
    upper = max(abs(lo), abs(hi))
    lower = 0 if lo <= 0 <= hi else min(abs(lo), abs(hi))
    return (F(lower), upper)


def log10_display(q):
    from math import log10

    return log10(q.numerator) - log10(q.denominator) if q else None


def test(c, g, s=1, r=1):
    f = (
        sqrt_interval(F(3 * g**s, 3 * g**s + 1)),
        sqrt_interval(F(c * g**r, c * g**r - 1)),
    )
    candidates = []
    ratios = [
        (1, 1, 1),
        (1, 2, 1),
        (1, 1, 2),
        (2, 1, 1),
        (0, 1, 1),
        (1, 0, 1),
        (1, 1, 0),
    ]
    for ratio in ratios:
        previous = None
        for m in range(1, 5):
            ds = tuple((m * d for d in ratio))
            rows, contents = ([], [])
            for ell in range(3):
                d = tuple((ds[i] + int(i == ell) for i in range(3)))
                row, content = forms(d, c, g, s, r)
                rows.append(row)
                contents.append(content)
            determinant = det3(rows)
            check(determinant != 0, 'three adjacent asymmetric forms independent')
            es = [error_interval(row, f) for row in rows]
            e_low, e_high = (max((z[0] for z in es)), max((z[1] for z in es)))
            individual_C = [F(abs(row[1]) + abs(row[2]), g) for row in rows]
            C = max(individual_C)
            product_low, product_high = (C * e_low, C * e_high)
            rec = {
                'degrees': ds,
                'log10_C': log10_display(C),
                'log10_error_upper': log10_display(e_high),
                'log10_product_upper': log10_display(product_high),
                'product_below_quarter': product_high < F(1, 4),
                'product_above_quarter': product_low > F(1, 4),
                'a_single_row_bound_already_fails': any(
                    (h * e[0] > F(1, 4) for h, e in zip(individual_C, es))
                ),
                'contents': contents,
            }
            if product_high < F(1, 4):
                rec['excluded_t_interval'] = [str(2 * C), str(1 / (2 * e_high))]
            if previous is not None:
                old_C, old_low, old_high = previous
                rec['Q_step'] = str(C / old_C)
                rec['E_step_lower'] = str(old_low / e_high)
                rec['E_greater_Q_certified'] = old_low / e_high > C / old_C
            previous = (C, e_low, e_high)
            candidates.append(rec)
    best = min(candidates, key=lambda x: x['log10_product_upper'])
    return {
        'g': g,
        'c': c,
        's': s,
        'r': r,
        'count': len(candidates),
        'best': best,
        'candidates': candidates,
    }
