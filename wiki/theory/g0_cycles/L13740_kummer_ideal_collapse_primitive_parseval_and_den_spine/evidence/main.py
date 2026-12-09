#!/usr/bin/env python3
"""Exact integer, FLINT, and flint.arb verification suite for L13740.

Verifies:
  1. Clause (a) Kummer ideal collapse I = (F, beta) = (d, beta) and explicit
     187/5 witness pi = 1 + alpha^2 (K = 17, Nm(pi) = 5, f = beta/pi, exact
     FLINT HNF equality (2^s F, beta) = (d, beta) = (f) of index 1015513).
  2. Clause (b) 256-bit flint.arb entropy check 1 - h_2(1/theta) > 0.05004 >
     0.01477, derivative bound < 1/2, and exact small-cell Mobius/Parseval
     checks on (5, 3) and (10, 6).
  3. Clause (c) exact p-adic binomial valuation checks v_p(binom(x_i, j)) =
     -j v_p(q) - v_p(j!) and truncated formal recurrence verification on
     23/5, 187/5, 3811/29, and 177337/343.
  4. Clause (d) 120-digit flint.arb reduced-cell floors (semi(7+18) and
     semi(21+1)), certified 18000-bit 4748-term CF-8228 certificate, and all
     L328 / CF-8228 + L13505(b) linear, quadratic, and degree-4 DEN spine
     thresholds.
"""

from __future__ import annotations

import itertools
import math
import time
from fractions import Fraction

from flint import arb, ctx, fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser


def rho_word(word: str) -> int:
    """Compute cycle numerator rho(w) = sum_{w_j = 1} 3^(K - 1 - o_j) 2^j."""
    k_tot = word.count('1')
    acc = 0
    ones_seen = 0
    for idx, ch in enumerate(word):
        if ch == '1':
            acc += (3 ** (k_tot - 1 - ones_seen)) << idx
            ones_seen += 1
    return acc


def trace_cycle(start_num: int, denom: int) -> tuple[str, list[int]]:
    """Trace a positive rational 3x + 1 cycle and return (bits, odd_numerators)."""
    cur = start_num
    seen: dict[int, int] = {}
    bits: list[str] = []
    odds: list[int] = []
    step = 0
    while cur not in seen:
        seen[cur] = step
        if cur % 2 == 0:
            bits.append('0')
            cur //= 2
        else:
            bits.append('1')
            odds.append(cur)
            cur = (3 * cur + denom) // 2
        step += 1
    if seen[cur] != 0:
        msg = f'start {start_num}/{denom} did not close back to step 0'
        raise RuntimeError(msg)
    return ''.join(bits), odds


def vp_int(val: int, prime: int) -> int:
    """Return p-adic valuation of nonzero integer val."""
    m = abs(val)
    cnt = 0
    while m % prime == 0:
        m //= prime
        cnt += 1
    return cnt


def vp_frac(fr: Fraction, prime: int) -> int:
    """Return p-adic valuation of nonzero Fraction fr."""
    return vp_int(fr.numerator, prime) - vp_int(fr.denominator, prime)


def binom_frac(x_val: Fraction, j: int) -> Fraction:
    """Compute exact generalized binomial coefficient binom(x_val, j)."""
    res = Fraction(1, 1)
    for m in range(j):
        res *= (x_val - m) / (m + 1)
    return res


def poly_mul_trunc(a: list[Fraction], b: list[Fraction], deg: int) -> list[Fraction]:
    """Multiply truncated power series a, b up to degree deg."""
    out = [Fraction(0, 1)] * (deg + 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j in range(min(len(b), deg + 1 - i)):
            out[i + j] += ai * b[j]
    return out


def poly_pow_trunc(a: list[Fraction], exp: int, deg: int) -> list[Fraction]:
    """Raise truncated power series a to positive integer power exp up to degree deg."""
    res = [Fraction(1, 1)] + [Fraction(0, 1)] * deg
    base = a[: deg + 1]
    e = exp
    while e > 0:
        if e & 1:
            res = poly_mul_trunc(res, base, deg)
        e >>= 1
        if e > 0:
            base = poly_mul_trunc(base, base, deg)
    return res


def check_clause_a_kummer(chk: Checker) -> None:
    """Verify Kummer ideal collapse and the 187/5 witness pi = 1 + alpha^2."""
    n_len, k_wt = 27, 17
    d_full = (1 << n_len) - (3**k_wt)
    w187, odds187 = trace_cycle(187, 5)
    e_pos = [i for i, ch in enumerate(w187) if ch == '1']
    rho187 = rho_word(w187)
    d_gcd = math.gcd(d_full, rho187)
    q187 = d_full // d_gcd

    mod_poly = fmpz_poly([-2] + [0] * (k_wt - 1) + [1])
    beta_coeffs = [-3] + [0] * 9 + [2] + [0] * 6
    pi_coeffs = [1, 0, 1] + [0] * (k_wt - 3)
    f_coeffs = [1, 2, -1, -2, 1, 2, -1, -2, 1, 2, 1, -2, -1, 2, 1, -2, -1]

    def mul_mod_alpha(a_c: list[int], b_c: list[int]) -> list[int]:
        res = [0] * k_wt
        for i, ai in enumerate(a_c):
            for j, bj in enumerate(b_c):
                s = i + j
                if s < k_wt:
                    res[s] += ai * bj
                else:
                    res[s - k_wt] += 2 * ai * bj
        return res

    prod_pi_f = mul_mod_alpha(pi_coeffs, f_coeffs)
    nm_beta = abs(int(mod_poly.resultant(fmpz_poly(beta_coeffs))))
    nm_pi = abs(int(mod_poly.resultant(fmpz_poly(pi_coeffs))))
    nm_f = abs(int(mod_poly.resultant(fmpz_poly(f_coeffs))))

    # Evaluation map phi: (-5)*27 + 8*17 = 1 => a0 = 3^(-5) 2^8 mod D
    a0 = (pow(3, -5, d_full) * pow(2, 8, d_full)) % d_full
    phi_f = sum(c * pow(a0, j, d_full) for j, c in enumerate(f_coeffs)) % d_full
    phi_cap_f = (
        sum(pow(2, e_pos[i], d_full) * pow(3, -i, d_full) for i in range(k_wt)) % d_full
    )
    phi_cap_f_exp = (pow(3, 1 - k_wt, d_full) * rho187) % d_full

    # Exact FLINT HNF ideal check in Z[alpha]: (2^s F, beta) == (d, beta) == (f)
    exps_f = [k_wt * e_pos[i] - n_len * i for i in range(k_wt)]
    shift_m = max(0, (-min(exps_f) + k_wt - 1) // k_wt)
    cap_f_int = [0] * k_wt
    for e_val in exps_f:
        q_e, r_e = divmod(e_val + k_wt * shift_m, k_wt)
        cap_f_int[r_e] += 1 << q_e

    def mul_rows(c: list[int]) -> list[list[int]]:
        rows: list[list[int]] = []
        cur = c[:]
        for _ in range(k_wt):
            rows.append(cur[:])
            cur = [2 * cur[-1], *cur[:-1]]
        return rows

    def hnf_top(rows: list[list[int]]) -> list[list[int]]:
        mat = fmpz_mat(rows).hnf()
        return [[int(mat[i, j]) for j in range(k_wt)] for i in range(k_wt)]

    h_i = hnf_top(mul_rows(cap_f_int) + mul_rows(beta_coeffs))
    h_d = hnf_top(mul_rows([d_gcd] + [0] * (k_wt - 1)) + mul_rows(beta_coeffs))
    h_f = hnf_top(mul_rows(f_coeffs))
    idx_i = math.prod(h_i[i][i] for i in range(k_wt))

    chk.check(
        'Clause (a) 187/5 witness: Nm(pi)=5, pi*f=beta, Nm(f)=1015513=D/5, exact HNF I=(d,beta)=(f)',
        len(w187) == 27
        and len(odds187) == 17
        and d_full == 5077565
        and q187 == 5
        and d_gcd == 1015513
        and prod_pi_f == beta_coeffs
        and f_coeffs[0] == 1
        and nm_beta == d_full
        and nm_pi == 5
        and nm_f == d_gcd
        and pow(a0, k_wt, d_full) == 2
        and pow(a0, n_len, d_full) == 3
        and phi_f == d_gcd
        and phi_cap_f == phi_cap_f_exp
        and h_i == h_d
        and h_i == h_f
        and idx_i == d_gcd,
    )


def check_clause_b_parseval(chk: Checker) -> None:
    """Verify 256-bit flint.arb Parseval entropy constants and exact small-cell Mobius/Parseval."""
    ctx.prec = 256
    ln2 = arb(2).log()
    theta = arb(3).log() / ln2

    def h2_arb(p_val: arb) -> arb:
        return -(
            p_val * (p_val.log() / ln2)
            + (arb(1) - p_val) * ((arb(1) - p_val).log() / ln2)
        )

    exp_theta = arb(1) - h2_arb(arb(1) / theta)
    exp_47 = arb(1) - h2_arb(arb(4) / arb(7))
    deriv_ratio = -((theta - arb(1)).log() / ln2) / theta

    chk.check(
        'Clause (b3) 256-bit flint.arb: 1 - h_2(1/theta) > 0.05004 > 0.014772 > 1 - h_2(4/7) and deriv ratio < 1/2',
        bool(exp_theta > arb('0.050044'))
        and bool(exp_theta < arb('0.050045'))
        and bool(exp_47 > arb('0.014771'))
        and bool(exp_47 < arb('0.014772'))
        and bool(exp_theta > arb('0.05004') > exp_47)
        and bool(deriv_ratio < arb(1) / arb(2)),
    )

    # Exact small-cell check on (5, 3) and (10, 6) (cofactor-5 repetitions vanish from primitive count)
    def cell_counts(nn: int, kk: int) -> tuple[int, int, int, int, int]:
        dd = (1 << nn) - (3**kk)
        n_prim = 0
        h_all = 0
        h_prim = 0
        c5_prim = 0
        for ones in itertools.combinations(range(nn), kk):
            arr = ['0'] * nn
            for idx in ones:
                arr[idx] = '1'
            w_s = ''.join(arr)
            r_val = rho_word(w_s)
            is_p = all(w_s[s:] + w_s[:s] != w_s for s in range(1, nn))
            if is_p:
                n_prim += 1
            if r_val % dd == 0:
                h_all += 1
                if is_p:
                    h_prim += 1
            if dd % 5 == 0 and r_val % (dd // 5) == 0 and is_p:
                c5_prim += 1
        return dd, n_prim, h_all, h_prim, c5_prim

    d5, np5, h5, hp5, c5_5 = cell_counts(5, 3)
    d10, np10, h10, hp10, c5_10 = cell_counts(10, 6)
    # Exact Parseval L2^2 = D / N_p^2 * sum_r count(r)^2 >= D / N_p on (10, 6)
    rem_counts: dict[int, int] = {}
    for ones in itertools.combinations(range(10), 6):
        arr = ['0'] * 10
        for idx in ones:
            arr[idx] = '1'
        w_s = ''.join(arr)
        if all(w_s[s:] + w_s[:s] != w_s for s in range(1, 10)):
            rem = rho_word(w_s) % d10
            rem_counts[rem] = rem_counts.get(rem, 0) + 1
    diag_pairs = sum(v * v for v in rem_counts.values())
    l2_sq_minus_1 = Fraction(d10 * diag_pairs, np10 * np10) - 1
    floor_10 = Fraction(d10, np10) - 1

    chk.check(
        'Clause (b2)-(b3) small-cell check on (5, 3) and (10, 6): Mobius H_p = 0, c_p(Delta/5) drops 10 -> 0, Parseval >= D/N_p - 1',
        d5 == 5
        and np5 == 10
        and h5 == 0
        and hp5 == 0
        and c5_5 == 10
        and d10 == 295
        and np10 == 200
        and h10 == 0
        and hp10 == 0
        and hp10 == h10 - h5
        and c5_10 == 0
        and l2_sq_minus_1 >= floor_10 > 0,
    )


def check_clause_c_binomial_germs(chk: Checker, quick: bool) -> None:
    """Verify exact p-adic binomial valuations and recurrence on 23/5, 187/5, 3811/29, 177337/343."""
    controls = [
        ('23/5', 23, 5, 5, 5, 3),
        ('187/5', 187, 5, 5, 27, 17),
        ('3811/29', 3811, 29, 29, 65, 41),
        ('177337/343', 177337, 343, 7, 149, 94),
    ]
    all_ok = True
    deg_rec = 6 if quick else 10
    for _lbl, a0, q_val, p_val, exp_n, exp_k in controls:
        bits, odds = trace_cycle(a0, q_val)
        if len(bits) != exp_n or len(odds) != exp_k:
            all_ok = False
        if any(math.gcd(a_i, q_val) != 1 for a_i in odds):
            all_ok = False

        # Compute first halving exponent e_0 and check recurrence G_1^(2^e_0) == (1+z) G_0^3 up to z^deg_rec
        pos = [i for i, ch in enumerate(bits) if ch == '1']
        e0 = (pos[1] - pos[0]) if len(pos) > 1 else len(bits)
        x0 = Fraction(odds[0], q_val)
        x1 = Fraction(odds[1 % len(odds)], q_val)
        if (1 << e0) * x1 != 3 * x0 + 1:
            all_ok = False
        g0 = [binom_frac(x0, j) for j in range(deg_rec + 1)]
        g1 = [binom_frac(x1, j) for j in range(deg_rec + 1)]
        lhs = poly_pow_trunc(g1, 1 << e0, deg_rec)
        g0_cubed = poly_pow_trunc(g0, 3, deg_rec)
        rhs = poly_mul_trunc([Fraction(1, 1), Fraction(1, 1)], g0_cubed, deg_rec)
        if lhs != rhs:
            all_ok = False

        # Check exact p-adic valuation formula on x_0 for j = 0..25 (and all odd states j = 0..8 in full mode)
        e_p = vp_int(q_val, p_val)
        for j in range(26):
            if vp_frac(binom_frac(x0, j), p_val) != -j * e_p - vp_int(
                math.factorial(j), p_val
            ):
                all_ok = False
        if not quick:
            for a_i in odds:
                xi = Fraction(a_i, q_val)
                for j in range(9):
                    if vp_frac(binom_frac(xi, j), p_val) != -j * e_p - vp_int(
                        math.factorial(j), p_val
                    ):
                        all_ok = False

    chk.check(
        'Clause (c) exact p-adic binomial valuations and formal recurrence on 23/5, 187/5, 3811/29, 177337/343',
        all_ok,
    )


def check_clause_d_den_spine(chk: Checker) -> None:
    """Certify reduced-cell floors, 4748-term CF-8228 bound, and all 120-digit DEN spine thresholds."""
    ctx.dps = 120
    ln2 = arb(2).log()
    theta = arb(3).log() / ln2

    # 1. Certify all upper convergents and semiconvergents through semi(21+1)
    a_cf: list[int] = []
    cur = theta
    for _ in range(25):
        ai = int(cur.floor().unique_fmpz())
        a_cf.append(ai)
        cur = arb(1) / (cur - ai)
    p_cf, q_cf = [0, 1], [1, 0]
    for ai in a_cf:
        p_cf.append(ai * p_cf[-1] + p_cf[-2])
        q_cf.append(ai * q_cf[-1] + q_cf[-2])
    p_conv, q_conv = p_cf[2:], q_cf[2:]

    uppers: list[tuple[str, int, int]] = [('conv(1)', p_conv[1], q_conv[1])]
    for m in range(1, 12):
        for t in range(1, a_cf[2 * m + 1] + 1):
            pp = p_conv[2 * m - 1] + t * p_conv[2 * m]
            qq = q_conv[2 * m - 1] + t * q_conv[2 * m]
            lbl = (
                f'conv({2 * m + 1})'
                if t == a_cf[2 * m + 1]
                else f'semi({2 * m - 1}+{t})'
            )
            uppers.append((lbl, pp, qq))

    def x_ub(pp: int, qq: int) -> arb:
        return arb(qq) / (arb(3) * (arb(pp) - arb(qq) * theta) * ln2)

    first_above_24 = next(
        (lbl, pp, qq) for lbl, pp, qq in uppers if bool(x_ub(pp, qq) > arb(2) ** 24)
    )
    first_above_68 = next(
        (lbl, pp, qq) for lbl, pp, qq in uppers if bool(x_ub(pp, qq) > arb(2) ** 68)
    )
    first_above_71 = next(
        (lbl, pp, qq) for lbl, pp, qq in uppers if bool(x_ub(pp, qq) > arb(2) ** 71)
    )

    idx_24 = uppers.index(first_above_24)
    idx_68 = uppers.index(first_above_68)
    prev_24_ok = all(bool(x_ub(pp, qq) < arb(2) ** 24) for _, pp, qq in uppers[:idx_24])
    prev_68_ok = all(bool(x_ub(pp, qq) < arb(2) ** 68) for _, pp, qq in uppers[:idx_68])

    chk.check(
        'Clause (d) 120-digit reduced-cell floors: semi(7+18) = (19457, 12276) for 2^24, semi(21+1) = (114208327604, 72057431991) for 2^68 and 2^71',
        first_above_24 == ('semi(7+18)', 19457, 12276)
        and first_above_68 == ('semi(21+1)', 114208327604, 72057431991)
        and first_above_71 == ('semi(21+1)', 114208327604, 72057431991)
        and prev_24_ok
        and prev_68_ok,
    )

    # 2. Certified 18000-bit flint.arb CF-8228 certificate through q_4747 > 2^8192
    ctx.prec = 18000
    theta_hi = arb(3).log() / arb(2).log()
    q_prev, q_curr = 1, 0
    cur_hi = theta_hi
    a_all: list[int] = []
    limit_q = 1 << 8192
    while q_curr <= limit_q:
        ai = int(cur_hi.floor().unique_fmpz())
        a_all.append(ai)
        q_prev, q_curr = q_curr, ai * q_curr + q_prev
        cur_hi = arb(1) / (cur_hi - ai)
    max_a = max(a_all[1:])
    chk.check(
        f'Clause (d) certified 18000-bit CF-8228: {len(a_all)} terms (a_0..a_{len(a_all) - 1}), q_prev <= 2^8192 < q_curr, max a_r = {max_a}',
        len(a_all) == 4748 and q_prev <= limit_q < q_curr and max_a == 8228,
    )

    # 3. Verify all 120-digit DEN spine thresholds, monotonicity, and upgrade ratios
    ctx.dps = 120
    ln2 = arb(2).log()
    theta = arb(3).log() / ln2

    def b_l328(p_val: arb, eta_m: arb) -> arb:
        return (
            (arb(720) * eta_m).log() / ln2
            + p_val.log() / ln2
            + (arb(133) / arb(10)) * ((p_val / theta).log() / ln2)
        )

    def b_cf(p_val: arb, eta_m: arb) -> arb:
        return (arb(16460) * eta_m / theta).log() / ln2 + arb(2) * (p_val.log() / ln2)

    p_unc = arb(19457)
    eta_unc = arb('0.99254')
    bu_328 = b_l328(p_unc, eta_unc)
    bu_cf = b_cf(p_unc, eta_unc)

    p_h68 = arb(114208327604)
    eta_h68 = arb('0.15091')
    bh_328 = b_l328(p_h68, eta_h68)
    bh_cf = b_cf(p_h68, eta_h68)

    eta_h71 = arb('0.13363')
    bh71_328 = b_l328(p_h68, eta_h71)
    bh71_cf = b_cf(p_h68, eta_h71)

    # Classic (301994, 190537) minimum at eta < 1/4
    eta_cl = arb(301994) - arb(190537) * theta
    g_cl = int((arb(1) / (arb(4) * eta_cl)).floor().unique_fmpz())
    classic_min = arb(301994) / ((arb(2) * arb(g_cl) * arb(301994)).log() / ln2)

    # Large-k transition check at k = 2^8192 for L13505(b)
    p_big = (arb(2) ** 8192) * theta
    b_big = (
        (arb(2) ** 54 * ln2 * eta_unc).log() / ln2
        + p_big.log() / ln2
        + (arb(25) / arb(6)) * ((p_big / theta).log() / ln2)
    )

    mono_ok = (
        bool(bu_328 > arb(4) * (arb(143) / arb(10)) / ln2)
        and bool(bh_328 > arb(4) * (arb(143) / arb(10)) / ln2)
        and bool(bu_cf > arb(8) / ln2)
        and bool(bh_cf > arb(8) / ln2)
        and bool(b_big > arb(4) * (arb(31) / arb(6)) / ln2)
        and bool(p_big / (b_big**4) > arb(10) ** 2000)
    )

    unc_ok = (
        bool(p_unc / bu_328 > arb('95.19'))
        and bool(p_unc / (bu_328**2) > arb('0.465'))
        and bool(p_unc / (bu_328**4) > arb('1.11e-5'))
        and bool(p_unc / bu_cf > arb('465.1'))
        and bool(p_unc / (bu_cf**2) > arb('11.12'))
        and bool(p_unc / (bu_cf**4) > arb('6.35e-3'))
    )

    h68_ok = (
        bool(p_h68 / bh_328 > arb('2.1828e8'))
        and bool(p_h68 / (bh_328**2) > arb('4.172e5'))
        and bool(p_h68 / (bh_328**4) > arb('1.524'))
        and bool(p_h68 / bh_cf > arb('1.3583e9'))
        and bool(p_h68 / (bh_cf**2) > arb('1.6155e7'))
        and bool(p_h68 / (bh_cf**4) > arb('2285.2'))
        and bool(classic_min > arb('7445.363351'))
        and bool(classic_min < arb('7445.363352'))
        and bool((p_h68 / bh_328) / classic_min > arb(29318))
        and bool((p_h68 / bh_328) / arb(2500) > arb(87314))
    )

    h71_ok = bool(p_h68 / bh71_328 > arb('2.1835e8')) and bool(
        p_h68 / bh71_cf > arb('1.3611e9')
    )

    chk.check(
        'Clause (d) 120-digit DEN spine monotonicity, all unconditional/(H68)/(H71) thresholds, and > 29318x / > 87314x upgrade ratios',
        mono_ok and unc_ok and h68_ok and h71_ok,
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13740 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13740: Kummer ideal collapse, primitive Parseval floor, binomial germ degree, and DEN acceptance spine.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13740 checks [{"quick" if quick else "full"}]')

    check_clause_a_kummer(chk)
    check_clause_b_parseval(chk)
    check_clause_c_binomial_germs(chk, quick=quick)
    check_clause_d_den_spine(chk)

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
