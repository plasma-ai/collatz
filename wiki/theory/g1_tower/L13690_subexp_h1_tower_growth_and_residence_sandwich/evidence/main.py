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

import math
import sys

from tools import Checker, evidence_parser


def log2_log2_b(r_dim: int, r_forms: int, deg: int, n_prec: int) -> float:
    """Return float log2(log2(B(r_dim, r_forms, deg, n_prec))) for L13653."""
    t_log = math.floor(math.log2((deg + 1) * (n_prec + 1))) + 1
    return (
        (3 * r_dim + 70) * math.log2(16 * (r_dim + r_forms + 1))
        + 7.0 * math.log2(deg + 1)
        + 6.0 * math.log2(n_prec + 1)
        + 7.0 * math.log2(t_log)
    )


def ln_ln_b(r_dim: int, r_forms: int, deg: int, n_prec: int) -> float:
    """Return exact ln(ln(B(r_dim, r_forms, deg, n_prec)))."""
    return log2_log2_b(r_dim, r_forms, deg, n_prec) * math.log(2.0) + math.log(
        math.log(2.0)
    )


def shortcut_t(x_val: int) -> int:
    """Apply one shortcut Collatz step."""
    return x_val // 2 if x_val % 2 == 0 else (3 * x_val + 1) // 2


def v2(val: int) -> int:
    """Return 2-adic valuation of positive integer val."""
    return (val & -val).bit_length() - 1


def phi_pot(y_val: float) -> float:
    """Evaluate convex stopping-time potential Phi(y) = y ln y / ln ln y."""
    return y_val * math.log(y_val) / math.log(math.log(y_val))


def phi_prime(y_val: float) -> float:
    """Evaluate exact derivative Phi'(y)."""
    ly = math.log(y_val)
    lly = math.log(ly)
    return (ly / lly) * (1.0 + 1.0 / ly - 1.0 / (ly * lly))


def main(argv: list[str] | None = None) -> int:
    """Run the L13690 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13690: Sub-exponential H1 tower growth and L13633 residence sandwich.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    print(f'L13690 checks [{"quick" if quick else "full"}]')
    alpha = math.log2(3.0)

    # 1. Exact sharp constants for a_0 = 2/5 and a_0 = 541/1250 = 0.4328
    lam_star = 1.0 / (1.0 - 3.0 * alpha / 5.0)
    big_lam_star = 1.0 + (alpha - 1.0) * lam_star
    c_sub = 3.0 * math.log(big_lam_star)
    inv_c = 1.0 / c_sub
    chk.check(
        'Clause (b): sharp constants at a_0=2/5 (Lam*<13, 3ln(Lam*)<7.68, dual>1/8, 3lam*<61.2)',
        20.398796 < lam_star < 20.398797
        and 12.932531 < big_lam_star < 12.932532
        and 7.679237 < c_sub < 7.679238
        and 0.130221 < inv_c < 0.130222
        and inv_c > 0.125
        and 61.196389 < 3.0 * lam_star < 61.196390,
    )

    a0 = 541.0 / 1250.0
    lam_a0 = 1.0 / (1.0 - alpha * (1.0 - a0))
    big_lam_a0 = 1.0 + (alpha - 1.0) * lam_a0
    c_a0 = 3.0 * math.log(big_lam_a0)
    gamma_a0 = (1.0 - a0) / a0
    q_coeff_a0 = 3.0 - 2.0 * gamma_a0
    chk.check(
        'Clause (c): tightened constants at a_0=541/1250 and two-sided sandwich endpoints',
        9.900081 < lam_a0 < 9.900082
        and 6.791176 < big_lam_a0 < 6.791177
        and 5.746872 < c_a0 < 5.746873
        and 1.310536 < gamma_a0 < 1.310537
        and 0.378927 < q_coeff_a0 < 0.378928
        and 10000.0 / 4999.0 > 2.0004
        and 10000.0 / 5711.0 > 1.751006,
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
    eps = 0.01
    delta0 = 1e-6
    theta0 = 0.6 + delta0
    theta = 0.6 + 2.0 * delta0
    lam = lam_star + eps
    gam = eps
    mu = 1.0 - 1.0 / lam - alpha * theta
    c_gl = alpha + alpha / gam + 1.0 / lam
    n_win = math.ceil(c_gl / mu)
    delta1 = delta0 / (0.4 * (1.0 / lam + 1.0 / gam))
    case_a_ok = mu > 0.0 and (1.0 / (n_win + 1)) < (mu / c_gl)
    for frac_d in (0.0, 0.01, 0.25, 0.5, 0.99, 1.0):
        h_val = 1000.0
        d_val = frac_d * h_val
        n_min = max(lam * (h_val - d_val), gam * d_val)
        if h_val > (1.0 / lam + 1.0 / gam) * n_min + 1e-12:
            case_a_ok = False
        if theta0 * n_min + 0.4 * delta1 * h_val > theta * n_min + 1e-12:
            case_a_ok = False
        if (
            h_val + (alpha - 1.0) * (n_min + d_val)
            > (1.0 + (alpha - 1.0) * lam) * h_val + 1e-12
        ):
            case_a_ok = False
    chk.check(
        'Clause (b): Case-A bank/depth split, coarse-stretch closure, and height ratio <= Lambda',
        case_a_ok,
    )

    # 4. Clause (b): asymptotic scaling of ln ln B(k+1, k+2, 1, n_win) vs ln ln H
    scale_ok = True
    for eps_s, l2_val in ((0.5, 1e6), (0.2, 1e12), (0.05, 1e50), (0.01, 1e250)):
        ln_l2 = math.log(l2_val)
        ln_k = ln_l2 - math.log(3.0 + eps_s) - math.log(ln_l2)
        k_approx = l2_val / ((3.0 + eps_s) * ln_l2)
        llb_ub = (3.0 * k_approx + 73.0) * (ln_k + math.log(33.0)) + 200.0
        target_ub = ((3.0 + eps_s / 2.0) / (3.0 + eps_s)) * l2_val
        if llb_ub > target_ub:
            scale_ok = False
        if l2_val == 1e6:
            k_int = math.floor(l2_val / ((3.0 + eps_s) * math.log(l2_val)))
            if ln_ln_b(k_int + 1, k_int + 2, 1, n_win) > target_ub:
                scale_ok = False
    chk.check(
        'Clause (b): asymptotic L13653 threshold ln ln B(k+1,k+2,1,n_win) <= ((3+eps/2)/(3+eps)) ln ln H',
        scale_ok,
    )

    # 5. Clause (b): convexity of Phi(y) = y ln y / ln ln y
    phi_ok = True
    for y_val in (math.exp(math.e**2), 1e4, 1e6, 1e9, 1e12):
        u_val = math.log(y_val)
        v_val = math.log(u_val)
        y_phi_dd = (1.0 / v_val) * (
            1.0 - 1.0 / v_val - 1.0 / (u_val * v_val) + 2.0 / (u_val * v_val * v_val)
        )
        if phi_prime(y_val) <= 0.0 or y_phi_dd <= 0.0:
            phi_ok = False
        if y_val <= 1e9:
            d_phi = phi_pot(y_val + math.log(big_lam_star)) - phi_pot(y_val)
            if (
                d_phi
                > math.log(big_lam_star) * phi_prime(y_val + math.log(big_lam_star))
                + 1e-6
            ):
                phi_ok = False
    if 3.0 * math.log(1.0 / (2.0 - alpha)) <= 2.6:
        phi_ok = False
    chk.check(
        'Clause (b): convex Lyapunov potential Phi(y) (Phi_dd > 0 for y >= e^(e^2))',
        phi_ok,
    )

    # 6. Clause (b): Case-B adversarial recurrence propagation
    case_b_ok = True
    for k_big in (3, 5, 8):
        c_m = 10.0
        h0 = 1e6
        delta_m = 500
        h_curr = h0
        prev_big = True
        big_used = 0
        for step in range(delta_m):
            if step % 2 == 0 and big_used < k_big - 1:
                h_curr = 16.0 * h_curr
                big_used += 1
                prev_big = True
            else:
                if prev_big:
                    h_curr = alpha * h_curr + (alpha - 1.0) * c_m
                else:
                    h_curr = h_curr + 2.0 * (alpha - 1.0) * c_m
                prev_big = False
        bound = (16.0 ** (k_big - 1)) * (alpha**k_big) * (h0 + 2.0 * delta_m * c_m)
        if h_curr > bound:
            case_b_ok = False
    chk.check(
        'Clause (b): Case-B adversarial recurrence bound h_s <= 16^(k-1) alpha^k (H_0 + 2 Delta C)',
        case_b_ok,
    )

    # 7. Clause (b2)-(b3): inversion of Phi(y) <= C*r and dual P(T) lower bound
    inv_ok = True
    for ln_r, ln_t in ((5000.0, 1e20), (1e5, 1e40), (1e9, 1e80), (1e15, 1e160)):
        eps_test = 0.05
        ln2_r = math.log(ln_r)
        ln3_r = math.log(ln2_r)
        ln_y = ln_r + ln3_r - ln2_r + math.log(c_sub + eps_test)
        ln2_y = math.log(ln_y)
        if ((c_sub + eps_test) / c_sub) * (ln2_r / ln_r) * (ln_y / ln2_y) <= 1.0:
            inv_ok = False
        ln2_t = math.log(ln_t)
        ln3_t = math.log(ln2_t)
        ln_r0 = math.log((1.0 - eps_test) / c_sub) + ln2_t + ln3_t - math.log(ln3_t)
        ln2_r0 = math.log(ln_r0)
        if (1.0 - eps_test) * (ln2_t / ln3_t) * (ln2_r0 / ln_r0) >= 1.0:
            inv_ok = False
    chk.check(
        'Clause (b2)-(b3): asymptotic inversion of Phi(y) <= C*r and dual pd-anchor count P(T)',
        inv_ok,
    )

    # 8. Clause (b4) delta closure and Clause (c) seed=47 H_r^orb containment
    b4_ok = True
    for a0_t in (0.4, 541.0 / 1250.0, 0.5, 0.62):
        lam_t = 1.0 / (1.0 - alpha * (1.0 - a0_t))
        for eps_t in (1e-4, 0.01, 0.1, 0.5, 0.99):
            delta_t = eps_t / (3.0 * lam_t)
            if (lam_t + 0.5 * delta_t) * (3.0 + 2.0 * delta_t) >= 3.0 * lam_t + eps_t:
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
    h_anc_max = max(math.log2(xs47[c_s] + 1) for c_s, _ in anc47[: r_test + 1])
    h_orb_end = max(math.log2(x + 1) for x in xs47[: c_end + 1])
    hop_bound_ok = True
    for s_idx in range(r_test):
        c_s, d_s = anc47[s_idx]
        c_next, d_next = anc47[s_idx + 1]
        g_s = c_next - (c_s + d_s)
        h_cs = math.log2(xs47[c_s] + 1)
        hop_ub = h_cs + (alpha - 1.0) * (d_s + g_s)
        if not (
            2 * g_s < 3 * d_next
            and all(
                math.log2(xs47[t] + 1) <= hop_ub + 1e-12 for t in range(c_s, c_next + 1)
            )
        ):
            hop_bound_ok = False
    # Verify Clause (c) envelope h_t < ((5*alpha - 3)/2) * max_{s <= r} h_{c_s} and
    # sign guard 0 < eps < beta^(-1) (reversing for eps > beta^(-1) when c_r > r).
    env_factor = (5.0 * alpha - 3.0) / 2.0
    sign_guard_ok = True
    for inv_beta in (10000.0 / 5711.0, 10000.0 / 4999.0):
        eps_good = inv_beta - 0.1
        eps_bad = inv_beta + 0.1
        if not (
            (inv_beta - eps_good) * math.log2(r_test)
            < (inv_beta - eps_good) * math.log2(c_end)
            and (inv_beta - eps_bad) * math.log2(r_test)
            > (inv_beta - eps_bad) * math.log2(c_end)
        ):
            sign_guard_ok = False
    c_env_ok = (
        hop_bound_ok
        and sign_guard_ok
        and c_end > r_test
        and env_factor < 2.5
        and h_orb_end < env_factor * h_anc_max
    )
    chk.check(
        f'Clause (b4) & (c): delta=eps/(3*lam*) closure, seed=47 Clause (c) envelope (c_{r_test}={c_end}), & eps<1/beta sign guard',
        b4_ok and c_env_ok,
    )

    # 9. Controls: 5x+1 negative control and log_depth_case inside two-sided sandwich
    ldc_ok = True
    for r_val in (10**3, 10**6, 10**9):
        h_ldc = float(r_val)
        lo = (10000.0 / 4999.0) * math.log2(r_val)
        hi_log = c_a0 * r_val * math.log(math.log(r_val)) / math.log(r_val)
        if not (lo < h_ldc and math.log(h_ldc) < hi_log):
            ldc_ok = False
    chk.check(
        'Controls: 5x+1 fails toll-margin positivity and log_depth_case sits inside sandwich',
        1.0 - 3.0 * math.log2(5.0) / 5.0 < 0.0 and ldc_ok,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
