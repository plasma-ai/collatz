#!/usr/bin/env python3
"""Verification suite for L13703: Cycle prime support and arbitrary-circuit radical floors.

Verifies:
  1. Part (a): harmonic product bound, strict decrease of U(K)/K, and exact
     omega(C) = 2 cutoff (K <= 132 vs L13628(1a)'s K >= 12276).
  2. Part (a): exhaustive omega(C) = 3 prime/radical ceilings
     (p in {5, 7, 11}, q <= 31, r <= 6145850, R_C < 2.16e8).
  3. Part (b): L13653 singleBound(2, 3, 1, 0), exact Lambda(x) = H_Q(x)^(-3)
     for positive and swapped-frame negative (3x - 1) steps, omega = 3
     constants (< 22 and < 83), and Schoenfeld's theta(p) < 1.000081*p.
  4. Part (c): peak-drop exponent algebra and L77 prime-support controls on
     known negative T-cycles (positive 3x - 1 cycles).
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256
LN2 = arb(2).log()
LN3_2 = (arb(3) / 2).log()


def log2_arb(val: arb) -> arb:
    """Return certified base-2 logarithm of positive ball val."""
    return val.log() / LN2


def floor_arb(val: arb) -> int:
    """Return certified floor of ball val, raising if val straddles an integer."""
    res = val.floor().unique_fmpz()
    if res is None:
        msg = f'ambiguous integer floor for {val}'
        raise ValueError(msg)
    return int(res)


def prime_factors(n_val: int) -> dict[int, int]:
    """Return prime factorization of |n_val|."""
    rem = abs(n_val)
    facs: dict[int, int] = {}
    d_val = 2
    while d_val * d_val <= rem:
        while rem % d_val == 0:
            facs[d_val] = facs.get(d_val, 0) + 1
            rem //= d_val
        d_val += 1 if d_val == 2 else 2
    if rem > 1:
        facs[rem] = facs.get(rem, 0) + 1
    return facs


def sieve_primes(limit: int) -> list[int]:
    """Return all primes <= limit."""
    sieve = bytearray(b'\x01') * (limit + 1)
    sieve[0:2] = b'\x00\x00'
    for i in range(2, math.isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i : limit + 1 : i] = b'\x00' * ((limit - i * i) // i + 1)
    return [p for p in range(2, limit + 1) if sieve[p]]


def log2_log2_single_bound(r_val: int, big_r: int, d_val: int, n_val: int) -> arb:
    """Return certified log_2(log_2(singleBound(r, R, d, n))) for L13653."""
    fl_val = ((d_val + 1) * (n_val + 1)).bit_length()
    return (
        (3 * r_val + 70) * log2_arb(arb(16 * (r_val + big_r + 1)))
        + 7 * log2_arb(arb(d_val + 1))
        + 6 * log2_arb(arb(n_val + 1))
        + 7 * log2_arb(arb(fl_val))
    )


def ln_ymax_ub(k_val: int) -> arb:
    """Return certified unconditional upper bound U(K) on ln(y_max)."""
    return (
        (k_val - 1) * LN3_2
        + (arb(1) / 6) * (arb(2 * k_val + 3) / 3).log()
        + (120 / LN2).log()
        + (arb(143) / 10) * arb(k_val).log()
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13703 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13703: Unconditional omega(C) >= 3 / omega(C) = 3 ceilings and L13653/L13637 radical floors.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    print(f'L13703 checks [{"quick" if quick else "full"}]')

    # 1. Part (a): harmonic product bound & strict decrease of U(K)/K
    k_lim = 300 if quick else 1500
    odd_coprime6 = [n for n in range(5, 6 * k_lim) if n % 2 == 1 and n % 3 != 0]
    rank_ok = all(odd_coprime6[j - 1] >= 2 * j + 3 for j in range(1, k_lim))
    log_prod = arb(0)
    harm_ok = True
    for k_val in range(1, k_lim):
        log_prod += (1 + arb(1) / (3 * (2 * k_val + 3))).log()
        if not bool(log_prod < (arb(1) / 6) * (arb(2 * k_val + 3) / 3).log()):
            harm_ok = False
    dec_ks = (100, 200, 500, 1000, 5000, 12276, 50000, 10**6)
    dec_ok = all(
        bool(
            ln_ymax_ub(dec_ks[i + 1]) / dec_ks[i + 1]
            < ln_ymax_ub(dec_ks[i]) / dec_ks[i]
        )
        for i in range(len(dec_ks) - 1)
    )
    chk.check(
        f'Part (a): y_(j) >= 2j+3, harmonic bound (K < {k_lim}), and strict decrease of U(K)/K',
        rank_ok and harm_ok and dec_ok,
    )

    # 2. Part (a): exact omega(C) = 2 cutoff K <= 132 (clears at K >= 134)
    ln7 = arb(7).log()
    omega2_pass = all(
        bool((arb(k_val) / 2) * ln7 > ln_ymax_ub(k_val))
        for k_val in (134, 136, 200, 1000, 12276, 100000)
    )
    omega2_edge = bool(arb(66) * ln7 < ln_ymax_ub(132))
    chk.check(
        'Part (a): exact omega(C) = 2 cutoff (K = 132 fails, K >= 134 clears 7^(K/2) > exp(U(K)))',
        omega2_pass and omega2_edge,
    )

    # 3. Part (a): exhaustive omega(C) = 3 prime and radical ceilings at K >= 12276
    ln5 = arb(5).log()
    r_12276 = ln_ymax_ub(12276) / 12276
    req = (arb(1) / 2) / r_12276
    rem_q = req - 1 / ln5
    rem_r = req - 1 / ln5 - 1 / ln7
    r_max = (1 / rem_r).exp()
    rem_r_inf = (arb(1) / 2) / LN3_2 - 1 / ln5 - 1 / ln7
    r_max_inf = (1 / rem_r_inf).exp()
    small_primes = (5, 7, 11, 13, 17, 19, 23, 29, 31)
    max_rc = 0
    for idx, p_val in enumerate(small_primes):
        if p_val > 11:
            break
        for q_val in small_primes[idx + 1 :]:
            rem = req - 1 / arb(p_val).log() - 1 / arb(q_val).log()
            if not bool(rem > 0):
                continue
            r_lim = (1 / rem).exp()
            if bool(r_lim >= q_val + 2):
                max_rc = max(max_rc, p_val * q_val * floor_arb(r_lim))
    chk.check(
        'Part (a): omega(C) = 3 ceilings (p in {5,7,11}, q <= 31, r <= 6145850, R_C < 2.16e8)',
        bool(arb(41694201) / 10**8 < r_12276)
        and bool(r_12276 < arb(41694202) / 10**8)
        and bool(arb(119920753) / 10**8 < req)
        and bool(req < arb(119920754) / 10**8)
        and bool(3 / arb(13).log() < req)
        and bool(req < 3 / arb(11).log())
        and bool(2 / arb(37).log() < rem_q)
        and bool(rem_q < 2 / arb(31).log())
        and bool(arb(6145850) < r_max)
        and bool(r_max < arb(6145851))
        and bool(arb(27243) < r_max_inf)
        and bool(r_max_inf < arb(27244))
        and max_rc == 5 * 7 * 6145850
        and max_rc < 216_000_000,
    )

    # 4. Part (b): L13653 singleBound(2, 3, 1, 0), exact Lambda = H^(-3) frames, & omega = 3 constants
    ll_b2310 = log2_log2_single_bound(2, 3, 1, 0)
    pos_frame_ok = True
    for y_val in (5, 7, 17, 27, 31, 97, 255, 1023):
        val = 3 * y_val + 1
        a_exp = (val & -val).bit_length() - 1
        y_next = val >> a_exp
        h_val = max(3 * y_val, (1 << a_exp) * y_next)
        lam_pos = Fraction(3 * y_val, h_val * h_val) * Fraction(
            1, 3 * y_val * ((1 << a_exp) * y_next)
        )
        if not (
            math.gcd(3 * y_val, (1 << a_exp) * y_next) == 1
            and h_val == 3 * y_val + 1
            and lam_pos == Fraction(1, h_val) ** 3
        ):
            pos_frame_ok = False
    neg_frame_ok = True
    for y_abs in (5, 7, 17, 91):
        val_m = 3 * y_abs - 1
        h_m = 3 * y_abs
        lam_unswapped = Fraction(3 * y_abs, h_m * h_m) * Fraction(1, 3 * y_abs * val_m)
        lam_swapped = Fraction(val_m, h_m * h_m) * Fraction(1, 3 * y_abs * val_m)
        if not (
            lam_unswapped > Fraction(1, h_m**3) and lam_swapped == Fraction(1, h_m**3)
        ):
            neg_frame_ok = False
    chk.check(
        'Part (b): L13653 log2(log2(B)) = 514.457..., exact Lambda = H^(-3) (pos & swapped neg), < 22 & < 83',
        bool(arb(514457) / 1000 < ll_b2310)
        and bool(ll_b2310 < arb(514458) / 1000)
        and bool(log2_arb(log2_arb(arb(144))) < ll_b2310)
        and pos_frame_ok
        and neg_frame_ok
        and bool(1 + arb(6 * max_rc).log() < 22)
        and bool((6 / ln5) * 22 < 83),
    )

    # 5. Parts (b)-(c): Schoenfeld theta(p) < 1.000081*p
    p_lim = 50000 if quick else 300000
    schoenfeld_c = arb(1000081) / 10**6
    theta_sum = arb(0)
    schoenfeld_ok = True
    for p_val in sieve_primes(p_lim):
        theta_sum += arb(p_val).log()
        if not bool(theta_sum < schoenfeld_c * p_val):
            schoenfeld_ok = False
            break
    chk.check(
        f'Parts (b)-(c): Schoenfeld theta(p) < 1.000081*p for all primes p <= {p_lim}',
        schoenfeld_ok,
    )

    # 6. Part (c): peak-drop exponent algebra & negative T-cycle (3x - 1) L77 controls
    peak_ok = True
    for delta in (
        Fraction(1, 20),
        Fraction(1, 10),
        Fraction(1, 4),
        Fraction(1, 2),
        Fraction(9, 10),
    ):
        n_delta = math.ceil(2 / delta)
        eps_delta = Fraction(1, n_delta + 1)
        if not (
            eps_delta < delta / 2 and (1 - delta) * (1 + eps_delta) < 1 - delta / 2
        ):
            peak_ok = False
    ctrl_ok = True
    for cyc_odd in ((5, 7), (17, 25, 37, 55, 41, 61, 91)):
        prod_y = 1
        prod_3ym1 = 1
        n_steps = 0
        supp: set[int] = set()
        for y_val in cyc_odd:
            prod_y *= y_val
            val = 3 * y_val - 1
            a_exp = (val & -val).bit_length() - 1
            n_steps += a_exp
            prod_3ym1 *= val
            supp.update(prime_factors(y_val).keys())
        if not (
            prod_3ym1 == (1 << n_steps) * prod_y and len(supp) >= 2 and 3 not in supp
        ):
            ctrl_ok = False
    chk.check(
        'Part (c): peak-drop exponent (1 - delta)*(1 + eps_delta) < 1 - delta/2 & 3x - 1 cycle controls',
        peak_ok and ctrl_ok,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
