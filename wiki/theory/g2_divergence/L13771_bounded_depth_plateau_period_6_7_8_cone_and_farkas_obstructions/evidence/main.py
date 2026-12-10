#!/usr/bin/env python3
"""Zero-assert 256-bit flint.arb, exact int/Fraction, fmpq_mat, and SymPy suite for L13771.

Verifies:
  1. Clause (c) lifted degree-1 Farkas negative certificate & obstructions:
     - Exact SymPy symbolic identity diff == 0 for K_v(6,1,0) - K_v(r,s,x).
     - Tight 256-bit flint.arb enclosures for alpha_0, 4 - 3*alpha_0, and
       K_v(6,1,0) = -0.5559496957409303... < 0, plus 27^4 > 2^3*16^4 and
       27^25 < 2^19*16^25.
     - Exact rational grid verification across alpha_0 in {3/4, 19/25}.
     - Oversized stage intercept I_e > 3^(3e+1) > 2^(4e+3) for e >= 2.
     - Scalar growth-envelope linear countermodel for mu in {1.46, 1.4409}.
  2. Clause (a) width-dependent plateau filter & boundary sharpness:
     - Exact fmpq_mat RREF width-2 local filter with 512-bit divisibility
       across all three carries c in {1, -1, 5}.
     - Two-ray positivity (X_0, q) = (1, 0), (0, 1) on c > 0.
     - Sharp c = -1 boundary check: X_0 = 8 q keeps Y_i >= q vs X_0 = 6 q
       drives Y_1 < 0.
  3. Clause (d) sharp [1/4, 1) true-trough correction, depth-7 floor, & controls:
     - 4,362 native true-trough runs across all three maps verifying
       1/4 <= c_*/(d * 2^S) < 1 and fast-separation failure at r_b <= 7.
     - Constructive depth-2 sharpness family attaining c_* = d*(4^v - 3^v).
     - Exact threshold (3/2)^6 = 729/64 < 16 < 2187/128 = (3/2)^7.
     - Three-carry zero-determinant controls (195->55->47, 975->275->235, 5->5->5).
  4. Clause (b) exhaustive 1,344 period-6/7/8 positive-cone certificates:
     - All 64 + 128 + 256 masks x 3 carries on stages 4..27 (all 192 period-6
       plus extreme masks of periods 7, 8 in --quick), checking a > 0, b > 0,
       a*s + b == 0 mod 2^N, min = 777 at all-zero mask (N = 1560), max = 827,
       and full bit-by-bit parity replay at odd denominator q = 7.
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction
from itertools import pairwise, product

import flint
import sympy

from tools.core.harness import Checker, evidence_parser

flint.ctx.dps = 80


def stage_word(e: int) -> tuple[int, ...]:
    """Return the excursion bit word W_e = 10 (110)^e 1^e 0."""
    return (1, 0) + (1, 1, 0) * e + (1,) * e + (0,)


def parity_cylinder(bits: tuple[int, ...], carry: int) -> tuple[int, int]:
    """Exact parity cylinder residue r mod 2^len for bits and odd carry."""
    p_acc, c_acc, dy, r = 1, 0, 1, 0
    for bit in bits:
        if ((p_acc * r + c_acc) // dy) % 2 != bit:
            r += dy
        if bit:
            p_acc, c_acc = 3 * p_acc, 3 * c_acc + carry * dy
        dy <<= 1
    return r, dy


def cone_pair(s_res: int, mod_m: int) -> tuple[int, int]:
    """Construct positive (a, b) with a*s_res + b == 0 (mod mod_m) via Gauss reduction."""
    u, v = (0, mod_m), (1, -s_res)
    while True:
        norm = v[0] * v[0] + v[1] * v[1]
        if norm == 0:
            raise RuntimeError('zero lattice vector')
        k = (2 * (u[0] * v[0] + u[1] * v[1]) + norm) // (2 * norm)
        w = (u[0] - k * v[0], u[1] - k * v[1])
        if w[0] * w[0] + w[1] * w[1] >= norm:
            u = w
            break
        u, v = v, w
    det = u[0] * v[1] - u[1] * v[0]
    if abs(det) != mod_m:
        raise RuntimeError('determinant mismatch in Gauss reduction')
    rad = max(abs(u[0]) + abs(v[0]), abs(u[1]) + abs(v[1]))

    def rnd(num: int, den: int) -> int:
        return (2 * num + den) // (2 * den)

    i = rnd(rad * (v[1] - v[0]), det)
    j = rnd(rad * (u[0] - u[1]), det)
    a, b = i * u[0] + j * v[0], i * u[1] + j * v[1]
    if not (a > 0 and b > 0 and (a * s_res + b) % mod_m == 0):
        raise RuntimeError('positive-cone pair failed congruence')
    return a, b


# ---------------------------------------------------------------------------
# 1. Clause (c): Lifted degree-1 Farkas negative certificate & obstructions
# ---------------------------------------------------------------------------


def check_farkas_and_obstructions(chk: Checker) -> None:
    """Certify SymPy lifted degree-1 Farkas identity, arb constants, I_e, and envelopes."""
    ln2 = flint.arb(2).log()
    alpha0 = (flint.arb(27) / flint.arb(16)).log() / ln2
    plateau_coeff = flint.arb(4) - flint.arb(3) * alpha0
    kv_610 = (flint.arb(399) - flint.arb(586) * alpha0) / flint.arb(78)

    chk.check(
        '256-bit arb constants: alpha_0, 4-3*alpha_0 in (1.7353374935, 1.7353374936), K_v(6,1,0) in (-0.5559496958, -0.5559496957)',
        (27**4 > (1 << 3) * (16**4))
        and (27**25 < (1 << 19) * (16**25))
        and bool(flint.arb('0.75488750216') < alpha0 < flint.arb('0.75488750217'))
        and bool(flint.arb('1.7353374935') < plateau_coeff < flint.arb('1.7353374936'))
        and bool(flint.arb('-0.5559496958') < kv_610 < flint.arb('-0.5559496957')),
    )

    # Exact SymPy symbolic check of the lifted degree-1 Farkas identity
    a_sym, r_sym, s_sym, x_sym, z_sym = sympy.symbols('a r s x z')
    beta_sym = 4 + a_sym
    c0_sym = 1 + beta_sym / 4
    r_tot = r_sym + s_sym
    u_sym = r_tot - 7
    kv_sym = (
        c0_sym * (x_sym + r_tot / 3)
        + sympy.Rational(1, 6)
        - beta_sym / 24
        + beta_sym * r_sym / 54
        - (a_sym / 2) * (x_sym**2 + r_tot * x_sym + r_tot**2 / 3)
        + beta_sym * z_sym
    )
    kv_top = (399 - 586 * a_sym) / 78
    farkas_rhs = (
        (sympy.Rational(7, 2) * a_sym - c0_sym) * x_sym
        + (a_sym / 2) * (x_sym**2 + x_sym * u_sym)
        + (sympy.Rational(7, 3) * a_sym - c0_sym / 3 - beta_sym / 54) * u_sym
        + (beta_sym / 54) * (s_sym - 1)
        + (a_sym / 6) * u_sym**2
        + beta_sym * (sympy.Rational(1, 936) - z_sym)
    )
    sym_diff = sympy.simplify(kv_top - kv_sym - farkas_rhs)

    # Exact rational grid check at both endpoints of alpha_0 in (3/4, 19/25)
    grid_ok = True
    for a_val in (Fraction(3, 4), Fraction(19, 25)):
        beta_v = 4 + a_val
        c0_v = 1 + beta_v / 4
        if not (7 * a_val / 2 > c0_v and 7 * a_val / 3 > c0_v / 3 + beta_v / 54):
            grid_ok = False
        for r_v, s_v, x_v in product(
            (6, 7, 11),
            (1, 2, 5),
            (Fraction(0), Fraction(1, 8), Fraction(1, 2), Fraction(2)),
        ):
            r_sum = r_v + s_v
            u_v = r_sum - 7
            z_v = (max(1 - 2 * x_v, Fraction(0)) ** 3) * Fraction(
                1, 24 * (1 + 2 * r_v) * (1 + 2 * s_v)
            )
            kv_val = (
                c0_v * (x_v + Fraction(r_sum, 3))
                + Fraction(1, 6)
                - beta_v / 24
                + beta_v * r_v / 54
                - (a_val / 2) * (x_v * x_v + r_sum * x_v + Fraction(r_sum * r_sum, 3))
                + beta_v * z_v
            )
            slacks = (
                (7 * a_val / 2 - c0_v) * x_v,
                (a_val / 2) * x_v * x_v,
                (a_val / 2) * x_v * u_v,
                (7 * a_val / 3 - c0_v / 3 - beta_v / 54) * u_v,
                beta_v * (s_v - 1) / 54,
                (a_val / 6) * u_v * u_v,
                beta_v * (Fraction(1, 936) - z_v),
            )
            if min(slacks) < 0 or kv_val + sum(slacks) != (399 - 586 * a_val) / 78:
                grid_ok = False

    chk.check(
        'SymPy lifted degree-1 Farkas identity (diff == 0) and exact endpoint slack positivity on (3/4, 19/25)',
        sym_diff == 0 and grid_ok,
    )

    # Oversized stage intercept I_e > 3^(3e+1) > 2^(4e+3) for e >= 2 + growth envelope countermodel
    ie_ok = all(
        7 * (3 ** (3 * e + 1)) - (1 << (3 * e + 4)) * (3**e) - (1 << (4 * e + 2))
        > (3 ** (3 * e + 1))
        > (1 << (4 * e + 3))
        for e in (2, 3, 4, 6, 20, 80)
    )
    env_ok = all(
        all(10 + i <= (mu**i) * 10 for i in range(100))
        for mu in (Fraction(73, 50), Fraction(14409, 10000))
    )
    chk.check(
        'oversized stage intercept I_e > 3^(3e+1) > 2^(4e+3) (e >= 2) and linear growth-envelope countermodel',
        ie_ok and env_ok,
    )


# ---------------------------------------------------------------------------
# 2. Clause (a): Width-2 plateau filter, two-ray positivity, and c=-1 boundary
# ---------------------------------------------------------------------------


def check_plateau_filter(chk: Checker) -> None:
    """Verify width-2 local filter, 512-bit divisibility, two-ray positivity, and c=-1 8q boundary."""
    r_val, c_val, h_val = Fraction(16, 27), Fraction(3, 2), Fraction(8, 3)
    e_seq = [64, 66, 65, 64, 65, 66, 66, 64, 65]
    m_len, k_len = 6, 2
    mat: list[list[Fraction]] = []
    for lvl in range(1, k_len + 1):
        u_row = [
            r_val ** sum(v - 64 for v in e_seq[i : i + lvl]) for i in range(m_len + 1)
        ]
        mat.append(u_row)
        mat.append(
            [u_row[i] * (c_val ** (e_seq[i + lvl - 1] - 64)) for i in range(m_len + 1)]
        )

    ech, rank = flint.fmpq_mat([[str(v) for v in row] for row in mat]).rref()
    piv = [next(i for i in range(m_len + 1) if ech[j, i]) for j in range(rank)]
    free = next(i for i in range(m_len + 1) if i not in piv)
    w_vec = [Fraction(0)] * (m_len + 1)
    w_vec[free] = Fraction(1)
    for j, i in enumerate(piv):
        w_vec[i] = -Fraction(str(ech[j, free]))
    den = math.lcm(*(v.denominator for v in w_vec))
    w_int = [int(v * den) for v in w_vec]
    # Orient last nonzero entry positively
    last_nz = max(i for i, v in enumerate(w_int) if v != 0)
    if w_int[last_nz] < 0:
        w_int = [-v for v in w_int]

    filt_ok = all(sum(a * b for a, b in zip(row, w_int)) == 0 for row in mat)
    bits = sum((stage_word(t) for t in e_seq), ())
    for carry in (1, -1, 5):
        n_cur, _mod_m = parity_cylinder(bits, carry)
        vals: list[int] = []
        for t in e_seq:
            old = n_cur
            vals.append(n_cur + 7 * carry)
            for bit in stage_word(t):
                if (n_cur & 1) != bit:
                    filt_ok = False
                n_cur = (3 * n_cur + carry) // 2 if bit else n_cur // 2
            expected_y = (1 / h_val) * ((1 / r_val) ** t) * (old + 7 * carry) + (
                Fraction(13, 2) - 2 * (c_val**t)
            ) * carry
            if n_cur + 7 * carry != expected_y:
                filt_ok = False
        z_sum = sum(a * y for a, y in zip(w_int, vals))
        if z_sum == 0 or (z_sum % (1 << (4 * k_len * 64))) != 0:
            filt_ok = False
    chk.check(
        'width-2 local Siegel filter annihilation, stage recurrence, and exact 512-bit divisibility (c in {1,-1,5})',
        filt_ok,
    )

    # Two-ray positivity for c in {1, 5}: formal stage maps on (X_0, q) = (1, 0) and (0, 1)
    ray_ok = True
    for carry in (1, 5):
        for x0, q0 in ((Fraction(1), Fraction(0)), (Fraction(0), Fraction(1))):
            y_cur = x0 + 7 * carry * q0
            y_vals = [y_cur]
            for t in e_seq[:m_len]:
                y_cur = (1 / h_val) * ((1 / r_val) ** t) * y_cur + (
                    Fraction(13, 2) - 2 * (c_val**t)
                ) * carry * q0
                y_vals.append(y_cur)
            z_ray = sum(a * y for a, y in zip(w_int, y_vals))
            if not (all(y > 0 for y in y_vals) and z_ray > 0):
                ray_ok = False

    # Sharp c = -1 boundary check: X_0 = 8 q keeps Y_i >= q and positive growth, X_0 = 6 q drives Y_1 < 0
    neg_bd_ok = True
    q_test = Fraction(7)
    y_8q = 8 * q_test - 7 * q_test  # == q_test > 0
    for t in (20, 21, 20, 22):
        y_next = (1 / h_val) * ((1 / r_val) ** t) * y_8q - (
            Fraction(13, 2) - 2 * (c_val**t)
        ) * q_test
        if not (y_next >= q_test and y_next / y_8q >= ((1 / r_val) ** 20) / 12):
            neg_bd_ok = False
        y_8q = y_next
    y_6q = 6 * q_test - 7 * q_test  # == -q_test < 0
    y_6q_next = (1 / h_val) * ((1 / r_val) ** 20) * y_6q - (
        Fraction(13, 2) - 2 * (c_val**20)
    ) * q_test
    if not (y_6q < 0 and y_6q_next < 0):
        neg_bd_ok = False

    chk.check(
        'two-ray positivity (1,0)/(0,1) on c > 0 and sharp c = -1 boundary (X_0 = 8q succeeds vs X_0 = 6q fails)',
        ray_ok and neg_bd_ok,
    )


# ---------------------------------------------------------------------------
# 3. Clause (d): Sharp [1/4, 1) true-trough correction, depth-7 floor, controls
# ---------------------------------------------------------------------------


def check_true_troughs(chk: Checker, quick: bool) -> None:
    """Verify sharp [1/4, 1) range, depth-2 sharpness, depth-7 floor, and 3-carry zero-det controls."""

    def v2(z: int) -> int:
        return (z & -z).bit_length() - 1

    ok = True
    count = 0
    n_cap = 1500 if quick else 6000
    for carry in (1, -1, 5):
        for n in range(21, n_cap, 2):
            r0 = v2(n + carry)
            if r0 < 2:
                continue
            a_val = (n + carry) >> r0
            z = (3 ** (r0 - 1)) * 2 * a_val - carry
            s_sum = v_cnt = 0
            seen: set[int] = set()
            while z > 5 and z not in seen:
                seen.add(z)
                e = v2(3 * z + carry)
                if e == 1:
                    break
                z = (3 * z + carry) >> e
                s_sum += e
                v_cnt += 1
            if not v_cnt or z <= 5 or v2(z + carry) < 2:
                continue
            r1 = v2(z + carry)
            l_tot = s_sum + r1 - 1
            b_val = (z + carry) >> r1
            gap = (b_val << l_tot) - a_val * (3 ** (v_cnt + r0 - 1))
            ratio = Fraction(gap, carry * (1 << s_sum))
            if not (Fraction(1, 4) <= ratio < 1):
                ok = False
            if r0 <= 7 and not (z + carry < 16 * (n + carry)):
                ok = False
            count += 1

        # Sharpness family with depth-2 rises: c_* = carry * (4^v - 3^v)
        for v_cnt in (1, 2, 5, 20):
            bits = (1,) + (1, 0) * v_cnt + (1, 1, 0, 1)
            n_val, mod_m = parity_cylinder(bits, carry)
            n_val += 100 * mod_m
            z = (3 * n_val + carry) // 2
            for _ in range(v_cnt):
                if (3 * z + carry) % 8 != 4:
                    ok = False
                z = (3 * z + carry) // 4
            r0, r1 = v2(n_val + carry), v2(z + carry)
            if r0 != 2 or r1 != 2:
                ok = False
            gap = (((z + carry) >> r1) << (2 * v_cnt + r1 - 1)) - (
                (n_val + carry) >> r0
            ) * (3 ** (v_cnt + 1))
            if gap != carry * ((4**v_cnt) - (3**v_cnt)):
                ok = False

    # Exact depth-7 threshold: (3/2)^6 = 729/64 < 16 < 2187/128 = (3/2)^7
    depth7_ok = (
        Fraction(3, 2) ** 6 == Fraction(729, 64)
        and Fraction(729, 64) < 16
        and Fraction(3, 2) ** 7 == Fraction(2187, 128)
        and Fraction(2187, 128) > 16
    )

    # Three-carry zero-determinant controls
    zero_det_ok = True
    for carry, ns in ((1, (195, 55, 47)), (5, (975, 275, 235)), (-1, (5, 5, 5))):
        ratios: list[Fraction] = []
        for x, y in pairwise(ns):
            u_rise = v2(x + carry) - 1
            peak = (3**u_rise) * ((x + carry) >> u_rise) - carry
            z, s_sum, v_cnt = peak, 0, 0
            while True:
                e = v2(3 * z + carry)
                if e < 2:
                    zero_det_ok = False
                    break
                s_sum += e
                v_cnt += 1
                z = (3 * z + carry) >> e
                if z == y:
                    break
            ratios.append(
                Fraction((1 << s_sum) * (y + carry), (3**v_cnt) * (peak + carry))
            )
        if len(ratios) != 2 or ratios[0] != ratios[1]:
            zero_det_ok = False
        if carry in (1, 5) and ratios[0] != Fraction(64, 63):
            zero_det_ok = False

    chk.check(
        f'Clause (d) sharp [1/4, 1) correction across {count} native runs, depth-2 family, depth-7 floor (729/64 < 16 < 2187/128), and 3-carry zero-det controls',
        ok
        and depth7_ok
        and zero_det_ok
        and (count == 4362 if not quick else count > 800),
    )


# ---------------------------------------------------------------------------
# 4. Clause (b): Exhaustive 1,344 period-6/7/8 positive-cone certificates
# ---------------------------------------------------------------------------


def check_period_678_certificates(chk: Checker, quick: bool) -> None:
    """Certify all 1,344 period-6/7/8 mask/carry combinations (min=777 at N=1560, max=827)."""
    total_checked = 0
    for period in (6, 7, 8):
        if quick and period > 6:
            # In --quick mode, check extreme & representative masks for periods 7, 8
            masks = [
                (0,) * period,
                (1,) * period,
                tuple(i % 2 for i in range(period)),
                tuple((i + 1) % 2 for i in range(period)),
            ]
        else:
            masks = list(product((0, 1), repeat=period))
        lows: list[int] = []
        zero_mask_bits: list[int] = []
        zero_mask_n = -1
        period_ok = True
        for eps in masks:
            bits = sum((stage_word(t + eps[t % period]) for t in range(4, 28)), ())
            r_cyl, mod_m = parity_cylinder(bits, 1)
            if eps == (0,) * period:
                zero_mask_n = len(bits)
            for carry in (1, -1, 5):
                s_res = (carry * r_cyl) % mod_m
                a_c, b_c = cone_pair(s_res, mod_m)
                floor_bits = (mod_m // (a_c + b_c)).bit_length() - 1
                lows.append(floor_bits)
                if eps == (0,) * period:
                    zero_mask_bits.append(floor_bits)
                # Independent bit-by-bit parity replay at odd denominator q = 7
                q_den = 7
                n_cur = (s_res * q_den) % mod_m or mod_m
                for bit in bits:
                    if (n_cur & 1) != bit:
                        period_ok = False
                    n_cur = (3 * n_cur + carry * q_den) // 2 if bit else n_cur // 2
                total_checked += 1
        if quick and period > 6:
            chk.check(
                f'period={period} quick spot-check ({len(lows)} cases): min={min(lows)} at zero mask (N={zero_mask_n}), max={max(lows)}',
                period_ok
                and min(lows) == 777
                and min(zero_mask_bits) == 777
                and zero_mask_n == 1560
                and max(lows) == 827,
            )
        else:
            chk.check(
                f'period={period} exhaustive ({len(masks)} masks x 3 carries = {len(lows)} cases): min=777 at zero mask (N={zero_mask_n}), max=827',
                period_ok
                and len(lows) == 3 * (1 << period)
                and min(lows) == 777
                and min(zero_mask_bits) == 777
                and zero_mask_n == 1560
                and max(lows) == 827,
            )
    if not quick:
        chk.check(
            f'all 1,344 period-6/7/8 mask/carry positive-cone certificates verified (total={total_checked})',
            total_checked == 1344,
        )


def main() -> int:
    """Run all L13771 evidence checks."""
    parser = evidence_parser(
        'Verify L13771 plateau height floor, period-6/7/8 cone certificates, Farkas certificate, and trough obstructions.'
    )
    args = parser.parse_args()

    chk = Checker()
    check_farkas_and_obstructions(chk)
    check_plateau_filter(chk)
    check_true_troughs(chk, quick=args.quick)
    check_period_678_certificates(chk, quick=args.quick)
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
