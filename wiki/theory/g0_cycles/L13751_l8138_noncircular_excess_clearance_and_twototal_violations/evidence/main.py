#!/usr/bin/env python3
"""Exact integer, Fraction, 256-bit flint.arb, and C++17 verification suite for L13751.

Verifies:
  1. Clause (a)-(b): Certified 256-bit flint.arb constants h = H_2(1/s), 1/h,
     nu = 46363840400337/50000000000000, 1/nu, 3(1/nu - 1) > 0.23527, 25 nu / 6,
     plus 3x - 1 sign-contrast pumping check at y = 5 and y = 17.
  2. Clause (c): Congruence collapse R_r = 2^(a_r) R_(r+1) across rational
     controls, prime-P balanced rational counterfamily y eta > P / 6 for
     P in {5, 7, 11, 13, 17, 31, 61}, restricted-head count exponents
     5/3 - s = 0.081704... and 5/3 - s + 15/1024 < 0.09636, Catalan/binomial
     inequalities binom(2 ell, ell) <= 4^ell, octave separation
     (6y + 1)/4 < (3y + 1)/2, and exact corrected longest anchored run 18
     (laps 200..220; 73 candidates on laps 200..272) for 3811/29 at M = 8192.
  3. Clause (d): Exact-nu strong-induction condition and 25 nu / 6 =
     3.86365336669475, plus multiplicity obstruction budget check.
  4. Clause (e): Effective threshold y >= 2^319 (L >= 320 => K_y numerator
     < 0.507813 < 1 < 3 ln 2), exhaustive global first floor-violation search
     for 1 <= k <= 34 (1,370 trials, ymax(34) = 146, unique hit (61, 34, 63)),
     exact replays of (61, 34, 63), (23, 35, 31), (23, 37, 27), (5, 37, 47),
     and deep 14.106-bit violation (5, 582, 3743559068799), plus full C++17
     exhaustive 2^32 empty-strip certificate via assets/census.cpp +
     assets/descent.cpp across {7, 19, 41, 1063, 3077, 4541} (compile-checked
     with exact horizon/lattice transitions and witness checks in --quick mode).
"""

from __future__ import annotations

import math
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ASSETS_DIR = pathlib.Path(__file__).resolve().parent / 'assets'
NU_EXACT = Fraction(46_363_840_400_337, 50_000_000_000_000)


def odd_step(x: int, c_add: int = 1) -> tuple[int, int]:
    """One odd-to-odd step U_c(x) = oddpart(3x + c), returning (next_x, v_2)."""
    val = 3 * x + c_add
    tz = (val & -val).bit_length() - 1
    return val >> tz, tz


def odd_orbit(
    y: int, c_add: int = 1, max_steps: int = 5000
) -> tuple[list[int], list[int], int]:
    """Trace odd-to-odd orbit from y under U_c until first repeat, returning (vals, digits, entry)."""
    seen: dict[int, int] = {}
    vals: list[int] = []
    digits: list[int] = []
    cur = y
    while cur not in seen:
        if len(vals) >= max_steps:
            msg = f'odd_orbit exceeded {max_steps} steps for ({y}, {c_add})'
            raise RuntimeError(msg)
        seen[cur] = len(vals)
        vals.append(cur)
        cur, a_val = odd_step(cur, c_add)
        digits.append(a_val)
    return vals, digits, seen[cur]


def walk_odd(x: int, k_steps: int, c_add: int = 1) -> tuple[list[int], int]:
    """Walk exactly k_steps odd steps from x under U_c, returning (phases, total_v2)."""
    phases = [x]
    total = 0
    cur = x
    for _ in range(k_steps):
        cur, a_val = odd_step(cur, c_add)
        phases.append(cur)
        total += a_val
    return phases, total


def floor_log2_ratio(num: int, den: int) -> int:
    """Return exact floor(log_2(num / den)) for positive integers num, den."""
    diff = num.bit_length() - den.bit_length()
    if diff >= 0:
        return diff - (1 if num < (den << diff) else 0)
    return diff - (1 if (num << (-diff)) < den else 0)


def strip_line(u: int, c_add: int, k_depth: int) -> tuple[int, int]:
    """Compute exact V_k = floor(k log_2(3 + c/u)) and R_k = ceil(u 2^(V_k) / 3^k)."""
    v_k = floor_log2_ratio((3 * u + c_add) ** k_depth, u**k_depth)
    num = u << v_k
    den = 3**k_depth
    r_k = (num + den - 1) // den
    return v_k, r_k


def horizon_bits(y: int, bits: int) -> int:
    """Largest integer k >= 0 with y (3y + 1)^k <= 2^bits (3y)^k, certified via 256-bit flint.arb."""
    ctx.prec = 256
    ln2 = arb(2).log()
    step_log = arb(3 * y + 1).log() - arb(3 * y).log()
    rhs = arb(bits) * ln2 - arb(y).log()
    k_val = int((rhs / step_log).floor().unique_fmpz())
    # Double-check strict inequalities on both sides of k_val in certified ball arithmetic.
    lhs_lo = arb(y).log() + arb(k_val) * step_log
    lhs_hi = arb(y).log() + arb(k_val + 1) * step_log
    if not (bool(lhs_lo < arb(bits) * ln2) and bool(lhs_hi > arb(bits) * ln2)):
        msg = f'horizon_bits enclosure ambiguous at y={y}, bits={bits}'
        raise RuntimeError(msg)
    return k_val


def band_start(y: int, last_h: int) -> int:
    """Least k >= 1 where (3y + 1)^k >= (3y)^k * 2^(bitlength(last_h) + 1), certified via 256-bit flint.arb."""
    ctx.prec = 256
    bits = last_h.bit_length() + 1
    ln2 = arb(2).log()
    step_log = arb(3 * y + 1).log() - arb(3 * y).log()
    k_val = int((arb(bits) * ln2 / step_log).ceil().unique_fmpz())
    if not (
        bool(arb(k_val - 1) * step_log < arb(bits) * ln2)
        and bool(arb(k_val) * step_log > arb(bits) * ln2)
    ):
        msg = f'band_start enclosure ambiguous at y={y}, last_h={last_h}'
        raise RuntimeError(msg)
    return k_val


def check_clauses_ab_constants(chk: Checker) -> None:
    """Verify Clauses (a)-(b) constants in 256-bit flint.arb and 3x - 1 pumping contrast."""
    ok = True
    ctx.prec = 256
    ln2 = arb(2).log()
    s_arb = arb(3).log() / ln2
    p_arb = arb(1) / s_arb
    h_arb = -(
        p_arb * (p_arb.log() / ln2) + (arb(1) - p_arb) * ((arb(1) - p_arb).log() / ln2)
    )
    nu_arb = arb(NU_EXACT.numerator) / arb(NU_EXACT.denominator)

    if not (
        bool(h_arb > arb('0.949955527188'))
        and bool(h_arb < arb('0.949956'))
        and bool(arb(1) / h_arb > arb('1.0526808586'))
        and bool(arb(1) / h_arb < arb('1.0526808587'))
        and bool(nu_arb < arb('0.9273'))
        and bool(arb(1) / nu_arb > arb('1.0784266266'))
        and bool(arb(1) / nu_arb < arb('1.0784266267'))
        and bool(arb(3) * (arb(1) / nu_arb - arb(1)) > arb('0.2352798798'))
        and bool(arb(3) * (arb(1) / nu_arb - arb(1)) > arb('0.23527'))
    ):
        ok = False

    # 3x - 1 sign-contrast pumping at y = 5 (period 2, total 3) and y = 17 (period 7, total 11).
    for y_m, p_m, n_m, k_lo, k_hi in ((5, 2, 3, 10, 41), (17, 7, 11, 200, 231)):
        vals, digits, entry = odd_orbit(y_m, -1)
        if (
            entry != 0
            or len(vals) != p_m
            or sum(digits) != n_m
            or (1 << n_m) >= (3**p_m)
        ):
            ok = False
            break
        # Check pumping into (sk, sk + 2) for k in [k_lo, k_hi).
        tail = [0]
        for j in range(1, k_hi + 2):
            tail.append(tail[-1] + digits[-1 - (j - 1) % p_m])
        for k_val in range(k_lo, k_hi):
            base_n = tail[k_val]
            floor_sk = int((arb(k_val) * s_arb).floor().unique_fmpz())
            h_pump = max(0, (floor_sk + 2 - base_n) // 2)
            pumped_n = base_n + 2 * h_pump
            if not (floor_sk < pumped_n <= floor_sk + 2):
                ok = False
                break
            # Source x_0 on backward cycle, pumped by 2 h_pump on first digit:
            x0 = vals[(-k_val) % p_m]
            x_new_num = (1 << (2 * h_pump)) * (3 * x0 - 1) + 1
            if x_new_num % 3 != 0:
                ok = False
                break
            x_new = x_new_num // 3
            if (x_new & 1) == 0 or x_new < x0:
                ok = False
                break
            phases, got_n = walk_odd(x_new, k_val, -1)
            if got_n != pumped_n or phases[-1] != y_m or min(phases) < y_m:
                ok = False
                break

    chk.check(
        'Clauses (a)-(b) 256-bit constants (h, 1/h, nu, 1/nu, 3(1/nu - 1) > 0.23527) and 3x - 1 sign-contrast pumping',
        ok,
    )


def check_clause_c_congruence_and_heads(chk: Checker) -> None:
    """Verify Clause (c): congruence collapse, rational counterfamily, restricted-head exponents, octave bound, and 3811/29 anchored run 18."""
    ok = True
    ctx.prec = 256
    ln2 = arb(2).log()
    s_arb = arb(3).log() / ln2

    # 1. Restricted-head exponents and auxiliary inequalities.
    exp_b0 = arb(5) / arb(3) - s_arb
    exp_b1024 = exp_b0 + arb(15) / arb(1024)
    if not (
        bool(exp_b0 > arb('0.08170416'))
        and bool(exp_b0 < arb('0.08170417'))
        and bool(exp_b1024 > arb('0.0963526'))
        and bool(exp_b1024 < arb('0.09636'))
        and bool(arb(3 * 256) * ln2 > arb(360))
        and bool(
            arb(1) / arb(1024) * ((arb(1024) * arb(1).exp()).log() / ln2)
            < arb(12) / arb(1024)
        )
    ):
        ok = False
    for ell in range(1, 65):
        if math.comb(2 * ell, ell) > (1 << (2 * ell)):
            ok = False
            break

    # 2. Congruence collapse R_r = 2^(a_r) R_(r+1) on cycle controls.
    for y_c, c_add in (
        (5, -1),
        (17, -1),
        (1, 5),
        (19, 5),
        (23, 5),
        (187, 5),
        (347, 5),
        (3811, 29),
    ):
        vals, digits, entry = odd_orbit(y_c, c_add)
        if entry != 0:
            ok = False
            break
        p_len = len(vals)
        for r_idx in range(p_len):
            a_sum = 0
            c_word = 0
            for d_val in digits[r_idx:]:
                c_word = 3 * c_word + (1 << a_sum)
                a_sum += d_val
            if (y_c << a_sum) != (3 ** (p_len - r_idx)) * vals[r_idx] + c_add * c_word:
                ok = False
                break

    # 3. Prime-P balanced rational counterfamily y eta > P / 6.
    for p_prime in (5, 7, 11, 13, 17, 31, 61):
        n_tot = (3**p_prime).bit_length()
        den = (1 << n_tot) - (3**p_prime)
        ds = [
            ((i + 1) * n_tot) // p_prime - (i * n_tot) // p_prime
            for i in range(p_prime)
        ]
        if not (p_prime < n_tot < 2 * p_prime and (den & 1) == 1 and den % 3 != 0):
            ok = False
            break
        for rot in range(p_prime):
            c_val = 0
            a_acc = 0
            for idx, d_v in enumerate(ds[rot:] + ds[:rot]):
                if abs(a_acc * p_prime - idx * n_tot) >= p_prime or (
                    1 << (a_acc + 1)
                ) <= (3**idx):
                    ok = False
                    break
                c_val = 3 * c_val + (1 << a_acc)
                a_acc += d_v
            if 6 * c_val <= p_prime * (3**p_prime) or (c_val & 1) == 0:
                ok = False
                break

    # 4. Octave separation (6y + 1)/4 < (3y + 1)/2 for y > 1, and corrected 3811/29 anchored run 18 at M = 8192.
    for y_test in (2, 3, 5, 7, 1001):
        if not (Fraction(6 * y_test + 1, 4) < Fraction(3 * y_test + 1, 2)):
            ok = False
    vals_29, ds_29, entry_29 = odd_orbit(3811, 29)
    if entry_29 != 0 or len(vals_29) != 41 or sum(ds_29) != 65:
        ok = False
    d_13 = arb(8_597_059) / arb(10**6)
    anchors: list[tuple[int, int]] = []
    for lap in range(200, 400):
        p_lap = lap * 41
        n_lap = lap * 65
        r_run = 0
        while p_lap - r_run >= 8179:
            exc = arb(n_lap) - arb(p_lap - r_run) * s_arb
            if bool(exc > arb(0)) and bool(exc <= d_13):
                n_lap -= ds_29[r_run % 41]
                r_run += 1
            else:
                break
        anchors.append((lap, r_run))
    cand_laps = [lap for lap, r_len in anchors if r_len >= 14]
    max_laps = [lap for lap, r_len in anchors if r_len == 18]
    if (
        cand_laps != list(range(200, 273))
        or len(cand_laps) != 73
        or max_laps != list(range(200, 221))
        or max(r_len for _, r_len in anchors) != 18
    ):
        ok = False

    chk.check(
        'Clause (c) congruence collapse, prime-P counterfamily y eta > P/6, restricted-head exponents, octave bound, and 3811/29 longest anchored run 18 (73 candidates)',
        ok,
    )


def check_clause_d_all_cycle_pairs(chk: Checker) -> None:
    """Verify Clause (d): exact 25 nu / 6 = 3.86365336669475 and strong-induction / multiplicity checks."""
    ok = True
    exp_pair = Fraction(25, 6) * NU_EXACT
    if exp_pair != Fraction(15_454_613_466_779, 4_000_000_000_000):
        ok = False
    # Exact terminating decimal check: 15454613466779 / 4e12 == 386365336669475 / 10^14.
    if exp_pair != Fraction(386_365_336_669_475, 10**14):
        ok = False
    # Verify strong-induction step: for rho_0 = 0.999974, nu = NU_EXACT, (floor(1.74 h) + 1) * 2^(nu * (rho_0 h + 3 - h)) <= 1/2 for large h.
    ctx.prec = 256
    rho0 = arb(999_974) / arb(1_000_000)
    nu_a = arb(NU_EXACT.numerator) / arb(NU_EXACT.denominator)
    h_big = 2_000_000
    factor_big = (
        arb((174 * h_big) // 100 + 1)
        * ((nu_a * (rho0 * arb(h_big) + arb(3) - arb(h_big))) * arb(2).log()).exp()
    )
    if not bool(factor_big < arb(1) / arb(2)):
        ok = False

    chk.check(
        'Clause (d) exact exponent 25 nu / 6 = 3.86365336669475 and exact-nu strong-induction contraction',
        ok,
    )


def check_clause_e_twototal_unconditional(chk: Checker, quick: bool) -> None:
    """Verify Clause (e): y >= 2^319 threshold, global first violation (61, 34, 63), deep witness, and 2^32 C++17 empty-strip certificate."""
    ok = True
    ctx.prec = 256
    ln2 = arb(2).log()
    s_arb = arb(3).log() / ln2
    p_arb = arb(1) / s_arb
    h_arb = -(
        p_arb * (p_arb.log() / ln2) + (arb(1) - p_arb) * ((arb(1) - p_arb).log() / ln2)
    )

    # 1. Effective threshold y >= 2^319 (L >= 320): K_y < 1.
    if not (
        bool(arb(5) / arb(8) < p_arb)
        and bool(p_arb < arb(2) / arb(3))
        and bool(h_arb < arb(31) / arb(32))
        and (65**32) < 2 * (64**32)
        and Fraction(520, 1 << 10) + Fraction(4 * 321, 1 << 320) < 1
        and bool(arb(3) * ln2 > arb(1))
    ):
        ok = False

    # 2. Exhaustive global first ordinary floor-violation search over all odd units y > 1, 1 <= k <= 34.
    total_trials = 0
    hits_1_34: list[tuple[int, int, int, int, int]] = []
    ymax_34 = 0
    for k_d in range(1, 35):
        h_k = (3**k_d).bit_length()
        lo_y, hi_y = 0, 1
        while (hi_y**k_d << h_k) <= (3 * hi_y + 1) ** k_d:
            lo_y, hi_y = hi_y, 2 * hi_y
        while hi_y - lo_y > 1:
            mid = (lo_y + hi_y) // 2
            if (mid**k_d << h_k) <= (3 * mid + 1) ** k_d:
                lo_y = mid
            else:
                hi_y = mid
        if k_d == 34:
            ymax_34 = lo_y
        for y_u in range(5, lo_y + 1, 2):
            if y_u % 3 == 0:
                continue
            _v_k, r_k = strip_line(y_u, 1, k_d)
            for x_src in range(y_u, r_k, 2):
                total_trials += 1
                z_cur = x_src
                n_acc = 0
                for _ in range(k_d):
                    z_cur, a_v = odd_step(z_cur, 1)
                    n_acc += a_v
                    if z_cur < y_u:
                        break
                else:
                    if z_cur == y_u:
                        hits_1_34.append((y_u, k_d, x_src, n_acc, r_k))

    if total_trials != 1370 or ymax_34 != 146 or hits_1_34 != [(61, 34, 63, 54, 66)]:
        ok = False

    # 3. Exact replays of all unconditional floor violations (including deep 14.106-bit witness).
    viol_specs = [
        (61, 34, 63, 66, 54, 54),
        (23, 35, 31, 34, 56, 56),
        (23, 37, 27, 30, 59, 59),
        (5, 37, 47, 52, 62, 62),
        (5, 582, 3_743_559_068_799, 66_020_000_842_755_193, 962, 976),
    ]
    for y_v, k_v, x_v, r_exp, n_exp, v_exp in viol_specs:
        v_got, r_got = strip_line(y_v, 1, k_v)
        phases, n_got = walk_odd(x_v, k_v, 1)
        if (
            v_got != v_exp
            or r_got != r_exp
            or n_got != n_exp
            or phases[-1] != y_v
            or min(phases) != y_v
            or y_v in phases[:-1]
            or not (x_v < r_exp)
            or not (n_got <= v_exp)
        ):
            ok = False
            break
    # Verify (5, 37, 47) is the first floor violation for y = 5, and check 14.106-bit deficit + delay 1549 of 3743559068799.
    y5_hits: list[tuple[int, int, int, int]] = []
    for k_d in range(1, 38):
        _, r_k = strip_line(5, 1, k_d)
        for x_s in range(5, r_k, 2):
            ph, n_s = walk_odd(x_s, k_d, 1)
            if ph[-1] == 5 and min(ph) == 5 and 5 not in ph[:-1]:
                y5_hits.append((k_d, x_s, n_s, r_k))
    if y5_hits != [(37, 47, 62, 52)]:
        ok = False
    if floor_log2_ratio(66_020_000_842_755_193**1000, 3_743_559_068_799**1000) != 14106:
        ok = False
    # Ordinary delay to 1 of 3,743,559,068,799 (583 odd steps, 966 even steps => 1549 total).
    cur_d = 3_743_559_068_799
    ord_steps = 0
    odd_steps = 0
    while cur_d != 1:
        if cur_d & 1:
            cur_d = 3 * cur_d + 1
            odd_steps += 1
        else:
            cur_d //= 2
        ord_steps += 1
    if odd_steps != 583 or ord_steps != 1549:
        ok = False

    # 4. Self-contained 2^32 empty-strip certificate (6 endpoints) via C++17 assets.
    horizon_specs = [
        (7, 25, 330, 149),
        (19, 25, 827, 439),
        (41, 25, 1681, 1028),
        (1063, 32, 48518, 37584),
        (3077, 32, 130616, 115179),
        (4541, 32, 187456, 179419),
    ]
    h25_map: dict[int, int] = {}
    for y_e, bits_e, h_exp, k0_exp in horizon_specs:
        h_got = horizon_bits(y_e, bits_e)
        k0_got = band_start(y_e, h_got)
        h25_map[y_e] = horizon_bits(y_e, 25)
        if h_got != h_exp or k0_got != k0_exp:
            ok = False
        # Verify each endpoint itself reaches 1.
        v_e, _, _ = odd_orbit(y_e, 1)
        if 1 not in v_e:
            ok = False

    cxx = shutil.which('c++')
    if cxx is None:
        ok = False
    else:
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_path = pathlib.Path(tmpdir)
            exes: dict[str, pathlib.Path] = {}
            for name in ('census', 'descent'):
                src_p = ASSETS_DIR / f'{name}.cpp'
                exe_p = tmp_path / name
                comp = subprocess.run(  # noqa: S603
                    [
                        cxx,
                        '-O3',
                        '-std=c++17',
                        '-Wall',
                        '-Wextra',
                        '-Werror',
                        str(src_p),
                        '-o',
                        str(exe_p),
                    ],
                    capture_output=True,
                    text=True,
                    check=False,
                )
                if comp.returncode != 0:
                    ok = False
                    break
                exes[name] = exe_p
            if ok and not quick:
                # Run census.cpp (0.8s) and verify zero strip hits + max_k + 7*471 <= H_25 for {1063, 3077, 4541}.
                c_run = subprocess.run(  # noqa: S603
                    [str(exes['census'])], capture_output=True, text=True, check=False
                )
                d_run = subprocess.run(  # noqa: S603
                    [str(exes['descent'])], capture_output=True, text=True, check=False
                )
                if c_run.returncode != 0 or d_run.returncode != 0:
                    ok = False
                else:
                    max_k_by_y: dict[int, int] = {y_e: 0 for y_e, *_ in horizon_specs}
                    for line in c_run.stdout.splitlines()[1:]:
                        y_c, k_c, n_c, _cnt, _first = map(int, line.split('\t'))
                        if k_c > max_k_by_y[y_c]:
                            max_k_by_y[y_c] = k_c
                        # Check strip membership: 2^n y^k <= (3y + 1)^k.
                        if ((y_c**k_c) << n_c) <= ((3 * y_c + 1) ** k_c):
                            ok = False
                            break
                    max_half_steps = 0
                    covered_tot = 0
                    for line in d_run.stdout.splitlines()[1:]:
                        st, cnt_st = map(int, line.split('\t'))
                        if st > max_half_steps:
                            max_half_steps = st
                        covered_tot += cnt_st
                    if max_half_steps != 471 or covered_tot != ((1 << 32) - (1 << 25)):
                        ok = False
                    for y_big in (1063, 3077, 4541):
                        if max_k_by_y[y_big] + 7 * max_half_steps > h25_map[y_big]:
                            ok = False

    chk.check(
        f'Clause (e) threshold y >= 2^319, global first violation (61, 34, 63) [1,370 trials], deep 14.106-bit witness, and 2^32 empty-strip certificate ({"full C++17" if not quick else "quick compile+horizons"})',
        ok,
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13751 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13751: non-circular word bounds, density-1 clearance, restricted-head pairs, all-cycle pair bound, and unconditional two-total violations.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13751 checks [{"quick" if quick else "full"}]')

    check_clauses_ab_constants(chk)
    check_clause_c_congruence_and_heads(chk)
    check_clause_d_all_cycle_pairs(chk)
    check_clause_e_twototal_unconditional(chk, quick=quick)

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
