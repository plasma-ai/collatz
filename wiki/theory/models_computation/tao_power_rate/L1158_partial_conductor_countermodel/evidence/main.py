#!/usr/bin/env python3
"""Check finite illustrations of the partial-conductor countermodel.

Parameter checks use t=2,4,8,16,32,64 symbolically, without huge powers.
Four integer corners at n=20000,L=200,M=20,T=2000 are individually maximal
and agree modulo 3^T but have incompatible next digits.
Quick mode uses t=2,64 and the first two corners.
All checks are integer arithmetic. Expected runtime a few seconds.
This checks no single-frequency sparse-budget counterexample and does not
establish the asymptotic probability lower bound by finite computation.
"""

from __future__ import annotations

import sys

from tools import Checker, evidence_parser


def parameters(checker: Checker, t: int) -> None:
    """Check the finite geometric parameter inequalities."""
    n, length, margin, terminal = t**30, t**20, t**18, t**27
    horizon = n // 2
    spacing = length + margin
    count = 1 + (horizon - terminal - length - 1) // spacing
    last = 1 + (count - 1) * spacing
    depth = 4 * length + 2 * margin
    remaining = 4 * length + margin + 1
    top = 4 * (last + length) + margin
    min_conductor = n - 2 * last + 2
    uncovered = horizon - count * (length + 1)
    checker.check(
        f't={t}: interval packing and positive number of entries',
        count > 0
        and spacing % 2 == 0
        and last + length <= horizon - terminal
        and last + spacing + length > horizon - terminal,
    )
    checker.check(
        f't={t}: marked-entry depth, separated height and terminal margin',
        top - (4 * last - 1) == remaining <= depth
        and 4 * (last + spacing) - margin - top == 2 * margin
        and last + (depth + 2) // 3 < horizon - terminal // 2
        and top < 2 * n
        and min_conductor >= 2 * terminal,
    )
    checker.check(
        f't={t}: fixed-count size capacity and uncovered-column bound',
        2 * (depth + 1) < 3 * min_conductor
        and 0 <= uncovered <= terminal + count * margin + 2 * length + margin,
    )


def integer_corner(checker: Checker, index: int) -> int:
    """Verify an individual maximal corner and return its partial constraint."""
    n, length, margin, terminal = 20000, 200, 20, 2000
    full = 3**n
    low = 3**terminal
    next_modulus = 3 * low
    depth = 4 * length + 2 * margin
    column = 1 + index * (length + margin)
    top = 4 * (column + length) + margin
    conductor = n - 2 * column + 2
    modulus = 3**conductor
    threshold_floor = modulus // (256 << depth)
    target = 1 + (index % 2) * low
    rho_class = target * pow(2, 1 - top, next_modulus) % next_modulus
    if rho_class % 2 == 0:
        rho_class += next_modulus
    rho = threshold_floor - (threshold_floor - rho_class) % (2 * next_modulus)
    lift = rho + (4 * modulus if column > 1 else 0)
    xi = lift * pow(2, top - 1, full) % full
    above = xi * pow(2, -top, modulus) % modulus
    checker.check(
        f'corner={index}: odd primitive numerator and integer size interval',
        rho > 0
        and rho % 2 != 0
        and rho % 3 != 0
        and (256 << depth) * rho <= modulus < (256 << (depth + 1)) * rho,
    )
    checker.check(
        f'corner={index}: common partial conductor and prescribed next digit',
        xi % low == 1 and xi % next_modulus == target,
    )
    checker.check(
        f'corner={index}: correct black top and white point above',
        xi * pow(2, 1 - top, modulus) % modulus == rho
        and 256 * rho <= modulus
        and min(above, modulus - above) * 256 > modulus,
    )
    if column > 1:
        left = xi * pow(2, 1 - top, 9 * modulus) % (9 * modulus)
        checker.check(
            f'corner={index}: maximality at the left edge',
            min(left, 9 * modulus - left) * 256 > 9 * modulus,
        )
    return target


def main() -> int:
    """Run the declared finite checks and report their combined exit status."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    for t in (2, 64) if args.quick else (2, 4, 8, 16, 32, 64):
        parameters(checker, t)
    corners = (0, 1) if args.quick else (0, 1, 2, 35)
    targets = [integer_corner(checker, index) for index in corners]
    checker.check(
        'corner constraints deliberately incompatible at conductor 2001',
        len(set(targets)) == 2,
    )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
