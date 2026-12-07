#!/usr/bin/env python3
"""Exact Fraction and 133-bit flint.arb verification for L13620.

Verifies:
  1. Reflection-principle / Hoeffding bad-index bound 8 exp(-9/2) < 1/10,
     exact concentration rate 1/50, KL rate, and exact 3/4 < 4/5 margin.
  2. Certified 133-bit flint.arb enclosures for (alpha/9)^3, alpha^3/486,
     (1.01 alpha/2)^3, and (7 alpha/48)^3.
"""

from __future__ import annotations

import sys
import time
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.dps = 40  # ~133-bit certified ball arithmetic

LN2 = arb(2).log()
ALPHA = arb(3).log() / LN2
ONE = arb(1)
TWO = arb(2)


def main(argv: list[str] | None = None) -> int:
    """Run the L13620 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13620: cubic plateau entry-height floor and doubling exclusion constants.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13620 checks [{"quick" if quick else "full"}, arb dps={ctx.dps}]')

    p_bad = arb(8) * (-arb(9) / TWO).exp()
    kl_rate = (arb(1) / arb(5)) * arb(2).log() + (arb(4) / arb(5)) * (
        arb(8) / arb(9)
    ).log()
    chk.check(
        'Reflection-principle p_bad < 1/10, Hoeffding rate 1/50, KL rate, and 3/4 < 4/5',
        bool(arb('0.08887197') < p_bad < arb('0.08887198'))
        and bool(p_bad < ONE / arb(10))
        and Fraction(2, 1) * Fraction(1, 10) ** 2 == Fraction(1, 50)
        and bool(arb('0.04440300') < kl_rate < arb('0.04440301'))
        and Fraction(6, 1) * Fraction(1, 8) == Fraction(3, 4) < Fraction(4, 5),
    )

    k_opt_coef = (ALPHA / arb(9)) ** 3
    h_cubic_coef = (ALPHA**3) / arb(486)
    a3_lim = ((arb(101) / arb(100)) * ALPHA / TWO) ** 3
    dbl3_lim = (arb(7) * ALPHA / arb(48)) ** 3
    chk.check(
        'Certified 133-bit arb cubic constants (alpha/9)^3, alpha^3/486, (1.01 alpha/2)^3, (7 alpha/48)^3',
        bool(arb('0.00546172') < k_opt_coef < arb('0.00546173'))
        and bool(arb('0.00819258') < h_cubic_coef < arb('0.00819259'))
        and bool(arb('0.51278003') < a3_lim < arb('0.51278004'))
        and bool(arb('0.01234887') < dbl3_lim < arb('0.01234888')),
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
