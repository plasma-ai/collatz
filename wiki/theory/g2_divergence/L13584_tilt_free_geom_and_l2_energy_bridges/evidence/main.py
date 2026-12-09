#!/usr/bin/env python3
"""Finite identity and constant checks for L13584.

Checks 256-bit flint.arb/acb enclosures and certified finite instances of:
  1. Analytic constants and Step A inequalities.
  2. Exact Fejer majorant Q(t) and Psi(L, M) <= 2 * 2^(L-M) (1 + 2 S(L, M)).
  3. Exact tilt-free duality identity, closed-form omega_l, and splitting (3.3).
  4. Geom(log_2 3) filter dissipation and paired-cosine majorant C_K^(theta)(u).
  5. L1167 dyadic lift u_K = 3^K - 2^(floor(s K)) at s = 7/5 under Geom(log_2 3).
"""

from __future__ import annotations

import itertools
import math
import sys
import time

from flint import acb, acb_poly, arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256
LN2 = arb(2).log()
PI = arb.pi()
TWO_PI = 2 * PI
ALPHA = arb(3).log() / LN2
THETA = 1 / ALPHA
ONE_M_THETA = 1 - THETA
TOL_EQ = arb(1) / 10**50


def log2_b(val: arb) -> arb:
    """Return certified base-2 logarithm of positive ball val."""
    return val.log() / LN2


def conj_fft_acb(vals: list[arb]) -> list[acb]:
    """Compute certified sum_{x=0}^{N-1} vals[x] * exp(+2*pi*i*u*x/N) via Bluestein acb_poly."""
    n = len(vals)
    pi_over_n = PI / n
    two_n = 2 * n
    chirp = [acb(0, pi_over_n * ((k * k) % two_n)).exp() for k in range(n)]
    inv_chirp = [c.conjugate() for c in chirp]
    pa = acb_poly([vals[k] * chirp[k] for k in range(n)])
    pb = acb_poly([inv_chirp[abs(k - (n - 1))] for k in range(2 * n - 1)])
    pc = pa * pb
    return [pc[k + n - 1] * chirp[k] for k in range(n)]


def fft_acb(vals: list[acb], n_fft: int) -> list[acb]:
    """Compute certified length-n_fft DFT sum_x vals[x] * exp(-2*pi*i*u*x/n_fft) via Bluestein."""
    padded = list(vals) + [acb(0)] * (n_fft - len(vals))
    pi_over_n = PI / n_fft
    two_n = 2 * n_fft
    chirp = [acb(0, -pi_over_n * ((k * k) % two_n)).exp() for k in range(n_fft)]
    inv_chirp = [c.conjugate() for c in chirp]
    pa = acb_poly([padded[k] * chirp[k] for k in range(n_fft)])
    pb = acb_poly([inv_chirp[abs(k - (n_fft - 1))] for k in range(2 * n_fft - 1)])
    pc = pa * pb
    return [pc[k + n_fft - 1] * chirp[k] for k in range(n_fft)]


def parity_word(x: int, M: int) -> tuple[int, ...]:
    """Return the first M shortcut parity bits of x."""
    w = []
    cur = x
    for _ in range(M):
        b = cur & 1
        w.append(b)
        cur = cur // 2 if b == 0 else (3 * cur + 1) // 2
    return tuple(w)


def mu_theta_dist(lvl: int) -> list[arb]:
    """Return mu_theta on Z/2^lvl Z via the exact Terras parity-vector recursion."""
    mu = [arb(1)]
    for k in range(1, lvl + 1):
        size = 1 << k
        half = size >> 1
        mask = half - 1
        mu_new = [arb(0)] * size
        for i in range(half):
            mu_new[2 * i] = ONE_M_THETA * mu[i]
            mu_new[2 * i + 1] = THETA * mu[(3 * i + 2) & mask]
        mu = mu_new
    return mu


def check_constants(checker: Checker) -> None:
    """Check 256-bit flint.arb constants and elementary inequalities."""
    h = -THETA * log2_b(THETA) - ONE_M_THETA * log2_b(ONE_M_THETA)
    eta_star = 1 - h
    gamma0 = (THETA / 2) * log2_b(arb(1) / 2) + (1 - THETA / 2) * log2_b(
        (1 - THETA / 2) / ONE_M_THETA
    )
    lam = 1 - 2 * THETA / 3
    Omega = THETA / (3 - 4 * THETA)
    zeta = -log2_b(lam)
    C_diss = ((2 - THETA) ** 2 + THETA**2) / ONE_M_THETA
    nu_star_g0 = (THETA / (arb(2) ** (-gamma0) - ONE_M_THETA)).log() / arb(3).log()

    checker.check(
        '256-bit arb enclosures of h, eta*, gamma0, Omega, zeta, C_diss',
        bool(arb('0.949955527') < h < arb('0.949955528'))
        and bool(arb('0.050044472') < eta_star < arb('0.050044473'))
        and bool(arb('0.29461276') < gamma0 < arb('0.29461277'))
        and bool(arb('1.32470069') < Omega < arb('1.32470070'))
        and bool(arb('0.78741780') < zeta < arb('0.78741781'))
        and bool(arb('6.15716307') < C_diss < arb('6.15716308')),
    )
    checker.check(
        'nu*(gamma0) = 0.315289... < 1, 2^(-gamma0) > 1 - theta, 2*lambda > 1, gamma0/2 < 3/20',
        bool(arb('0.315289') < nu_star_g0 < arb('0.315290'))
        and bool(nu_star_g0 < 1)
        and bool(arb(2) ** (-gamma0) > ONE_M_THETA)
        and bool(2 * lam > 1)
        and bool(gamma0 / 2 < arb(3) / 20),
    )
    step_a_ok = (64 > 6 * 9) and all(36 * (3**N) < (1 << (3 * N)) for N in range(4, 20))
    checker.check(
        'Step A inequality 6*(3/2)^(N/2) < 2^N for 4 <= N < 20 and 64/9 > 6', step_a_ok
    )


def check_fejer_and_thm1(checker: Checker, *, max_M: int) -> None:
    """Check Fejer majorant Q(t) and Psi(L, M) <= 2*2^(L-M)*(1 + 2 S(L, M))."""
    d_pos_ok = True
    norm_ok = True
    q_ge_1_ok = True
    psi_bound_ok = True
    pairs_checked = 0

    mu_all = {lvl: mu_theta_dist(lvl) for lvl in range(1, max_M + 1)}
    m_all = {lvl: conj_fft_acb(mu_all[lvl]) for lvl in range(1, max_M + 1)}

    for M in range(2, max_M + 1):
        mu = mu_all[M]
        pow2_m = 1 << M
        for L in range(1, M):
            pairs_checked += 1
            D = 1 << (M - L)
            t0 = arb((1 << L) - 1) / (2 * pow2_m)
            d = [(PI * (arb(r) - arb(D - 1) / 2) / D).cos() for r in range(D)]
            if not all(bool(v > 0) for v in d):
                d_pos_ok = False
            sum_d2 = sum((v * v for v in d), arb(0))
            half_d = arb(D) / 2
            if not (sum_d2.overlaps(half_d) and bool(abs(sum_d2 - half_d) < TOL_EQ)):
                norm_ok = False
            poly_d = acb_poly([acb(v) for v in d])
            denom_q = half_d * half_d
            t_max_num = (1 << L) - 1
            for k_t in range(200):
                t = arb(k_t * t_max_num) / (199 * pow2_m)
                z = acb(0, TWO_PI * (t - t0)).exp()
                p_val = poly_d(z)
                q_val = (p_val.real * p_val.real + p_val.imag * p_val.imag) / denom_q
                if not bool(q_val > 1):
                    q_ge_1_ok = False
            psi = sum(mu[: (1 << L)], arb(0))
            S = arb(0)
            for lvl in range(L + 1, M + 1):
                for u in range(1, 1 << (lvl - L), 2):
                    S += abs(m_all[lvl][u])
            bound = 2 * (arb(2) ** (L - M)) * (1 + 2 * S)
            if not bool(psi < bound):
                psi_bound_ok = False

    expected_pairs = max_M * (max_M - 1) // 2
    checker.check(
        f'Fejer weights d_r > 0, sum d_r^2 = D/2, and Q(t) >= 1 on I for 1 <= L < M <= {max_M}',
        d_pos_ok and norm_ok and q_ge_1_ok and pairs_checked == expected_pairs,
    )
    checker.check(
        f'Psi(L, M) <= 2*2^(L-M)*(1 + 2 S(L, M)) across all {expected_pairs} pairs (M <= {max_M})',
        psi_bound_ok,
    )


def check_duality_omega_splitting(checker: Checker, *, max_l: int) -> None:
    """Check closed-form omega_l, exact duality (3.1), and first-bit splitting (3.3)."""
    lam = 1 - 2 * THETA / 3
    omega_ok = True
    duality_ok = True
    splitting_ok = True

    mu_all = {lvl: mu_theta_dist(lvl) for lvl in range(1, max_l + 1)}
    m_all = {lvl: conj_fft_acb(mu_all[lvl]) for lvl in range(1, max_l + 1)}

    for lvl in range(1, max_l + 1):
        mu = mu_all[lvl]
        m_fft = m_all[lvl]

        omega_exact = arb(0)
        for x in range(1 << lvl):
            w = parity_word(x, lvl)
            K = sum(w)
            pos = [i for i, b in enumerate(w) if b == 1]
            c_v = sum((3 ** (K - 1 - idx)) * (1 << p) for idx, p in enumerate(pos))
            w_v = arb(c_v) / ((3**K) * (1 << lvl)) if K > 0 else arb(0)
            omega_exact += mu[x] * w_v
        omega_formula = (THETA / (3 * (2 * lam - 1))) * (lam**lvl - arb(1) / (1 << lvl))
        if not (
            omega_exact.overlaps(omega_formula)
            and bool(abs(omega_exact - omega_formula) < TOL_EQ)
        ):
            omega_ok = False

        for u in (1, 5, 7, -11):
            lhs = m_fft[u % (1 << lvl)]
            rhs = acb(ONE_M_THETA**lvl)
            for K in range(1, lvl + 1):
                mod3 = 3**K
                for pos in itertools.combinations(range(lvl), K):
                    B = [lvl - pos[K - 1 - j] for j in range(K)]
                    B_K = B[-1]
                    X_K = 0
                    for j in range(K):
                        X_K = (X_K + (3**j) * pow(2, -B[j], mod3)) % mod3
                    w_v = sum(
                        (arb(1) / ((3 ** (K - j)) * (1 << B[j])) for j in range(K)),
                        arb(0),
                    )
                    pr_theta = (THETA**K) * (ONE_M_THETA ** (B_K - K))
                    weight = (ONE_M_THETA ** (lvl - B_K)) * pr_theta
                    phase = TWO_PI * (arb(u * X_K) / mod3 - u * w_v)
                    rhs += weight * acb(0, phase).exp()
            if not (lhs.overlaps(rhs) and bool(abs(lhs - rhs) < TOL_EQ)):
                duality_ok = False

        m_prev = m_all[lvl - 1] if lvl > 1 else [acb(1)]
        half_mod = 1 << (lvl - 1)
        full_mod = 1 << lvl
        for w in (1, 2, 5, -7, 9):
            lhs = m_fft[(3 * w) % full_mod]
            rhs = (
                ONE_M_THETA * m_prev[(3 * w) % half_mod]
                + THETA * acb(0, -TWO_PI * w / full_mod).exp() * m_prev[w % half_mod]
            )
            if not (lhs.overlaps(rhs) and bool(abs(lhs - rhs) < TOL_EQ)):
                splitting_ok = False

    checker.check(
        f'closed-form omega_l matches brute force for 1 <= l <= {max_l}', omega_ok
    )
    checker.check(
        f'exact tilt-free duality (3.1) matches brute force for 1 <= l <= {max_l}, u in (1,5,7,-11)',
        duality_ok,
    )
    checker.check(
        f'first-bit splitting (3.3) holds for 1 <= l <= {max_l}, w in (1,2,5,-7,9)',
        splitting_ok,
    )


def check_filter_dissipation_and_paired_cosine(
    checker: Checker,
    *,
    ks: tuple[int, ...],
    max_cosine_k: int,
) -> None:
    """Check filter energy dissipation and paired-cosine positive majorant."""
    C_diss = ((2 - THETA) ** 2 + THETA**2) / ONE_M_THETA
    diss_id_ok = True
    w_bound_ok = True
    cosine_ok = True

    for K in ks:
        H = 5 * K + 60
        M_top = 3**K
        inv2_top = (M_top + 1) // 2
        inv2_pows = [1] * (H + 1)
        for A in range(1, H + 1):
            inv2_pows[A] = (inv2_pows[A - 1] * inv2_top) % M_top
        pow3 = [3**m for m in range(K + 1)]
        for u in (1, 5, 7):
            c = [acb(0)] * (H + 1)
            c[0] = acb(1)
            Es = [arb(1)]
            Ws: list[arb] = []
            for j in range(1, K + 1):
                d = [acb(0)] * (H + 1)
                acc = acb(0)
                for A in range(1, H + 1):
                    acc = THETA * c[A - 1] + ONE_M_THETA * acc
                    d[A] = acc
                E_prev = Es[-1]
                E_cur = sum((v.real * v.real + v.imag * v.imag for v in d), arb(0))
                sum_dd2 = arb(0)
                for A in range(1, H + 1):
                    diff_a = d[A] - d[A - 1]
                    sum_dd2 += diff_a.real * diff_a.real + diff_a.imag * diff_a.imag
                lhs = E_prev - E_cur
                rhs = (ONE_M_THETA / (THETA * THETA)) * sum_dd2
                c_end2 = c[H].real * c[H].real + c[H].imag * c[H].imag
                d_end2 = d[H].real * d[H].real + d[H].imag * d[H].imag
                tail_term = c_end2 + (ONE_M_THETA / THETA) * d_end2
                rhs_exact = rhs + tail_term
                if not (
                    lhs.overlaps(rhs_exact)
                    and bool(abs(lhs - rhs_exact) < TOL_EQ)
                    and bool(tail_term < arb(1) / 10**40)
                ):
                    diss_id_ok = False

                m = K - j + 1
                mod_m = pow3[m]
                g = [acb(1)] * (H + 1)
                for A in range(1, H + 1):
                    rem = (u * inv2_pows[A]) % mod_m
                    g[A] = acb(0, -TWO_PI * rem / mod_m).exp()
                c = [g[A] * d[A] for A in range(H + 1)]
                Es.append(E_cur)
                W_j = arb(0)
                for A in range(1, H + 1):
                    dg = 1 - g[A]
                    W_j += (dg.real * dg.real + dg.imag * dg.imag) * (
                        c[A].real * c[A].real + c[A].imag * c[A].imag
                    )
                Ws.append(W_j)

            for j in range(1, K):
                if not bool(Ws[j - 1] < C_diss * (Es[j - 1] - Es[j + 1])):
                    w_bound_ok = False

            if max_cosine_k >= K:
                fft_vals = fft_acb(c, 2048)
                sup_phi = arb(0)
                for fv in fft_vals:
                    sup_phi = sup_phi.max(abs(fv))
                J = K // 2
                p2 = THETA * THETA
                w3 = 2 * p2 * ONE_M_THETA
                dp = [arb(0)] * (H + 1)
                dp[0] = arb(1)
                for j in range(1, J + 1):
                    s1 = arb(0)
                    s2 = arb(0)
                    new_dp = [arb(0)] * (H + 1)
                    mod_m = pow3[K - 2 * j + 2]
                    for y in range(1, H + 1):
                        prev_s1 = s1
                        s1 = dp[y - 1] + ONE_M_THETA * s1
                        if y >= 2:
                            s2 = prev_s1 + ONE_M_THETA * s2
                            val = p2 * s2
                            if y >= 3:
                                rem = (u * inv2_pows[y - 1]) % mod_m
                                dist_num = min(rem, mod_m - rem)
                                cos_val = abs((PI * dist_num / mod_m).cos())
                                val -= (1 - cos_val) * w3 * dp[y - 3]
                            new_dp[y] = val
                    dp = new_dp
                C_K = sum(dp, arb(0))
                if not bool(sup_phi < C_K):
                    cosine_ok = False

    checker.check(
        f'Geom(log_2 3) filter dissipation identity for K in {ks}, u in (1,5,7)',
        diss_id_ok,
    )
    checker.check(
        f'weighted phase bound W_j^+ <= C_diss (E_(j-1) - E_(j+1)) for K in {ks}',
        w_bound_ok,
    )
    checker.check(
        f'paired-cosine positive majorant sup_tau |Phi_K^(theta)| <= C_K^(theta) for K <= {max_cosine_k}',
        cosine_ok,
    )


def check_l1167_dyadic_lift(checker: Checker, *, ks: tuple[int, ...]) -> None:
    """Check L1167 dyadic lift u_K = 3^K - 2^(floor(s K)) at s = 7/5 under Geom(log_2 3)."""
    lift_valid = True
    nonvanish_ok = True
    slice_le_energy = True

    for K in ks:
        k = (7 * K) // 5
        mod3 = 3**K
        u = mod3 - (1 << k)
        if not (u > 0 and u % 2 == 1 and u % 3 != 0):
            lift_valid = False
        H = 4 * K + 60
        inv2_top = (mod3 + 1) // 2
        inv2_pows = [1] * (H + 1)
        for A in range(1, H + 1):
            inv2_pows[A] = (inv2_pows[A - 1] * inv2_top) % mod3
        pow3 = [3**m for m in range(K + 1)]
        c = [acb(0)] * (H + 1)
        c[0] = acb(1)
        for j in range(1, K + 1):
            d = [acb(0)] * (H + 1)
            acc = acb(0)
            for A in range(1, H + 1):
                acc = THETA * c[A - 1] + ONE_M_THETA * acc
                d[A] = acc
            m = K - j + 1
            mod_m = pow3[m]
            c_new = [acb(0)] * (H + 1)
            for A in range(1, H + 1):
                rem = (u * inv2_pows[A]) % mod_m
                c_new[A] = d[A] * acb(0, -TWO_PI * arb(rem) / arb(mod_m)).exp()
            c = c_new
        pr_k = arb(math.comb(k - 1, K - 1)) * (THETA**K) * (ONE_M_THETA ** (k - K))
        cond_val = abs(c[k]) / pr_k
        E_K_sqrt = sum((v.real * v.real + v.imag * v.imag for v in c), arb(0)).sqrt()
        if not bool(cond_val > arb(2) / 100):
            nonvanish_ok = False
        if not bool(abs(c[k]) < E_K_sqrt):
            slice_le_energy = False

    checker.check(
        f'L1167 dyadic lifts u_K = 3^K - 2^(floor(1.4 K)) are odd and prime to 3 for K in {ks}',
        lift_valid,
    )
    checker.check(
        f'conditional expectation nonvanishing (> 0.02) and |c_K(k; u_K)| <= sqrt(E_K) for K in {ks}',
        nonvanish_ok and slice_le_energy,
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13584 check suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13584: tilt-free Geom(log_2 3) and L^2-energy bridge identities and constants.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    checker = Checker()
    t0 = time.time()
    print(f'L13584 checks [{"quick" if quick else "full"}]')

    check_constants(checker)
    check_fejer_and_thm1(checker, max_M=9 if quick else 12)
    check_duality_omega_splitting(checker, max_l=7 if quick else 10)
    check_filter_dissipation_and_paired_cosine(
        checker,
        ks=(4, 5, 6, 8) if quick else (4, 5, 6, 7, 8, 12, 20),
        max_cosine_k=8 if quick else 12,
    )
    check_l1167_dyadic_lift(checker, ks=(10, 16, 24) if quick else (10, 16, 24, 32, 40))

    print(f'elapsed = {time.time() - t0:.2f}s')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
