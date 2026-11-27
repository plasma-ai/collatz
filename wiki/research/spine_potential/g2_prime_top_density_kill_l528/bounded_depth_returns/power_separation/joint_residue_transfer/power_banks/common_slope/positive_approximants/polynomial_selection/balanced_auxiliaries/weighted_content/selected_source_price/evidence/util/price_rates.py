"""Exact short-pin thresholds and delayed-bank geometric factors."""

from checks import require
import json
from fractions import Fraction as F
from math import log

for a, b, M, y in (
    (243, 128, 115, 2608289966896035103518189240573311),
    (9, 8, 1, 61132856),
    (2187, 2048, 1, 1701280529502199655554463744),
):
    c = F(M, a - b)
    xi = y + c
    r = F(a, b)
    for K in range(1, 1000):
        n = 2 * K + 1
        bound = n * n * (xi * r ** (2 * K + 1) / b**K + c / a**K)
        if b**K > n * n and bound < 1:
            print(
                json.dumps(
                    dict(
                        a=a,
                        b=b,
                        M=M,
                        y=str(y),
                        K=K,
                        h=2 * K,
                        conditional_guard=3 * K + 1,
                        norm_bound=n * n,
                        full_bound=str(bound),
                        log_bound=log(bound.numerator) - log(bound.denominator),
                        value_factor=str(F(a * a, b**3)),
                    )
                ),
                flush=True,
            )
            break
for a, b, M in ((243, 128, 115), (9, 8, 1), (2187, 2048, 1), (3, 2, 1), (5, 2, 1)):
    r = F(a, b)
    delay_factor = F(4 * b, (a - b) ** 2)
    maximum_factor = max(F(1), (r - 1) ** 2)
    value_factor = delay_factor * maximum_factor
    require(
        'price_rates: value_factor == F(4, b) if r >= 2 else value_factor == delay_factor',
        value_factor == F(4, b) if r >= 2 else value_factor == delay_factor,
    )
    print(
        json.dumps(
            dict(
                test='delayed_positive_coefficient_mass_rates',
                a=a,
                b=b,
                M=M,
                delay_factor=str(delay_factor),
                maximum_over_orders_factor=str(maximum_factor),
                value_factor=str(value_factor),
                tail_factor=str(F(4, a)),
            )
        ),
        flush=True,
    )
