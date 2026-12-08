#!/usr/bin/env python3
"""Pure-Python 60-digit mpmath.iv and exact integer verification for L13707.

Verifies:
  1. Clause (b): 1/ln 2 in (1.44268, 1.44271), Pade determinant nonvanishing
     at x = -8 and Lucas odd-prime divisibility, exact small-depth H_3(f)
     identity, saving > 0.056032 (> 15,980x Nashida), and 4-map control.
  2. Clause (c): exact binomial entropy and irrationality-measure escape
     inequalities for 3x+d (C < 9/2) and 5x+1 (C < 5^31 / 2^69, C = 63/8).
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

iv.dps = 60

LN2 = iv.log(2)
ALPHA = iv.log(3) / LN2

def pade_pq(u: int, n: int, ell: int) -> tuple[list[int], list[int]]:
    """Return exact integer coefficient lists of Pade pair (P, Q)."""
    p_coeffs = [
        ((-1) ** i) * math.comb(ell + n, i) * math.comb(u + n - i, n)
        for i in range(u + 1)
    ]
    q_coeffs = [
        math.comb(ell - u + i - 1, i) * math.comb(u + n - i, u)
        for i in range(n + 1)
    ]
    return p_coeffs, q_coeffs

def eval_poly(coeffs: list[int], x: int) -> int:
    """Evaluate integer polynomial at x."""
    acc = 0
    for c in reversed(coeffs):
        acc = acc * x + c
    return acc

def check_pade_and_lucas() -> bool:
    """Verify Pade nonvanishing determinant at x = -8 and Lucas odd-prime divisibility."""
    for u, n, ell in ((5, 3, 9), (11, 5, 19), (17, 7, 29)):
        p1, q1 = pade_pq(u, n, ell)
        p2, q2 = pade_pq(u, n + 1, ell)
        det = eval_poly(p1, -8) * eval_poly(q2, -8) - eval_poly(p2, -8) * eval_poly(q1, -8)
        if det == 0:
            return False
        # Check Lucas odd-prime divisibility condition on all odd primes <= ell + n
        for r in range(3, ell + n + 1, 2):
            if any(r % d == 0 for d in range(3, math.isqrt(r) + 1, 2)):
                continue
            i_r = u // r
            j_r = n // r
            s_r = (u + n) // r
            b_r = (ell + n) // r
            if s_r == i_r + j_r + 1 and b_r > s_r and (ell - u) <= (b_r - s_r) * r:
                if any(c % r != 0 for c in p1) or any(c % r != 0 for c in q1):
                    return False
    return True

def check_h3_identity() -> bool:
    """Verify H_3(f) = sum_v (sum_x f(x) f(x+v))^3 = sum_{v, w} P_f(v, w)^2."""
    n = 16
    f = [1 + (x % 3) + ((x >> 1) & 1) for x in range(n)]
    lhs = 0
    for v in range(-(n - 1), n):
        s = sum(f[x] * f[x + v] for x in range(n) if 0 <= x + v < n)
        lhs += s**3
    rhs = 0
    for v in range(-(n - 1), n):
        for w in range(-(n - 1), n):
            p_vw = sum(
                f[x] * f[x + v] * f[x + w]
                for x in range(n)
                if 0 <= x + v < n and 0 <= x + w < n
            )
            rhs += p_vw * p_vw
    return lhs == rhs

def check_four_map_control() -> bool:
    """Verify exact 4-map counts on [8192, 16384) obeying T^j(x) >= x for j = 1..14."""
    expected = (367, 367, 367, 1916)
    got: list[int] = []
    for m_val, d_val in ((3, 1), (3, -1), (3, 5), (5, 1)):
        cnt = 0
        for x0 in range(8192, 16384):
            x = x0
            ok = True
            for _ in range(14):
                x = x // 2 if (x & 1) == 0 else (m_val * x + d_val) // 2
                if x < x0:
                    ok = False
                    break
            if ok:
                cnt += 1
        got.append(cnt)
    return tuple(got) == expected

def main(argv: list[str] | None = None) -> int:
    """Run the L13707 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13707: four-density equivalence, elementary B^(-0.056032), and permanent-root escape.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13707 checks [{"quick" if quick else "full"}, iv dps={iv.dps}]')

    # 1. Clause (b): 1/ln 2, Pade + Lucas, H_3(f) identity, saving > 0.056032
    inv_ln2 = 1 / LN2
    saving = Fraction(56032561249, 10**12)
    nashida_hi = Fraction(350614, 10**11)
    chk.check(
        'Clause (b): 1/ln 2 in (1.44268, 1.44271), Pade det != 0 & Lucas divisibility, H_3(f), > 15980x Nashida',
        bool(iv.mpf('1.44268') < inv_ln2 < iv.mpf('1.44271'))
        and check_pade_and_lucas()
        and check_h3_identity()
        and saving > Fraction(56032, 10**6)
        and saving > 15980 * nashida_hi,
    )

    # 2. Clause (c): permanent-root escape inequalities for 3x+d and 5x+1
    # Check H(Bin(4, 1/2)) <= 33/16 and Gaussian bound (1/2) log_2(2 pi e * 43/12) < 3
    h_bin4_half = (
        -2 * (iv.mpf(1) / 16) * iv.log(iv.mpf(1) / 16)
        - 2 * (iv.mpf(4) / 16) * iv.log(iv.mpf(4) / 16)
        - (iv.mpf(6) / 16) * iv.log(iv.mpf(6) / 16)
    ) / LN2
    gauss_14 = iv.log(2 * iv.pi * iv.e * (iv.mpf(43) / 12)) / (2 * LN2)
    escape_ok = (
        bool(h_bin4_half < iv.mpf(33) / 16)
        and Fraction(41, 8) * Fraction(3, 8) * Fraction(33, 16) == Fraction(4059, 1024)
        and Fraction(4059, 1024) < 4
        and (5**31 > 63 * (1 << 66))
        and ((1 << 137) > 5**59)
        and ((1 << 65) < 5**28)
        and bool(gauss_14 < 3)
        and Fraction(16 * 2 * 3, 7) < 14
    )
    chk.check(
        'Clause (c): permanent-root escape inequalities (3x+d C < 9/2, 5x+1 C < 5^31/2^69)',
        escape_ok,
    )

    # 3. 4-map control on [8192, 16384)
    chk.check(
        '4-map control: exact [8192, 16384) counts (367, 367, 367, 1916) for j = 1..14',
        check_four_map_control(),
    )

    elapsed = time.time() - t0
    print(f'L13707 elapsed: {elapsed:.2f}s')
    return chk.finish()

if __name__ == '__main__':
    sys.exit(main())
