#!/usr/bin/env python3
"""Pure-Fraction and 110-dps mpmath.iv verification for L13727.

Zero bare `assert` statements (safe under `python -O`).
Verifies:
  1. Clause (a): full LP dual inequality verification for two-sided H1
     occupation (< 147/250 = 0.588) and zero-import strip-collision
     occupation (< 1693/2500 = 0.6772).
  2. Clause (b): 500-cell pure-Fraction verification of short-hop coalescing
     with exact derived k_0 = (3 + 2 alpha)/5 (< 186/125 = 1.488 and < 3/2
     at p = 1/28 + 1e-8), slope-alone (< 4899/1000), universal (< 133/5),
     volume wall, unit-carry coprimality, and 110-dps two-run (< 0.794) &
     d-colored (< 0.336, < 1) bounds.
  3. Clause (c): exact Fraction multi-plateau Hankel cofactors, central zeros,
     scale-normalized (301, 845, 933, 2535) and Q_0-normalized (939) residual
     valuations, frozen-vs-true difference valuations, 4-species changing-
     intercept valuations (1875, 12763) + 2^1920 > 3^1190, 110-dps leading
     coefficients, and live 160-hop canonical cylinder inversion (> 2^126075).
  4. Clause (d): affine/native-bank/3D-carry identities and unbounded 8-regular
     control e_j = 1 + 3 v_8(j + 1) exact mean -> 10/7.
"""

from __future__ import annotations

import sys
import time
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, isqrt
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

iv: Any = _mp.iv
iv.dps = 110


def iv_gt(lhs: Any, rhs: Any) -> bool:
    """Return True iff interval lhs > interval rhs."""
    return bool(lhs.a > rhs.b)


def iv_lt(lhs: Any, rhs: Any) -> bool:
    """Return True iff interval lhs < interval rhs."""
    return bool(lhs.b < rhs.a)


def v2(x: F) -> int:
    """Exact 2-adic valuation of nonzero Fraction x."""
    fx = F(x)
    if fx == 0:
        raise ValueError('v2(0)')

    def val(a: int) -> int:
        a = abs(a)
        return (a & -a).bit_length() - 1

    return val(fx.numerator) - val(fx.denominator)


def _smalllog(x: F) -> F:
    t = (x - 1) / (x + 1)
    return 2 * sum(t ** (2 * i + 1) / (2 * i + 1) for i in range(16))


def ln_rat(x: F, upper: bool = True) -> F:
    """Outward-rounded exact rational enclosure of ln(x) for x > 0."""
    fx = F(x)
    if fx <= 0:
        raise ValueError('ln nonpositive')
    e = 0
    while fx >= 2:
        fx /= 2
        e += 1
    while fx < 1:
        fx *= 2
        e -= 1
    z = _smalllog(fx) + e * _smalllog(F(2))
    err = F(abs(e) + 1, 10**15)
    whole = (z * 10**10).__floor__()
    if upper:
        return F(whole + 1, 10**10) + err
    return F(whole, 10**10) - err


def f_ent_rat(x: F) -> F:
    """Upper rational bound on f(x) = ln(1 + x) + x ln(1 + 1/x)."""
    return ln_rat(1 + x) + x * ln_rat(1 + 1 / x) if x else F(0)


def ent_rat(x: F) -> F:
    """Upper rational bound on binary entropy -x ln x - (1 - x) ln(1 - x)."""
    return (x * ln_rat(1 / x) if x else F(0)) + (
        (1 - x) * ln_rat(1 / (1 - x)) if x < 1 else F(0)
    )


def soft_rat(x: F) -> F:
    """Upper rational bound on S(x) = log_2(1 + 2^x)."""
    fx = F(x)
    y = fx * ln_rat(F(2), fx > 0)
    if abs(y) >= 5:
        raise ValueError('soft arg out of range')
    term = F(1)
    value = term
    for i in range(1, 50):
        term *= y / i
        value += term
    value += F(243 * 5**50, factorial(50))
    top = F((value * 10**10).__floor__() + 1, 10**10)
    return ln_rat(1 + top) / ln_rat(F(2), False)


def _det(mat: list[list[F]]) -> F:
    """Exact Fraction determinant."""
    a = [r[:] for r in mat]
    p = F(1)
    for j in range(len(a)):
        i = next((k for k in range(j, len(a)) if a[k][j]), None)
        if i is None:
            return F(0)
        if i != j:
            a[i], a[j] = a[j], a[i]
            p = -p
        x = a[j][j]
        p *= x
        for r in a[j + 1 :]:
            v = r[j] / x
            for k in range(j + 1, len(a)):
                r[k] -= v * a[j][k]
    return p


def check_clause_a_occupation_duals() -> bool:
    """Verify full LP duals for two-sided (< 147/250) and elementary (< 1693/2500)."""
    D = F(29, 50)
    al, ah = F(15849, 10000), F(15850, 10000)
    if not (2**15849 < 3**10000 < 2**15850):
        return False
    z = F(8087, 10000)
    if not (z**5 + z**2 < 1 and 3**29 * z**150 > 1):
        return False

    # Part (a)(i): Two-sided qualitative-Subspace occupation < 147/250 = 0.588
    for P_v, l_i, m_i, n_i, h_i, eta in (
        (D, 292, 326, 247, 135, F(69, 800)),
        (F(0), 160, 0, 504, 336, F(235, 1000)),
    ):
        lam_w, m, n, h = (F(x, 1000) for x in (l_i, m_i, n_i, h_i))
        c = (m + n) * D
        T = lam_w * P_v + c + eta
        if not (lam_w + m + n + h == 1 and F(147, 250) > T):
            return False
        if not (
            lam_w * soft_rat(-al * (P_v + c / lam_w))
            + c / 3
            - 2 * (lam_w * P_v + eta) / 3
            < 0
        ):
            return False
        if not (
            lam_w * soft_rat(-al * P_v) - 2 * c / 3 - 2 * (lam_w * P_v + eta) / 3 < 0
        ):
            return False
        if not (
            lam_w * soft_rat((c * (ah - 1) + eta * ah) / lam_w)
            - (5 * lam_w * P_v + 2 * c + 5 * eta) / 3
            < 0
        ):
            return False
        if not (n * (F(3, 5) - D) + F(3, 5) * h - eta < 0):
            return False
        if not (h * soft_rat(n * D * (ah - 1) / h) - 2 * n * D / 3 - eta < 0):
            return False
    if not (max(D * (1 + F(1, 75)), F(3, 5) * (1 - F(2, 75))) < F(147, 250)):
        return False

    # Part (a)(ii): Zero-import elementary occupation < 1693/2500 = 0.6772
    bb, tau = F(3, 10), F(7, 25)
    beta = bb - tau
    K = soft_rat(ah * bb)
    c_e = K - al * bb
    a_e = (
        bb + max(F(0), bb * (ah - 1) + F(3, 5) * (c_e - tau), K - 5 * bb / 3 - tau)
    ) / (1 + beta)
    k_e = ah * bb / (1 + beta)
    l_e = F(233, 500)
    C_e = l_e * D + (1 - l_e) * (a_e - k_e)
    if not (
        1 - ah * bb > tau
        and l_e * D + (1 - l_e) * a_e < F(1693, 2500)
        and l_e * soft_rat(-al * D) - 2 * C_e / 3 < 0
        and l_e * soft_rat(ah * (1 - l_e) * a_e / l_e)
        - 2 * C_e / 3
        - (1 - l_e) * a_e
        - l_e * D
        < 0
    ):
        return False

    # Strip alternative < 2/3 & nonpositive-bracket kappa = 1999/1000
    lam_w, m, n, eta = (F(i, 1000) for i in (722, 184, 94, 151))
    T = lam_w * D + n + eta
    return bool(
        F(2, 3) > T
        and lam_w + m + n == 1
        and lam_w * soft_rat(-D * al) < 2 * T / 3
        and lam_w * soft_rat(ah * (n + eta) / lam_w) < 5 * T / 3
        and n * (ah - 1) + F(3, 5) * m * soft_rat(-(al - 1) * n / m) < eta
        and m * soft_rat((ah - 1) * n / m) < 2 * n / 3 + eta
        and soft_rat(F(1999, 1000) * ah) < F(5 * 1999, 3000)
        and F(2 * 1999, 3000) > 1
    )


def check_clause_b_crossings(quick: bool) -> bool:
    """Verify exact 500-cell coalescing bounds (< 186/125, < 3/2) & all (b) formulas."""
    alpha_r = F(158497, 100000)
    if not (2**158496 < 3**100000 < 2**158497):
        return False
    n_cells = 500
    for off, cap in ((F(0), F(186, 125)), (F(1, 10**8), F(3, 2))):
        R, xi = (F(67, 50), F(11, 100)) if off else (F(671, 500), F(1, 8))
        p = F(1, 28) + off
        l_frac = (1 - p) / (F(13, 4) - p)
        W = F(28, 9) * off * R / (R - 1)
        delta = F(1, 5000) if off else F(0)
        M = (
            F(2, 5)
            - (alpha_r * (1 - l_frac) - 1) / (R - 1)
            - 2 * W
            - 5 * delta
            - F(1, 10**6)
        )
        extra = (
            2 * f_ent_rat(F(2, 5) * W / delta) + f_ent_rat(2 * W / delta)
            if off
            else F(0)
        )
        # Exact derived clock rounding coefficient k_0 = (3 + 2 alpha) / 5
        k0 = (3 + 2 * alpha_r) / 5
        for i in range(n_cells):
            a_i, b_i = F(i, n_cells), F(i + 1, n_cells)
            den = M - 2 * alpha_r * xi * (1 - a_i) / 5
            if not (den > 0 and 2 * alpha_r / 5 > M):
                return False
            z_v = k0 * (1 - xi * a_i) / den
            x_v = min(max(F(1, 2), a_i), b_i)
            if not (
                ln_rat(R)
                * (ent_rat(x_v) + b_i * (ln_rat(F(4)) + f_ent_rat(z_v)) + extra)
                < cap
            ):
                return False

    # Volume obstruction ln(R) * ln(4 / M) > 1
    for i in range(127, 160):
        U_v = F(2, 5) - F(109, 1000) / (F(i + 1, 100) - 1)
        if not (ln_rat(F(i, 100), False) * ln_rat(4 / U_v, False) > 1):
            return False
    if not (3**700 > 2**1109 and ln_rat(F(8, 5), False) * ln_rat(F(10), False) > 1):
        return False

    # Slope-alone (< 4899/1000) and universal (< 133/5)
    al0, ah0 = F(15849625, 10**7), F(158496251, 10**8)
    if not (
        ln_rat(F(3), False) > al0 * ln_rat(F(2))
        and ln_rat(F(3)) < ah0 * ln_rat(F(2), False)
    ):
        return False
    R, x = F(8019, 5000), F(3, 10)
    M = 1 - 3 * ah0 / 5 + (al0 - 1) * x - (ah0 * (1 - x) - 1) / (R - 1)
    a_v = 2 * (5 * ah0 / 3) * (F(3, 5) - x) / M
    b_v = 2 * (1 + 2 * ah0 / 3) * x / M
    corr = 1 - 1 / ((1 + a_v) * (1 + b_v))
    if not (
        ln_rat(R) * (ln_rat(F(4)) + f_ent_rat(a_v) + f_ent_rat(b_v) + ln_rat(corr))
        < F(4899, 1000)
    ):
        return False
    R = F(67, 4)
    a_u = ah0 / (1 - 3 * ah0 / 5 - (ah0 - 1) / (R - 1))
    b_u = ah0 / (al0 - 1)
    if not (
        ln_rat(R) * (ln_rat(F(4)) + f_ent_rat(a_u - 1) + f_ent_rat(b_u)) < F(133, 5)
    ):
        return False

    # Unit-carry coprimality control across b in {1, -1, 5}
    for b_map, q_len in product((1, -1, 5), range(1, 20)):
        A_num, D_den = 0, 1
        for e_v in (1,) + (2,) * q_len + (1,):
            A_num, D_den = (
                3 * A_num + (b_map * D_den if e_v == 1 else 0),
                D_den * (2**e_v),
            )
        if not (
            A_num == b_map * (3 ** (q_len + 1) + 2 * (4**q_len))
            and A_num % 2 != 0
            and A_num % 3 != 0
        ):
            return False

    # 110-dps mpmath.iv checks for Part (b)(ii): two-run (< 0.794) & d-colored (< 0.336, < 1)
    alpha = iv.log(3) / iv.log(2)
    v_val = 7 * alpha / 10 - 1

    def f_iv(z_val: Any) -> Any:
        return iv.log(1 + z_val) + z_val * iv.log(1 + 1 / z_val)

    r_2run = iv.mpf(1127) / iv.mpf(1000)
    c_2run = iv.log(r_2run) * (
        iv.log(16)
        + f_iv((iv.mpf(3) / iv.mpf(5) + 11 * alpha / 10) / (1 - v_val / (r_2run - 1)))
    )
    c_d1 = iv.log(4) * iv.log(1 + 5 * v_val / 2)
    c_d15 = iv.log(60) * iv.log(1 + 5 * v_val / 2)
    return bool(
        iv_lt(c_2run, iv.mpf('0.794'))
        and iv_gt(c_2run, iv.mpf('0.793106'))
        and iv_lt(c_d1, iv.mpf('0.336'))
        and iv_gt(c_d1, iv.mpf('0.335363'))
        and iv_lt(c_d15, iv.mpf(1))
        and iv_gt(c_d15, iv.mpf('0.990478'))
    )


def check_clause_c_pade_and_160hop(quick: bool) -> bool:
    """Verify exact Hankel Padé (scale & Q_0 norms), 4-species Padé, and 160-hop replay."""
    q_r, t_r, eta = F(2**10, 3**7), F(4, 3) ** 3, F(3, 4)
    cases = (
        [(4, 3, 301), (15, 3, 933)]
        if quick
        else [(4, 3, 301), (9, 4, 845), (15, 3, 933), (9, 9, 2535)]
    )
    for J, n, want in cases:
        m = isqrt(J)
        D_v, E_v = F(3, 2) * (eta**m) * (q_r**J), (eta**m) * (t_r**J)
        h = [isqrt(J + i) - m for i in range(2 * n + 1)]
        for b_map in (1, -1, 5):
            c: list[F] = []
            prod_v = F(1)
            for i, z_v in enumerate(h):
                c.append(2 * b_map * prod_v * (1 - E_v * (t_r**i) * (eta**z_v)))
                prod_v *= D_v * (q_r**i) * (eta**z_v)
            U_val = sum(c) + prod_v * (3 + b_map)
            u_val = F(3 + b_map)
            for i in reversed(range(len(h))):
                a_e = 3 * (J + i) - m - h[i]
                u_val = 2 * b_map + F(4, 3) ** a_e * (
                    F(2, 3) ** (4 * (J + i) - 1) * u_val - 2 * b_map
                )
            if U_val != u_val:
                return False
            A_mat = [[c[n + i - j] for j in range(n + 1)] for i in range(n)]
            scale = (
                (2 * b_map) ** n
                * (D_v ** (n * (n - 1)))
                * (q_r ** (n * comb(n - 1, 2)))
            )
            Q_c = [
                (-1) ** j * _det([r[:j] + r[j + 1 :] for r in A_mat]) / scale
                for j in range(n + 1)
            ]

            def row_val(
                k: int, q_vec: list[F] = Q_c, c_vec: list[F] = c, deg: int = n
            ) -> F:
                return sum(q_vec[j] * c_vec[k - j] for j in range(min(deg, k) + 1))

            if not all(row_val(k) == 0 for k in range(n, 2 * n)):
                return False
            t_n = sum(h[:n])
            t_nm1 = sum(h[: n - 1])
            scale_want = 1 + 2 * n * v2(D_v) + 15 * n * (n - 1) - 2 * (n + 1) * t_n
            if scale_want != want:
                return False
            res_v = v2(row_val(2 * n))
            if (
                res_v != want
                or v2(sum(Q_c) * U_val - sum(row_val(k) for k in range(n))) != want
            ):
                return False
            # Also check Q_0-normalized valuation adds +2*n*T_{n-1} (939 at J=15, n=3)
            if res_v - v2(Q_c[0]) != want + 2 * n * t_nm1:
                return False
            if (J, n) == (15, 3) and (res_v - v2(Q_c[0]) != 939):
                return False
            if v2(sum(Q_c) * prod_v) <= want:
                return False

    # Frozen-vs-true difference valuation and q-exponent upper bound
    for m in (2, 3, 4):
        J, stop = m * m, (m + 1) ** 2
        for b_map in (1, -1, 5):
            heads: list[F] = []
            for frozen in (True, False):
                u_v = F(3 + b_map)
                for i in reversed(range(J, stop + 3)):
                    a_e = 3 * i - (m if frozen else isqrt(i))
                    u_v = 2 * b_map + F(4, 3) ** a_e * (
                        F(2, 3) ** (4 * i - 1) * u_v - 2 * b_map
                    )
                heads.append(u_v)
            if (
                v2(heads[0] - heads[1])
                != (2 * m + 1) * (10 * m * m + 8 * m - 1) + 6 * stop - 2 * m - 1
            ):
                return False
    for n in range(1, 55):
        e_q = sum(comb(1 + 2 * i, 2) for i in range(n)) - n * comb(n - 1, 2)
        if not (0 <= e_q <= F(n**3, 6) + 3 * n * n):
            return False

    # 110-dps leading Hankel coefficients at g=1 and g=17/16
    alpha = iv.log(3) / iv.log(2)
    hc_1 = (14 - 7 * alpha) - 7 * alpha / 6
    g17 = iv.mpf(17) / iv.mpf(16)
    hc_17 = (14 - 7 * alpha) * g17 - (7 * alpha / 6) * (g17**3)
    if not (
        iv_gt(hc_1, iv.mpf('1.056139577443'))
        and iv_lt(hc_1, iv.mpf('1.056139577444'))
        and iv_gt(hc_17, iv.mpf('0.868887081131'))
        and iv_lt(hc_17, iv.mpf('0.868887081132'))
    ):
        return False

    # 4-species changing-intercept exclusion (Part (c)(ii))
    sp_cases = (
        [(8, 1, 2, 5, 1875)] if quick else [(8, 1, 2, 5, 1875), (16, 3, 4, 9, 12763)]
    )
    for idx_i, n, m0, m1, want in sp_cases:
        t_p, r_p = F(4, 3) ** 6, F(2**20, 3**14)
        q_p = r_p * r_p
        mv = (m0, m1)
        T_v = [F(4, 3) ** (3 * a - mv[a]) for a in (0, 1)]
        R_v = [T_v[a] * F(2, 3) ** (4 * a - 1) for a in (0, 1)]
        Z_v = R_v[0] * R_v[1] * (q_p**idx_i)
        lam = (1, t_p, r_p, r_p * t_p)
        zz = [Z_v * x for x in lam]
        poly = [F(1)]
        for z_e in zz:
            for j in range(4 * n, 5 * n):
                poly = [x - z_e * (q_p**j) * y for x, y in zip([*poly, 0], [0, *poly])]
        Q_c = [x / (q_p ** comb(i + 1, 2)) for i, x in enumerate(poly)]
        for b_map in (1, -1, 5):
            aa = [
                2 * b_map * c_e * (x**idx_i)
                for c_e, x in zip((1, -T_v[0], R_v[0], -R_v[0] * T_v[1]), lam)
            ]
            coeff = [
                (q_p ** comb(j, 2)) * sum(a_e * (z_e**j) for a_e, z_e in zip(aa, zz))
                for j in range(5 * n + 2)
            ]

            def r_val(
                j: int, q_vec: list[F] = Q_c, c_vec: list[F] = coeff, deg: int = n
            ) -> F:
                return sum(q_vec[i] * c_vec[j - i] for i in range(min(j, 4 * deg) + 1))

            u_v = F(3 + b_map)
            for i in reversed(range(2 * idx_i, 2 * (idx_i + 5 * n))):
                u_v = 2 * b_map + F(4, 3) ** (3 * i - mv[i % 2]) * (
                    F(2, 3) ** (4 * i - 1) * u_v - 2 * b_map
                )
            if not (
                all(r_val(j) == 0 for j in range(4 * n, 5 * n))
                and v2(sum(Q_c)) == 0
                and v2(r_val(5 * n)) == want < v2(r_val(5 * n + 1))
                and v2(sum(Q_c) * u_v - sum(r_val(j) for j in range(4 * n))) == want
                and want == 420 * n * n - 116 * n + 5 * n * v2(Z_v) + 1
                and 5 * n * v2(Z_v) + 40 * comb(5 * n, 2) - want
                == 80 * n * n + 16 * n - 1
            ):
                return False
    if not ((1 << 1920) > 3**1190):
        return False

    # Live exact 160-hop canonical cylinder inversion mod 2^126077
    S_tot, T_tot, A_acc = 0, 0, 0
    for i in range(1, 161):
        a_e, h_e = 3 * i - isqrt(i), 4 * i - 1
        k_e = 2 * a_e + h_e
        C_e = (4**a_e - 3**a_e) * (3**h_e) + (3**h_e - 2**h_e) * (4**a_e)
        A_acc = (3 ** (a_e + h_e)) * A_acc + (C_e << S_tot)
        S_tot += k_e
        T_tot += a_e + h_e
    if (S_tot, T_tot) != (126076, 88718):
        return False
    mod = 1 << (S_tot + 1)
    inv3 = pow(pow(3, T_tot, mod), -1, mod)
    for b_map, top in zip((1, -1, 5), (5641, 2550, 3633)):
        y_res = (((1 << S_tot) - b_map * A_acc) * inv3) % mod
        if (y_res >> (S_tot - 12)) != top or y_res <= (1 << 126075):
            return False
    return True


def check_clause_d_identities_and_8reg() -> bool:
    """Verify affine/native-bank/3D-carry identities and 8-regular mean-10/7 control."""

    def affine_w(word: tuple[int, ...]) -> tuple[F, F]:
        a, c = 1, 0
        for i, x in enumerate(word):
            if x:
                a, c = 3 * a, 3 * c
            else:
                c += 1 << i
        return F(a, 1 << len(word)), F(c, 1 << len(word))

    for n in range(8):
        for w in product((0, 1), repeat=n):
            a, c = affine_w(w)
            for i in range(n + 1):
                b_l, x_l = affine_w(w[:i])
                d_r, y_r = affine_w(w[i:])
                if (a, c) != (d_r * b_l, d_r * x_l + y_r):
                    return False
            if c > n * max(affine_w(w[i:])[0] for i in range(n + 1)):
                return False

    for w1, w2 in product(((0,), (0, 1, 0), (0, 1, 1, 0), (0, 0, 1, 0)), repeat=2):
        first, m_v = 2, F(5)
        Y = (3**first) * m_v
        p_t, C_t, ts = 0, 0, 0
        for w in (w1, w2):
            d_e = 2 * len(w) + 1
            K_e = len(w) + d_e
            mul, shift = affine_w(w)
            Ai = shift * (1 << len(w))
            C_t = (3 ** (first + sum(w))) * C_t + (1 << p_t) * Ai
            ts += first + sum(w)
            p_t += K_e
            Y = (mul * Y + shift) * (F(3, 2) ** d_e)
            first = d_e
        if Y / (3**first) != (3**ts * m_v + C_t) / (1 << p_t):
            return False

    for q_v, v_v, w_v in product(range(-2, 3), repeat=3):
        A_v, B_v, C_v = 3**7 * q_v, 2**3 * 3**5 * v_v, 2**7 * w_v
        c1, c2 = 3**2 * q_v - 2**3 * v_v, 3**5 * v_v - 2**4 * w_v
        if A_v - B_v != 3**5 * c1 or B_v - C_v != 2**3 * c2:
            return False

    for m in range(1, 5):
        w_reg = [
            1 + 3 * sum(j % (8**i) == 0 for i in range(1, m + 1))
            for j in range(1, 8**m + 1)
        ]
        if sum(w_reg) != 8**m + 3 * (8**m - 1) // 7:
            return False
    return True


def main(argv: list[str] | None = None) -> int:
    """Run the L13727 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13727: H1 occupation 0.588, critical 10/7 crossings, multi-plateau Hankel, and k-regular.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13727 checks [{"quick" if quick else "full"}, iv.dps={iv.dps}]')

    chk.check(
        'Clause (a): full LP duals for two-sided (< 147/250 = 0.588) & elementary (< 1693/2500 = 0.6772)',
        check_clause_a_occupation_duals(),
    )
    chk.check(
        'Clause (b): 500-cell coalescing (< 186/125, < 3/2 with k_0=(3+2a)/5), < 4899/1000, < 133/5, < 0.794, < 0.336, < 1',
        check_clause_b_crossings(quick=quick),
    )
    chk.check(
        'Clause (c): exact Hankel (933 & Q_0-norm 939), 4-species (1875, 12763, 2^1920 > 3^1190), & 160-hop > 2^126075',
        check_clause_c_pade_and_160hop(quick=quick),
    )
    chk.check(
        'Clause (d): affine/native-bank/3D-carry identities & unbounded 8-regular mean-10/7 control',
        check_clause_d_identities_and_8reg(),
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
