"""Check negative potential inequalities and complete reserve minima.

Run from the repository root:
  uv run --no-sync python wiki/theory/models_computation/L5824_negative_reserve_minima/evidence/main.py

Checks every local move at 2<=v<100000 and both minimum formulas at
K=0,...,12 and units 1,...,80. Arithmetic is exact; runtime is seconds.
The all-parameter proof is written separately. No finite inverse depth
cutoff or assertion of negative native convergence is used.
"""

from fractions import Fraction

from tools import Checker, evidence_parser
from util.core import endpoint, smaller


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    check = Checker(quiet=True)
    for v in range(2, 100000):
        check.check(
            f'P potential {v}', Fraction(16 * (4 * v + 1), 81 * v) <= Fraction(8, 9)
        )
        if v % 3 == 2:
            ratio = Fraction(8 * v + 2, 9 * v)
            check.check(f'U equality {v}', (ratio == 1) == (v == 2))
            if v > 2:
                check.check(f'U strict charge {v}', ratio <= Fraction(14, 15))
        if v % 3 == 0:
            check.check(
                f'V potential {v}', Fraction(2 * v // 3, v) * Fraction(3, 2) == 1
            )
    for phase in (3, 4):
        for k in range(13):
            for unit in range(1, 81):
                y = 3**k * unit - phase
                if y < 0:
                    continue
                if phase == 3:
                    result = 8 ** (k // 2) * 3 ** (k % 2) * unit - 3
                    word = 'UV' * (k // 2)
                elif k == 0:
                    result, word = y, ''
                else:
                    result = 2 * 8 ** ((k - 1) // 2) * 3 ** ((k - 1) % 2) * unit - 3
                    word = 'V' + 'UV' * ((k - 1) // 2)
                check.check(
                    f'attainment {phase},{k},{unit}', endpoint(y, word) == result
                )
                check.check(
                    f'complete minimum {phase},{k},{unit}',
                    smaller(y, k, result) is None,
                )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
