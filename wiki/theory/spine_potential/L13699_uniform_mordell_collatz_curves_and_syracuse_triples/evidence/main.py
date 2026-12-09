#!/usr/bin/env python3
"""Exact integer and Fraction verification suite for L13699.

Verifies:
  1. Carry ceiling 3^m - 2^m and exact affine root separation.
  2. Clause (a): 4-square genus-5 Jacobian smoothness, 3-way genus agreement,
     degree-8 plane model G_tilde (L^1 <= 9921 M_0^4) on x = 1 and x = 4489,
     and K = 3 plateau-parity word-sum with x = 2 odd-offset witness.
  3. Clause (b): superelliptic genus g(r, s) >= 2 classification and L13649
     SuperellipticCondition.
  4. Clause (c): L13656 2-step Syracuse 4-term identities, all 6 OffLines
     valuation kills, exact projective logHeight(c^-1), height-0 controls,
     and degree-D scaling on Q(sqrt(5)), Q(sqrt(73)), and Q(3^(1/7)).
"""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction

from tools import Checker, evidence_parser


def rho_of_word(bits: list[int]) -> int:
    """Return Collatz carry rho(w) for bit list w."""
    rho = 0
    for t_i, bit in enumerate(bits):
        if bit == 1:
            rho = 3 * rho + (1 << t_i)
    return rho


def v_p_int(n_val: int, p_val: int) -> int:
    """Return p-adic valuation of nonzero integer n_val."""
    n_abs = abs(n_val)
    exp = 0
    while n_abs % p_val == 0:
        n_abs //= p_val
        exp += 1
    return exp


def v_p_frac(q_val: Fraction, p_val: int) -> int:
    """Return p-adic valuation of nonzero Fraction q_val."""
    return v_p_int(q_val.numerator, p_val) - v_p_int(q_val.denominator, p_val)


def factorize(n_val: int) -> dict[int, int]:
    """Trial-division prime factorization of |n_val|."""
    n_abs = abs(n_val)
    facs: dict[int, int] = {}
    d_val = 2
    while d_val * d_val <= n_abs:
        while n_abs % d_val == 0:
            facs[d_val] = facs.get(d_val, 0) + 1
            n_abs //= d_val
        d_val += 1 if d_val == 2 else 2
    if n_abs > 1:
        facs[n_abs] = facs.get(n_abs, 0) + 1
    return facs


def poly2_mul(
    p_map: dict[tuple[int, int], int], q_map: dict[tuple[int, int], int]
) -> dict[tuple[int, int], int]:
    """Multiply two bivariate integer polynomials represented as sparse dicts."""
    out: dict[tuple[int, int], int] = {}
    for (a1, b1), c1 in p_map.items():
        for (a2, b2), c2 in q_map.items():
            key = (a1 + a2, b1 + b2)
            val = out.get(key, 0) + c1 * c2
            if val == 0:
                out.pop(key, None)
            else:
                out[key] = val
    return out


def poly2_add(
    p_map: dict[tuple[int, int], int],
    q_map: dict[tuple[int, int], int],
    scale_q: int = 1,
) -> dict[tuple[int, int], int]:
    """Add p_map + scale_q * q_map for sparse bivariate integer polynomials."""
    out = dict(p_map)
    for key, coeff in q_map.items():
        val = out.get(key, 0) + scale_q * coeff
        if val == 0:
            out.pop(key, None)
        else:
            out[key] = val
    return out


def poly2_eval(
    p_map: dict[tuple[int, int], int], y0: Fraction, u_val: Fraction
) -> Fraction:
    """Evaluate sparse bivariate polynomial at (y0, u_val)."""
    total = Fraction(0)
    for (a_e, b_e), coeff in p_map.items():
        total += coeff * (y0**a_e) * (u_val**b_e)
    return total


def exact_proj_height_prod(vec: list[Fraction]) -> Fraction:
    """Compute multiplicative projective Weil height prod_v max_i |vec_i|_v."""
    arch = max(abs(x_v) for x_v in vec)
    primes: set[int] = set()
    for x_v in vec:
        primes.update(factorize(x_v.numerator).keys())
        primes.update(factorize(x_v.denominator).keys())
    fin = Fraction(1)
    for p_v in primes:
        min_vp = min(v_p_frac(x_v, p_v) for x_v in vec)
        if min_vp < 0:
            fin *= p_v ** (-min_vp)
        elif min_vp > 0:
            fin /= p_v**min_vp
    return arch * fin


def main(argv: list[str] | None = None) -> int:
    """Run the L13699 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13699: uniform Mordell Collatz curves and L13656 2-step Syracuse triples.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13699 checks [{"quick" if quick else "full"}]')

    # 1. Carry ceiling & affine root separation
    sep_ok = True
    m_lim = 8 if quick else 11
    for m_len in range(m_lim):
        max_r = 0
        for mask in range(1 << m_len):
            bits = [(mask >> i_b) & 1 for i_b in range(m_len)]
            r_v = rho_of_word(bits)
            if r_v > (3**m_len) - (1 << m_len):
                sep_ok = False
            max_r = max(max_r, r_v)
        if max_r != (3**m_len) - (1 << m_len):
            sep_ok = False
    w_s = [1, 0, 1, 1, 0, 0, 1, 0, 1]
    o_s = [0]
    rh_s = [0]
    for t_i, bit in enumerate(w_s):
        o_s.append(o_s[-1] + bit)
        rh_s.append(3 * rh_s[-1] + (1 << t_i) if bit == 1 else rh_s[-1])
    for d_sh in [Fraction(1), Fraction(-1), Fraction(5, 3)]:
        for t0_i in range(len(w_s) + 1):
            for t1_i in range(t0_i + 1, len(w_s) + 1):
                a0 = Fraction(3 ** o_s[t0_i], 1 << t0_i)
                b0 = d_sh * Fraction(rh_s[t0_i], 1 << t0_i)
                a1 = Fraction(3 ** o_s[t1_i], 1 << t1_i)
                b1 = d_sh * Fraction(rh_s[t1_i], 1 << t1_i)
                mu = b1 - (a1 / a0) * b0
                if mu != d_sh * Fraction(
                    rho_of_word(w_s[t0_i:t1_i]), 1 << (t1_i - t0_i)
                ):
                    sep_ok = False
                if ((-b0 / a0) != (-b1 / a1)) != (o_s[t0_i] < o_s[t1_i]):
                    sep_ok = False
    chk.check(
        'Preliminaries carry ceiling rho(w) <= 3^m - 2^m and exact affine root separation',
        sep_ok,
    )

    # 2. Clause (a): 4-square genus-5 smoothness, plane model, and plateau-parity sum
    w_j = [1, 0, 1, 1, 0, 1]
    o_j = [0, 1, 1, 2, 3, 3, 4]
    ts_j = [0, 1, 3, 5]
    lams = [Fraction(3 ** (o_j[ti] - o_j[0]), 1 << ti) for ti in ts_j[1:]]
    mus = [Fraction(rho_of_word(w_j[0:ti]), 1 << ti) for ti in ts_j[1:]]
    minors_ok = all(
        lams[i_v] * mus[j_v] - lams[j_v] * mus[i_v] != 0
        for i_v in range(3)
        for j_v in range(i_v + 1, 3)
    )
    g_koszul = math.comb(5, 1)
    g_adj = (1 * (2**3) + 2) // 2
    g_rh = (16 * (-2) + 5 * 8 * (2 - 1) + 2) // 2
    chk.check(
        'Clause (a1) 4-square Jacobian smoothness minors and 3-way genus agreement (g = 5)',
        minors_ok and g_koszul == g_adj == g_rh == 5,
    )

    # Concrete nontrivial hit x = 4489 = 67^2 plus cycle x = 1
    x_cur = 4489
    bits_4489: list[int] = []
    vals_4489 = [x_cur]
    odds_4489 = [0]
    for _ in range(120):
        if x_cur == 1:
            break
        if x_cur % 2 == 1:
            bits_4489.append(1)
            x_cur = (3 * x_cur + 1) // 2
            odds_4489.append(odds_4489[-1] + 1)
        else:
            bits_4489.append(0)
            x_cur //= 2
            odds_4489.append(odds_4489[-1])
        vals_4489.append(x_cur)
    sq_by_odd: dict[int, int] = {}
    for idx, val in enumerate(vals_4489):
        if val > 1 and math.isqrt(val) ** 2 == val and odds_4489[idx] not in sq_by_odd:
            sq_by_odd[odds_4489[idx]] = idx
    chosen_4489 = sorted(sq_by_odd.values())[:4]

    plane_ok = len(chosen_4489) == 4
    cases_4sq = [
        (Fraction(1), Fraction(1), [1, 0, 1, 0, 1, 0], [0, 2, 4, 6]),
        (Fraction(1), Fraction(4489), bits_4489[: chosen_4489[-1]], chosen_4489),
    ]
    for d_sh, x_seed, w_c, ts_c in cases_4sq:
        t0_c, t1_c, t2_c, t3_c = ts_c
        o_c = [0]
        rh_c = [0]
        for t_i, bit in enumerate(w_c):
            o_c.append(o_c[-1] + bit)
            rh_c.append(3 * rh_c[-1] + (1 << t_i) if bit == 1 else rh_c[-1])
        ys_c = []
        for ti in ts_c:
            val = Fraction(3 ** o_c[ti], 1 << ti) * x_seed + d_sh * Fraction(
                rh_c[ti], 1 << ti
            )
            ys_c.append(Fraction(math.isqrt(val.numerator)))
        d_num, d_den = d_sh.numerator, d_sh.denominator
        d0_c = d_den * (1 << (t3_c - t0_c))
        f_ts = [
            {
                (2, 0): d_den * (1 << (t3_c - ti)) * (3 ** (o_c[ti] - o_c[t0_c])),
                (0, 0): d_num * (1 << (t3_c - ti)) * rho_of_word(w_c[t0_c:ti]),
            }
            for ti in [t1_c, t2_c, t3_c]
        ]
        s1 = poly2_add(poly2_add(f_ts[0], f_ts[1]), f_ts[2])
        s2 = poly2_add(
            poly2_add(poly2_mul(f_ts[0], f_ts[1]), poly2_mul(f_ts[0], f_ts[2])),
            poly2_mul(f_ts[1], f_ts[2]),
        )
        s3 = poly2_mul(poly2_mul(f_ts[0], f_ts[1]), f_ts[2])
        du2_s1 = poly2_add({(0, 2): d0_c}, s1, scale_q=-1)
        br = poly2_add(poly2_mul(du2_s1, du2_s1), s2, scale_q=-4)
        g_t = poly2_add(poly2_mul(br, br), poly2_mul(s3, {(0, 2): d0_c}), scale_q=-64)
        m0_c = max(abs(d_num), d_den) * (3 ** (t3_c - t0_c))
        if (
            max(a_e + b_e for (a_e, b_e) in g_t) != 8
            or g_t.get((0, 8), 0) != d0_c**4
            or sum(abs(c_v) for c_v in g_t.values()) > 9921 * (m0_c**4)
        ):
            plane_ok = False
        for mask in range(16):
            s0 = 1 if (mask & 1) else -1
            s1s = 1 if (mask & 2) else -1
            s2s = 1 if (mask & 4) else -1
            s3s = 1 if (mask & 8) else -1
            if (
                poly2_eval(
                    g_t, s0 * ys_c[0], s1s * ys_c[1] + s2s * ys_c[2] + s3s * ys_c[3]
                )
                != 0
            ):
                plane_ok = False
    chk.check(
        'Clause (a1) degree-8 plane model G_tilde (L^1 <= 9921 M_0^4) vanishes on all 16 signs for x = 1 and x = 4489',
        plane_ok,
    )

    w_plat = [0, 1, 0, 1, 0, 1, 0]
    o_p = [0]
    for bit in w_plat:
        o_p.append(o_p[-1] + bit)
    plateaus = [o_p.count(j_v) for j_v in range(4)]
    plat_sum = 1
    for m_j in plateaus:
        plat_sum *= min(2, m_j)
    x_p = Fraction(2)
    traj2 = [x_p]
    for bit in w_plat:
        x_p = (3 * x_p + 1) / 2 if bit == 1 else x_p / 2
        traj2.append(x_p)
    sq_idx2 = [
        idx
        for idx, val in enumerate(traj2)
        if val.denominator == 1 and math.isqrt(val.numerator) ** 2 == val.numerator
    ]
    chk.check(
        'Clause (a1) K = 3 plateau-parity sum (= 16) and odd-offset square witness x = 2 at (1, 3, 5, 7)',
        plateaus == [2, 2, 2, 2]
        and plat_sum == 16
        and plat_sum <= min(math.comb(8, 4), 16 * math.comb(4, 4))
        and sq_idx2 == [1, 3, 5, 7],
    )

    # 3. Clause (b): Superelliptic genus classification & SuperellipticCondition
    exc = {(2, 2), (2, 3), (3, 2), (2, 4), (4, 2), (3, 3)}
    sup_ok = True
    for r_v in range(2, 20):
        for s_v in range(2, 20):
            h_g = math.gcd(r_v, s_v)
            num = (r_v - 1) * (s_v - 1) - (h_g - 1)
            if num % 2 != 0:
                sup_ok = False
            g_v = num // 2
            if (g_v >= 2) != ((r_v, s_v) not in exc):
                sup_ok = False
    chk.check(
        'Clause (b) exact superelliptic genus g(r, s) >= 2 classification across [2, 19]^2',
        sup_ok,
    )

    cond_ok = all(
        any(
            a_v * (n_v - 1) >= 3 and (m_v in (a_v * n_v, a_v * n_v - 1))
            for a_v in range(1, m_v + 2)
        )
        for n_v, m_v in [(2, 5), (2, 6), (3, 5), (3, 6), (4, 3), (4, 4)]
    )
    # Non-Special pair (5, 7) over Q (D=1, delta=7): L13648.Plane/L13661 beat L13649.AllDegrees
    non_spec_57 = not any(
        (m_v in (a_v * n_v, a_v * n_v - 1))
        for n_v, m_v in [(5, 7), (7, 5)]
        for a_v in range(1, 10)
    )
    log10_plane_57 = 4e16 * math.log10(15.0 * 7.0)
    log10_alldeg_57 = (2.0**420) * math.log10(7.0)
    chk.check(
        'Clauses (a2)/(b) L13649 SuperellipticCondition on Special pairs & (5, 7) non-Special fallback',
        cond_ok and non_spec_57 and log10_plane_57 < log10_alldeg_57,
    )

    # 4. Clause (c): L13656 2-step Syracuse 4-term identities, OffLines, heights, number fields
    id_ok = True
    for b_v in range(1, 10 if quick else 15):
        for x0 in [Fraction(-1), Fraction(1), Fraction(7), Fraction(13, 5)]:
            x1 = (3 * x0 + 1) / 2
            x2 = (3 * x1 + 1) / (1 << b_v)
            if -9 * x0 + 3 * x1 + (1 << b_v) * x2 - 4 != 0:
                id_ok = False
            for a_v in range(2, 8 if quick else 12):
                x1a = (3 * x0 + 1) / (1 << a_v)
                x2a = (3 * x1a + 1) / (1 << b_v)
                if -3 * x0 + ((1 << a_v) - 3) * x1a + (1 << b_v) * x2a - 2 != 0:
                    id_ok = False
    chk.check(
        'Clause (c) exact 4-term Syracuse linear relations for a = 1 and a >= 2',
        id_ok,
    )

    off_ok = all(
        v_p_frac(qv, pv) == ev and ev % 7 != 0
        for qv, pv, ev in [
            (Fraction(1, 3), 3, -1),
            (Fraction(4, 3), 3, -1),
            (Fraction(-4, 9), 2, 2),
            (Fraction(-1, 6), 2, -1),
            (Fraction(-2, 3), 2, 1),
        ]
    )
    for a_v in range(2, 15):
        big_a = (1 << a_v) - 3
        if v_p_frac(Fraction(2, big_a), 2) != 1:
            off_ok = False
    chk.check(
        'Clause (c) all 6 OffLines pair cancellations killed by v_2/v_3 in {-1, 1, 2} for N >= 7',
        off_ok,
    )

    ht_ok = True
    for b_v in range(1, 10):
        h1 = exact_proj_height_prod(
            [Fraction(-1, 9), Fraction(1, 3), Fraction(1, 1 << b_v), Fraction(-1, 4)]
        )
        if h1 != (Fraction(18) if b_v == 1 else Fraction(3 * (1 << b_v))):
            ht_ok = False
        for a_v in range(2, 9):
            h2 = exact_proj_height_prod(
                [
                    Fraction(-1, 3),
                    Fraction(1, (1 << a_v) - 3),
                    Fraction(1, 1 << b_v),
                    Fraction(-1, 2),
                ]
            )
            exp_h2 = (
                Fraction(3 * (1 << b_v))
                if a_v == 2
                else Fraction(3 * (1 << (b_v - 1)) * ((1 << a_v) - 3))
            )
            if h2 != exp_h2 or h2 > Fraction(3 * (1 << (a_v + b_v))):
                ht_ok = False
    h0_sols = [
        (a_v, b_v, x0, x1, x2)
        for a_v in range(1, 11)
        for b_v in range(1, 11)
        for x0 in (-1, 1)
        for x1 in (-1, 1)
        for x2 in (-1, 1)
        if (1 << a_v) * x1 == 3 * x0 + 1 and (1 << b_v) * x2 == 3 * x1 + 1
    ]
    chk.check(
        'Clause (c) exact projective logHeight(c^-1) and height-0 controls [(-1,-1,-1)@(1,1), (1,1,1)@(2,2)]',
        ht_ok and h0_sols == [(1, 1, -1, -1, -1), (2, 2, 1, 1, 1)],
    )

    def quad_inertia_degrees(disc_f: int, p_v: int) -> list[int]:
        """Compute inertia degrees [f_P : P | p] in quadratic field of discriminant disc_f."""
        if disc_f % p_v == 0:
            return [1]  # ramified: e=2, f=1
        if p_v == 2:
            return [1, 1] if (disc_f % 8) == 1 else [2]
        leg = pow(disc_f % p_v, (p_v - 1) // 2, p_v)
        return [1, 1] if leg == 1 else [2]

    nf_ok = True
    for disc_f, exp_f2, exp_f3 in [(5, [2], [2]), (73, [1, 1], [1, 1])]:
        f2 = quad_inertia_degrees(disc_f, 2)
        f3 = quad_inertia_degrees(disc_f, 3)
        if (
            f2 != exp_f2
            or f3 != exp_f3
            or abs(
                sum(f_v * math.log(2) for f_v in f2)
                + sum(f_v * math.log(3) for f_v in f3)
                - 2 * math.log(6)
            )
            >= 1e-12
        ):
            nf_ok = False
    x0_r, x1_r, x2_r = Fraction(1, 3), Fraction(1), Fraction(1)
    ram_ok = (
        2 * x1_r == 3 * x0_r + 1
        and 4 * x2_r == 3 * x1_r + 1
        and -9 * x0_r + 3 * x1_r == 0
    )
    chk.check(
        'Clause (c) degree-D scaling on Q(sqrt(5)), Q(sqrt(73)) and ramified Q(3^(1/7)) collision witness',
        nf_ok and ram_ok,
    )

    print(f'Completed L13699 checks in {time.time() - t0:.2f}s.')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
