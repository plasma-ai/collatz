"""Exact first tests of the one-sided three-factor integral construction."""

from __future__ import annotations

import json
from fractions import Fraction as F
from functools import lru_cache
from math import comb, lcm

from lcm import check_lcm

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)


def require(ok, message):
    CHECK.check(message, bool(ok))
    if not ok:
        raise RuntimeError(message)


@lru_cache(maxsize=None)
def atanh_log(z, bits=160, terms=90):
    scale = 1 << bits
    zn, zd = z.numerator, z.denominator
    pn, pd = zn, zd
    total = 0
    for j in range(terms):
        total += (2 * scale * pn) // ((2 * j + 1) * pd)
        pn *= zn * zn
        pd *= zd * zd
    tail = F(2 * pn, (2 * terms + 1) * pd) / (1 - z * z)
    return F(total, scale), F(total + terms, scale) + tail


@lru_cache(maxsize=None)
def log_bound(value):
    value = F(value)
    require(value > 0, 'positive logarithm argument')
    exponent = 0
    while value >= 2:
        value /= 2
        exponent += 1
    while value < 1:
        value *= 2
        exponent -= 1
    lo, hi = atanh_log((value - 1) / (value + 1))
    l2, h2 = atanh_log(F(1, 3))
    if exponent >= 0:
        return lo + exponent * l2, hi + exponent * h2
    return lo + exponent * h2, hi + exponent * l2


WEIGHTS = tuple(F(x, 1024) for x in (507, 512, 517))


def potential(z):
    bounds = [log_bound(abs(z - 49)), log_bound(abs(z - 25)), log_bound(z)]
    den = log_bound(1225 - z)
    return (
        sum(w * b[0] for w, b in zip(WEIGHTS, bounds)) - den[1],
        sum(w * b[1] for w, b in zip(WEIGHTS, bounds)) - den[0],
    )


def derivative(z):
    w1, w2, w3 = WEIGHTS
    return w1 / (z - 49) + w2 / (z - 25) + w3 / z + 1 / (1225 - z)


def analytic_checks():
    lo2, hi2 = log_bound(F(2))
    lo3, hi3 = log_bound(F(3))
    require(lo2 > F(2, 3), 'log2>2/3')
    den_hi = F(28, 25) + F(527, 1024) * hi2 + F(5, 1024) * hi3
    require(den_hi < F(1483, 1000), 'denominator exponent below1.483')
    neg_hi = sum(w * log_bound(F(v))[1] for w, v in zip(WEIGHTS, (3551, 3575, 3600)))
    neg_hi -= log_bound(F(2375))[0]
    require(neg_hi < F(4501, 1000), 'negative-circle exponent below4.501')
    require(den_hi + neg_hi < 6, 'coefficient growth below6')
    maxima = []
    for lo, threshold in (
        (F(10716200867, 10**9), F(-277, 100)),
        (F(38998908531, 10**9), F(-2769, 1000)),
    ):
        hi = lo + F(1, 10**9)
        require(derivative(lo) > 0 and derivative(hi) < 0, 'critical point bracket')
        upper = potential(lo)[1] + derivative(lo) * (hi - lo)
        require(upper < threshold, 'concave tangent upper bound')
        maxima.append(float(upper))
    for endpoint in (F(24336, 625), F(625, 16)):
        require(potential(endpoint)[0] > F(-6923, 2500), 'small interval lower bound')
    require(WEIGHTS[2] / 49**2 > F(1, 1176**2), 'strict concavity on both intervals')
    require(24 * 2**8 > 6125, 'ratio exceeds one half at P10000')
    require(F(643, 500) > F(9, 7), 'integral decay exceeds9/7')
    require(3**2120 > 2**14 * 25000**229, 'entropy base power comparison')
    require(26 * (22 * 600 + 29) * 25000 < 2**34, 'entropy initial polynomial factor')
    require(14 * 600 > 34 * 229, 'entropy initial exponential factor')
    require(2**14 * 31**229 > 32**229, 'entropy induction ratio')
    require(26 * (22 * 600 + 7) < 25000**2, 'n>=25000^602 gives t>=600')
    require(F(229, 40) - F(17, 3) == F(7, 120), 'positive exponent gap')
    require(F(2, 3) * 327680 > F(12288 * 120, 7), 'large-n contradiction')
    require(2**327680 > 25000**602, 'large-n entropy threshold')
    require(F(7, 9) * F(2, 3) * 327680 > 32768, 'large-n integral threshold')
    return {
        'maxima_upper_displays': maxima,
        'denominator_upper_display': float(den_hi),
        'growth_upper_display': float(den_hi + neg_hi),
    }


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def evaluate(a, x):
    out = 0
    for coefficient in reversed(a):
        out = out * x + coefficient
    return out


def integral_poly(a, lo, hi):
    return sum(
        F(coefficient * (hi ** (j + 1) - lo ** (j + 1)), j + 1)
        for j, coefficient in enumerate(a)
    )


def algebra_case(p, r):
    require(
        sum(r) == 3 * p // 2 and all(x % 2 == 0 for x in r), 'even symmetric exponents'
    )
    numerator = [1]
    for constant, exponent in zip((1176, 1200, 1225), r):
        for _ in range(exponent):
            numerator = mul(numerator, [constant, -70, 1])
    denominator = [0] * (p + 1) + [
        comb(p + 1, j) * 70 ** (p + 1 - j) * (-1) ** j for j in range(p + 2)
    ]
    work = list(numerator)
    quotient = [0] * (len(work) - len(denominator) + 1)
    for j in range(len(quotient) - 1, -1, -1):
        coefficient = work[len(denominator) - 1 + j] // denominator[-1]
        quotient[j] = coefficient
        for k, d in enumerate(denominator):
            work[k + j] -= coefficient * d
    require(
        all(x == 0 for x in work[len(denominator) - 1 :]), 'polynomial long division'
    )
    partial = {}
    for k in range(p + 1):
        num = sum(numerator[j] * comb(p + k - j, k - j) * 70**j for j in range(k + 1))
        partial[p + 1 - k] = F(num, 70 ** (p + 1 + k))
    require(partial[1] > 0, 'positive residue')
    for x in (1, 7, 23, 33, 44, 67):
        right = evaluate(quotient, x) + sum(
            a * (F(1, x**l) + F(1, (70 - x) ** l)) for l, a in partial.items()
        )
        require(
            right == F(evaluate(numerator, x), evaluate(denominator, x)),
            'partial fraction identity',
        )
    deficits = (
        max(0, 4 * p - 3 * r[0] - 4 * r[1]),
        max(0, p - r[0] - r[1]),
        max(0, 2 * p - 2 * r[1] - 2 * r[2]),
        max(0, 2 * p - 2 * r[0] - 2 * r[2]),
    )
    clearing = 70
    for prime, exponent in zip((2, 3, 5, 7), deficits):
        clearing *= prime**exponent
    for l, a in partial.items():
        require(
            (clearing * a / 840 ** (l - 1)).denominator == 1, 'endpoint power clearing'
        )
    d = lcm(*range(1, p + 1))
    for lo, hi in ((35, 40), (40, 42)):
        rational = integral_poly(quotient, lo, hi)
        for l, a in partial.items():
            if l > 1:
                rational += (
                    a
                    * F(1, l - 1)
                    * (
                        F(1, lo ** (l - 1))
                        - F(1, hi ** (l - 1))
                        + F(1, (70 - hi) ** (l - 1))
                        - F(1, (70 - lo) ** (l - 1))
                    )
                )
        require(
            (clearing * d * rational).denominator == 1, 'exact rational part integral'
        )
    return {'P': p, 'r': r, 'clearing_exponents': deficits}


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check_lcm(CHECK)
    result = {'analytic': analytic_checks()}
    cases = []
    for p in (4, 8, 12, 16, 24, 32, 48, 64):
        cases.append(algebra_case(p, (p // 2, p // 2, p // 2)))
        if p >= 8:
            cases.append(algebra_case(p, (p // 2 - 2, p // 2, p // 2 + 2)))
    result['algebra_cases'] = cases
    print(json.dumps(result, indent=2))
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
