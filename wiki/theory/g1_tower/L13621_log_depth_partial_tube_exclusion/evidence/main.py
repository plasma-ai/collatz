#!/usr/bin/env python3
"""Certified 133-bit flint.arb verification for L13621.

Verifies:
  1. Rigorous tail-bracketed C_chain = sum_(j>=1) (2 + {1 - j alpha}) 2^(-j)
     in (2.507486475969, 2.507486475970) using J = 150 and tail <= 3 * 2^(-150).
  2. Arbitrary-slope full-plateau and partial-tube thresholds (> 1016/10000
     and < 7504/10000).
  3. Balanced-density full-plateau and partial-tube thresholds (0.14564822...
     and 0.65372214...).
"""

from __future__ import annotations

import sys
import time

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.dps = 40  # ~133-bit certified ball arithmetic

LN2 = arb(2).log()
ALPHA = arb(3).log() / LN2
ONE = arb(1)
TWO = arb(2)
HALF = ONE / TWO


def main(argv: list[str] | None = None) -> int:
    """Run the L13621 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13621: C_chain and partial-tube thresholds for log_depth_case.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13621 checks [{"quick" if quick else "full"}, arb dps={ctx.dps}]')

    j_cut = 150
    c_partial = arb(0)
    floors_ok = True
    for j in range(1, j_cut + 1):
        val = ONE - arb(j) * ALPHA
        fl = val.floor()
        if not fl.is_exact():
            floors_ok = False
            break
        frac = val - fl
        if not (arb(0) < frac < ONE):
            floors_ok = False
            break
        c_partial += (TWO + frac) * (TWO ** (-j))

    tail_hi = arb(3) * (TWO ** (-j_cut))
    c_lo = c_partial
    c_hi = c_partial + tail_hi
    chk.check(
        'Tail-bracketed C_chain in (2.507486475969, 2.507486475970) with exact floors',
        floors_ok
        and bool(arb('2.507486475969') < c_lo)
        and bool(c_hi < arb('2.507486475970')),
    )

    d_full_lo = ALPHA / (TWO + c_hi) - ONE / arb(4)
    d_full_hi = ALPHA / (TWO + c_lo) - ONE / arb(4)
    dmin_lo = (arb(3) + c_lo) / (arb(4) * ALPHA + ONE)
    dmin_hi = (arb(3) + c_hi) / (arb(4) * ALPHA + ONE)
    chk.check(
        'Arbitrary-slope thresholds: Delta/d > 1016/10000 and delta_min < 7504/10000',
        bool(arb('0.10162889') < d_full_lo)
        and bool(d_full_hi < arb('0.10162890'))
        and bool(d_full_lo > arb(1016) / arb(10000))
        and bool(arb('0.75035409') < dmin_lo)
        and bool(dmin_hi < arb('0.75035410'))
        and bool(dmin_hi < arb(7504) / arb(10000)),
    )

    d_bal_lo = (arb(5) / arb(4)) * ALPHA / (arb(5) / TWO + c_hi) - ONE / arb(4)
    d_bal_hi = (arb(5) / arb(4)) * ALPHA / (arb(5) / TWO + c_lo) - ONE / arb(4)
    dbal_lo = (arb(3) + c_lo) / (arb(5) * ALPHA + HALF)
    dbal_hi = (arb(3) + c_hi) / (arb(5) * ALPHA + HALF)
    chk.check(
        'Balanced-density thresholds: Delta/d in (0.14564822, 0.14564823), delta in (0.65372214, 0.65372215)',
        bool(arb('0.14564822') < d_bal_lo)
        and bool(d_bal_hi < arb('0.14564823'))
        and bool(arb('0.65372214') < dbal_lo)
        and bool(dbal_hi < arb('0.65372215')),
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
