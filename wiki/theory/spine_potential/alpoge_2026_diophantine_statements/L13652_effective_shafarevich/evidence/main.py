#!/usr/bin/env python3
"""Structural and small-instance checks for L13652 (EffectiveShafarevich.lean)."""

from __future__ import annotations

import math
import sys

from tools import Checker, evidence_parser


def conductor_size(deg_f: int, prime_norms: list[int], abs_discr: int) -> float:
    """Compute conductorSize(F, S) = 1 + (1/d) sum log N(l) + log |Delta_F|."""
    return 1.0 + sum(math.log(n) for n in prime_norms) / deg_f + math.log(abs_discr)


def main(argv: list[str] | None = None) -> int:
    """Run structural checks for L13652 and return process exit code."""
    parser = evidence_parser(
        'Check L13652 (EffectiveShafarevich.lean) degree bound and conductorSize.'
    )
    parser.parse_args(argv)

    chk = Checker()

    # 1. 8g - 8 = 4 * (2g - 2) >= 8 for all g >= 2.
    deg_ok = all(8 * g - 8 == 4 * (2 * g - 2) and 8 * g - 8 >= 8 for g in range(2, 20))
    chk.check('4-canonical degree bound 8g - 8 = 4(2g - 2) >= 8 for g >= 2', deg_ok)

    # 2. conductorSize >= 1 and unnormalized log |Delta_F| quirk at d = 2.
    c_q = conductor_size(1, [2], 1)
    c_q5 = conductor_size(2, [5], 5)
    c_q5_norm = 1.0 + (math.log(5) + math.log(5)) / 2.0
    cond_ok = (
        abs(c_q - (1.0 + math.log(2))) < 1e-12
        and c_q5 > c_q5_norm
        and abs((c_q5 - c_q5_norm) - 0.5 * math.log(5)) < 1e-12
    )
    chk.check(
        'conductorSize >= 1 and unnormalized log |Delta_F| exceeds d-normalized by (1 - 1/d) log |Delta_F|',
        cond_ok,
    )

    # 3. Concrete genus-2 curve Y^2 = X^5 - X: roots {0, 1, -1, i, -i}, disc = -256 = -2^8.
    # Product of (r_i - r_j)^2 over the 5 roots of X^5 - X equals -256 (one complex conjugate pair).
    roots = [0j, 1 + 0j, -1 + 0j, 1j, -1j]
    disc_prod = 1 + 0j
    for i in range(len(roots)):
        for j in range(i + 1, len(roots)):
            disc_prod *= (roots[i] - roots[j]) ** 2
    model_ok = (
        5 <= (8 * 2 - 8)
        and abs(disc_prod.real - (-256.0)) < 1e-9
        and abs(disc_prod.imag) < 1e-9
    )
    chk.check(
        'Genus-2 model Y^2 = X^5 - X has deg 5 <= 8g - 8 = 8 and disc = -256 = -2^8',
        model_ok,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
