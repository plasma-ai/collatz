"""Check the exact endpoint comparisons in L14463.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/L14463_binary_filter_separation_by_minors/evidence/main.py

Both modes use integer powers and rational arithmetic. The proof gives
the reduction to endpoints and the determinant estimates.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser

LAMBDA = Fraction(243, 128)
RADIUS = LAMBDA - Fraction(1, 10**7)
ROWS = (
    (8, 46),
    (10, 180),
    (12, 667),
    (14, 2423),
    (15, 4607),
    (16, 8755),
    (17, 16631),
)


def minor(h: int, radius: Fraction, twice_slope: Fraction | int) -> bool:
    """Compare the squared Cramer bound with the binary determinant."""
    power = int((twice_slope - 4) * h)
    a, b = radius.as_integer_ratio()
    return (a - b) ** 2 * a**power * 4**h > (h + 1) ** (h + 1) * b ** (power + 2)


def main() -> int:
    """Check the radius choices, endpoint table and large degree estimates."""
    evidence_parser('Verify all comparisons in L14463.').parse_args()
    checker = Checker()
    checker.check('unit disk', LAMBDA**3 * (LAMBDA - 1) > 6)
    for lo, radius, power in (
        (1, Fraction(3, 2), 0),
        (15, Fraction(9, 5), 5),
        (32, RADIUS, 30),
    ):
        goal = 3 if power else 1
        factor = LAMBDA**3 * (LAMBDA - radius) * radius**power
        checker.check(f'root factor at {lo}', factor > goal * (1 + radius))
        checker.check(f'height at {lo}', 3 ** (4 * lo) > (3 * lo + 1) ** power)
        checker.check(f'first minor at {lo}', minor(lo, radius, 8))
    checker.check('end at 14', minor(14, Fraction(3, 2), 8))
    checker.check('end at 31', minor(31, Fraction(9, 5), 8))
    for slope, h in ROWS:
        checker.check(f'end at {h}', minor(h, RADIUS, slope))
    checker.check('overlap at 18000', minor(18000, RADIUS, Fraction(859, 50)))
    checker.check(
        'unit coefficients', all(2 ** (6 * h + 2) > (h + 1) ** (h + 1) for h in (1, 60))
    )
    checker.check('large root', RADIUS**250 > 2**231)
    checker.check('evaluation exponent', LAMBDA**7592 > 2**7021)
    checker.check('height logarithm', 18001 < 2**18)
    checker.check('binomial bounds', 3 * 501 < 2**11 and 3 * 1101 < 2**12)
    checker.check(
        'reciprocal log', Fraction(8, 3) ** 5 > 2**7 and Fraction(11, 4) ** 2 < 2**3
    )
    checker.check('logarithm maximum', 45000**2 < 2**31)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
