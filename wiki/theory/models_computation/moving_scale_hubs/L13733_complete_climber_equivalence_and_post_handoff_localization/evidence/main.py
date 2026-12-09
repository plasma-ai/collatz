#!/usr/bin/env python3
"""Pure-Python 60-digit mpmath.iv and exact integer/rational verification for L13733.

Verifies:
  1. Clause (b1)-(b3): K_* = 4.818841679306..., tau_* = 9.947375553360...,
     t_* = 0.90291408909774520724..., alpha_* = 1.436116553606429884... > 43/30,
     D''(t) > 0 convexity check (b = 1..4), R^1.48 exponent < 2.7, exact
     zero-float directed drift checks for b = 1..4 at t = 903/1000, and all
     12/12 positive limiting drift witnesses at t in {19/20, 49/50, 99/100}.
  2. Clause (c): live 398-step 3y - 1 shadow trajectory of 16635905 -> 1
     (236 odd steps, 3^(16 * odd_i) > 2^(15 i) at all 1 <= i <= 398),
     50^16 < 2 * 49^16, floor(2^398 / 3^236) = 16192807, and
     (2/3)^237 / 99 > 1 / (3 * 2^161).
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
SIGMA = iv.log(3) / LN2
Q_CELL = (iv.mpf(500) / 493) ** 4
Q_FRAC = Fraction(500, 493) ** 4


def f_cell(t: Any) -> Any:
    """Return 2^(-t) + (3 Q / 2)^t - 1 - Q^t."""
    return (
        iv.power(2, -t) + iv.power(iv.mpf(3) * Q_CELL / 2, t) - 1 - iv.power(Q_CELL, t)
    )


def floor_scaled_pow(scale: int, num: int, den: int, p: int, q: int) -> int:
    """Exact floor(scale * (num/den)^(p/q)) for positive integers via integer search."""
    rhs = (scale**q) * (num**p)
    dp = den**p
    val = rhs // dp
    bits = (val.bit_length() + q - 1) // q
    lo = 0
    hi = 1 << (bits + 1)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if (mid**q) * dp <= rhs:
            lo = mid
        else:
            hi = mid
    return lo


def check_cells_b1_to_b4() -> bool:
    """Verify exact directed drift bounds at t = 903/1000 (b=1..4) and 12/12 positive witnesses."""
    s9 = 10**9
    s18 = 10**18
    t903 = Fraction(903, 1000)

    # b = 1 sign change across 9029/10000 and 903/1000
    for (p, q), exp_trip, want_sgn in (
        ((9029, 10000), (534810612, 1517423940, 1052238369), -1),
        ((903, 1000), (534773543, 1517494026, 1052244303), +1),
    ):
        a1 = floor_scaled_pow(s9, 1, 2, p, q)
        a2 = floor_scaled_pow(
            s9, (3 * Q_FRAC / 2).numerator, (3 * Q_FRAC / 2).denominator, p, q
        )
        a3 = floor_scaled_pow(s9, Q_FRAC.numerator, Q_FRAC.denominator, p, q)
        if (a1, a2, a3) != exp_trip:
            return False
        if want_sgn < 0 and not ((a1 + 1) + (a2 + 1) - s9 - a3 < 0):
            return False
        if want_sgn > 0 and not (a1 + a2 - s9 - (a3 + 1) > 0):
            return False

    # b = 2 derivative > 0 and D(903/1000) <= -588546347746238 / 10^18
    u2 = (Q_FRAC * Q_FRAC - 1) / 3
    d94_lo = Fraction(floor_scaled_pow(s9, 9, 4, 903, 1000), s9)
    d34_lo = Fraction(floor_scaled_pow(s9, 3, 4, 903, 1000), s9)
    if not ((d94_lo - 1) / (Q_FRAC * Q_FRAC) + d34_lo - 1 > 0):
        return False
    d2_hi = Fraction(0)
    for j, c_val in enumerate(
        (Fraction(1, 4), Fraction(3, 4), Fraction(3, 4), Fraction(9, 4))
    ):
        ct_lo = Fraction(
            floor_scaled_pow(s18, c_val.numerator, c_val.denominator, 903, 1000), s18
        )
        ct_hi = ct_lo + Fraction(1, s18)
        wt = 1 + j * u2
        wt_lo = Fraction(
            floor_scaled_pow(s18, wt.numerator, wt.denominator, 903, 1000), s18
        )
        wt_hi = wt_lo + Fraction(1, s18)
        d2_hi += (wt_hi if ct_hi - 1 >= 0 else wt_lo) * (ct_hi - 1)
    if not (d2_hi * s18 <= -588546347746238):
        return False

    # b = 3, 4 exhaustive replay across carries (1, -1, 5) at t = 903/1000
    b34_max: list[int] = []
    for b in (3, 4):
        n = 1 << b
        ub = (Q_FRAC**b - 1) / (n - 1)
        qb = Q_FRAC**b
        cb = Fraction(floor_scaled_pow(s9, qb.denominator, qb.numerator, 97, 1000), s9)
        u_tab = {
            o: Fraction(
                floor_scaled_pow(
                    s9,
                    Fraction(3**o, n).numerator,
                    Fraction(3**o, n).denominator,
                    903,
                    1000,
                )
                + 1,
                s9,
            )
            - 1
            for o in range(b + 1)
        }
        mx: Fraction | None = None
        for car in (1, -1, 5):
            for a0 in range(n):
                for m0 in range(1, n, 2):
                    us: list[Fraction] = []
                    for j in range(n):
                        x = a0 + j * m0
                        o = 0
                        for _ in range(b):
                            if x & 1:
                                o += 1
                                x = (3 * x + car) // 2
                            else:
                                x //= 2
                        us.append(u_tab[o])
                    s1 = sum(us, Fraction(0))
                    s2 = sum(
                        (j * (u if u > 0 else cb * u) for j, u in enumerate(us)),
                        Fraction(0),
                    )
                    val = (s1 + t903 * ub * (s2 if s2 > 0 else Fraction(0))) / n
                    if mx is None or val > mx:
                        mx = val
        if mx is None:
            return False
        b34_max.append(math.floor(mx * 10**7))
    if b34_max != [-55927, -78579]:
        return False

    # 12/12 positive limiting drift witnesses for 3x+1 at t in {19/20, 49/50, 99/100}
    expected_pos = {
        (19, 20): [6695, 13614, 14659, 19402],
        (49, 50): [11294, 23155, 29223, 39508],
        (99, 100): [12884, 26469, 34304, 46553],
    }
    witness_am = {1: (0, 1), 2: (0, 1), 3: (2, 3), 4: (0, 1)}
    for (p, q), exp_row in expected_pos.items():
        got_row: list[int] = []
        for b in (1, 2, 3, 4):
            n = 1 << b
            ub = (Q_FRAC**b - 1) / (n - 1)
            a0, m0 = witness_am[b]
            tot = 0
            for j in range(n):
                x = a0 + j * m0
                o = 0
                for _ in range(b):
                    if x & 1:
                        o += 1
                        x = (3 * x + 1) // 2
                    else:
                        x //= 2
                cf = Fraction(3**o, n)
                uj = floor_scaled_pow(s9, cf.numerator, cf.denominator, p, q) - s9
                wt = 1 + j * ub
                vj = floor_scaled_pow(s9, wt.numerator, wt.denominator, p, q)
                tot += uj * (vj + (1 if uj < 0 else 0))
            got_row.append((tot * 10**6) // (n * s9 * s9))
        if got_row != exp_row:
            return False
    return True


def check_shadow_word_398() -> bool:
    """Replay the 398-step 3y - 1 shadow trajectory of 16635905 -> 1."""
    y = 16635905
    if y % 3 != 2 or (y & 1) != 1:
        return False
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
        'Check L13733: complete climber localization, critical t_* (b=1..4), and 398-step shadow word.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13733 checks [{"quick" if quick else "full"}, iv dps={iv.dps}]')

    # 1. Clause (b): K_*, tau_*, t_*, alpha_*, convexity, R^1.48 exponent
    k_star = 1 / (1 - SIGMA / 2)
    tau_star = k_star + 3 / (SIGMA - 1)
    t_lo = iv.mpf('0.90291408909774520724')
    t_hi = iv.mpf('0.90291408909774520725')
    t_iv = iv.mpf([t_lo.a, t_hi.b])
    alpha_star = (3 * t_iv) / (iv.log(1 + iv.power(3, t_iv)) / LN2)
    convex_ok = all(
        Fraction(b * b, 9) > 21 * Fraction(2 * b, 35) ** 2 for b in range(1, 5)
    )
    occ_exp = Fraction(37, 25) * (Fraction(918590, 10**6) + Fraction(9, 10)) + Fraction(
        9, 1250
    )
    chk.check(
        'Clause (b): K_*, tau_* = 9.947375..., t_* = 0.902914089..., alpha_* = 1.436116... > 43/30, R^1.48',
        bool(iv.mpf('4.818841679306') < k_star < iv.mpf('4.818841679307'))
        and bool(iv.mpf('9.947375553360') < tau_star < iv.mpf('9.947375553361'))
        and bool(f_cell(t_lo) < 0)
        and bool(f_cell(t_hi) > 0)
        and bool(
            iv.mpf('1.436116553606429884') < alpha_star < iv.mpf('1.436116553606429885')
        )
        and bool(alpha_star > iv.mpf(43) / 30)
        and convex_ok
        and occ_exp == Fraction(6746783, 2500000)
        and occ_exp < Fraction(27, 10),
    )

    # 2. Clause (b1): exact zero-float b=1..4 drift bounds at t = 903/1000 & 12/12 positive witnesses
    chk.check(
        'Clause (b1): exact directed b=1..4 drift bounds at t=903/1000 & 12/12 positive drift table',
        check_cells_b1_to_b4(),
    )

    # 3. Clause (c): 398-step shadow word and tilted-root margin
    chk.check(
        'Clause (c): live 398-step shadow word 16635905 -> 1 (236 odds) and > 2 + 1/(3 * 2^161)',
        check_shadow_word_398()
        and (50**16 < 2 * (49**16))
        and ((1 << 398) // (3**236) == 16192807)
        and (Fraction(2, 3) ** 237 / 99 > Fraction(1, 3 * (1 << 161))),
    )

    elapsed = time.time() - t0
    print(f'L13733 elapsed: {elapsed:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
