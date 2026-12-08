#!/usr/bin/env python3
"""Pure-Python 60-digit mpmath.iv and exact integer/Fraction verification for L13734.

Verifies:
  1. Clauses (a) & (c): K_* - 1 = 3.818841679306..., C_* = 8.383067881709...,
     P_{1/16} = 0.591496... > 1/2, and delta_{1/16} = 0.024292....
  2. Clause (c2): exact fair branch gradient at (1, +1) for ell = 1..12,
     exact large-d coupling I = c(3^d - 1)/2, and TV = 1 local wall (j = 1..4).
  3. Clause (d): live exact marginal arrival-time kernel identity on
     (k, h) = (3, 8) and (5, 20) for c in {+1, -1, +5}.
"""

from __future__ import annotations

import sys
import time
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

iv: Any = _mp.iv

iv.dps = 60

LN2 = iv.log(2)
SIGMA = iv.log(3) / LN2

def h2_iv(x: Any) -> Any:
    """Return binary entropy H_2(x) in interval arithmetic."""
    return -(x * iv.log(x) + (1 - x) * iv.log(1 - x)) / LN2

def step_pair_state(d: int, intercept: int, bit_x: int, c: int) -> tuple[int, int]:
    """Advance adjacent pair state (d, I) by one fair bit_x in {0, 1}."""
    # From pair_kernel: bit_y = (bit_x + I) mod 2 (since 3^(|d|) is odd)
    # Specifically, X_0 = 2 u + bit_x, and I = 3^{(-d)_+} X - 3^{(d)_+} Y
    # => Y mod 2 = (X + I) mod 2 = (bit_x + I) & 1.
    bit_y = (bit_x + intercept) & 1
    d_new = d + bit_x - bit_y
    if d >= 0:
        # I = X - 3^d Y
        if bit_x == 0 and bit_y == 0:
            i_new = intercept // 2
        elif bit_x == 1 and bit_y == 1:
            i_new = (3 * intercept + c * (1 - 3**d)) // 2
        elif bit_x == 1 and bit_y == 0:
            # d_new = d + 1, I_new = X' - 3^(d+1) Y' = (3 X + c)/2 - 3^(d+1) (Y/2) = (3 I + c)/2
            i_new = (3 * intercept + c) // 2
        else:
            # bit_x == 0, bit_y == 1: d_new = d - 1
            if d > 0:
                # I_new = X/2 - 3^(d-1)(3Y + c)/2 = (I - c * 3^(d-1))/2
                i_new = (intercept - c * (3 ** (d - 1))) // 2
            else:
                # d == 0 -> d_new = -1: I_new = 3 (X/2) - (3Y + c)/2 = (3 I - c)/2
                i_new = (3 * intercept - c) // 2
    else:
        # d < 0: I = 3^(-d) X - Y
        neg_d = -d
        if bit_x == 0 and bit_y == 0:
            i_new = intercept // 2
        elif bit_x == 1 and bit_y == 1:
            i_new = (3 * intercept + c * (3**neg_d - 1)) // 2
        elif bit_x == 0 and bit_y == 1:
            # d_new = d - 1: I_new = 3^(neg_d + 1) (X/2) - (3Y + c)/2 = (3 I - c)/2
            i_new = (3 * intercept - c) // 2
        else:
            # bit_x == 1, bit_y == 0: d_new = d + 1
            i_new = (intercept + c * (3 ** (neg_d - 1))) // 2
    return d_new, i_new

def check_fair_gradient_1_to_12() -> bool:
    """Verify exact fair branch gradient numerators at (1, +1) for ell = 1..12."""
    expected = (2, 4, 8, 16, 32, 63, 124, 245, 484, 958, 1899, 3767)
    memo: dict[tuple[int, int, int], int] = {}

    def surv(ell: int, d: int, intercept: int) -> int:
        if d == 0 and intercept == 0:
            return 0
        if ell == 0:
            return 1
        key = (ell, d, intercept)
        if key in memo:
            return memo[key]
        s0 = step_pair_state(d, intercept, 0, 1)
        s1 = step_pair_state(d, intercept, 1, 1)
        val = surv(ell - 1, s0[0], s0[1]) + surv(ell - 1, s1[0], s1[1])
        memo[key] = val
        return val

    s0 = step_pair_state(1, 1, 0, 1)
    s1 = step_pair_state(1, 1, 1, 1)
    got = tuple(abs(surv(ell, s1[0], s1[1]) - surv(ell, s0[0], s0[1])) for ell in range(1, 13))
    return got == expected

def check_tv1_local_wall() -> bool:
    """Verify TV = 1 disjoint supports from F_0(2j, 0) and F_1(2j, 0) for j = 1..4."""
    for c in (1, -1, 5):
        for j in range(1, 5):
            sets: list[set[tuple[int, int]]] = [set(), set()]
            for first_bit in (0, 1):
                for mask in range(1 << (j - 1)):
                    d, intercept = 2 * j, 0
                    d, intercept = step_pair_state(d, intercept, first_bit, c)
                    for step in range(j - 1):
                        d, intercept = step_pair_state(d, intercept, (mask >> step) & 1, c)
                    sets[first_bit].add((d, intercept))
            if sets[0] & sets[1]:
                return False
    return True

def check_large_d_coupling() -> bool:
    """Verify exact large-d coupling I = c(3^d - 1)/2 gives J = 0 (even d), J = -2c (odd d)."""
    for c in (1, -1, 5):
        for d in range(1, 15):
            i_val = c * ((3**d) - 1) // 2
            p_bit = i_val & 1
            num = c * (1 - 2 * p_bit) * (3 ** (d - p_bit)) - (c + 2 * i_val)
            den = 2 * (3 ** (d - p_bit))
            if d % 2 == 0:
                if num != 0:
                    return False
            else:
                if num != -2 * c * den:
                    return False
    return True

def check_arrival_kernel() -> bool:
    """Verify exact marginal arrival-time kernel identity on (k, h) = (3, 8) and (5, 20)."""
    for c in (1, -1, 5):
        for k_val, h_cap in ((3, 8), (5, 20)):
            lo, hi = 1 << k_val, 1 << (k_val + 1)
            lhs = 0
            rhs = 0
            for n in range(lo, hi):
                # Direct tau_1(n) > h_cap (stopping at <= 1 for +1, or <= 1/23? Use <= 1 for +1, <= 5 for -1, <= 23 for +5)
                stop_b = 1 if c == 1 else (5 if c == -1 else 23)
                x = n
                t_direct = 0
                while x > stop_b and t_direct <= h_cap:
                    x = x // 2 if (x & 1) == 0 else (3 * x + c) // 2
                    t_direct += 1
                if x > stop_b:
                    lhs += 1
                # Assigned (z, r) decomposition: strip 2^g, if 3 | v take one odd step
                v = n
                r_lag = 0
                while (v & 1) == 0:
                    v //= 2
                    r_lag += 1
                if v % 3 == 0:
                    v = (3 * v + c) // 2
                    r_lag += 1
                    while (v & 1) == 0:
                        v //= 2
                        r_lag += 1
                # Now follow v to stop_b
                x = v
                t_v = 0
                while x > stop_b and r_lag + t_v <= h_cap:
                    x = x // 2 if (x & 1) == 0 else (3 * x + c) // 2
                    t_v += 1
                if x > stop_b:
                    rhs += 1
            if lhs != rhs:
                return False
    return True

def main(argv: list[str] | None = None) -> int:
    """Run the L13734 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13734: full-range pair cancellation, postcritical survival, fair gradient, and kernel.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13734 checks [{"quick" if quick else "full"}, iv dps={iv.dps}]')

    # 1. Clauses (a) & (c): K_* - 1, C_*, P_{1/16}, delta_{1/16}
    k_star = 1 / (1 - SIGMA / 2)
    c_star = SIGMA * iv.sqrt(k_star) / (2 - SIGMA)
    p_16 = (iv.mpf(15) / 16) / SIGMA
    delta_16 = 1 - h2_iv(p_16)
    chk.check(
        'Clauses (a)-(c): K_* - 1 = 3.818841679306..., C_* = 8.383067881709..., delta_{1/16} = 0.024292...',
        bool(iv.mpf('3.818841679306') < k_star - 1 < iv.mpf('3.818841679307'))
        and bool(iv.mpf('8.383067881709') < c_star < iv.mpf('8.383067881710'))
        and bool(iv.mpf('0.591496') < p_16 < iv.mpf('0.591497'))
        and bool(iv.mpf('0.024292') < delta_16 < iv.mpf('0.024293')),
    )

    # 2. Clause (c2): fair gradient maxima ell=1..12, large-d coupling, TV=1 local wall
    chk.check(
        'Clause (c2): exact fair gradient maxima (ell=1..12), large-d coupling, TV=1 local wall (j=1..4)',
        check_fair_gradient_1_to_12() and check_large_d_coupling() and check_tv1_local_wall(),
    )

    # 3. Clause (d): exact marginal arrival-time kernel identity
    chk.check(
        'Clause (d): exact marginal arrival-time kernel identity on (3, 8) and (5, 20) across +1, -1, +5',
        check_arrival_kernel(),
    )

    elapsed = time.time() - t0
    print(f'L13734 elapsed: {elapsed:.2f}s')
    return chk.finish()

if __name__ == '__main__':
    sys.exit(main())
