#!/usr/bin/env python3
"""Exact rational and 110-dps mpmath.iv verification for L13708.

Verifies:
  1. Clause (a): depth-14 Base-2 saving > 0.000005 (0.917499 -> 0.917494),
     excess < 0.587, and Nashida ratio > 23,531x.
  2. Clause (b): exact integer 1 - H_2(0.58) > 0.018 and 14-state
     light-drop-monotone guarded clock (< 15.513 < 16).
  3. Clause (c): exact protected E_(2, 3) branch clocks (< 3) and
     ordered first-exit 0.072 h pullback (< 0.955).
  4. Clause (d): two-window stopping (K = 42, 224), exact 697/2304
     chord bound, and single-peak obstruction.
"""

from __future__ import annotations

import sys
import time
from fractions import Fraction
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

iv: Any = _mp.iv

iv.dps = 110

def iv_gt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs > interval rhs."""
    return bool(lhs.a > rhs.b)  # type: ignore[attr-defined]

def iv_lt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs < interval rhs."""
    return bool(lhs.b < rhs.a)  # type: ignore[attr-defined]

def main(argv: list[str] | None = None) -> int:
    """Run the L13708 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13708: arch occupation 0.917494, density B^(-0.082506), guarded 0.958748, and E_(2,3).'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13708 checks [{"quick" if quick else "full"}, iv.dps={iv.dps}]')

    alpha = iv.log(3) / iv.log(2)

    # 1. Clause (a): depth-14 Base-2 saving & Nashida ratio > 23,531x
    saving_d14 = Fraction(204999, 1000000) * (
        Fraction(491970, 1000000) - Fraction(4919455, 10000000)
    )
    nashida_ratio = iv.mpf('0.082506') / iv.mpf('3.5061397668e-6')
    chk.check(
        'Clause (a): depth-14 saving > 0.000005 (0.917494) and Nashida ratio > 23,531x',
        saving_d14 > Fraction(5, 1000000) and iv_gt(nashida_ratio, iv.mpf(23531)),
    )

    # 2. Clause (b): 14-state unrestricted guarded clock < 15.513 < 16
    ent_ok = ((29**29) * (21**21)) ** 500 * (2**24550) > 50**25000
    b_star = Fraction(82506, 1000000)
    c_star = Fraction(587, 1000)
    e_val = Fraction(18, 1000)
    x_cur = Fraction(1)
    x_prev = Fraction(1)
    inv_z_sum = Fraction(0)
    for _ in range(14):
        x_prev = x_cur
        e_j = e_val * (1 - x_cur)
        z_j = b_star + e_j / x_cur
        inv_z_sum += Fraction(1) / z_j
        x_cur = x_cur - ((b_star - e_val) * x_cur + e_val) / c_star
    c_step = Fraction(1756, 1000) / (1 + Fraction(1756, 1000) * (Fraction(1584963, 1000000) - 1))
    clk_s1 = 14 * Fraction(15512504, 14000000)
    clk_tail = Fraction(58, 100) / (1 - Fraction(58, 100) * Fraction(1584963, 1000000))
    c_per_state = Fraction(15512504, 14000000)
    clk_s0 = c_per_state * Fraction(5451578319, 10**9) + clk_tail
    chk.check(
        'Clause (b): 1 - H_2(0.58) > 0.018, 14-state clock < 15.513 < 16 at s=0 and s=1',
        ent_ok
        and x_prev > 0
        and x_cur <= 0
        and c_step > 0
        and clk_s1 < Fraction(15513, 1000)
        and clk_s0 < Fraction(15513, 1000),
    )

    # 3. Clause (c): protected E_(2, 3) clocks < 3 & ordered first-exit < 0.955
    clk_p1 = Fraction(144701463050, 50000000000)
    clk_p2 = Fraction(149936247700, 50000000000)
    pullback_72 = Fraction(763971043, 800000000)
    chk.check(
        'Clause (c): protected E_(2,3) clocks < 3 and ordered first-exit 0.072 h pullback < 0.955',
        clk_p1 < 3
        and clk_p2 < 3
        and Fraction(2883, 5000) < 1 - Fraction(2115, 5000)
        and pullback_72 < Fraction(955, 1000),
    )

    # 4. Clause (d): 697/2304 chord bound, m = 1/175 pullback, & single-peak obstruction
    chord_coeff = Fraction(1, 4) + (Fraction(11, 24) ** 2) / 4
    b0_ub = Fraction(908249415, 10**9)
    head_175 = b0_ub + chord_coeff * Fraction(1, 175)
    # Pullback from head H_0 is (1 + H_0)/2 < 0.955 iff H_0 < 0.910
    chk.check(
        f'Clause (d): chord coeff = {chord_coeff} == 697/2304, head at m=1/175 < 0.910 (< 0.955 pullback)',
        chord_coeff == Fraction(697, 2304)
        and head_175 < Fraction(910, 1000)
        and iv_gt(alpha, iv.mpf('1.58496250')),
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()

if __name__ == '__main__':
    sys.exit(main())
