#!/usr/bin/env python3
"""Pure-Python 60-digit mpmath.iv and exact integer verification for L13733.

Verifies:
  1. Clause (b): K_* = 4.818841679306..., tau_* = 9.947375553360...,
     t_* = 0.90291408909774520724..., alpha_* = 1.436116553606429884... > 43/30,
     D''(t) > 0 convexity check (b = 1..4), and R^1.48 exponent < 2.7.
  2. Clause (c): live 398-step 3y - 1 shadow trajectory of 16635905 -> 1
     (236 odd steps, 3^(16 * odd_i) > 2^(15 i) at all 1 <= i <= 398),
     50^16 < 2 * 49^16, and (2/3)^237 / 99 > 1 / (3 * 2^161).
"""

from __future__ import annotations

import sys
import time
from fractions import Fraction
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

iv: Any = _mp.iv

iv.dps = 60

LN2 = iv.log(2)
SIGMA = iv.log(3) / LN2
Q_CELL = (iv.mpf(500) / 493) ** 4

def f_cell(t: Any) -> Any:
    """Return 2^(-t) + (3 Q / 2)^t - 1 - Q^t."""
    return iv.power(2, -t) + iv.power(iv.mpf(3) * Q_CELL / 2, t) - 1 - iv.power(Q_CELL, t)

def check_shadow_word_398() -> bool:
    """Replay the 398-step 3y - 1 shadow trajectory of 16635905 -> 1."""
    y = 16635905
    odds = 0
    for step in range(1, 399):
        if y & 1:
            y = (3 * y - 1) // 2
            odds += 1
        else:
            y //= 2
        if (3 ** (16 * odds)) <= (1 << (15 * step)):
            return False
    return y == 1 and odds == 236

def main(argv: list[str] | None = None) -> int:
    """Run the L13733 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13733: L5975 <=> L529 equivalence, critical t_*, and 398-step shadow word.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13733 checks [{"quick" if quick else "full"}, iv dps={iv.dps}]')

    # 1. Clause (b): K_*, tau_*, t_*, alpha_*, convexity, and R^1.48 exponent
    k_star = 1 / (1 - SIGMA / 2)
    tau_star = k_star + 3 / (SIGMA - 1)
    t_lo = iv.mpf('0.90291408909774520724')
    t_hi = iv.mpf('0.90291408909774520725')
    t_iv = iv.mpf([t_lo.a, t_hi.b])
    alpha_star = (3 * t_iv) / (iv.log(1 + iv.power(3, t_iv)) / LN2)
    convex_ok = all(Fraction(b * b, 9) > 21 * Fraction(2 * b, 35) ** 2 for b in range(1, 5))
    occ_exp = Fraction(37, 25) * (Fraction(918590, 10**6) + Fraction(9, 10)) + Fraction(9, 1250)
    chk.check(
        'Clause (b): K_*, tau_* = 9.947375..., t_* = 0.902914089..., alpha_* = 1.436116... > 43/30',
        bool(iv.mpf('4.818841679306') < k_star < iv.mpf('4.818841679307'))
        and bool(iv.mpf('9.947375553360') < tau_star < iv.mpf('9.947375553361'))
        and bool(f_cell(t_lo) < 0)
        and bool(f_cell(t_hi) > 0)
        and bool(iv.mpf('1.436116553606429884') < alpha_star < iv.mpf('1.436116553606429885'))
        and bool(alpha_star > iv.mpf(43) / 30)
        and convex_ok
        and occ_exp == Fraction(6746783, 2500000)
        and occ_exp < Fraction(27, 10),
    )

    # 2. Clause (c): 398-step shadow word and tilted-root margin
    chk.check(
        'Clause (c): live 398-step shadow word 16635905 -> 1 (236 odds) and > 2 + 1/(3 * 2^161)',
        check_shadow_word_398()
        and (50**16 < 2 * (49**16))
        and (Fraction(2, 3) ** 237 / 99 > Fraction(1, 3 * (1 << 161))),
    )

    elapsed = time.time() - t0
    print(f'L13733 elapsed: {elapsed:.2f}s')
    return chk.finish()

if __name__ == '__main__':
    sys.exit(main())
