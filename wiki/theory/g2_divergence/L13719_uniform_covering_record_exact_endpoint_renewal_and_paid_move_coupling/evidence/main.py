#!/usr/bin/env python3
"""Exact rational and 140-dps mpmath.iv verification for L13719.

Verifies:
  1. Clause (a): 140-dps c > 0.048242247144 -> A < 3.155816165081,
     B > 0.004179872198, B_pin > 0.005573123291, and (ln 2)^3 / 27.
  2. Clause (b): exact b = 1/2 endpoint renewal arithmetic (4^25 > 3^30,
     3^19 > 8^10, ord_(3^m)(8) = 2 * 3^(m - 2)) and central binomials.
  3. Clause (c): exact Shmerkin bracket (281723/62212, 225/49] of width
     193273/3048388 < 0.064 and period-49 integer gate.
  4. Clause (d): exact 11-move witness reaching M_11 =
     3,118,956,667,413,107,126,283 and 2-move cutoff witness.
"""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

iv: Any = _mp.iv

iv.dps = 140

def iv_gt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs > interval rhs."""
    return bool(lhs.a > rhs.b)  # type: ignore[attr-defined]

def iv_lt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs < interval rhs."""
    return bool(lhs.b < rhs.a)  # type: ignore[attr-defined]

def paid_move(x_val: int, mult: int, d_off: int, f_free: int) -> int:
    """Apply one L13506 paid move (mult in {9, 27, 81}, |d_off| <= 44, f_free >= 0)."""
    num = mult * x_val + d_off
    if num % 8 != 0:
        raise RuntimeError(f'Paid step not divisible by 8: {mult}*{x_val}+{d_off}')
    cur = num // 8
    for _ in range(f_free):
        if cur % 8 != 0:
            raise RuntimeError(f'Free step not divisible by 8 at {cur}')
        cur = (27 * cur) // 8
    return cur

def main(argv: list[str] | None = None) -> int:
    """Run the L13719 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13719: covering record, exact b=1/2 renewal, Shmerkin width < 0.064, and M_11.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13719 checks [{"quick" if quick else "full"}, iv.dps={iv.dps}]')

    ln2 = iv.log(2)

    # 1. Clause (a): covering conversions c -> A, B, B_pin
    c_lb = iv.mpf('0.048242247144252')
    a_ub = ln2 / iv.sqrt(c_lb)
    b_lb = c_lb * ln2 / 8
    b_pin_lb = iv.mpf('0.048241904013336947') * ln2 / 6
    thresh_a3 = (ln2**3) / 27
    chk.check(
        'Clause (a): c > 0.048242247144 -> A < 3.155816165081, B > 0.004179872198, B_pin > 0.005573123291',
        iv_lt(a_ub, iv.mpf('3.155816165081'))
        and iv_gt(b_lb, iv.mpf('0.004179872198'))
        and iv_gt(b_pin_lb, iv.mpf('0.005573123291'))
        and iv_gt(thresh_a3, iv.mpf('0.012334246369'))
        and iv_lt(thresh_a3, iv.mpf('0.012334246370')),
    )

    # 2. Clause (b): exact b = 1/2 renewal arithmetic & central binomials
    ord_ok = True
    for m_pow in range(3, 16):
        mod = 3**m_pow
        ord_exp = 2 * (3 ** (m_pow - 2))
        if pow(8, ord_exp, mod) != 1 or pow(8, ord_exp // 2, mod) == 1:
            ord_ok = False
        if m_pow >= 4 and pow(8, ord_exp // 3, mod) == 1:
            ord_ok = False

    binom_ok = all(
        (math.comb(2 * ell, ell) ** 2) * (1 + ell) <= (4 ** (2 * ell))
        for ell in range(1, 61)
    )
    chk.check(
        'Clause (b): 4^25 > 3^30, 3^19 > 8^10, ord_(3^m)(8) = 2*3^(m-2) (m=3..15), central binomials',
        4**25 > 3**30
        and 3**19 > 8**10
        and Fraction(99, 100) * Fraction(51, 50) - 1 == Fraction(49, 5000)
        and ord_ok
        and binom_ok,
    )

    # 3. Clause (c): Shmerkin bracket (281723/62212, 225/49] width < 0.064 & period-49 gate
    h_lo = Fraction(500, 2263)
    beta_f = Fraction(28, 125)
    sigma_lo = Fraction(4) + 3 * (1 - 4 * h_lo) / (4 * h_lo - beta_f)
    sigma_hi = Fraction(225, 49)
    width = sigma_hi - sigma_lo
    gate_49 = (8**49) * (57049**80) * (67500**145) > 100000**225
    chk.check(
        'Clause (c): sigma_*(phi) in (281723/62212, 225/49], width = 193273/3048388 < 0.064, period-49 gate',
        sigma_lo == Fraction(281723, 62212)
        and width == Fraction(193273, 3048388)
        and width < Fraction(64, 1000)
        and gate_49
        and (8 * 71) % 81 == 1
        and pow(8, 9, 81) == 80,
    )

    # 4. Clause (d): exact 11-move M_11 witness & 2-move cutoff witness
    moves_11 = (
        (-25, 0),
        (41, 0),
        (-12, 2),
        (20, 3),
        (41, 1),
        (3, 3),
        (30, 1),
        (-13, 4),
        (15, 1),
        (-23, 1),
        (-24, 4),
    )
    val = 1
    for d_off, f_free in moves_11:
        val = paid_move(val, 81, d_off, f_free)
    m11_target = 3118956667413107126283

    cut_start = 326629611646
    cut_mid = paid_move(cut_start, 81, 34, 10)
    cut_end = paid_move(cut_mid, 27, -24, 6)
    chk.check(
        f'Clause (d): exact M_11 = {m11_target} and 2-move cutoff witness {cut_end} > M_11',
        val == m11_target and cut_end == 3163040831695898967237 and cut_end > m11_target,
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()

if __name__ == '__main__':
    sys.exit(main())
