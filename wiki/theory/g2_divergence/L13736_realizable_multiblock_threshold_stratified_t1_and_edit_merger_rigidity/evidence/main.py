"""Zero-assert exact Fraction and 80-dps outward mpmath.iv verifier for L13736.

Modes:
  default    : Fast live verification of Clauses (a), (b)(1)-(4), (c)(4), and (d),
               including the full 17,193-box hybrid L13587 certificate, 36-term
               rational log-series realizable obstruction, real physical-shell
               zero-mode Parseval, all 8 asymptotic cubic bounds, ternary suffix
               lists (35, 417, 4458, 57741), all 9 inverse Perron levels through
               M = 59049 + 3 tilted M = 2187 rows, k = 8186 3-block automaton,
               unnormalized diagonal < 0.99003, live mod-256 additive-energy DP,
               and exact (9/4) e_can - (3/1280) log_2(3/2) < 1.226868 certificate.
  --replay-c : Compiles and executes assets/moments.c (-O3 -Wall -Wextra -Werror)
               and evaluates all dumped L = 12..24 polynomials in 80-dps outward
               mpmath.iv (13 streams, 96 table ints, 6 pass counts, 6 all-cut
               thresholds).
"""

from __future__ import annotations

import hashlib
import itertools
import math
import shutil
import subprocess
import tempfile
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

_mp.mp.dps = 80
_mp.iv.dps = 80
iv: Any = _mp.iv

HERE = Path(__file__).resolve().parent
MOMENTS_C_PATH = HERE / 'assets' / 'moments.c'


def _require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f'L13736 verification failed: {msg}')


def _ceil_div(a: int, b: int) -> int:
    return -((-a) // b)


def _ceil_frac(x: F) -> int:
    return -((-x.numerator) // x.denominator)


def _floor_frac(x: F) -> int:
    return x.numerator // x.denominator


def _iv_lo(x: Any) -> Any:
    return _mp.mpf(x.a)


def _iv_hi(x: Any) -> Any:
    return _mp.mpf(x.b)


def _ln_iv(x: F, terms: int = 45) -> tuple[F, F]:
    _require(x > 0, 'ln_iv domain')
    v = (x - 1) / (x + 1)
    v2 = v * v
    p = v
    s = F(0)
    for j in range(terms):
        s += p / (2 * j + 1)
        p *= v2
    lo = 2 * s
    rem = 2 * p / ((2 * terms + 1) * (1 - v2))
    return lo, lo + rem


_LN2_45 = _ln_iv(F(2), 45)


@lru_cache(None)
def _log2_iv(x: F, terms: int = 45) -> tuple[F, F]:
    if x == 1:
        return F(0), F(0)
    k = x.numerator.bit_length() - x.denominator.bit_length()
    m = x / (F(2) ** k)
    if m < 1:
        m *= 2
        k -= 1
    elif m >= 2:
        m /= 2
        k += 1
    if m == 1:
        return F(k), F(k)
    l2_lo, l2_hi = _LN2_45 if terms == 45 else _ln_iv(F(2), terms)
    lo, hi = _ln_iv(m, terms)
    return k + lo / l2_hi, k + hi / l2_lo


def _h2_iv(x: F, terms: int = 45) -> tuple[F, F]:
    if x == 0 or x == 1:
        return F(0), F(0)
    l1_lo, l1_hi = _log2_iv(x, terms)
    l2_lo, l2_hi = _log2_iv(1 - x, terms)
    return -x * l1_hi - (1 - x) * l2_hi, -x * l1_lo - (1 - x) * l2_lo


def _lg_iv_mp(x: F) -> Any:
    n, d = x.numerator, x.denominator
    if n > 0 and (n & (n - 1)) == 0 and (d & (d - 1)) == 0:
        return iv.mpf(n.bit_length() - d.bit_length())
    return iv.log(iv.mpf(n) / iv.mpf(d)) / iv.log(2)


ALPHA_IV = iv.log(3) / iv.log(2)
P0_IV = 1 / ALPHA_IV
H_P0_IV = -(P0_IV * iv.log(P0_IV) + (1 - P0_IV) * iv.log(1 - P0_IV)) / iv.log(2)


def _check_clause_a(c: Checker) -> None:
    # 1. Full 17,193-box hybrid L13587 certificate (SHA-256 b5dee206...)
    n_sc = 10**12
    dn = 113025579000
    n_h = 291105282
    h_s = 10**8
    b_cap = 499999999999
    a_lo, a_hi = 1584962500721, 1584962500722
    v_top = (2 * n_sc // 5 - dn, 230929753572, 369070246429)
    g_sc = 1 << 45
    z_sc = 1 << 192

    @lru_cache(None)
    def k_fn(m: int) -> int:
        e = m.bit_length() - 1
        lo = hi = m << (192 - e)
        o = e
        two_z = z_sc << 1
        for _ in range(45):
            lo = (lo * lo) >> 192
            hi = _ceil_div(hi * hi, z_sc)
            bl = 1 if lo >= two_z else 0
            br = 1 if hi >= two_z else 0
            _require(bl == br, f'k_fn ambiguous at {m}')
            if bl:
                lo >>= 1
                hi = (hi + 1) >> 1
            o = (o << 1) | bl
        return o

    _require(k_fn(3) == 55765910372218, 'k(3)')

    def cp(u: int, v: int) -> int:
        return 0 if u <= 0 else _ceil_div(u, v)

    def h_p(i: int, j: int) -> int:
        return (
            0
            if (i <= 0 or j <= 0)
            else cp((i + j) * (k_fn(i + j) + 1) - i * k_fn(i) - j * k_fn(j), g_sc)
        )

    def j_p(a: int, x: int, y: int) -> int:
        return h_p(x, y) + cp(h_p(a, x + y), 64)

    nh_n = cp(n_sc * h_s, n_h)
    t_par, p_par = 1000000, 125155

    def tangent_test(lo_c: tuple[int, int, int], hi_c: tuple[int, int, int]) -> bool:
        m2 = (lo_c[0] + hi_c[0], lo_c[1] + hi_c[1], lo_c[2] + hi_c[2])
        vm2 = (2 * v_top[0] - m2[0], 2 * v_top[1] - m2[1], 2 * v_top[2] - m2[2])

        def grad_j(tv: tuple[int, int, int]) -> tuple[F, F, F]:
            a, x, y = max(1, tv[0]), max(1, tv[1]), max(1, tv[2])
            xy = x + y
            d_sum = a + xy
            g_a = F(k_fn(d_sum) - k_fn(a) + 1, 64 * g_sc)
            c_xy = F(k_fn(d_sum) - k_fn(xy) + 1, 64 * g_sc)
            g_x = F(k_fn(xy) - k_fn(x) + 1, g_sc) + c_xy
            g_y = F(k_fn(xy) - k_fn(y) + 1, g_sc) + c_xy
            return g_a, g_x, g_y

        sa, sx, sy = grad_j(m2)
        pa, px, py = grad_j(vm2)
        cen = [F(lo_c[i] + hi_c[i], 2) for i in range(3)]
        rad = [F(hi_c[i] - lo_c[i], 2) for i in range(3)]
        s0 = sa * cen[0] + sx * cen[1] + sy * cen[2]
        si = [sa * rad[0], sx * rad[1], sy * rad[2]]
        p0 = (
            pa * (v_top[0] - cen[0])
            + px * (v_top[1] - cen[1])
            + py * (v_top[2] - cen[2])
        )
        pi = [-pa * rad[0], -px * rad[1], -py * rad[2]]
        w0 = F(a_lo, n_sc) * (cen[0] + cen[1])
        wi = [F(a_lo, n_sc) * rad[0], F(a_lo, n_sc) * rad[1], F(0)]
        c0 = n_sc - dn - (cen[0] + cen[1] + cen[2])
        ci = [-rad[0], -rad[1], -rad[2]]
        v0 = nh_n - dn + F(a_hi - n_sc, n_sc) * (cen[0] + cen[1]) - cen[2]
        vi = [F(a_hi - n_sc, n_sc) * rad[0], F(a_hi - n_sc, n_sc) * rad[1], -rad[2]]
        u0 = t_par * v0 - p_par * c0
        ui = [t_par * vi[i] - p_par * ci[i] for i in range(3)]
        if u0 - sum(abs(u) for u in ui) < 0:
            return False
        if (u0 - t_par * w0) + sum(abs(ui[i] - t_par * wi[i]) for i in range(3)) > 0:
            return False
        d0 = F(t_par * b_cap * h_s, n_h) - p_par * p0
        lhs = w0 * d0 - u0 * s0
        rhs = sum(
            abs(wi[i] * d0 - p_par * w0 * pi[i] - ui[i] * s0 - u0 * si[i])
            for i in range(3)
        ) + sum(
            abs(p_par * wi[i] * pi[j] + ui[i] * si[j])
            for i in range(3)
            for j in range(3)
        )
        return lhs >= rhs

    stack: list[tuple[tuple[int, int, int], tuple[int, int, int], int]] = [
        ((0, 0, 0), v_top, 0)
    ]
    boxes = 0
    max_d = 0
    max_leaf = 0
    while stack:
        lo_c, hi_c, dep = stack.pop()
        boxes += 1
        if dep > max_d:
            max_d = dep
        r_p = cp((a_hi - n_sc) * (hi_c[0] + hi_c[1]), n_sc) - lo_c[2]
        if r_p < 0:
            continue
        s_v = j_p(*hi_c)
        pf_v = j_p(v_top[0] - lo_c[0], v_top[1] - lo_c[1], v_top[2] - lo_c[2])
        v_v = max(0, nh_n - dn + r_p)
        a_v = (a_lo * (lo_c[0] + lo_c[1])) // n_sc
        c_v = max(0, n_sc - dn - sum(hi_c))
        if a_v + c_v < v_v:
            cost = s_v + pf_v
        else:
            u1, z1 = min(v_v, a_v), min(v_v, c_v)
            cost = min(
                cp(u1 * s_v, a_v) + cp((v_v - u1) * pf_v, c_v),
                cp(z1 * pf_v, c_v) + cp((v_v - z1) * s_v, a_v),
            )
        sc = cp(n_h * cost, h_s)
        if sc <= b_cap:
            if sc > max_leaf:
                max_leaf = sc
            continue
        if dep > 15 and tangent_test(lo_c, hi_c):
            continue
        lens = [hi_c[i] - lo_c[i] for i in range(3)]
        ax = max(range(3), key=lambda i: (lens[i], -i))
        _require(lens[ax] > 1, 'box bisection atomic failure')
        mid = (lo_c[ax] + hi_c[ax]) // 2
        hi1 = list(hi_c)
        hi1[ax] = mid
        lo2 = list(lo_c)
        lo2[ax] = mid
        stack.append(((lo2[0], lo2[1], lo2[2]), hi_c, dep + 1))
        stack.append((lo_c, (hi1[0], hi1[1], hi1[2]), dep + 1))
    rec = f'{dn},{n_h},{h_s},{b_cap},{boxes},{max_d},{max_leaf}\n'
    _require(
        hashlib.sha256(rec.encode()).hexdigest()
        == 'b5dee2064ffada5e695755f9b2d80d684fa05c9f41a83934989baefddf437df0',
        f'17193-box SHA mismatch: {rec}',
    )

    # 2. 36-term rational log-series realizable obstruction (SHA-256 e9c4e87b...)
    d20 = 10**20
    d_o = 11302557829381300000
    e_o = 28697442170618700000
    x_o = 20705584705275534003
    y_o = 17596360315136269072
    s_o = e_o + x_o + y_o
    p_o = d20 - d_o - s_o
    eps = F(1, 3**72)

    def l36(u: F) -> F:
        z = (u - 1) / (u + 1)
        z2 = z * z
        pw = z
        tot = F(0)
        for j in range(36):
            tot += pw / (2 * j + 1)
            pw *= z2
        return 2 * tot

    l2 = l36(F(2))

    def lb_fn(z0: F) -> tuple[F, F]:
        k = z0.numerator.bit_length() - z0.denominator.bit_length()
        u = z0 / (F(2) ** k)
        if u < 1:
            u *= 2
            k -= 1
        elif u >= 2:
            u /= 2
            k += 1
        lu = l36(u)
        return k + lu / (l2 + eps), k + (lu + eps) / l2

    def h_fn(i: F, j: F) -> F:
        return (i + j) * lb_fn(i + j)[0] - i * lb_fn(i)[1] - j * lb_fn(j)[1]

    l3, b3 = lb_fn(F(3))
    s_m = (
        h_fn(F(x_o), F(y_o))
        + h_fn(F(e_o), F(x_o + y_o)) / 64
        - F(54 * d20, 64 * (1 << 52))
    )
    p_m = h_fn(F(d20) / b3 - F(2 * d20, 5) - x_o, F(d20) - F(d20) / l3 - y_o)
    f1 = _floor_frac((l3 - 1) * (e_o + x_o) - y_o - d_o)
    c1 = _ceil_frac((b3 - 1) * (e_o + x_o) - y_o - d_o)
    f2 = _floor_frac(2 * s_m - s_o - d_o)
    f3 = _floor_frac(2 * p_m - p_o)
    _require(
        (f1, f2, f3, c1) == (10000, 119757, 43160, 10001),
        f'obstruction floors {(f1, f2, f3, c1)}',
    )
    _require(
        hashlib.sha256(f'{f1},{f2},{f3}\n'.encode()).hexdigest()
        == 'e9c4e87ba1ebcff61bfb3bb224e13ea9dcad0f930cb612380bc5b26be64d951e',
        'obstruction SHA',
    )
    _require(20 * x_o < 11 * (x_o + y_o) and (1 << 52) * (11**64) < 20**64, 'mark loss')
    gap = F(113025579, 10**9) - F(113025578293813, 10**15)
    c.check(
        'clause_a_17193_box_cert_and_realizable_obstruction',
        boxes == 17193 and max_d == 62 and gap == F(706187, 10**15),
        detail=f'17193 boxes (depth 62, leaf {max_leaf}) & realizable obstruction; width={gap}',
    )


def _check_clause_b(c: Checker) -> None:
    # 1. Exact physical-shell zero-mode Parseval on REAL D(u) = (H/B) sum F(n)
    x_iv = 2 * (1 - P0_IV)
    y_iv = 2 * P0_IV
    b_iv = y_iv - 1

    def check_physical_parseval(
        l_val: int, s_val: int, c_par: int
    ) -> tuple[list[int], Any]:
        b_size = 1 << l_val
        h_val = 2 * l_val - s_val
        h_size = 1 << h_val
        odd_counts: list[int] = []
        d_bins = [iv.mpf(0) for _ in range(h_size)]
        f_vals: list[tuple[int, Any]] = []
        for n in range(b_size, 2 * b_size):
            y = n
            a = 0
            for _ in range(s_val):
                if y & 1:
                    a += 1
                    y = (3 * y + c_par) >> 1
                else:
                    y >>= 1
            odd_counts.append(a)
            fn = (x_iv ** (s_val - a)) * (y_iv**a)
            d_bins[y % h_size] += fn * (iv.mpf(h_size) / b_size)
            f_vals.append((y % h_size, fn))
        z_s = sum(d_bins, iv.mpf(0)) / h_size
        e_d2 = sum((v * v for v in d_bins), iv.mpf(0)) / h_size
        e_d3 = sum((v * v * v for v in d_bins), iv.mpf(0)) / h_size
        f_hat = []
        for r in range(h_size):
            re_s = iv.mpf(0)
            im_s = iv.mpf(0)
            for res_u, fn in f_vals:
                ang = 2 * iv.pi * r * res_u / h_size
                re_s += fn * iv.cos(ang)
                im_s += fn * iv.sin(ang)
            f_hat.append((re_s / b_size, im_s / b_size))
        rhs2 = sum((re * re + im * im for re, im in f_hat[1:]), iv.mpf(0))
        diff2 = (e_d2 - z_s * z_s) - rhs2
        _require(
            _iv_lo(diff2) <= 0 <= _iv_hi(diff2),
            f'Parseval L={l_val} s={s_val} c={c_par}',
        )
        rhs3 = iv.mpf(0)
        for r in range(h_size):
            r_re, r_im = f_hat[r]
            for t_i in range(h_size):
                t_re, t_im = f_hat[t_i]
                u_re, u_im = f_hat[(-r - t_i) % h_size]
                rt_re = r_re * t_re - r_im * t_im
                rt_im = r_re * t_im + r_im * t_re
                rhs3 += rt_re * u_re - rt_im * u_im
        diff3 = e_d3 - rhs3
        _require(
            _iv_lo(diff3) <= 0 <= _iv_hi(diff3),
            f'Cubic Parseval L={l_val} s={s_val} c={c_par}',
        )
        return odd_counts, z_s

    ac_23, z3 = check_physical_parseval(2, 3, 1)
    _require(ac_23 == [1, 1, 2, 3], f'L=2 s=3 odd counts {ac_23}')
    z3_formula = 1 + (b_iv + b_iv**3) / 2
    _require(
        _iv_lo(z3 - z3_formula) <= 0 <= _iv_hi(z3 - z3_formula) and _iv_lo(z3) > 1,
        'Z_3 = 1 + (b + b^3)/2 > 1',
    )
    for c_par in (1, -1, 5):
        check_physical_parseval(4, 5, c_par)

    # 2. All 8 asymptotic cubic millionth bounds + ternary suffix saving > 1/20
    p0_lo, p0_hi = F(630929, 10**6), F(630930, 10**6)
    _, a_hi = _log2_iv(F(3), 45)
    x_hi, y_hi = 2 * (1 - p0_lo), 2 * p0_hi
    lam = F(4, 5)
    ell = F(707, 1000)
    g_v = max((x_hi**3 + lam * y_hi**3) / 2, 2 * (x_hi**3 + lam * y_hi**3 / 9))
    v_v = max(4 * x_hi**3, lam * y_hi**3)
    b_lo_1 = [
        _ceil_frac(
            (
                _log2_iv(g_v, 45)[1]
                + (gam - 1) * (_log2_iv(v_v, 45)[1] - 2)
                - ell * _log2_iv(lam, 45)[0]
                + 2 * max(F(0), a_hi * ell - 1, (a_hi - 1) * ell + gam - 2)
            )
            * 10**6
        )
        for gam in (F(3, 2), F(2))
    ]
    _require(b_lo_1 == [27758, -43287], f'cubic low1 {b_lo_1}')
    b_hi = [
        _ceil_frac(
            (
                3
                * (
                    _h2_iv(F(97, 100), 45)[1]
                    - 1
                    + F(3, 100) * _log2_iv(x_hi, 45)[1]
                    + (gam - F(3, 100)) * _log2_iv(y_hi, 45)[1]
                )
                + 2 * (2 - gam)
            )
            * 10**6
        )
        for gam in (F(3, 2), F(2))
    ]
    _require(b_hi == [23537, -473135], f'cubic high {b_hi}')
    b_lo_2 = [
        _ceil_frac(
            (
                3 * ((gam - lp) * _log2_iv(x_hi, 45)[1] + lp * _log2_iv(y_hi, 45)[1])
                + 2 * (2 - gam)
            )
            * 10**6
        )
        for gam, lp in ((F(3, 2), F(42, 100)), (F(2), F(116, 100)))
    ]
    _require(b_lo_2 == [3580, 63886], f'cubic low2 {b_lo_2}')
    delta_lo = 2 * (1 - _h2_iv(p0_lo, 45)[1]) - (1 - F(92183556099184, 10**14))

    def sq_up(v: F) -> F:
        return F(1 + math.isqrt(_floor_frac(10**16 * v)), 10**8)

    k32_hi = _log2_iv((x_hi * sq_up(x_hi) + y_hi * sq_up(y_hi)) / 2, 45)[1]
    th_lo = [
        _floor_frac((3 * delta_lo - (2 - gam) * 2 * k32_hi) * 10**6)
        for gam in (F(3, 2), F(2))
    ]
    _require(th_lo == [28981, 65770], f'cubic theta {th_lo}')
    _require(_iv_lo(1 - H_P0_IV) > _mp.mpf(1) / 20, 'ternary suffix saving > 1/20')

    # 3. Balanced-stratum ternary suffix lists (35, 417, 4458, 57741, SHA d3dee375...)
    hctx = hashlib.sha256()
    sizes = []
    for t_len, k_wt in ((8, 5), (12, 7), (16, 10), (20, 12)):
        mod3 = 3**k_wt
        inv2t = pow(1 << t_len, -1, mod3)
        c_vals = [
            sum((1 << pos[j]) * (3 ** (k_wt - 1 - j)) for j in range(k_wt))
            for comb in itertools.combinations(range(1, t_len), k_wt - 1)
            for pos in [(0, *comb)]
        ]
        for ci, c_par in enumerate((1, -1, 5)):
            rs = sorted({(inv2t * c_par * cv) % mod3 for cv in c_vals})
            if ci == 0:
                sizes.append(len(rs))
            for r in rs:
                hctx.update(r.to_bytes(4, 'little'))
    _require(
        sizes == [35, 417, 4458, 57741]
        and hctx.hexdigest()
        == 'd3dee37557f5fe94a2c3c4e87de03758bb03add4513f34ac216f9aa025a7890d',
        'ternary suffix list SHA',
    )

    # 4. 9-level inverse Perron (M = 9..59049) + 3 tilted M = 2187 rows
    def perron_step(m_sz: int, n_z: int, d_z: int) -> tuple[int, list[int]]:
        m3 = m_sz // 3
        vec = [1] * m_sz

        def apply(v_in: list[int]) -> list[int]:
            return [
                d_z * v_in[(2 * r) % m_sz]
                + (
                    n_z
                    * max(v_in[((2 * r - 1) // 3 + i * m3) % m_sz] for i in range(3))
                    if r % 3 == 2
                    else 0
                )
                for r in range(m_sz)
            ]

        for _ in range(180):
            vec = apply(vec)
        av = apply(vec)
        q_v = max(_ceil_div(10**9 * av[r], d_z * vec[r]) for r in range(m_sz))
        return q_v, vec

    exp_q9 = [
        1403602125,
        1376708843,
        1359047075,
        1347127732,
        1341997500,
        1338193515,
        1336361026,
        1335216173,
        1334512137,
    ]
    comb_ctx = hashlib.sha256()
    for j in range(2, 11):
        m_sz = 3**j
        q_v, vec = perron_step(m_sz, 1, 1)
        _require(q_v == exp_q9[j - 2], f'Perron M={m_sz}: {q_v}')
        if j <= 7:
            comb_ctx.update((','.join(map(str, vec)) + '\n').encode())
        if j == 10:
            _require(
                hashlib.sha256(','.join(map(str, vec)).encode()).hexdigest()
                == '1b072d2445e1c4e16bfff98476be5a76410b80c1511c2b8abc03b58b89ac590a',
                'M=59049 Perron SHA',
            )
    eps65_lo = _iv_lo(
        H_P0_IV - 1 + (iv.mpf(1) / 5) * (1 - _lg_iv_mp(F(exp_q9[-1], 10**9)))
    )
    _require(eps65_lo > _mp.mpf(6669304) / 10**8, 'gamma=6/5 survival > 0.06669304')
    for gam, b_f, n_z, d_z, exp_q, exp_eps in [
        (F(8, 5), F(327, 1000), 23, 20, 1395438624, F(30108488, 10**8)),
        (F(9, 5), F(7, 20), 6, 5, 1416076143, F(42208608, 10**8)),
        (F(19, 10), F(9, 25), 5, 4, 1437784102, F(48279787, 10**8)),
    ]:
        q_v, vec = perron_step(2187, n_z, d_z)
        _require(q_v == exp_q, f'tilted Perron Q {q_v}')
        comb_ctx.update((','.join(map(str, vec)) + '\n').encode())
        eps_lo = _iv_lo(
            H_P0_IV
            - 1
            + (iv.mpf(gam.numerator) / gam.denominator - 1)
            * (
                1
                - _lg_iv_mp(F(q_v, 10**9))
                + (iv.mpf(b_f.numerator) / b_f.denominator) * _lg_iv_mp(F(n_z, d_z))
            )
        )
        _require(
            eps_lo > _mp.mpf(exp_eps.numerator) / exp_eps.denominator,
            f'tilted eps {gam}',
        )
    _require(
        comb_ctx.hexdigest()
        == '68cfd5771ca6126aafff980ca6a843d97d456d2e7f5f599848d80c88710fbef8',
        'combined 9-vector Perron SHA',
    )
    c.check(
        'clause_b_parseval_cubic_suffix_and_9level_perron',
        True,
        detail='real physical Parseval (L=2,s=3 & L=4,s=5), 8 cubic bounds, suffix lists, & 9-level + 3 tilted Perron',
    )


def _check_clause_c(c: Checker) -> None:
    u_h, v_h = '1' * 8187 + '01000', '0' + '1' * 8186 + '00011'
    u_l, v_l = '00011001', '11100000'
    u_e, v_e = '1000', '0010'
    _require(
        hashlib.sha256(
            ('\n'.join([u_h, v_h, u_l, v_l, u_e, v_e]) + '\n').encode()
        ).hexdigest()
        == 'efae1790f91199fdb935dcbaeaf7f0f0e46dbe32763f716571195341f52d550b',
        'k=8186 automaton SHA',
    )

    def c_word(w: str) -> tuple[int, int]:
        a = w.count('1')
        s = 0
        seen = 0
        for i, ch in enumerate(w):
            if ch == '1':
                seen += 1
                s += (1 << i) * (3 ** (a - seen))
        return a, s

    for u, v, d_in, e_out in ((u_h, v_h, 1, -1), (u_l, v_l, 1, 1), (u_e, v_e, 1, 0)):
        au, cu = c_word(u)
        av, cv = c_word(v)
        _require(
            au == av
            and len(u) == len(v)
            and (3**au) * d_in + cu - cv == (1 << len(u)) * e_out,
            f'block id {len(u)}',
        )
    _require(3**63 < 2**100, '3^63 < 2^100')

    for c_par, (x0, y0, targ) in (
        (1, (844992, 31295, 1)),
        (-1, (39744, 1473, 17)),
        (5, (686016, 25403, 31)),
    ):
        x, y = x0, y0
        for _ in range(60):
            x = (3 * x + c_par) >> 1 if (x & 1) else (x >> 1)
            y = (3 * y + c_par) >> 1 if (y & 1) else (y >> 1)
        _require(x == y == targ, f'physical merger c={c_par}')
    c.check(
        'clause_c_k8186_automaton_and_physical_mergers',
        True,
        detail='High/Low/Exit transition identities (SHA efae1790...), 3^63 < 2^100, & q=60 physical mergers',
    )


def _check_clause_d(c: Checker) -> None:
    # 1. Clause (d)(1) unnormalized diagonal < 0.99003 at L = 5/4
    p0_hi = F(630930, 10**6)
    diag = F(1, 4) + F(5, 4) * (
        _h2_iv(F(2, 5), 45)[1] / 64
        + F(3, 5) * _h2_iv((p0_hi - F(2, 5)) / F(3, 5), 45)[1]
    )
    _require(diag < F(99003, 10**5), f'unnormalized diagonal {diag}')

    # 2. Clause (d)(2) live mod-256 DP for weight-24 and weight-25 64-cells
    dp = [[0] * 256 for _ in range(26)]
    dp[0][0] = 1
    p3_mod = [pow(3, w, 256) for w in range(26)]
    for _ in range(64):
        ndp = [[0] * 256 for _ in range(26)]
        for w in range(26):
            row = dp[w]
            p3 = p3_mod[w]
            for r in range(256):
                cnt = row[r]
                if not cnt:
                    continue
                r2 = (2 * r) & 255
                ndp[w][r2] += cnt
                if w < 25:
                    ndp[w + 1][(p3 + r2) & 255] += cnt
        dp = ndp
    lines_en = []
    exp_en = [
        (2056292842625919335696275, 3345886641220718854994784),
        (9036952804341908008317749069, 13704751682440064430058635264),
    ]
    for idx_b, b in enumerate((24, 25)):
        n_c = dp[b]
        nb = math.comb(64, b)
        _require(sum(n_c) == nb, f'sum C(64,{b})')
        dz = [sum(n_c[i] * n_c[(i + z) & 255] for i in range(256)) for z in range(256)]
        uz = [
            sum(min(n_c[i], n_c[(i + z) & 255]) for i in range(256)) for z in range(256)
        ]
        mx_q = max(
            sum(dz[i] * uz[(i + s) & 255] for i in range(256)) for s in range(256)
        )
        frac = F(mx_q, nb**3)
        _require(
            (frac.numerator, frac.denominator) == exp_en[idx_b] and frac < F(2, 3),
            f'mod256 b={b}',
        )
        lines_en.append(f'{frac.numerator}/{frac.denominator}')
    _require(
        hashlib.sha256(('\n'.join(lines_en) + '\n').encode()).hexdigest()
        == 'aa8b359422c60bd1cd83b43740d716eb81cc65bb29e5efd35f54c8c9346a2fe7',
        'mod-256 energy SHA',
    )

    # 3. Exact mpmath.iv and integer certificates for (9/4) e_can - (3/1280) log_2(3/2) < 1.226868 and 2 e_can > 1
    rho_iv = (iv.mpf(64) / 3) * (5 * P0_IV - 2) - 24
    e_can_iv = (iv.mpf(3) / 320) * (
        iv.log(iv.mpf(math.comb(64, 24))) / iv.log(2) + rho_iv * _lg_iv_mp(F(8, 5))
    )
    bound_iv = (iv.mpf(9) / 4) * e_can_iv - (iv.mpf(3) / 1280) * _lg_iv_mp(F(3, 2))
    _require(
        _iv_hi(bound_iv) < _mp.mpf(1226868) / 10**6 and _iv_lo(2 * e_can_iv) > 1,
        'e_can bounds',
    )
    _require(
        3**63093 > 2**100000
        and (math.comb(64, 24) ** 9375) * (8**5930) < (5**5930) * (2**545882)
        and 3**12 > 2**19
        and math.comb(64, 24) ** 3 > 2**160
        and 3**5 < 2**8,
        'exact integer certificates',
    )
    c.check(
        'clause_d_diagonal_live_mod256_dp_and_ecan_bounds',
        True,
        detail='diag < 0.99003, live mod-256 DP (SHA aa8b3594...), (9/4)e_can - (3/1280)log2(3/2) < 1.226868, 2 e_can > 1',
    )


def _verify_moment_polys(poly_path: Path) -> None:
    ln2 = iv.log(2)
    x_iv = 2 * (1 - P0_IV)
    y_iv = 2 * P0_IV
    y_over_x = y_iv / x_iv
    delta = 2 * (1 - H_P0_IV) - (1 - iv.mpf(5761472256199) / iv.mpf(6250000000000))

    def k_iv(v: Any) -> Any:
        return iv.log((x_iv**v + y_iv**v) / 2) / ln2

    def theta_iv(gamma: Any, p: int) -> Any:
        v = iv.mpf(p) / iv.mpf(p - 1)
        return p * delta - (2 - gamma) * (p - 1) * k_iv(v)

    def eval_poly_iv(
        l_val: int, s_val: int, p: int, terms: list[tuple[int, int]]
    ) -> Any:
        h_val = 2 * l_val - s_val
        acc = iv.mpf(0)
        for j, coeff in terms:
            acc += coeff * (y_over_x**j)
        return (
            (iv.mpf(2) ** ((p - 1) * h_val - p * l_val)) * (x_iv ** (p * s_val)) * acc
        )

    def exact_iv_floor(iv_val: Any, label: str) -> int:
        lo = int(_mp.floor(_iv_lo(iv_val)))
        hi = int(_mp.floor(_iv_hi(iv_val)))
        _require(lo == hi, f'ambiguous interval floor for {label}: [{lo}, {hi}]')
        return lo

    polys: dict[tuple[str, int, int, int, int, int], list[tuple[int, int]]] = {}
    n_lines = 0
    for raw in poly_path.read_text().splitlines():
        if not raw.strip():
            continue
        n_lines += 1
        parts = raw.split()
        key = (
            parts[0],
            int(parts[1]),
            int(parts[2]),
            int(parts[3]),
            int(parts[4]),
            int(parts[5]),
        )
        terms = [(int(tok.split(':')[0]), int(tok.split(':')[1])) for tok in parts[6:]]
        if key in polys:
            _require(polys[key] == terms, f'inconsistent duplicate poly for {key}')
        else:
            polys[key] = terms
    _require(
        n_lines == 1098 and len(polys) == 1062, f'poly count {n_lines}/{len(polys)}'
    )

    gs = (120, 125, 130, 140, 150, 160, 170, 180)
    exp_rates = {
        (22, 120): (389, 1065, 2021),
        (22, 125): (236, 672, 1305),
        (22, 130): (134, 399, 801),
        (22, 140): (38, 120, 246),
        (22, 150): (1, 13, 31),
        (22, 160): (-4, -3, 0),
        (22, 170): (-7, -9, -11),
        (22, 180): (-9, -14, -18),
        (24, 120): (405, 1111, 2139),
        (24, 125): (144, 426, 863),
        (24, 130): (80, 244, 498),
        (24, 140): (22, 70, 143),
        (24, 150): (0, 6, 16),
        (24, 160): (-3, -3, -1),
        (24, 170): (-4, -6, -7),
        (24, 180): (-5, -7, -10),
    }
    exp_eqep = {
        (22, 120): (-1, 0, 2),
        (22, 125): (-2, -1, 0),
        (22, 130): (-2, -3, -2),
        (22, 140): (-4, -7, -8),
        (22, 150): (-7, -12, -15),
        (22, 160): (-9, -15, -20),
        (22, 170): (-10, -18, -25),
        (22, 180): (-12, -22, -30),
        (24, 120): (0, 1, 4),
        (24, 125): (-2, -3, -1),
        (24, 130): (-3, -4, -4),
        (24, 140): (-5, -8, -9),
        (24, 150): (-8, -13, -17),
        (24, 160): (-9, -16, -22),
        (24, 170): (-11, -20, -26),
        (24, 180): (-14, -25, -35),
    }
    exp_pass_both = {
        120: (),
        125: (),
        130: (),
        140: (3, 4),
        150: (3, 4),
        160: (2, 3, 4),
        170: (2, 3, 4),
        180: (2, 3, 4),
    }
    lg_rates_c1: dict[tuple[int, int, int], Any] = {}
    lg_eqep_c1: dict[tuple[int, int, int], Any] = {}
    for l_val in (22, 24):
        for g in gs:
            s_val = (g * l_val) // 100
            got_r, got_e = [], []
            for p in (2, 3, 4):
                val = eval_poly_iv(
                    l_val, s_val, p, polys[('LG', l_val, s_val, 1, p, 0)]
                )
                rate = iv.log(val) / ln2 / l_val
                lg_rates_c1[(l_val, g, p)] = rate
                got_r.append(
                    exact_iv_floor(rate * 10000, f'rate L={l_val} g={g} p={p}')
                )
                epv = eval_poly_iv(
                    l_val, s_val, p, polys[('LG', l_val, s_val, 1, p, 1)]
                )
                lg_eqep_c1[(l_val, g, p)] = epv
                got_e.append(
                    exact_iv_floor(iv.log(epv) / ln2, f'eqep L={l_val} g={g} p={p}')
                )
            _require(tuple(got_r) == exp_rates[(l_val, g)], f'rates L={l_val} g={g}')
            _require(tuple(got_e) == exp_eqep[(l_val, g)], f'eqep L={l_val} g={g}')
    for p in (2, 3, 4):
        _require(
            _iv_lo(lg_rates_c1[(24, 120, p)]) > _iv_hi(lg_rates_c1[(22, 120, p)]),
            f'gamma=1.20 reversal p={p}',
        )
        _require(
            _iv_lo(lg_eqep_c1[(24, 120, p)]) > _mp.mpf(1), f'gamma=1.20 E0>1 p={p}'
        )
    for g in gs:
        gamma = iv.mpf(g) / 100
        both = [
            p
            for p in (2, 3, 4)
            if _iv_hi(lg_rates_c1[(22, g, p)]) < _iv_lo(theta_iv(gamma, p))
            and _iv_hi(lg_rates_c1[(24, g, p)]) < _iv_lo(theta_iv(gamma, p))
        ]
        _require(tuple(both) == exp_pass_both[g], f'pass-both g={g}')

    for tag, ls_list, exp_counts in (
        ('SM', (12, 14, 16, 18, 20), {1: 59, -1: 57, 5: 59}),
        ('LG', (22, 24), {1: 26, -1: 26, 5: 26}),
    ):
        for c_par in (1, -1, 5):
            n_pass = 0
            for l_val in ls_list:
                for g in gs:
                    s_val = (g * l_val) // 100
                    gamma = iv.mpf(g) / 100
                    for p in (2, 3, 4):
                        val = eval_poly_iv(
                            l_val, s_val, p, polys[(tag, l_val, s_val, c_par, p, 0)]
                        )
                        rate = iv.log(val) / ln2 / l_val
                        th = theta_iv(gamma, p)
                        if _iv_hi(rate) < _iv_lo(th):
                            n_pass += 1
                        elif _iv_lo(rate) <= _iv_hi(th):
                            _require(
                                False,
                                f'ambiguous pass {tag} L={l_val} g={g} c={c_par} p={p}',
                            )
            _require(
                n_pass == exp_counts[c_par], f'{tag} c={c_par} pass count {n_pass}'
            )

    for l_val, p, s_crit in (
        (22, 3, 30),
        (22, 4, 30),
        (24, 3, 32),
        (24, 4, 32),
        (24, 2, 37),
    ):
        for s_val in range((6 * l_val) // 5, (9 * l_val) // 5 + 1):
            val = eval_poly_iv(l_val, s_val, p, polys[('AC', l_val, s_val, 1, p, 0)])
            rate = iv.log(val) / ln2 / l_val
            if s_val < s_crit:
                _require(
                    _iv_lo(rate) > _iv_hi(theta_iv(iv.mpf(s_val + 1) / l_val, p)),
                    f'AC fail L={l_val} p={p} s={s_val}',
                )
            else:
                _require(
                    _iv_hi(rate) < _iv_lo(theta_iv(iv.mpf(s_val) / l_val, p)),
                    f'AC pass L={l_val} p={p} s={s_val}',
                )
    for s_val in range((6 * 22) // 5, (9 * 22) // 5 + 1):
        val = eval_poly_iv(22, s_val, 2, polys[('AC', 22, s_val, 1, 2, 0)])
        rate = iv.log(val) / ln2 / 22
        if s_val <= 32:
            _require(
                _iv_lo(rate) > _iv_hi(theta_iv(iv.mpf(s_val + 1) / 22, 2)),
                f'AC fail L=22 p=2 s={s_val}',
            )
        elif s_val >= 34:
            _require(
                _iv_hi(rate) < _iv_lo(theta_iv(iv.mpf(s_val) / 22, 2)),
                f'AC pass L=22 p=2 s={s_val}',
            )
        else:
            th_lo = theta_iv(iv.mpf(154379275150475) / 10**14, 2)
            th_hi = theta_iv(iv.mpf(154379275150476) / 10**14, 2)
            _require(
                _iv_lo(rate) > _iv_hi(th_lo) and _iv_hi(rate) < _iv_lo(th_hi),
                'AC L=22 p=2 s=33 bracket',
            )


def _check_replay_c(c: Checker) -> None:
    _require(MOMENTS_C_PATH.exists(), 'missing assets/moments.c')
    cc = shutil.which('cc') or '/usr/bin/cc'
    with tempfile.TemporaryDirectory() as td:
        bin_path = Path(td) / 'moments'
        poly_path = Path(td) / 'polys.txt'
        subprocess.run(  # noqa: S603
            [
                cc,
                '-O3',
                '-Wall',
                '-Wextra',
                '-Werror',
                '-o',
                str(bin_path),
                str(MOMENTS_C_PATH),
            ],
            check=True,
        )
        res = subprocess.run(  # noqa: S603
            [str(bin_path), '--dump', str(poly_path)], capture_output=True, text=True
        )
        _require(res.returncode == 0, f'moments.c failed:\n{res.stdout}\n{res.stderr}')
        for expected_line in (
            'L=12..20 c= 1 tot_match=1 ep_match=1',
            'L=12..20 c=-1 tot_match=1 ep_match=1',
            'L=12..20 c= 5 tot_match=1 ep_match=1',
            'L=22..24 c= 1 tot_match=1 ep_match=1',
            'L=22..24 c=-1 tot_match=1 ep_match=1',
            'L=22..24 c= 5 tot_match=1 ep_match=1',
            'all-cut L=22..24 c=1 match=1 (2ce4839792f3318d9d45ae32fa7faf35a23b6eff722fef48b48208741a08931a)',
            'ALL_13_STREAMS_OK=1',
        ):
            _require(
                expected_line in res.stdout, f'missing stdout line: {expected_line}'
            )
        _verify_moment_polys(poly_path)
    c.check(
        'replay_c_13_moment_streams_96_ints_6_counts_6_thresholds',
        True,
        detail='assets/moments.c + 80-dps outward mpmath.iv PASS',
    )


def main() -> int:
    """Run all L13736 checks and return the Checker exit code."""
    parser = evidence_parser('Exact rational and outward interval verifier for L13736.')
    parser.add_argument(
        '--replay-c', action='store_true', help='Compile and execute assets/moments.c.'
    )
    args = parser.parse_args()

    c = Checker()
    _check_clause_a(c)
    _check_clause_b(c)
    _check_clause_c(c)
    _check_clause_d(c)
    if args.replay_c:
        _check_replay_c(c)
    return c.finish()


if __name__ == '__main__':
    raise SystemExit(main())
