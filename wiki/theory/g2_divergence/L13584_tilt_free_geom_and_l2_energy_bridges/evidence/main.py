#!/usr/bin/env python3
"""Finite identity and constant checks for L13584.

Checks 50-digit mpmath constants and float64/complex128 finite instances of:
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

import mpmath as mp
import numpy as np

from tools import Checker, evidence_parser

mp.mp.dps = 50
ALPHA = mp.log(3, 2)
THETA = 1 / ALPHA
ONE_M_THETA = 1 - THETA
THETA_F = float(THETA)
OMT_F = float(ONE_M_THETA)


def parity_word(x: int, M: int) -> tuple[int, ...]:
    """Return the first M shortcut parity bits of x."""
    w = []
    cur = x
    for _ in range(M):
        b = cur & 1
        w.append(b)
        cur = cur // 2 if b == 0 else (3 * cur + 1) // 2
    return tuple(w)


def mu_theta_dist(lvl: int) -> np.ndarray:
    """Return mu_theta on Z/2^lvl Z via the exact Terras parity-vector recursion."""
    mu = np.array([1.0], dtype=np.float64)
    for k in range(1, lvl + 1):
        size = 1 << k
        half = size >> 1
        mu_new = np.empty(size, dtype=np.float64)
        mu_new[0::2] = OMT_F * mu
        idx = (3 * np.arange(half, dtype=np.int64) + 2) & (half - 1)
        mu_new[1::2] = THETA_F * mu[idx]
        mu = mu_new
    return mu


def check_constants(checker: Checker) -> None:
    """Check 50-digit mpmath constants and elementary inequalities."""
    h = -THETA * mp.log(THETA, 2) - ONE_M_THETA * mp.log(ONE_M_THETA, 2)
    eta_star = 1 - h
    gamma0 = (THETA / 2) * mp.log(mp.mpf(1) / 2, 2) + (1 - THETA / 2) * mp.log(
        (1 - THETA / 2) / ONE_M_THETA, 2
    )
    lam = 1 - 2 * THETA / 3
    Omega = THETA / (3 - 4 * THETA)
    zeta = -mp.log(lam, 2)
    C_diss = ((2 - THETA) ** 2 + THETA**2) / ONE_M_THETA
    nu_star_g0 = mp.log(THETA / (mp.power(2, -gamma0) - ONE_M_THETA), 3)

    checker.check(
        '50-digit enclosures of h, eta*, gamma0, Omega, zeta, C_diss',
        mp.mpf('0.949955527') < h < mp.mpf('0.949955528')
        and mp.mpf('0.050044472') < eta_star < mp.mpf('0.050044473')
        and mp.mpf('0.29461276') < gamma0 < mp.mpf('0.29461277')
        and mp.mpf('1.32470069') < Omega < mp.mpf('1.32470070')
        and mp.mpf('0.78741780') < zeta < mp.mpf('0.78741781')
        and mp.mpf('6.15716307') < C_diss < mp.mpf('6.15716308'),
    )
    checker.check(
        'nu*(gamma0) = 0.315289... < 1, 2^(-gamma0) > 1 - theta, 2*lambda > 1, gamma0/2 < 3/20',
        mp.mpf('0.315289') < nu_star_g0 < mp.mpf('0.315290')
        and nu_star_g0 < 1
        and mp.power(2, -gamma0) > ONE_M_THETA
        and 2 * lam > 1
        and gamma0 / 2 < mp.mpf(3) / 20,
    )
    step_a_ok = (64 > 6 * 9) and all(
        6 * (mp.mpf(3) / 2) ** (mp.mpf(N) / 2) < mp.power(2, N) for N in range(4, 20)
    )
    checker.check('Step A inequality 6*(3/2)^(N/2) < 2^N for 4 <= N < 20 and 64/9 > 6', step_a_ok)


def check_fejer_and_thm1(checker: Checker, *, max_M: int) -> None:
    """Check Fejer majorant Q(t) and Psi(L, M) <= 2*2^(L-M)*(1 + 2 S(L, M))."""
    d_pos_ok = True
    norm_ok = True
    q_ge_1_ok = True
    psi_bound_ok = True
    pairs_checked = 0

    for M in range(2, max_M + 1):
        mu = mu_theta_dist(M)
        m_all = {lvl: np.conj(np.fft.fft(mu_theta_dist(lvl))) for lvl in range(1, M + 1)}
        for L in range(1, M):
            pairs_checked += 1
            D = 1 << (M - L)
            t0 = ((1 << L) - 1) / (2.0 * (1 << M))
            r = np.arange(D, dtype=np.float64)
            d = np.cos(math.pi * (r - (D - 1) / 2.0) / D)
            if not bool(np.all(d > 0)):
                d_pos_ok = False
            if abs(float(np.sum(d**2)) - D / 2.0) >= 1e-12:
                norm_ok = False
            ts = np.linspace(0.0, ((1 << L) - 1) / float(1 << M), 200)
            for t in ts:
                P = np.sum(d * np.exp(2j * math.pi * r * (t - t0)))
                Q = (abs(P) ** 2) / ((D / 2.0) ** 2)
                if Q < 1.0 - 1e-11:
                    q_ge_1_ok = False
            psi = float(np.sum(mu[: (1 << L)]))
            S = 0.0
            for lvl in range(L + 1, M + 1):
                for u in range(1, 1 << (lvl - L), 2):
                    S += float(abs(m_all[lvl][u]))
            bound = 2.0 * (2.0 ** (L - M)) * (1.0 + 2.0 * S)
            if psi > bound + 1e-12:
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
    lam = 1.0 - 2.0 * THETA_F / 3.0
    omega_ok = True
    duality_ok = True
    splitting_ok = True

    for lvl in range(1, max_l + 1):
        mu = mu_theta_dist(lvl)
        m_fft = np.conj(np.fft.fft(mu))

        omega_exact = 0.0
        for x in range(1 << lvl):
            w = parity_word(x, lvl)
            K = sum(w)
            pos = [i for i, b in enumerate(w) if b == 1]
            c_v = sum((3 ** (K - 1 - idx)) * (1 << p) for idx, p in enumerate(pos))
            w_v = c_v / ((3**K) * (1 << lvl)) if K > 0 else 0.0
            omega_exact += mu[x] * w_v
        omega_formula = (THETA_F / (3.0 * (2.0 * lam - 1.0))) * (lam**lvl - 2.0 ** (-lvl))
        if abs(omega_exact - omega_formula) >= 1e-13:
            omega_ok = False

        for u in (1, 5, 7, -11):
            lhs = m_fft[u % (1 << lvl)]
            rhs = OMT_F**lvl + 0.0j
            for K in range(1, lvl + 1):
                mod3 = 3**K
                for pos in itertools.combinations(range(lvl), K):
                    B = [lvl - pos[K - 1 - j] for j in range(K)]
                    B_K = B[-1]
                    X_K = 0
                    for j in range(K):
                        X_K = (X_K + (3**j) * pow(2, -B[j], mod3)) % mod3
                    w_v = sum((3.0 ** (j - K)) * (2.0 ** (-B[j])) for j in range(K))
                    pr_theta = (THETA_F**K) * (OMT_F ** (B_K - K))
                    weight = (OMT_F ** (lvl - B_K)) * pr_theta
                    rhs += weight * np.exp(2j * math.pi * (u * X_K / mod3 - u * w_v))
            if abs(lhs - rhs) >= 1e-11:
                duality_ok = False

        mu_prev = mu_theta_dist(lvl - 1) if lvl > 1 else np.array([1.0])
        m_prev = np.conj(np.fft.fft(mu_prev))
        for w in (1, 2, 5, -7, 9):
            lhs = m_fft[(3 * w) % (1 << lvl)]
            rhs = OMT_F * m_prev[(3 * w) % (1 << (lvl - 1))] + THETA_F * np.exp(
                -2j * math.pi * w / (1 << lvl)
            ) * m_prev[w % (1 << (lvl - 1))]
            if abs(lhs - rhs) >= 1e-12:
                splitting_ok = False

    checker.check(f'closed-form omega_l matches brute force for 1 <= l <= {max_l}', omega_ok)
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
    C_diss = ((2.0 - THETA_F) ** 2 + THETA_F**2) / OMT_F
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
            c = np.zeros(H + 1, dtype=np.complex128)
            c[0] = 1.0
            Es = [1.0]
            Ws = []
            for j in range(1, K + 1):
                d = np.zeros(H + 1, dtype=np.complex128)
                acc = 0.0 + 0.0j
                for A in range(1, H + 1):
                    acc = THETA_F * c[A - 1] + OMT_F * acc
                    d[A] = acc
                E_prev = Es[-1]
                E_cur = float(np.sum(np.abs(d) ** 2))
                Dd = np.diff(d)
                lhs = E_prev - E_cur
                rhs = (OMT_F / (THETA_F**2)) * float(np.sum(np.abs(Dd) ** 2))
                if abs(lhs - rhs) >= 1e-11:
                    diss_id_ok = False

                m = K - j + 1
                mod_m = pow3[m]
                g = np.ones(H + 1, dtype=np.complex128)
                for A in range(1, H + 1):
                    frac = ((u * inv2_pows[A]) % mod_m) / float(mod_m)
                    g[A] = np.exp(-2j * math.pi * frac)
                c = g * d
                Es.append(E_cur)
                W_j = float(np.sum((np.abs(1.0 - g[1:]) ** 2) * (np.abs(c[1:]) ** 2)))
                Ws.append(W_j)

            for j in range(1, K):
                if Ws[j - 1] > C_diss * (Es[j - 1] - Es[j + 1]) + 1e-11:
                    w_bound_ok = False

            if max_cosine_k >= K:
                fft_vals = np.fft.fft(c, n=2048)
                sup_phi = float(np.max(np.abs(fft_vals)))
                J = K // 2
                p2 = THETA_F * THETA_F
                w3 = 2.0 * p2 * OMT_F
                dp = np.zeros(H + 1, dtype=np.float64)
                dp[0] = 1.0
                for j in range(1, J + 1):
                    s1 = 0.0
                    s2 = 0.0
                    new_dp = np.zeros(H + 1, dtype=np.float64)
                    mod_m = pow3[K - 2 * j + 2]
                    for y in range(1, H + 1):
                        prev_s1 = s1
                        s1 = dp[y - 1] + OMT_F * s1
                        if y >= 2:
                            s2 = prev_s1 + OMT_F * s2
                            val = p2 * s2
                            if y >= 3:
                                frac = ((u * inv2_pows[y - 1]) % mod_m) / float(mod_m)
                                dist = frac if frac <= 0.5 else (1.0 - frac)
                                val -= (1.0 - abs(math.cos(math.pi * dist))) * w3 * dp[y - 3]
                            new_dp[y] = val
                    dp = new_dp
                C_K = float(np.sum(dp))
                if sup_phi > C_K + 1e-11:
                    cosine_ok = False

    checker.check(f'Geom(log_2 3) filter dissipation identity for K in {ks}, u in (1,5,7)', diss_id_ok)
    checker.check(f'weighted phase bound W_j^+ <= C_diss (E_(j-1) - E_(j+1)) for K in {ks}', w_bound_ok)
    checker.check(
        f'paired-cosine positive majorant sup_tau |Phi_K^(theta)| <= C_K^(theta) for K <= {max_cosine_k}',
        cosine_ok,
    )


def check_l1167_dyadic_lift(checker: Checker, *, ks: tuple[int, ...]) -> None:
    """Check L1167 dyadic lift u_K = 3^K - 2^(floor(s K)) at s = 7/5 under Geom(log_2 3)."""
    s = 1.40
    lift_valid = True
    nonvanish_ok = True
    slice_le_energy = True

    for K in ks:
        k = int(s * K)
        mod3 = 3**K
        u = mod3 - (1 << k)
        if not (u > 0 and u % 2 == 1 and u % 3 != 0):
            lift_valid = False
        H = int(4 * K + 60)
        inv2_top = (mod3 + 1) // 2
        inv2_pows = [1] * (H + 1)
        for A in range(1, H + 1):
            inv2_pows[A] = (inv2_pows[A - 1] * inv2_top) % mod3
        pow3 = [3**m for m in range(K + 1)]
        c = np.zeros(H + 1, dtype=np.complex128)
        c[0] = 1.0
        for j in range(1, K + 1):
            d = np.zeros(H + 1, dtype=np.complex128)
            acc = 0.0 + 0.0j
            for A in range(1, H + 1):
                acc = THETA_F * c[A - 1] + OMT_F * acc
                d[A] = acc
            m = K - j + 1
            mod_m = pow3[m]
            bits = mod_m.bit_length()
            sh = max(0, bits - 53)
            denom = float(mod_m >> sh) if sh > 0 else float(mod_m)
            phases = np.empty(H + 1, dtype=np.float64)
            phases[0] = 0.0
            for A in range(1, H + 1):
                rem = (u * inv2_pows[A]) % mod_m
                frac = (rem >> sh) / denom if sh > 0 else rem / denom
                phases[A] = -2.0 * math.pi * frac
            c = d * np.exp(1j * phases)
        pr_k = math.comb(k - 1, K - 1) * (THETA_F**K) * (OMT_F ** (k - K))
        cond_val = abs(c[k]) / pr_k if pr_k > 0 else 0.0
        E_K_sqrt = math.sqrt(float(np.sum(np.abs(c) ** 2)))
        if cond_val <= 0.02:
            nonvanish_ok = False
        if abs(c[k]) > E_K_sqrt + 1e-12:
            slice_le_energy = False

    checker.check(f'L1167 dyadic lifts u_K = 3^K - 2^(floor(1.4 K)) are odd and prime to 3 for K in {ks}', lift_valid)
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
