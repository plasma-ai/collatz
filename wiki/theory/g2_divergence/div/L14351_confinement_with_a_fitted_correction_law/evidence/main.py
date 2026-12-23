"""Check the entropy iteration for confinement in a fixed band.

Run from the repository root with
uv run --no-sync python wiki/theory/g2_divergence/div/L14351_confinement_with_a_fitted_correction_law/evidence/main.py

Both modes check all 211 summands and the example at ratio 3.01
using exact integers, rational bounds and the repository checker.
Allow a few seconds. The projection and entropy arguments and the
application of the Subspace Theorem are separate paper deductions.
"""

from __future__ import annotations

from fractions import Fraction
from math import ceil, factorial

from tools import Checker, evidence_parser

SCALE = 10**12
LOG_LO = Fraction('0.693147')
LOG_HI = Fraction('0.693148')
K = Fraction('1.442')
LOW = Fraction('0.7936')
HIGH = Fraction('0.7937')


def round_up(x: Fraction) -> Fraction:
    """Round upwards to a multiple of one trillionth."""
    return Fraction(ceil(x * SCALE), SCALE)


def log_bounds(y: Fraction) -> tuple[Fraction, Fraction]:
    """Enclose the natural logarithm after reduction to [1,2]."""
    if not 1 <= y <= 2:
        raise ValueError(f'Logarithm argument {y} outside [1,2]')
    v = (y - 1) / (y + 1)
    low = 2 * sum(v**i / i for i in range(1, 20, 2))
    return low, low + 3 * v**21


def log_sum_upper(u: Fraction) -> Fraction:
    """Bound the binary logarithm of 2 + 2**u from above."""
    x = LOG_HI * u
    if not 0 <= x <= 4:
        raise ValueError(f'Exponential argument {x} outside [0,4]')
    high = sum(x**i / factorial(i) for i in range(21)) + 2 * x**21 / factorial(21)
    y = 2 + round_up(high)
    shift = 0
    while y >= 2:
        y /= 2
        shift += 1
    return shift + log_bounds(y)[1] / LOG_LO


def main() -> int:
    """Check the weighted sum and the margin after sixteen iterations."""
    evidence_parser(__doc__).parse_args()
    chk = Checker()
    lo, hi = log_bounds(Fraction(2))
    chk.check(
        'Bracket for ln 2 and curvature constant',
        LOG_LO < lo < hi < LOG_HI < 1 / K,
    )

    weights = [Fraction(1, 280)] * 210 + [Fraction(70, 280)]
    chk.check('Weights sum to one', sum(weights) == 1)
    total = Fraction(625, 1000)
    count = 0
    for i, weight in enumerate(weights):
        beta = 1 - Fraction(625 + i, 1000)
        t = sum(weights[i + 1 :], Fraction(0)) / (1000 * weight)
        expected = Fraction(279 - i, 1000) if i < 210 else Fraction(0)
        if t != expected or beta <= 0 or K * t + beta > LOW:
            raise ArithmeticError(f'Invalid tail weight or derivative bound at {i}')
        term = t * (1 + K / 2) + beta * log_sum_upper((HIGH - K * t) / beta)
        total += weight * round_up(term)
        count += 1
    bound = round_up(total / 2)
    chk.check('All 211 summands and derivative bounds covered', count == 211)
    chk.check(
        'Upper bound for F(0.7937)',
        bound == Fraction(793620884129, SCALE),
        f'Computed {bound}',
    )
    chk.check(
        'Sixteen iterations give a coefficient below 0.7936',
        bound - (HIGH - LOW) / 4 + (1 - LOW) / 2**16 < LOW,
    )
    chk.check(
        'Band ratio 3.01 gives exponent below 0.002404',
        301**198400 < 3**601 * 300**198400,
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
