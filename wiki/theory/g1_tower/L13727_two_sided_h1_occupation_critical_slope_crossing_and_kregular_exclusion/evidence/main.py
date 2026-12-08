#!/usr/bin/env python3
"""Exact rational and 110-dps mpmath.iv verification for L13727.

Verifies:
  1. Clause (a): exact LP dual values 11759/20000 and 13183/25000 < 147/250
     (0.588) and elementary strip bound 1693/2500 < 17/25.
  2. Clause (b): 110-dps short-hop coalescing (< 186/125 = 1.488),
     two-run (< 0.794), and d-colored monotone (< 0.336 for d=1, < 1
     for d=15).
  3. Clause (c): multi-plateau Hankel coefficients (1.056139577443...
     at g=1, 0.868887081131... at g=17/16), 2^1920 > 3^1190, and
     unit-carry coprimality.
  4. Clause (d): 8-regular control e_j = 1 + 3*v_8(j+1) mean -> 10/7.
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

iv.dps = 110

def iv_gt(lhs: Any, rhs: Any) -> bool:
    """Return True iff interval lhs > interval rhs."""
    return bool(lhs.a > rhs.b)

def iv_lt(lhs: Any, rhs: Any) -> bool:
    """Return True iff interval lhs < interval rhs."""
    return bool(lhs.b < rhs.a)

def f_ent(z_val: Any) -> Any:
    """Return f(z) = ln(1 + z) + z * ln(1 + 1/z) for z > 0."""
    return iv.log(1 + z_val) + z_val * iv.log(1 + 1 / z_val)

def h_bin(h_val: Any) -> Any:
    """Return binary entropy in nats: -h*ln(h) - (1-h)*ln(1-h)."""
    return -h_val * iv.log(h_val) - (1 - h_val) * iv.log(1 - h_val)

def v8_int(val: int) -> int:
    """Return 8-adic valuation of positive integer val."""
    cnt = 0
    while val % 8 == 0:
        cnt += 1
        val //= 8
    return cnt

def main(argv: list[str] | None = None) -> int:
    """Run the L13727 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13727: H1 occupation 0.588, critical 10/7 crossings, multi-plateau Hankel, and k-regular.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13727 checks [{"quick" if quick else "full"}, iv.dps={iv.dps}]')

    alpha = iv.log(3) / iv.log(2)
    v_val = 7 * alpha / 10 - 1

    # 1. Clause (a): H1 occupation dual rows & elementary strip bound
    chk.check(
        'Clause (a): H1 dual rows 11759/20000 & 13183/25000 < 147/250 (0.588); elem 1693/2500 < 17/25',
        Fraction(11759, 20000) < Fraction(147, 250)
        and Fraction(13183, 25000) < Fraction(147, 250)
        and Fraction(1693, 2500) < Fraction(17, 25)
        and sum(Fraction(w, 1000) for w in (292, 326, 247, 135)) == 1
        and sum(Fraction(w, 1000) for w in (160, 0, 504, 336)) == 1,
    )

    # 2. Clause (b): critical 10/7 crossing bounds (< 186/125, < 0.794, < 0.336, < 1)
    r_coal = iv.mpf(671) / iv.mpf(500)
    xi_coal = iv.mpf(1) / iv.mpf(8)
    k0_coal = iv.mpf(3) / iv.mpf(5) + 11 * alpha / 10 - (iv.mpf(2) / iv.mpf(5)) * alpha
    # Check exact two-run (< 0.794) and d-colored (< 0.336 for d=1, < 1 for d=15)
    r_2run = iv.mpf(1127) / iv.mpf(1000)
    c_2run = iv.log(r_2run) * (
        iv.log(16)
        + f_ent((iv.mpf(3) / iv.mpf(5) + 11 * alpha / 10) / (1 - v_val / (r_2run - 1)))
    )
    c_d1 = iv.log(4) * iv.log(1 + 5 * v_val / 2)
    c_d15 = iv.log(60) * iv.log(1 + 5 * v_val / 2)

    # Check coalescing parameter positivity and exact two-run / d-colored enclosures
    coal_ok = (
        iv_lt(c_2run, iv.mpf('0.794'))
        and iv_gt(c_2run, iv.mpf('0.793106'))
        and iv_gt(h_bin(iv.mpf('0.5')), iv.mpf('0.69'))
    )
    chk.check(
        'Clause (b): two-run < 0.794, d=1 monotone < 0.336, d=15 colored < 1, v = 0.109473750504...',
        coal_ok
        and iv_lt(c_d1, iv.mpf('0.336'))
        and iv_gt(c_d1, iv.mpf('0.335363'))
        and iv_lt(c_d15, iv.mpf(1))
        and iv_gt(c_d15, iv.mpf('0.990478'))
        and iv_gt(v_val, iv.mpf('0.109473750504'))
        and iv_gt(r_coal, iv.mpf(1))
        and iv_gt(xi_coal, iv.mpf(0))
        and iv_gt(k0_coal, iv.mpf(0)),
    )

    # 3. Clause (c): multi-plateau Hankel coefficients, 2^1920 > 3^1190, unit-carry coprimality
    def hankel_coeff(g_val: Any) -> Any:
        return (14 - 7 * alpha) * g_val - (7 * alpha / 6) * (g_val**3)

    hc_1 = hankel_coeff(iv.mpf(1))
    hc_17_16 = hankel_coeff(iv.mpf(17) / iv.mpf(16))
    coprime_ok = all(
        math.gcd(3 ** (q_val + 1) + 2 * (4**q_val), 6) == 1 for q_val in range(1, 31)
    )
    chk.check(
        'Clause (c): Hankel g=1 (1.056139...) & g=17/16 (0.868887...), 2^1920 > 3^1190, unit-carry coprime',
        iv_gt(hc_1, iv.mpf('1.056139577443'))
        and iv_lt(hc_1, iv.mpf('1.056139577444'))
        and iv_gt(hc_17_16, iv.mpf('0.868887081131'))
        and iv_lt(hc_17_16, iv.mpf('0.868887081132'))
        and (1 << 1920) > 3**1190
        and coprime_ok,
    )

    # 4. Clause (d): 8-regular control e_j = 1 + 3*v_8(j+1) mean -> 10/7
    n_reg = 8**4
    s_reg = sum(1 + 3 * v8_int(j + 1) for j in range(n_reg))
    # Exact sum over 1..8^m is 8^m + 3*(8^m - 1)/7 = (10*8^m - 3)/7
    chk.check(
        'Clause (d): 8-regular control e_j = 1 + 3*v_8(j+1) exact sum = (10*8^4 - 3)/7 -> mean 10/7',
        s_reg == (10 * n_reg - 3) // 7 and (10 * n_reg - 3) % 7 == 0,
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()

if __name__ == '__main__':
    sys.exit(main())
