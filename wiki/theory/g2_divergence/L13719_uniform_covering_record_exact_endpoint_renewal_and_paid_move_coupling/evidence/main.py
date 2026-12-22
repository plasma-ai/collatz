#!/usr/bin/env python3
"""Exact rational, 192-bit flint.arb, 140-dps mpmath.iv, and C verification for L13719.

Verifies:
  1. Clause (a): 17-gate Padé check, 33,405 grid kernels from polynomials of degree
     at most 79 and flint.arb quadrature with 65,536 cells per varying piece certifying
     c > 4824224714425 / 10^14, A < 3155816165081 / 10^12,
     B > 4179872198 / 10^12, B_pin > 0.005573162931, plus live exact-integer
     branch-and-bound box certificate for c < 4933/100000 with triangular cost.
  2. Clause (b): exact b = 1/2 endpoint renewal arithmetic, 1/8 shell integral,
     central binomials, displaced-binomial ratios, and reverse-CRT integrality.
  3. Clause (c): live 10,240-cell Frostman contraction (beta = 28/125),
     live 284,842-state Perron carry cert (h = 500/2263), live 4-place ternary
     C decoder (d = 4, d = 5), effective a_4/a_5 contraction gates, period-49
     gate, and bracket (281723/62212, 225/49] width < 0.064.
  4. Clause (d): exact 11-move M_11 witness, 2-move cutoff witness, and live
     438,710,165-node zero-float C exhaustion proving exact M_11.
"""

from __future__ import annotations

import math
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time
from bisect import bisect_right
from fractions import Fraction
from functools import lru_cache
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]
from flint import arb as _Arb, ctx as _flint_ctx  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

iv: Any = _mp.iv
mp: Any = _mp.mp
Arb: Any = _Arb

iv.dps = 140
mp.dps = 110
_flint_ctx.prec = 192

HERE = pathlib.Path(__file__).resolve().parent
UTIL_DIR = HERE / 'util'


def iv_gt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs > interval rhs."""
    return bool(lhs.a > rhs.b)  # type: ignore[attr-defined]


def iv_lt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs < interval rhs."""
    return bool(lhs.b < rhs.a)  # type: ignore[attr-defined]


def arb_rat(num: int, den: int) -> Any:
    """Return exact flint.arb ball for num / den."""
    return Arb(num) / den


def paid_move(x_val: int, mult: int, d_off: int, f_free: int) -> int:
    """Apply one L13506 paid move (mult in {9, 27, 81}, |d_off| <= 44, f_free >= 0)."""
    num = mult * x_val + d_off
    if num % 8 != 0:
        raise RuntimeError(f'Paid step not divisible by 8: {mult}*{x_val}+{d_off}')
    cur = num // 8
    for _ in range(f_free):
        if cur % 8 != 0:
            raise RuntimeError(f'Free step not divisible by 8 at {cur}')
        cur = (27 * cur) // 8
    return cur


def verify_shifted_quadratic_wall() -> tuple[bool, int, int]:
    """Exact-integer branch-and-bound box proof that c < 4933/100000 for triangular cost."""
    qbits = 1 << 36
    mlog = 1 << 12

    table: list[tuple[int, int]] = []
    for i in range(mlog, 2 * mlog + 1):
        t_val = Fraction(i - mlog, i + mlog)
        total = Fraction(0)
        v_pow = t_val
        for k in range(1, 25, 2):
            total += 2 * v_pow / k
            v_pow *= t_val * t_val
        lo = int(total * qbits)
        hi = -(-(total + 2 * v_pow / (25 * (1 - t_val * t_val))) * qbits // 1)
        table.append((lo, hi))

    def logb(p_int: int, q_int: int, upper: bool = False) -> int:
        k_sh = p_int.bit_length() - q_int.bit_length()
        if k_sh >= 0:
            if p_int < q_int << k_sh:
                k_sh -= 1
        elif p_int << -k_sh < q_int:
            k_sh -= 1
        if k_sh >= 0:
            q_int <<= k_sh
        else:
            p_int <<= -k_sh
        idx = (-(-p_int * mlog // q_int) if upper else p_int * mlog // q_int) - mlog
        return (
            table[idx][1 if upper else 0]
            + k_sh * table[-1][1 if (upper == (k_sh >= 0)) else 0]
        )

    def run_boxes(small: bool) -> tuple[bool, int]:
        s_scale = qbits
        d0 = s_scale * 58496 // 100000
        d1 = -(-s_scale * 58497 // 100000)
        a_scale = s_scale + d0
        log2_hi = logb(2, 1, True)
        boxes = [
            (
                3 * s_scale // 100,
                -(-3 * s_scale // 100) if small else 43 * s_scale // 100 + 1,
                0,
                s_scale // 2,
                0,
                3 * s_scale // 2,
            )
        ]
        count = 0
        while boxes:
            count += 1
            x_lo, y_hi, i_lo, j_hi, p_lo, q_hi = boxes.pop()
            p_lo = max(p_lo, i_lo - y_hi, 0)
            if p_lo > q_hi:
                continue
            u_lo, v_hi = s_scale - 2 * j_hi, s_scale - 2 * i_lo
            x_eff, y_eff = (0, 0) if small else (x_lo, y_hi)
            b_hi = (
                min(
                    3 * j_hi,
                    -(-(s_scale - j_hi) * s_scale // d0)
                    - s_scale
                    + 2 * j_hi
                    - 2 * x_eff,
                )
                - p_lo
            )
            if b_hi <= 0:
                continue
            b_lo = max(
                0,
                min(
                    3 * i_lo,
                    (s_scale - i_lo) * s_scale // d1 - s_scale + 2 * i_lo - 2 * y_eff,
                )
                - q_hi,
            )
            e_lo, e_hi = x_lo + 2 * p_lo // 3, y_hi - (-2 * q_hi // 3)
            l_lo, l_hi = logb(s_scale + y_hi, y_hi), logb(s_scale + x_lo, x_lo, True)
            b_term = logb(
                a_scale * a_scale * l_lo * l_lo * x_lo * (s_scale + x_lo),
                s_scale * s_scale * d1 * d1 * b_hi * b_hi,
            )
            bound = (l_lo if b_term >= 0 else l_hi) * b_term // (2 * s_scale)
            if 8 * u_lo >= 2 * u_lo + b_hi and u_lo > 0:
                bound += (
                    logb(8 * u_lo, 2 * u_lo + b_hi) * logb(u_lo + e_hi, e_hi) // s_scale
                )
            else:
                den = 2 * v_hi + b_hi
                if u_lo > 0 and 8 * u_lo * 27 >= den * 10:
                    neg = min(0, u_lo * logb(8 * u_lo, den))
                elif 8 * v_hi * 28 <= den * 10:
                    neg = min(0, v_hi * logb(8 * v_hi, den)) if v_hi else 0
                else:
                    neg = (-den * s_scale * 37) // 800
                bound += neg // e_lo
            if u_lo > 0:
                bound += (
                    logb(10 * u_lo + b_hi, 2 * u_lo + b_hi)
                    * logb(2 * (e_hi + v_hi) + b_lo, 2 * (e_hi + v_hi))
                    // s_scale
                )
            if 2 * 4933 * bound * s_scale > 100000 * log2_hi * log2_hi:
                continue
            widths = (y_hi - x_lo, j_hi - i_lo, q_hi - p_lo)
            if max(widths) < 10:
                return False, count
            axis = max(range(3), key=widths.__getitem__)
            if axis == 0:
                mid = (x_lo + y_hi) // 2
                boxes.extend(
                    (
                        (x_lo, mid, i_lo, j_hi, p_lo, q_hi),
                        (mid, y_hi, i_lo, j_hi, p_lo, q_hi),
                    )
                )
            elif axis == 1:
                mid = (i_lo + j_hi) // 2
                boxes.extend(
                    (
                        (x_lo, y_hi, i_lo, mid, p_lo, q_hi),
                        (x_lo, y_hi, mid, j_hi, p_lo, q_hi),
                    )
                )
            else:
                mid = (p_lo + q_hi) // 2
                boxes.extend(
                    (
                        (x_lo, y_hi, i_lo, j_hi, p_lo, mid),
                        (x_lo, y_hi, i_lo, j_hi, mid, q_hi),
                    )
                )
        return True, count

    ok_main, n_main = run_boxes(False)
    ok_small, n_small = run_boxes(True)
    return ok_main and ok_small, n_main, n_small


def verify_frostman_beta_28_125() -> tuple[bool, int, int]:
    """Exact-integer 10,240-cell Frostman contraction at beta = 28/125."""
    n_cell, q_scale = 512, 1 << 20
    c_cells = 20 * n_cell
    edges: list[list[tuple[int, int, int]]] = [[] for _ in range(c_cells)]
    for b_let, p_wt in ((2, 1), (3, 2), (4, 1)):
        c3 = 3**b_let
        lo, hi = q_scale, 8 * q_scale
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if (mid**125) * (8**28) <= (q_scale**125) * (c3**28):
                lo = mid
            else:
                hi = mid
        if not ((lo**125) * (8**28) <= (q_scale**125) * (c3**28) < (hi**125) * (8**28)):
            return False, -1, 0
        for i, row in enumerate(edges):
            for digit, q_wt in ((-1, 1), (0, 6), (1, 1)):
                a_i, z_i = sorted(
                    (abs(i - digit * n_cell), abs(i + 1 - digit * n_cell))
                )
                a_i = (a_i * c3) // 8
                z_i = min(c_cells, (z_i * c3 + 7) // 8)
                if a_i < z_i:
                    row.append((p_wt * q_wt * hi, a_i, z_i))

    vf = [1 << 30] * c_cells
    for it in range(64):
        yf = [sum(w_v * max(vf[a_i:z_i]) for w_v, a_i, z_i in row) for row in edges]
        margin = min(32 * q_scale * x_v - t_v for x_v, t_v in zip(vf, yf))
        if margin > 0:
            return (it == 11 and margin == 5139249574), it, margin
        vf = [max(1000, (z_v + 32 * q_scale - 1) // (32 * q_scale)) for z_v in yf]
    return False, -1, 0


def compile_and_run_c(
    src: pathlib.Path, runs: list[list[str]]
) -> tuple[bool, list[str]]:
    """Compile a standalone C11 certifier cleanly and run it on each argument list."""
    cc = shutil.which('cc')
    if cc is None:
        return False, ['cc compiler not found']
    outputs: list[str] = []
    with tempfile.TemporaryDirectory() as tmpdir:
        exe = pathlib.Path(tmpdir) / src.stem
        comp = subprocess.run(  # noqa: S603
            [cc, '-std=c11', '-O3', '-Wall', '-Wextra', str(src), '-o', str(exe)],
            capture_output=True,
            text=True,
            check=False,
        )
        if comp.returncode != 0:
            return False, [f'compile failed: {comp.stderr.strip()}']
        for args in runs:
            res = subprocess.run(  # noqa: S603
                [str(exe), *args],
                capture_output=True,
                text=True,
                check=False,
            )
            outputs.append(res.stdout.strip())
            if res.returncode != 0:
                return False, [*outputs, res.stderr.strip()]
    return True, outputs


def main(argv: list[str] | None = None) -> int:
    """Run the L13719 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13719: covering record, triangular cost, b=1/2 renewal, Shmerkin bracket, and M_11.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(
        f'L13719 checks [{"quick" if quick else "full"}, flint.prec={_flint_ctx.prec}, iv.dps={iv.dps}]'
    )

    ln2 = iv.log(2)

    # 1. Clause (a): 17-gate Padé check + Fourier spot checks + live 33,405-kernel quadrature
    d_p, e_p, v_p, a_p = [arb_rat(n, 10**5) for n in (29882, 12929, 50683, 23259)]
    l2_arb = Arb(2).log()
    alpha_arb = Arb(3).log() / l2_arb
    delta_arb = alpha_arb - 1
    th_arb = (1 - (1 + 3 * delta_arb) * d_p) / delta_arb
    s_arb = th_arb + d_p
    e_var = th_arb - 1 + v_p + a_p
    j_int = (d_p + e_p) * (1 + e_p / d_p).log() - e_p
    m_rad = arb_rat(19, 654) + arb_rat(1, 10**10)
    b0_arb = 2 * alpha_arb * m_rad
    c_arb = (
        2
        * (delta_arb * (s_arb + 2 * d_p - 1) - b0_arb * (2 - 3 * d_p + 2 * j_int))
        / (a_p * a_p + (v_p - a_p) ** 2 + e_var * e_var)
    )
    gates_17 = (
        a_p,
        d_p - a_p,
        v_p - a_p,
        1 - d_p - v_p + a_p,
        s_arb - e_p,
        1 - d_p - e_p,
        1 - v_p - e_p,
        e_var,
        s_arb - e_var,
        th_arb,
        1 - th_arb,
        b0_arb,
        c_arb,
        delta_arb - b0_arb * e_p / d_p - c_arb * e_var,
        delta_arb + b0_arb - c_arb * a_p,
        1 - delta_arb - b0_arb,
        delta_arb * (1 + d_p) - alpha_arb * d_p,
    )
    gates_ok = all(bool(x > 0) for x in gates_17)

    # Direct Fourier nonnegativity spot-checks on paired-root kernels
    fourier_spot_ok = True
    for m_k, q_k in ((19, 654), (20, 687), (40, 1375), (79, 2719)):
        roots_m = [
            mp.cos(2 * mp.pi * h / q_k)
            for j in range(1, (m_k + 1) // 2)
            for h in (q_k * j // m_k, (q_k * j + m_k - 1) // m_k)
        ]
        if m_k % 2 == 0:
            roots_m.append(mp.cos(2 * mp.pi * (q_k // 2) / q_k))
        for k_idx in range(q_k // 2 + 1):
            xk = mp.cos(2 * mp.pi * k_idx / q_k)
            val_p = mp.mpf(1)
            for z_r in roots_m:
                val_p *= xk - z_r
            if val_p < -mp.mpf('1e-90'):
                fourier_spot_ok = False
                break

    if quick:
        c_lb = iv.mpf(4824224714425) / iv.mpf(10**14)
        a_ub = ln2 / iv.sqrt(c_lb)
        b_lb = c_lb * ln2 / 8
        b_pin_lb = c_lb * ln2 / 6
        thresh_a3 = (ln2**3) / 27
        chk.check(
            'Clause (a) [quick]: 17 Padé gates, Fourier spot checks, c > 0.04824224714425 -> A, B, B_pin',
            gates_ok
            and fourier_spot_ok
            and iv_lt(a_ub, iv.mpf('3.155816165081'))
            and iv_gt(b_lb, iv.mpf('0.004179872198'))
            and iv_gt(b_pin_lb, iv.mpf('0.005573162931'))
            and iv_gt(thresh_a3, iv.mpf('0.012334246369'))
            and iv_lt(thresh_a3, iv.mpf('0.012334246370')),
        )
    else:
        q_grid = 10**15

        def down_arb(x_val: Any) -> int:
            return int((x_val * q_grid).lower().floor().unique_fmpz())

        @lru_cache(None)
        def cos_arb(j_idx: int, k_den: int) -> Any:
            return (Arb.pi() * (2 * j_idx) / k_den).cos()

        entries: list[tuple[int, int]] = []
        den_ok = True
        for m_k in range(2, 81):
            for q_k in range(18 * m_k, 35 * m_k + 1):
                if math.gcd(m_k, q_k) != 1:
                    continue
                roots = [
                    cos_arb(h, q_k)
                    for j in range(1, (m_k + 1) // 2)
                    for h in (q_k * j // m_k, (q_k * j + m_k - 1) // m_k)
                ]
                if m_k % 2 == 0:
                    roots.append(cos_arb(q_k // 2, q_k))
                den = Arb(1)
                for j in range(1, m_k // 2 + 1):
                    xj = cos_arb(j, m_k)
                    den += (1 if 2 * j == m_k else 2) * math.prod(
                        (xj - z_r) / (1 - z_r) for z_r in roots
                    )
                if not (den > 0):
                    den_ok = False
                    break
                entries.append(
                    ((m_k * q_grid + q_k - 1) // q_k, down_arb(m_k / (q_k * den)))
                )
            if not den_ok:
                break

        radii, means = [0], [0]
        for r_val, v_val in sorted(entries):
            if v_val > means[-1]:
                radii.append(r_val)
                means.append(v_val)

        def mu_low(x_val: Any) -> int:
            h_v = down_arb(x_val)
            return max(h_v, means[bisect_right(radii, h_v) - 1])

        def wt_log(x_v: Any, y_v: Any) -> Any:
            return ((d_p + y_v) / (d_p + x_v)).log()

        n_cells = 65536
        total_i = (Arb(q_grid) / mu_low(m_rad)).log() * wt_log(e_p, 1 - v_p)
        for left_b, right_b, desc in ((Arb(0), e_p, True), (1 - v_p, Arb(1), False)):
            step_b = (right_b - left_b) / n_cells
            for k_c in range(n_cells):
                u_c = left_b + k_c * step_b
                v_c = u_c + step_b
                x_c = (
                    m_rad * (d_p + e_p) / (d_p + v_c)
                    if desc
                    else m_rad + c_arb * (u_c - 1 + v_p) / (2 * alpha_arb)
                )
                total_i += (Arb(q_grid) / mu_low(x_c)).log() * wt_log(u_c, v_c)

        c_cert = l2_arb * l2_arb / (2 * total_i)
        a_cert = (2 * total_i).sqrt()
        b_cert = c_cert * l2_arb / 8
        b_pin_cert = c_cert * l2_arb / 6
        thresh_a3 = (ln2**3) / 27
        chk.check(
            f'Clause (a) [full]: 17 gates, {len(entries)} kernels, 65536 cells per varying piece in flint.arb -> c > 0.04824224714425, A < 3.155816165081',
            gates_ok
            and fourier_spot_ok
            and den_ok
            and len(entries) == 33405
            and bool(c_cert > arb_rat(4824224714425, 10**14))
            and bool(a_cert < arb_rat(3155816165081, 10**12))
            and bool(b_cert > arb_rat(4179872198, 10**12))
            and bool(b_pin_cert > arb_rat(5573162931, 10**12))
            and iv_gt(thresh_a3, iv.mpf('0.012334246369'))
            and iv_lt(thresh_a3, iv.mpf('0.012334246370')),
        )

    # 2. Clause (a): shifted/shortened quadratic bands with triangular cost c < 4933/100000
    wall_ok, n_boxes_main, n_boxes_small = verify_shifted_quadratic_wall()
    chk.check(
        f'Clause (a): exact-integer triangular cost c < 4933/100000 ({n_boxes_main}+{n_boxes_small} boxes)',
        wall_ok,
    )

    # 3. Clause (b): exact b = 1/2 endpoint renewal arithmetic, 1/8 integral, central binomials, reverse CRT
    ord_ok = True
    for m_pow in range(3, 26):
        mod = 3**m_pow
        ord_exp = 2 * (3 ** (m_pow - 2))
        if pow(8, ord_exp, mod) != 1 or pow(8, ord_exp // 2, mod) == 1:
            ord_ok = False
        if m_pow >= 4 and pow(8, ord_exp // 3, mod) == 1:
            ord_ok = False

    binom_ok = all(
        (math.comb(2 * ell, ell) ** 2) * (1 + ell) <= (4 ** (2 * ell))
        and (math.comb(2 * ell, ell) ** 2) * 4 * (1 + ell) >= (4 ** (2 * ell))
        for ell in range(0, 61)
    )
    displaced_ok = True
    for ell in (16, 64, 144, 400):
        a_max = math.isqrt(ell) // 4
        c0 = math.comb(2 * ell, ell)
        for a_d in range(-a_max, a_max + 1):
            if 16 * math.comb(2 * ell, ell + a_d) < 15 * c0:
                displaced_ok = False

    crt_ok = True
    for specs in ([(4, 11), (5, 16)], [(3, 10), (4, 11), (4, 13)]):
        slope = Fraction(1)
        const = Fraction(0)
        for l_i, s_i in reversed(specs):
            m_f = Fraction(3 ** (s_i + 3), 8 ** (l_i + 1))
            b_f = Fraction(3**s_i, 8 ** (l_i + 1))
            slope, const = m_f * slope, m_f * const + b_f
        mod8 = slope.denominator
        c_num = const.numerator * (mod8 // const.denominator)
        x0 = (-c_num * pow(slope.numerator, -1, mod8)) % mod8
        p_mod = 3**8
        x_val = x0 + mod8 * ((-x0 * pow(mod8, -1, p_mod)) % p_mod)
        cur = Fraction(x_val)
        for l_i, s_i in reversed(specs):
            cur = Fraction((3**s_i) * (27 * cur + 1), 8 ** (l_i + 1))
            if cur.denominator != 1 or cur <= 0:
                crt_ok = False
                break
            tmp_v = cur.numerator
            v3 = 0
            while tmp_v % 3 == 0:
                tmp_v //= 3
                v3 += 1
            if v3 != s_i:
                crt_ok = False
                break

    shell_int = mp.quad(
        lambda p_v: (
            mp.quad(lambda _g: p_v / 2, [0, p_v / 2])
            + mp.quad(lambda g_v: p_v - g_v, [p_v / 2, p_v])
        ),
        [0, 1],
    )
    chk.check(
        'Clause (b): 4^25 > 3^30, 3^19 > 8^10, ord_(3^m)(8) (m=3..25), 1/8 integral, binomials & CRT',
        4**25 > 3**30
        and 3**19 > 8**10
        and Fraction(99, 100) * Fraction(51, 50) - 1 == Fraction(49, 5000)
        and ord_ok
        and binom_ok
        and displaced_ok
        and crt_ok
        and abs(shell_int - mp.mpf(1) / 8) < mp.mpf('1e-95'),
    )

    # 4. Clause (c): Frostman (live always), Perron 284,842-state & 4-place ternary C decoder (full)
    frost_ok, frost_it, frost_margin = verify_frostman_beta_28_125()
    h_lo = Fraction(500, 2263)
    beta_f = Fraction(28, 125)
    sigma_lo = Fraction(4) + 3 * (1 - 4 * h_lo) / (4 * h_lo - beta_f)
    sigma_hi = Fraction(225, 49)
    width = sigma_hi - sigma_lo
    a4_gate = (57049**4) * (999664**2) <= (57040**4) * (10**12)
    a5_gate = (67500**5) * (998693**2) <= (67465**5) * (10**12)
    gate_49 = (8**49) * (57049**80) * (67500**145) > 100000**225

    # Exact integer 2263rd-root tilts for perron_carry_cert.c
    q_tilt = 1 << 26
    tilts: list[str] = []
    tilts_ok = True
    for j_t in range(8, 17):
        target = (q_tilt**2263) * (3 ** (500 * j_t)) // (8**2000)
        lo_t, hi_t = 0, 32 * q_tilt
        while lo_t + 1 < hi_t:
            mid_t = (lo_t + hi_t) // 2
            if mid_t**2263 <= target:
                lo_t = mid_t
            else:
                hi_t = mid_t
        if not (lo_t**2263 <= target < (lo_t + 1) ** 2263):
            tilts_ok = False
        tilts.append(str(lo_t))

    if quick:
        chk.check(
            f'Clause (c) [quick]: Frostman (it={frost_it}, margin={frost_margin}), a_4/a_5 & period-49 gates, width < 0.064',
            frost_ok
            and tilts_ok
            and sigma_lo == Fraction(281723, 62212)
            and width == Fraction(193273, 3048388)
            and width < Fraction(64, 1000)
            and a4_gate
            and a5_gate
            and gate_49
            and (8 * 71) % 81 == 1
            and pow(8, 9, 81) == 80,
        )
    else:
        perron_ok, perron_out = compile_and_run_c(
            UTIL_DIR / 'perron_carry_cert.c', [tilts]
        )
        dec_ok, _ = compile_and_run_c(
            UTIL_DIR / 'ternary_decoder_cert.c',
            [['4', '57040', '768'], ['5', '67465', '650']],
        )
        chk.check(
            f'Clause (c) [full]: Frostman + Perron ({perron_out[0]}) + 4-place C decoder + period-49 -> width < 0.064',
            frost_ok
            and tilts_ok
            and perron_ok
            and dec_ok
            and sigma_lo == Fraction(281723, 62212)
            and width == Fraction(193273, 3048388)
            and width < Fraction(64, 1000)
            and a4_gate
            and a5_gate
            and gate_49
            and (8 * 71) % 81 == 1
            and pow(8, 9, 81) == 80,
        )

    # 5. Clause (d): exact 11-move M_11 witness, 2-move cutoff witness, and live 438.7M-node C search
    moves_11 = (
        (-25, 0),
        (41, 0),
        (-12, 2),
        (20, 3),
        (41, 1),
        (3, 3),
        (30, 1),
        (-13, 4),
        (15, 1),
        (-23, 1),
        (-24, 4),
    )
    val = 1
    for d_off, f_free in moves_11:
        val = paid_move(val, 81, d_off, f_free)
    m11_target = 3118956667413107126283

    cut_start = 326629611646
    cut_mid = paid_move(cut_start, 81, 34, 10)
    cut_end = paid_move(cut_mid, 27, -24, 6)

    if quick:
        chk.check(
            f'Clause (d) [quick]: exact 11-move M_11 witness = {m11_target} and 2-move cutoff witness > M_11',
            val == m11_target
            and cut_end == 3163040831695898967237
            and cut_end > m11_target,
        )
    else:
        m11_ok, m11_out = compile_and_run_c(UTIL_DIR / 'm11_exact_cert.c', [[]])
        chk.check(
            f'Clause (d) [full]: exact M_11 witnesses + exhaustive C search ({m11_out[0]})',
            val == m11_target
            and cut_end == 3163040831695898967237
            and cut_end > m11_target
            and m11_ok,
        )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
