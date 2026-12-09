#!/usr/bin/env python3
"""Verification suite for L13690: Sub-exponential H1 tower growth and residence sandwich.

Verifies:
  1. Exact sharp constants at a_0 = 2/5 and a_0 = 541/1250 = 0.4328.
  2. Clause (a): non-consecutive anchor coarse-skip telescoping, prefix sums,
     exact v_2(P'_i) = S'_i, and summation-by-parts v_2 collapse on real orbits.
  3. Clause (b): Case-A bank/depth split and stretch closure, asymptotic L13653
     threshold scaling, convex potential Phi(y) = y ln y / ln ln y, Case-B
     adversarial recurrence, dual P(T) inversion, and exact delta closure.
  4. Clause (c) and controls: seed=47 running-orbit H_r^orb containment, 5x+1
     negative control, and log_depth_case boundary inside the sandwich.
"""

from __future__ import annotations

import sys
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256
LN2 = arb(2).log()
LN3 = arb(3).log()
ALPHA = LN3 / LN2


def log2_arb(val: arb) -> arb:
    """Return certified base-2 logarithm of positive ball val."""
    return val.log() / LN2


def ceil_arb(val: arb) -> int:
    """Return certified ceiling of ball val, raising if val straddles an integer."""
    res = val.ceil().unique_fmpz()
    if res is None:
        msg = f'ambiguous integer ceiling for {val}'
        raise ValueError(msg)
    return int(res)


def floor_arb(val: arb) -> int:
    """Return certified floor of ball val, raising if val straddles an integer."""
    res = val.floor().unique_fmpz()
    if res is None:
        msg = f'ambiguous integer floor for {val}'
        raise ValueError(msg)
    return int(res)


def log2_log2_b(r_dim: int, r_forms: int, deg: int, n_prec: int) -> arb:
    """Return certified log2(log2(B(r_dim, r_forms, deg, n_prec))) for L13653."""
    t_log = ((deg + 1) * (n_prec + 1)).bit_length()
    return (
        (3 * r_dim + 70) * log2_arb(arb(16 * (r_dim + r_forms + 1)))
        + 7 * log2_arb(arb(deg + 1))
        + 6 * log2_arb(arb(n_prec + 1))
        + 7 * log2_arb(arb(t_log))
    )


def ln_ln_b(r_dim: int, r_forms: int, deg: int, n_prec: int) -> arb:
    """Return certified ln(ln(B(r_dim, r_forms, deg, n_prec)))."""
    return log2_log2_b(r_dim, r_forms, deg, n_prec) * LN2 + LN2.log()


def shortcut_t(x_val: int) -> int:
    """Apply one shortcut Collatz step."""
    return x_val // 2 if x_val % 2 == 0 else (3 * x_val + 1) // 2


def v2(val: int) -> int:
    """Return 2-adic valuation of positive integer val."""
    return (val & -val).bit_length() - 1


def phi_pot(y_val: arb) -> arb:
    """Evaluate convex stopping-time potential Phi(y) = y ln y / ln ln y."""
    return y_val * y_val.log() / y_val.log().log()


def phi_prime(y_val: arb) -> arb:
    """Evaluate exact derivative Phi'(y)."""
    ly = y_val.log()
    lly = ly.log()
    return (ly / lly) * (1 + 1 / ly - 1 / (ly * lly))


def main(argv: list[str] | None = None) -> int:
    """Run the L13690 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13690: Sub-exponential H1 tower growth and L13633 residence sandwich.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    print(f'L13690 checks [{"quick" if quick else "full"}]')

    # 1. Exact sharp constants for a_0 = 2/5 and a_0 = 541/1250 = 0.4328
    lam_star = 1 / (1 - (arb(3) / 5) * ALPHA)
    big_lam_star = 1 + (ALPHA - 1) * lam_star
    c_sub = 3 * big_lam_star.log()
    inv_c = 1 / c_sub
    chk.check(
        'Clause (b): sharp constants at a_0=2/5 (Lam*<13, 3ln(Lam*)<7.68, dual>1/8, 3lam*<61.2)',
        bool(arb(20398796) / 10**6 < lam_star)
        and bool(lam_star < arb(20398797) / 10**6)
        and bool(arb(12932531) / 10**6 < big_lam_star)
        and bool(big_lam_star < arb(12932532) / 10**6)
        and bool(arb(7679237) / 10**6 < c_sub)
        and bool(c_sub < arb(7679238) / 10**6)
        and bool(arb(130221) / 10**6 < inv_c)
        and bool(inv_c < arb(130222) / 10**6)
        and bool(inv_c > arb(1) / 8)
        and bool(arb(61196389) / 10**6 < 3 * lam_star)
        and bool(3 * lam_star < arb(61196390) / 10**6),
    )

    a0 = Fraction(541, 1250)
    a0_arb = arb(541) / 1250
    lam_a0 = 1 / (1 - ALPHA * (1 - a0_arb))
    big_lam_a0 = 1 + (ALPHA - 1) * lam_a0
    c_a0 = 3 * big_lam_a0.log()
    gamma_a0 = (1 - a0) / a0
    q_coeff_a0 = 3 - 2 * gamma_a0
    chk.check(
        'Clause (c): tightened constants at a_0=541/1250 and two-sided sandwich endpoints',
        bool(arb(9900081) / 10**6 < lam_a0)
        and bool(lam_a0 < arb(9900082) / 10**6)
        and bool(arb(6791176) / 10**6 < big_lam_a0)
        and bool(big_lam_a0 < arb(6791177) / 10**6)
        and bool(arb(5746872) / 10**6 < c_a0)
        and bool(c_a0 < arb(5746873) / 10**6)
        and Fraction(1310536, 10**6) < gamma_a0 < Fraction(1310537, 10**6)
        and Fraction(378927, 10**6) < q_coeff_a0 < Fraction(378928, 10**6)
        and Fraction(10000, 4999) > Fraction(20004, 10000)
        and Fraction(10000, 5711) > Fraction(1751006, 10**6),
    )

    # 2. Clause (a): non-consecutive coarse-skip telescoping and prefix sums on real orbits
    seeds = (
        (27, 31, 47, 97, 703)
        if quick
        else (27, 31, 41, 47, 55, 63, 71, 97, 127, 255, 703, 871)
    )
    coarse_ok = True
    tested_windows = 0
    for seed in seeds:
        xs = [seed]
        while xs[-1] != 1 and len(xs) < 400:
            xs.append(shortcut_t(xs[-1]))
        anchors: list[tuple[int, int, int]] = []
        for t_idx, xv in enumerate(xs[:-2]):
            if xv % 2 == 1 and (t_idx == 0 or xs[t_idx - 1] % 2 == 0):
                d_val = v2(xv + 1)
                if t_idx + d_val < len(xs):
                    anchors.append((t_idx, d_val, (xv + 1) >> d_val))
        if len(anchors) < 7:
            continue
        sub = [anchors[0], anchors[2], anchors[4], anchors[6]]
        k_len = len(sub) - 1
        k_prime: list[int] = []
        d_prime: list[int] = []
        a_prime: list[int] = []
        for q_idx in range(k_len):
            c0, d0, m0 = sub[q_idx]
            c1, d1, m1 = sub[q_idx + 1]
            e0 = c0 + d0
            g_q = c1 - e0
            k_q = g_q + d1
            o_cnt = 0
            a_val = 0
            for s_idx in range(g_q):
                if xs[e0 + s_idx] % 2 == 1:
                    o_cnt += 1
                    a_val = 3 * a_val
                else:
                    a_val = a_val + (1 << s_idx)
            if (1 << k_q) * m1 != (3 ** (d0 + o_cnt)) * m0 + a_val:
                coarse_ok = False
            if a_val % 2 != 1 or a_val <= 0 or a_val > (3**g_q):
                coarse_ok = False
            k_prime.append(k_q)
            d_prime.append(d0 + o_cnt)
            a_prime.append(a_val)
        fine_k_sum = sum(
            (anchors[idx + 1][0] - (anchors[idx][0] + anchors[idx][1]))
            + anchors[idx + 1][1]
            for idx in range(6)
        )
        if sum(k_prime) != fine_k_sum:
            coarse_ok = False
        d_tot = sum(d_prime)
        s_pref = [0]
        for k_q in k_prime:
            s_pref.append(s_pref[-1] + k_q)
        d_ge = [sum(d_prime[i:]) for i in range(k_len + 1)]
        z_vec = [(3**d_tot) * sub[0][2]]
        for i in range(k_len):
            z_vec.append((1 << s_pref[i]) * (3 ** d_ge[i + 1]) * a_prime[i])
        psum = 0
        for i in range(k_len + 1):
            psum += z_vec[i]
            expected = (1 << s_pref[i]) * (3 ** d_ge[i]) * sub[i][2]
            if psum != expected or v2(psum) != s_pref[i]:
                coarse_ok = False
        y_vec = [z_vec[1], -z_vec[0], 0, 0]
        if sum(y_vec[i] * z_vec[i] for i in range(k_len + 1)) != 0:
            coarse_ok = False
        i_star = next(i for i in range(k_len) if y_vec[i] != y_vec[i + 1])
        if v2(abs(y_vec[i_star] - y_vec[i_star + 1])) < k_prime[i_star]:
            coarse_ok = False
        tested_windows += 1

    chk.check(
        f'Clause (a): non-consecutive coarse-skip telescoping and v_2 collapse ({tested_windows} windows)',
        coarse_ok and tested_windows >= (4 if quick else 10),
    )

    # 3. Clause (b): Case-A bank/depth split, stretch closure, and height ratio
    eps = arb(1) / 100
    delta0 = arb(1) / 10**6
    theta0 = arb(3) / 5 + delta0
    theta = arb(3) / 5 + 2 * delta0
    lam = lam_star + eps
    gam = eps
    mu = 1 - 1 / lam - ALPHA * theta
    c_gl = ALPHA + ALPHA / gam + 1 / lam
    n_win = ceil_arb(c_gl / mu)
    delta1 = delta0 / ((arb(2) / 5) * (1 / lam + 1 / gam))
    case_a_ok = bool(mu > 0) and bool(arb(1) / (n_win + 1) < mu / c_gl)
    for frac_d in (
        Fraction(0),
        Fraction(1, 100),
        Fraction(1, 4),
        Fraction(1, 2),
        Fraction(99, 100),
        Fraction(1),
    ):
        h_val = arb(1000)
        d_val = (arb(frac_d.numerator) / frac_d.denominator) * h_val
        n_min = (lam * (h_val - d_val)).max(gam * d_val)
        if not bool(h_val <= (1 / lam + 1 / gam) * n_min):
            case_a_ok = False
        if not bool(theta0 * n_min + (arb(2) / 5) * delta1 * h_val <= theta * n_min):
            case_a_ok = False
        if frac_d == 0:
            if not bool(lam * h_val >= gam * 0):
                case_a_ok = False
        elif not bool(
            h_val + (ALPHA - 1) * (n_min + d_val) <= (1 + (ALPHA - 1) * lam) * h_val
        ):
            case_a_ok = False
    chk.check(
        'Clause (b): Case-A bank/depth split, coarse-stretch closure, and height ratio <= Lambda',
        case_a_ok,
    )

    # 4. Clause (b): asymptotic scaling of ln ln B(k+1, k+2, 1, n_win) vs ln ln H
    scale_ok = True
    for eps_fr, l2_int in (
        (Fraction(1, 2), 10**6),
        (Fraction(1, 5), 10**12),
        (Fraction(1, 20), 10**50),
        (Fraction(1, 100), 10**250),
    ):
        eps_s = arb(eps_fr.numerator) / eps_fr.denominator
        l2_val = arb(l2_int)
        ln_l2 = l2_val.log()
        ln_k = ln_l2 - (3 + eps_s).log() - ln_l2.log()
        k_approx = l2_val / ((3 + eps_s) * ln_l2)
        llb_ub = (3 * k_approx + 73) * (ln_k + arb(33).log()) + 200
        target_ub = ((3 + eps_s / 2) / (3 + eps_s)) * l2_val
        if not bool(llb_ub <= target_ub):
            scale_ok = False
        if l2_int == 10**6:
            k_int = floor_arb(l2_val / ((3 + eps_s) * ln_l2))
            if not bool(ln_ln_b(k_int + 1, k_int + 2, 1, n_win) <= target_ub):
                scale_ok = False
    chk.check(
        'Clause (b): asymptotic L13653 threshold ln ln B(k+1,k+2,1,n_win) <= ((3+eps/2)/(3+eps)) ln ln H',
        scale_ok,
    )

    # 5. Clause (b): convexity of Phi(y) = y ln y / ln ln y
    phi_ok = True
    ln_big_lam = big_lam_star.log()
    for y_val in (arb(2).exp().exp(), arb(10**4), arb(10**6), arb(10**9), arb(10**12)):
        u_val = y_val.log()
        v_val = u_val.log()
        y_phi_dd = (1 / v_val) * (
            1 - 1 / v_val - 1 / (u_val * v_val) + 2 / (u_val * v_val * v_val)
        )
        if not (bool(phi_prime(y_val) > 0) and bool(y_phi_dd > 0)):
            phi_ok = False
        if bool(y_val <= arb(10**9)):
            d_phi = phi_pot(y_val + ln_big_lam) - phi_pot(y_val)
            if not bool(d_phi < ln_big_lam * phi_prime(y_val + ln_big_lam)):
                phi_ok = False
    if not bool(3 * (1 / (2 - ALPHA)).log() > arb(26) / 10):
        phi_ok = False
    chk.check(
        'Clause (b): convex Lyapunov potential Phi(y) (Phi_dd > 0 for y >= e^(e^2))',
        phi_ok,
    )

    # 6. Clause (b): Case-B adversarial recurrence propagation
    case_b_ok = True
    for k_big in (3, 5, 8):
        c_m = arb(10)
        h0 = arb(10**6)
        delta_m = 500
        h_curr = h0
        prev_big = True
        big_used = 0
        for step in range(delta_m):
            if step % 2 == 0 and big_used < k_big - 1:
                h_curr = 16 * h_curr
                big_used += 1
                prev_big = True
            else:
                if prev_big:
                    h_curr = ALPHA * h_curr + (ALPHA - 1) * c_m
                else:
                    h_curr = h_curr + 2 * (ALPHA - 1) * c_m
                prev_big = False
        bound = (arb(16) ** (k_big - 1)) * (ALPHA**k_big) * (h0 + 2 * delta_m * c_m)
        if not bool(h_curr <= bound):
            case_b_ok = False
    chk.check(
        'Clause (b): Case-B adversarial recurrence bound h_s <= 16^(k-1) alpha^k (H_0 + 2 Delta C)',
        case_b_ok,
    )

    # 7. Clause (b2)-(b3): inversion of Phi(y) <= C*r and dual P(T) lower bound
    inv_ok = True
    eps_test = arb(1) / 20
    for ln_r_int, ln_t_int in (
        (5000, 10**20),
        (10**5, 10**40),
        (10**9, 10**80),
        (10**15, 10**160),
    ):
        ln_r = arb(ln_r_int)
        ln_t = arb(ln_t_int)
        ln2_r = ln_r.log()
        ln3_r = ln2_r.log()
        ln_y = ln_r + ln3_r - ln2_r + (c_sub + eps_test).log()
        ln2_y = ln_y.log()
        if not bool(((c_sub + eps_test) / c_sub) * (ln2_r / ln_r) * (ln_y / ln2_y) > 1):
            inv_ok = False
        ln2_t = ln_t.log()
        ln3_t = ln2_t.log()
        ln_r0 = ((1 - eps_test) / c_sub).log() + ln2_t + ln3_t - ln3_t.log()
        ln2_r0 = ln_r0.log()
        if not bool((1 - eps_test) * (ln2_t / ln3_t) * (ln2_r0 / ln_r0) < 1):
            inv_ok = False
    chk.check(
        'Clause (b2)-(b3): asymptotic inversion of Phi(y) <= C*r and dual pd-anchor count P(T)',
        inv_ok,
    )

    # 8. Clause (b4) delta closure and Clause (c) seed=47 H_r^orb containment
    b4_ok = True
    for a0_fr in (
        Fraction(2, 5),
        Fraction(541, 1250),
        Fraction(1, 2),
        Fraction(31, 50),
    ):
        a0_t = arb(a0_fr.numerator) / a0_fr.denominator
        lam_t = 1 / (1 - ALPHA * (1 - a0_t))
        for eps_fr in (
            Fraction(1, 10000),
            Fraction(1, 100),
            Fraction(1, 10),
            Fraction(1, 2),
            Fraction(99, 100),
        ):
            eps_t = arb(eps_fr.numerator) / eps_fr.denominator
            delta_t = eps_t / (3 * lam_t)
            if not bool((lam_t + delta_t / 2) * (3 + 2 * delta_t) < 3 * lam_t + eps_t):
                b4_ok = False
    xs47 = [47]
    while xs47[-1] != 1 and len(xs47) < 200:
        xs47.append(shortcut_t(xs47[-1]))
    anc47 = [
        (t_idx, v2(xv + 1))
        for t_idx, xv in enumerate(xs47[:-1])
        if xv % 2 == 1 and (t_idx == 0 or xs47[t_idx - 1] % 2 == 0)
    ]
    r_test = 8
    c_end = anc47[r_test][0]
    h_anc_max = log2_arb(arb(max(xs47[c_s] + 1 for c_s, _ in anc47[: r_test + 1])))
    h_orb_end = log2_arb(arb(max(x + 1 for x in xs47[: c_end + 1])))
    hop_bound_ok = True
    for s_idx in range(r_test):
        c_s, d_s = anc47[s_idx]
        c_next, d_next = anc47[s_idx + 1]
        g_s = c_next - (c_s + d_s)
        hop_ub_frac = Fraction(xs47[c_s] + 1) * (Fraction(3, 2) ** (d_s + g_s))
        if not (
            2 * g_s < 3 * d_next
            and all(
                Fraction(xs47[t] + 1) <= hop_ub_frac for t in range(c_s, c_next + 1)
            )
        ):
            hop_bound_ok = False
    # Verify Clause (c) envelope h_t < ((5*alpha - 3)/2) * max_{s <= r} h_{c_s} and
    # sign guard 0 < eps < beta^(-1) (reversing for eps > beta^(-1) when c_r > r).
    env_factor = (5 * ALPHA - 3) / 2
    sign_guard_ok = True
    log2_r = log2_arb(arb(r_test))
    log2_cend = log2_arb(arb(c_end))
    for inv_beta in (arb(10000) / 5711, arb(10000) / 4999):
        eps_good = inv_beta - arb(1) / 10
        eps_bad = inv_beta + arb(1) / 10
        if not (
            bool((inv_beta - eps_good) * log2_r < (inv_beta - eps_good) * log2_cend)
            and bool((inv_beta - eps_bad) * log2_r > (inv_beta - eps_bad) * log2_cend)
        ):
            sign_guard_ok = False
    c_env_ok = (
        hop_bound_ok
        and sign_guard_ok
        and c_end > r_test
        and bool(env_factor < arb(5) / 2)
        and bool(h_orb_end < env_factor * h_anc_max)
    )
    chk.check(
        f'Clause (b4) & (c): delta=eps/(3*lam*) closure, seed=47 Clause (c) envelope (c_{r_test}={c_end}), & eps<1/beta sign guard',
        b4_ok and c_env_ok,
    )

    # 9. Controls: 5x+1 negative control and log_depth_case inside two-sided sandwich
    ldc_ok = True
    for r_val in (10**3, 10**6, 10**9):
        h_ldc = arb(r_val)
        lo = (arb(10000) / 4999) * log2_arb(h_ldc)
        hi_log = c_a0 * h_ldc * h_ldc.log().log() / h_ldc.log()
        if not (bool(lo < h_ldc) and bool(h_ldc.log() < hi_log)):
            ldc_ok = False
    chk.check(
        'Controls: 5x+1 fails toll-margin positivity and log_depth_case sits inside sandwich',
        bool(1 - (arb(3) / 5) * log2_arb(arb(5)) < 0) and ldc_ok,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
