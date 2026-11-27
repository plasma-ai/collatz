#!/usr/bin/env python3
"""Check the exact counterexamples delimiting L1151's stronger variants.

All checks use integer arithmetic. The finite checks verify the displayed
periodic and constant-excess families; the all-n constructions and the
asymptotic Subspace-Theorem argument are proved in the accompanying text.
No floating-point estimate is a premise. Full mode uses n=32,64,128;
quick mode uses n=32 and still checks both families and both mutations.
"""

import sys

from tools import Checker, evidence_parser

EPS_DEN = 1024


def centered(value, modulus):
    value %= modulus
    return value - modulus if 2 * value > modulus else value


def numerator(n, j, ell):
    """Reduced centered numerator at frequency one."""
    modulus = 3 ** (n - 2 * j + 2)
    return centered(pow(2, 1 - ell, modulus), modulus)


def black(n, j, ell):
    if not 1 <= j <= n // 2:
        return False
    modulus = 3 ** (n - 2 * j + 2)
    return EPS_DEN * abs(numerator(n, j, ell)) <= modulus


def corner(n, j, ell, rho):
    return (
        numerator(n, j, ell) == rho
        and rho % 2 != 0
        and rho % 3 != 0
        and black(n, j, ell)
        and not black(n, j, ell + 1)
        and (j == 1 or not black(n, j - 1, ell))
    )


def main():
    arguments = evidence_parser(__doc__).parse_args()
    depths = (32,) if arguments.quick else (32, 64, 128)
    checker = Checker()
    for n in depths:
        modulus = 3**n
        period = 2 * 3 ** (n - 1)
        checker.check(f'n={n}: modular period', pow(2, period, modulus) == 1)
        increments = (period - 2, 3, period - 3, 3)
        marks = []
        height = 0
        for j, increment in enumerate(increments, 1):
            height += increment
            if increment == 3:
                marks.append((j, height))
        checker.check(
            f'n={n}: actual positive-probability marked path',
            min(increments) >= 2
            and marks == [(2, period + 1), (4, 2 * period + 1)],
        )
        checker.check(
            f'n={n}: both visited corners maximal',
            corner(n, 1, period + 1, 1)
            and corner(n, 1, 2 * period + 1, 1),
        )
        checker.check(
            f'n={n}: visits lie in those triangles',
            black(n, *marks[0]) and black(n, *marks[1])
            and EPS_DEN * 9**3 <= modulus,
        )
        checker.check(
            f'n={n}: second entry above first top',
            marks[1][1] > period + 1,
        )
        checker.check(
            f'n={n}: unrestricted zero-error budget violated',
            modulus > EPS_DEN**2,
        )

        triple = ((1, 1, n, 1),
                  ((n - 10) // 2, 272, 12, 41),
                  ((n - 12) // 2, 424, 14, -55))
        checker.check(
            f'n={n}: exact constant-excess maximal corners',
            all(n - 2 * j + 2 == conductor and corner(n, j, ell, rho)
                for j, ell, conductor, rho in triple),
        )
        checker.check(
            f'n={n}: triple has fixed top span 423',
            max(row[1] for row in triple) - min(row[1] for row in triple) == 423,
        )
        checker.check(
            f'n={n}: mutated corner numerator is rejected',
            not corner(n, (n - 10) // 2, 272, 43),
        )

    checker.check(
        'constant excess: exact positive ratio',
        3**26 == 2541865828329
        and EPS_DEN**3 * 41 * 55 == 2421287813120
        and 3**26 > EPS_DEN**3 * 41 * 55,
    )
    checker.check(
        'mutated nonpositive excess inequality is rejected',
        not (3**26 <= EPS_DEN**3 * 41 * 55),
    )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
