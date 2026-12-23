"""Check the integer certificates for L14465.

From the repository root run
uv run --no-sync python wiki/theory/g1_tower/L14465_period_and_spread_of_unit_toll_cycles/evidence/main.py

Both modes check the five depth cutoffs and the period coefficient.
Only the standard library and the repository harness are required.
The uniform extension from each base depth is an analytic argument.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser

# Maximum drop count, first excluded depth, bound on the logarithm.
ROWS = (
    (2, 212, 337),
    (3, 299, 475),
    (5, 483, 768),
    (10, 980, 1555),
    (32, 3438, 5453),
)


def main() -> int:
    """Check every base inequality and the bounds on logarithms."""
    evidence_parser('Check the five floor-one depth cutoffs.').parse_args()
    checker = Checker()
    ell = Fraction(693, 1000)
    theta = Fraction(317, 200)
    alpha = Fraction(133, 10)
    partial = sum(Fraction(2, j * 3**j) for j in (1, 3, 5))
    checker.check('lower bound on ln 2', partial > ell)
    checker.check('upper bound on log2 3', 3**200 < 2**317)

    # Test at depth 76 with a rational lower bound on D.
    lower = Fraction(602, 5)
    checker.check('lower bound on D', 3**380 > 2**602)
    checker.check('logarithm at lower bound', (Fraction(11, 4) * lower) ** 5 < 2**42)
    checker.check('period coefficient', lower > Fraction(143, 10) * Fraction(42, 5))

    for r, d, y in ROWS:
        harmonic = sum(Fraction(1, 1 + 2 * (3 * k // 2)) for k in range(r))
        geometric = sum((d * theta) ** j for j in range(r))
        t = int(geometric * y) + 1
        power = (d * t) ** 133
        prefix = f'{r} drops at depth {d}'
        checker.check(f'{prefix} period separator', geometric * y < t)
        checker.check(
            f'{prefix} logarithm', (2**y - 1) ** 10 > (360 * r / ell) ** 10 * power
        )
        checker.check(
            f'{prefix} spread of run starts',
            (3**d - 2) ** 10 > (360 * harmonic / ell) ** 10 * power,
        )
        checker.check(f'{prefix} period tail', y * ell > alpha * (r + 1))
        checker.check(f'{prefix} depth tail', d > alpha * (r + 1))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
