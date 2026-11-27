#!/usr/bin/env python3
"""Verify separate transitions with identical finite valuation profiles.

Full mode checks K=0,2,8,16, both the base profile and an extension retaining
five binary digits and three ternary digits. Quick mode checks K=0,16.
All arithmetic is exact. The transitions SWITCH frequency between them.
They are not a single stopped chain and do not refute the sparse budget.
Expected runtime a few seconds; the general obstruction is proved in prose.
"""

from __future__ import annotations

import sys

from tools import Checker, evidence_parser

EPS_DEN = 256


def v2(value: int) -> int:
    """Return the exact binary valuation of a nonzero integer."""
    if not value:
        raise ValueError('v2(0) is not a finite profile entry')
    magnitude = abs(value)
    return (magnitude & -magnitude).bit_length() - 1


def check_alias(
    checker: Checker,
    kmax: int,
    binary_digits: int,
    ternary_digits: int,
) -> None:
    """Check three separate transitions and the features they share."""
    bank = range(-kmax, kmax + 1)
    profile = [v2(3 * k - 1) for k in bank]
    precision = max(max(profile) + 1, binary_digits)
    column = 2**precision
    while True:
        factor = 3 ** (2 * column - 2)
        if factor > 12 * 2**precision and 16 * 2 ** (2 * column) <= EPS_DEN * factor:
            break
        column += 2**precision
    carry = factor // 3 - 2**precision
    period = 2 ** (precision + 1)
    n = 1 + ((100 * column + 2000) // period + 1) * period
    level, height = n, 4 * n
    entry = 2 * column + 1
    ternary_period = 2 * 3 ** (ternary_digits - 1) if ternary_digits else 1
    depths = []
    initial_frequencies = []
    tails = []
    prefix = f'K={kmax}, binary={binary_digits}, ternary={ternary_digits}'
    checker.check(
        prefix + ': carry and size constants',
        carry > 0 and carry % 2 != 0 and 4 * carry > factor and 3 * carry < factor,
    )
    for index in range(3):
        modulus = 3**level
        q = 3 ** (level - 2 * column + 2)
        cap = q.bit_length() - 1 - 8
        depth = cap if index < 2 else height - entry
        exponent = depth + 2 * column
        if ternary_digits:
            exponent -= (exponent + 1) % ternary_period
            depth = exponent - 2 * column
        top = depth + entry
        xi = 2**exponent - carry * q
        newlevel = level - 2 * column
        newmodulus = 3**newlevel
        eta = -(newmodulus - 1) // 2
        label = prefix + f', transition={index + 1}'
        checker.check(
            label + ': admissible separate first entry',
            0 < depth <= cap
            and exponent >= precision
            and top <= height
            and xi % 3 != 0
            and -modulus < 2 * xi < 0
            and (2 ** (depth + entry - 1) - xi) == carry * q
            and EPS_DEN * 2**depth <= q,
        )
        checker.check(
            label + ': actual tail residue and equal exact profiles',
            (xi - (eta << top)) % newmodulus == 0
            and 2 * eta % newmodulus == 1
            and [v2(xi + k * modulus) for k in bank] == profile
            and [v2(eta + k * newmodulus) for k in bank] == profile,
        )
        checker.check(
            label + ': uniform logarithmic-size comparability',
            16 * abs(xi) >= 3 * modulus
            and 3 * abs(xi) <= modulus
            and 3 * abs(eta) >= newmodulus
            and 2 * abs(eta) <= newmodulus,
        )
        checker.check(
            label + ': fixed binary digits agree',
            (xi + 1) % 2**precision == 0 and (eta + 1) % 2**precision == 0,
        )
        if ternary_digits:
            low = 3**ternary_digits
            checker.check(
                label + ': fixed ternary digits agree',
                xi % low == eta % low == pow(2, -1, low),
            )
        depths.append(depth)
        initial_frequencies.append(xi)
        tails.append(eta)
        level, height = newlevel, height - top
    checker.check(
        prefix + ': height exhaustion up to fixed digit adjustment',
        0 <= height < ternary_period and sum(depths) == 4 * n - 3 * entry - height,
    )
    checker.check(
        prefix + ': intermediate frequencies are deliberately different',
        all(tails[i] != initial_frequencies[i + 1] for i in range(2)),
    )


def main() -> int:
    """Run the declared finite checks and report their combined exit status."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    for kmax in (0, 16) if args.quick else (0, 2, 8, 16):
        check_alias(checker, kmax, 0, 0)
        check_alias(checker, kmax, 5, 3)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
