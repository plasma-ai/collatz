#!/usr/bin/env python3
"""Certified 133-bit flint.arb and exact integer verification for L13619.

Verifies:
  1. Hoeffding box-count margin (2 - sqrt(2)) * sqrt(ln 8) * 2 > 1.
  2. Universal plateau constants (2.02 alpha)^2 and 3 alpha^2 / 4.
  3. Complete exact d = 12, 20-bit witness: 350-bit least bank, 350-step
     T-orbit replay, all four shifted-row equations, Z = X_2 - X_4 - X_5 + X_6
     (370 bits, v_2(Z) = 34, v_3(Z) = 24), one-sided differences, and
     forward pd certification across the entire future (to t = 796).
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


def v2_int(n: int) -> int:
    """Return the 2-adic valuation of a positive integer."""
    return (n & -n).bit_length() - 1


def vp_int(n: int, prime: int) -> int:
    """Return the p-adic valuation of a nonzero integer."""
    val = abs(n)
    cnt = 0
    while val % prime == 0:
        val //= prime
        cnt += 1
    return cnt


def main(argv: list[str] | None = None) -> int:
    """Run the L13619 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13619: discrepancy-adaptive two-sided divisibility engine and d = 12 witness.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13619 checks [{"quick" if quick else "full"}, arb dps={ctx.dps}]')

    lhs_min = (TWO - TWO.sqrt()) * arb(8).log().sqrt() * TWO
    chk.check(
        'Hoeffding box-count margin at (n=r=s=1, delta=0) in (1.6894395, 1.6894396) > 1',
        bool(arb('1.6894395') < lhs_min < arb('1.6894396')) and bool(lhs_min > ONE),
    )

    a2_lim = ((arb(202) / arb(100)) * ALPHA) ** 2
    dbl2_lim = (arb(3) / arb(4)) * (ALPHA**2)
    chk.check(
        'Universal constants (2.02 alpha)^2 and 3 alpha^2 / 4 in 133-bit arb',
        bool(arb('10.25039784') < a2_lim < arb('10.25039785'))
        and bool(arb('1.88407959') < dbl2_lim < arb('1.88407960')),
    )

    bits = [int(ch) for ch in '01101001100101101001']
    d = 12
    a = (3**d).bit_length() - 1 - 2
    p = 1 << a
    r_pow = 3**d
    u_val = r_pow - (1 << d)
    n_steps = sum(a + b for b in bits)

    v_sum = 0
    for i, b in enumerate(bits):
        gi = a - d + b
        ai = (1 << gi) - 1
        pref_k = sum(a + bits[j] for j in range(i))
        suf_d = d * (len(bits) - 1 - i)
        v_sum += (1 << pref_k) * (3**suf_d) * ai
    inv3 = pow(3, -(len(bits) * d), 1 << (n_steps + 1))
    m0 = (((1 << n_steps) - v_sum) * inv3) % (1 << (n_steps + 1))

    x0 = (1 << d) * m0 - 1
    xs = [x0]
    hops_ok = a == 17 and n_steps == 350 and m0.bit_length() == 350 and m0 % 2 == 1
    for b in bits:
        num = r_pow * xs[-1] + u_val
        den = p << b
        if num % den != 0:
            hops_ok = False
        xs.append(num // den)
    hops_ok = hops_ok and v2_int(xs[-1] + 1) == d

    v = x0
    anchor_times: list[int] = []
    t = 0
    orbit_ok = True
    for i, b in enumerate(bits):
        anchor_times.append(t)
        if v != xs[i] or v2_int(v + 1) != d:
            orbit_ok = False
        for _ in range(d):
            if (v & 1) == 0:
                orbit_ok = False
            v = (3 * v + 1) >> 1
            t += 1
        for _ in range(a - d + b):
            if (v & 1) != 0:
                orbit_ok = False
            v >>= 1
            t += 1
    anchor_times.append(t)
    orbit_ok = orbit_ok and t == 350 and v == xs[-1] and v2_int(v + 1) == d

    v = x0
    scores: list[int] = []
    cur_t = 0
    while True:
        dep = v2_int(v + 1)
        scores.append(3 * dep - 2 * cur_t)
        if 3 * (v + 1).bit_length() - 2 * cur_t < -664:
            break
        v = (3 * v + 1) >> 1 if (v & 1) else (v >> 1)
        cur_t += 1
    suf_max = [0] * len(scores)
    suf_max[-1] = scores[-1]
    for idx in range(len(scores) - 2, -1, -1):
        suf_max[idx] = max(scores[idx], suf_max[idx + 1])
    pd_ok = all(scores[at] >= suf_max[at] for at in anchor_times)
    min_q_ok = min(5 * d - 2 * (a + b) for b in bits) == 24

    t_wit = (2, 4, 5, 6)
    w_wit = (1, -1, -1, 1)
    rows_ok = True
    for j in (1, 2):
        p_vals = [sum(bits[idx - j : idx]) for idx in t_wit]
        mx_p = max(p_vals)
        if (
            sum(wt * (1 << (mx_p - pv)) for wt, pv in zip(w_wit, p_vals, strict=True))
            != 0
        ):
            rows_ok = False
    for j in (0, 1):
        f_vals = [sum(bits[idx : idx + j]) for idx in t_wit]
        mn_f = min(f_vals)
        if (
            sum(wt * (1 << (fv - mn_f)) for wt, fv in zip(w_wit, f_vals, strict=True))
            != 0
        ):
            rows_ok = False
    phi_2 = min(sum(bits[idx : idx + 2]) for idx in t_wit)

    z_val = xs[2] - xs[4] - xs[5] + xs[6]
    z_past = xs[5] - xs[2]
    z_fut = xs[4] - xs[2]
    div_ok = (
        z_val > 0
        and z_val.bit_length() == 370
        and vp_int(z_val, 2) == 34
        and vp_int(z_val, 2) >= 2 * a + phi_2
        and vp_int(z_val, 3) == 24
        and vp_int(z_past, 2) == 17
        and vp_int(z_past, 3) == 24
        and vp_int(z_fut, 2) == 52
        and vp_int(z_fut, 3) == 0
    )

    chk.check(
        f'Exact d = 12 witness: hops, 350-step orbit, shifted rows, Z=370b, all 21 pd (to t={cur_t})',
        hops_ok and orbit_ok and pd_ok and min_q_ok and rows_ok and div_ok,
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
