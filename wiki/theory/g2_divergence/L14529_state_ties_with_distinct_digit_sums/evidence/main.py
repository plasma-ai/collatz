"""Check the window count and the example of an unrestricted orbit.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L14529_state_ties_with_distinct_digit_sums/evidence/main.py

Allow a few seconds with the standard library and repository harness.
Both modes use integers and fractions for the thirteen block widths,
the logarithmic margins and the orbit from eight. The general rank
and counting arguments are proved on paper.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise

from tools import Checker, evidence_parser


def log_bounds(x: Fraction) -> tuple[Fraction, Fraction]:
    """Enclose log(x) for x >= 1 by an odd series and a geometric tail."""
    y = (x - 1) / (x + 1)
    terms = 96
    lower = 2 * sum(y**i / i for i in range(1, 2 * terms, 2))
    tail = 2 * y ** (2 * terms + 1) / ((2 * terms + 1) * (1 - y * y))
    return lower, lower + tail


def check_rates(checker: Checker) -> None:
    """Use the adverse ends of the log intervals in the rank and counting bounds."""
    widths = [Fraction(1, 32)]
    for _ in range(12):
        widths.append(3 * (1 + sum(widths)) / 53)
    x = 1 + sum(widths)
    checker.check('block lengths increase', all(a < b for a, b in pairwise(widths)))
    checker.check('blocks fit', x == Fraction(33, 32) * Fraction(56, 53) ** 12 < 2)
    growth, upper = log_bounds(Fraction(9, 8))
    checker.check(
        'rank margin',
        growth - 3 * log_bounds(Fraction(8))[1] / 53 > Fraction(78, 1000000),
    )
    rate = sum(
        w * log_bounds(Fraction(15 - j, 14 - j))[0] for j, w in enumerate(widths, 1)
    )
    gap = rate - x * upper - Fraction(2, 10000)
    checker.check('net exponent exceeds 0.000434', gap > Fraction(434, 1000000))


def check_example(checker: Checker) -> None:
    """Compare the shifted state sums on the orbit from eight."""
    states = [8]
    for _ in range(11):
        states.append(states[-1] + states[-1] // 8)
    values = [
        states[i + 3] + states[i + 4] - states[i + 2] - states[i + 5] for i in range(7)
    ]
    checker.check('octal state differences', values == [0, 0, 0, 0, -1, -1, 0])
    checker.check(
        'octal digit differences',
        [9 * a - 8 * b for a, b in pairwise(values)] == [0, 0, 0, 8, -1, -9],
    )


def main() -> int:
    """Use the full set of checks in both modes."""
    evidence_parser('Check the window count and octal example.').parse_args()
    checker = Checker()
    check_rates(checker)
    check_example(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
