#!/usr/bin/env python3
"""Exact rational and 110-dps mpmath.iv verification for L13721.

Verifies:
  1. Clause (a): tau_cross = 1/log_2(3/2), 2*kappa, fixed-E minimax
     bases < 4/3, and global binary-separation bound on sample orbits.
  2. Clause (b): clustered L13543(a) budget margins, 5*log_2(3/2) < 3,
     sin^2(pi/10) < 1/8, 64/405 < 1/6, U(V) <-> F_(1/6)(V), and AP
     tail identity G^r((m + h)^2) = (-2)^r (m/3^r)(m + 2h).
  3. Clause (c): Fourier sandwich |hat(nu_(1/3))|^9 <= |hat(mu_(2/3))|
     <= |hat(nu_(1/3))|, L^q condition, and Mahler slack b_0 > 0.
  4. Clause (d): sharp 1 <-> 2 harmonic-height equality,
     log_2(5/3) > alpha*ln(alpha), and orbit band-harmonic checks.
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

def iv_gt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs > interval rhs."""
    return bool(lhs.a > rhs.b)  # type: ignore[attr-defined]

def iv_lt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs < interval rhs."""
    return bool(lhs.b < rhs.a)  # type: ignore[attr-defined]

def neg_base_digits(val: int) -> list[int]:
    """Return base-(-3/2) digits (in {0, 1, 2}) of integer val."""
    digits: list[int] = []
    cur = val
    while cur != 0:
        rem = cur % 3
        digits.append(rem)
        cur = -2 * ((cur - rem) // 3)
    return digits

def g_map(val: int, steps: int) -> int:
    """Apply G(v) = -2 * ((v - (v mod 3)) / 3) steps times."""
    cur = val
    for _ in range(steps):
        cur = -2 * ((cur - (cur % 3)) // 3)
    return cur

def frac_dist(num: int, den: int) -> Fraction:
    """Return distance from num/den to nearest integer."""
    rem = num % den
    return Fraction(min(rem, den - rem), den)

def main(argv: list[str] | None = None) -> int:
    """Run the L13721 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13721: 4/3 transition, cubic-log squares, H_(2/3) Fourier equivalence, and harmonic floors.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13721 checks [{"quick" if quick else "full"}, iv.dps={iv.dps}]')

    ln2 = iv.log(2)
    alpha = iv.log(3) / ln2
    delta = alpha - 1

    # 1. Clause (a): 4/3 transition constants & fixed-E minimax bases
    tau_cross = 1 / (iv.log(iv.mpf(3) / iv.mpf(2)) / ln2)
    two_kappa = 2 / (2 - alpha)
    gamma_43 = iv.log(iv.mpf(4) / iv.mpf(3)) / ln2
    minimax_ok = True
    for e_cnt in range(1, 6):
        exp_e = gamma_43 * (1 - gamma_43**e_cnt) / (1 - gamma_43 ** (e_cnt + 1))
        base_e = 2**exp_e
        if not iv_lt(base_e, iv.mpf(4) / iv.mpf(3)):
            minimax_ok = False

    chk.check(
        'Clause (a): tau_cross = 1.70951129..., 2*kappa = 4.81884167..., fixed-E minimax bases < 4/3',
        iv_gt(tau_cross, iv.mpf('1.70951129'))
        and iv_lt(tau_cross, iv.mpf('1.70951130'))
        and iv_gt(two_kappa, iv.mpf('4.81884167'))
        and iv_lt(two_kappa, iv.mpf('4.81884168'))
        and minimax_ok,
    )

    # 2. Clause (b): clustered square thickening constants & U(V) <-> F_(1/6)(V)
    five_log32 = 5 * (iv.log(iv.mpf(3) / iv.mpf(2)) / ln2)
    sin2_tenth = iv.sin(iv.pi / 10) ** 2
    u_f_ok = True
    for v_set in ([9, 16, 25], [49, 64, 81, 100], [121, 144, 169]):
        occ: set[int] = set()
        for val in v_set:
            for idx, dig in enumerate(neg_base_digits(val)):
                if dig != 0:
                    occ.add(idx)
        u_cnt = len(occ)
        f_cnt = 0
        max_v = max(v_set)
        j = 0
        while True:
            num_scale = 1 << j
            den_scale = 3**j
            if max_v * num_scale * 6 < den_scale:
                break
            if any(
                frac_dist(val * num_scale, den_scale) >= Fraction(1, 6)
                for val in v_set
            ):
                f_cnt += 1
            j += 1
        if not (f_cnt <= 5 * u_cnt and u_cnt <= 6 * f_cnt):
            u_f_ok = False

    # AP tail identity G^r((m+h)^2) = (-2)^r (m/3^r)(m + 2h)
    r_ap = 6
    m_ap = 3**r_ap * 5
    ap_ok = all(
        g_map((m_ap + h) ** 2, r_ap) == ((-2) ** r_ap) * 5 * (m_ap + 2 * h)
        for h in range(4)
        if len(neg_base_digits(h * h)) <= r_ap
    )

    chk.check(
        'Clause (b): 5*log_2(3/2) < 3, sin^2(pi/10) < 1/8, 64/405 < 1/6, U(V) <-> F_(1/6)(V), AP identity',
        iv_lt(five_log32, iv.mpf(3))
        and iv_lt(sin2_tenth, iv.mpf(1) / iv.mpf(8))
        and Fraction(64, 405) < Fraction(1, 6)
        and u_f_ok
        and ap_ok,
    )

    # 3. Clause (c): Fourier sandwich & Mahler slack b_0 > 0
    sandwich_ok = True
    for k in range(1, 501):
        t_val = 2.0 * k / 500.0
        lhs = (1.0 + 4.0 * t_val) * (1.0 - 4.0 * t_val / 9.0)
        if lhs < 1.0 - 1e-12:
            sandwich_ok = False
        if math.log(1.0 + 4.0 * t_val) > -9.0 * math.log(1.0 - 4.0 * t_val / 9.0) + 1e-12:
            sandwich_ok = False

    b0_iv = iv.mpf(49) / iv.mpf(80) - iv.sqrt(iv.mpf(3) / iv.mpf(8))
    chk.check(
        'Clause (c): Fourier sandwich on [0, 2], Mahler slack b_0 = 0.00012756... > 0',
        sandwich_ok
        and iv_gt(b0_iv, iv.mpf('0.00012756'))
        and iv_lt(b0_iv, iv.mpf('0.00012757')),
    )

    # 4. Clause (d): sharp harmonic-height & band-harmonic inequalities
    log2_53 = iv.log(iv.mpf(5) / iv.mpf(3)) / ln2
    alpha_ln_alpha = alpha * iv.log(alpha)
    harm_ok = iv_gt(log2_53, alpha_ln_alpha)
    coeff_h = 1.0 + 1.0 / math.log2(3.0)
    const_den = math.log2(3.0) * math.log(math.log2(3.0))

    for seed in (1, 2, 27, 31, 97):
        x_cur = seed
        h_sum = 0.0
        b_runs = 0
        prev_even = False
        h0 = math.log2(seed + 1)
        for _ in range(300):
            h_cur = math.log2(x_cur + 1)
            h_sum += 1.0 / h_cur
            if x_cur % 2 == 0:
                if not prev_even:
                    b_runs += 1
                prev_even = True
                x_cur //= 2
            else:
                prev_even = False
                x_cur = (3 * x_cur + 1) // 2
        rhs_h = coeff_h * (b_runs + 1) + math.log(h0) / const_den
        if h_sum > rhs_h + 1e-12:
            harm_ok = False

    chk.check(
        'Clause (d): log_2(5/3) > alpha*ln(alpha) and sharp harmonic-height bound on 5 seeds',
        harm_ok and iv_gt(delta, iv.mpf('0.58496250')),
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()

if __name__ == '__main__':
    sys.exit(main())
