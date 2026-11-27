"""Small exact checks of the Gaussian-factorial division used in regularization."""

from __future__ import annotations

import json
import math
from fractions import Fraction

from .exact import require


def qbinomial_taylor(n, k, precision):
    rows = [[1] + [0] * (precision - 1)]
    for m in range(1, n + 1):
        nxt = []
        for j in range(min(m, k) + 1):
            first = rows[j][:] if j < len(rows) else [0] * precision
            if j:
                second = rows[j - 1]
                for u in range(precision):
                    first[u] += sum(
                        math.comb(m - j, v) * second[u - v]
                        for v in range(min(m - j, u) + 1)
                    )
            nxt.append(first)
        rows = nxt
    return rows[k] if k <= n else [0] * precision


def run():
    records = []
    for n in (1, 2, 3, 7):
        for k in range(4):
            degree = n + 2 * k
            values = [qbinomial_taylor(J + n, n, k + 1)[k] for J in range(degree + 3)]
            differences = []
            while values:
                differences.append(values[0])
                values = [y - x for x, y in zip(values, values[1:])]
            require(
                all(x == 0 for x in differences[degree + 1 :]),
                'all((x == 0 for x in differences[degree + 1:]))',
            )
            records.append(
                dict(n=n, delta_degree=k, newton_degree=degree, integral=True)
            )
    Q = 8
    n = 7
    factorial = math.prod(Q**j - 1 for j in range(1, n + 1))

    def v7(z):
        e = 0
        while z % 7 == 0:
            e += 1
            z //= 7
        return e

    require(v7(factorial) == 8, 'v7(factorial) == 8')
    for J in range(1, 40):
        product = math.prod(Q ** (J + j) - 1 for j in range(n))
        require(product % factorial == 0, 'product % factorial == 0')
        require(v7(product) >= 8, 'v7(product) >= 8')
    bound = Fraction(299, 20) - Fraction(2109, 220) * Fraction(19, 12)
    require(bound == Fraction(-201, 880), 'bound == Fraction(-201, 880)')
    print(
        json.dumps(
            dict(
                test='gaussian_factorial_regularization',
                newton_checks=records,
                first_seven_adic_factorial_gain=8,
                consecutive_products_checked=39,
                optimistic_unweighted_margin_upper=str(bound),
                actual_unweighted_margin=299 / 20 - 2109 / 220 * math.log2(3),
                conditional_quotient_margin_coefficient=(299 - 41 * math.log2(3)) / 40,
            )
        ),
        flush=True,
    )
