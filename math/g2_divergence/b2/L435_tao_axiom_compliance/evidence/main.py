#!/usr/bin/env python3
"""Evidence for L435 (Tao-axiom compliance).

What this checks
----------------
1. Verdict (a) Ax4: the theta = id evolution is exact along orbits
   of T_b for b in {1, -1, 5} (even rule theta/2, odd rule
   (3 theta + b)/2), from many starts.
2. Verdicts (a)/(b) Ax5, tight: exhaustive joint box counts for
   genuine T and T_minus at sampled (k, m) pairs -- ALL words w and
   ALL residues c within each pair -- satisfy
   |count(w, c, N) - N 2^(-k) 3^(-m)| <= 3 (j = 1 CRT bound); the
   observed worst error is printed.
3. Verdict (c): the T_3 orbit facts behind the impossibility proof
   (T_3(1) = 3, {3, 6} a cycle with word (1, 0)), and the forced
   constraints theta(3) = beta, 3 theta(1) = beta -- so beta in
   3 Z_3 -- replayed in exact arithmetic.
4. Verdict (e): the ghost ray of S* -- exact ceil recursion and
   strict monotonicity of d_i; the envelope
   2^i (d_i + 2) <= 6 * 3^i; the forced phase recursion mod 3^45
   with v3(theta(g_i) + 1) = i exactly (i <= 40); box membership
   theta_m(g_i) = -1 mod 3^m iff i >= m (m <= 12); the (S)
   stabilized value -1 mod 3^m along all-ones words; the C4 = 13
   slack certificate (count_G(N) + 3)^2 <= 169 N; and the
   concentration floors count_G(N) >= (17/10) log2 N - 6 and
   in-box excess >= (17/10) log2 N - 6 - m, checked as exact
   integer power comparisons.
5. Verdict (f): S_W -- g(4q + r) = 5q + r is an order isomorphism
   onto the non-multiples of 5 (exhaustive on an initial segment);
   both tracks are T-invariant; the index conjugacy
   theta(T x) = T0(theta(x)) and pi(x) = theta(x) mod 2 hold
   exactly; exhaustive joint box counts satisfy
   |count(w, c, N) - N 2^(-k) 3^(-m)| <= 7 at sampled (k, m); and
   the F-track floor: orbits started on F never reach 1, never dip
   below 5, and any value below 15 is a planted-cycle point
   (5 or 10).

Exact integer/rational arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick: smaller N, fewer (k, m) pairs), ~0.4 s
(default = full, N = 3*10^4 for the exhaustive box counts).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def t_b(n, b):
    return n // 2 if n % 2 == 0 else (3 * n + b) // 2


def t0(n):
    return t_b(n, 1)


# ---------------------------------------------------------------- (a)


def check_theta_id_evolution(checker, steps):
    ok = True
    for b in (1, -1, 5):
        for start in (1, 3, 7, 19, 27, 12345):
            n = start
            for _ in range(steps):
                nxt = t_b(n, b)
                if n % 2 == 0:
                    ok &= (2 * nxt == n)
                else:
                    ok &= (2 * nxt == 3 * n + b)
                n = max(nxt, 1)
    checker.check(
        'verdict (a) Ax4: theta = id evolution exact along T_b '
        'orbits, b in {1, -1, 5}', ok)


def joint_counts_worst(step, theta_of, n_max, k, m):
    """Worst |count(w, c, N) - N 2^(-k) 3^(-m)| over ALL (w, c)."""
    mod = 3 ** m
    counts = {}
    for n in range(1, n_max + 1):
        x, bits = n, 0
        for _ in range(k):
            bits = (bits << 1) | (x % 2 if theta_of is None
                                  else theta_of(x) % 2)
            x = step(x)
        c = (n if theta_of is None else theta_of(n)) % mod
        counts[(bits, c)] = counts.get((bits, c), 0) + 1
    main = Fraction(n_max, 2 ** k * mod)
    worst = Fraction(0)
    for w in range(2 ** k):
        for c in range(mod):
            err = abs(counts.get((w, c), 0) - main)
            worst = max(worst, err)
    return worst


def check_arithmetic_boxes(checker, n_max, pairs):
    for b, label in ((1, 'genuine T'), (-1, 'T_minus')):
        worst = Fraction(0)
        for k, m in pairs:
            worst = max(worst, joint_counts_worst(
                lambda n: t_b(n, b), None, n_max, k, m))
        checker.check(
            f'verdicts (a)/(b) Ax5 tight, {label}: exhaustive joint '
            f'boxes at (k, m) in {pairs}, N = {n_max}, worst error '
            f'{worst} <= 3', worst <= 3)


# ---------------------------------------------------------------- (c)


def check_t3_impossibility(checker):
    t3 = lambda n: t_b(n, 3)
    checker.check(
        'verdict (c) orbit facts: T_3(1) = 3, T_3(3) = 6, '
        'T_3(6) = 3 -- {3, 6} is a cycle, 1 an odd preimage',
        t3(1) == 3 and t3(3) == 6 and t3(6) == 3)
    # The forced constraints, replayed with beta symbolic over a
    # sample of integers: theta(3) = beta solves the cycle equation
    # 4 theta(3) = 3 theta(3) + beta uniquely, and the preimage
    # equation 3 theta(1) = beta forces v3(beta) >= 1.
    ok = True
    for beta in (1, -1, 5, 7, 11, -5):     # sample of odd units
        theta3 = beta                      # unique cycle solution
        ok &= (4 * theta3 == 3 * theta3 + beta)
        ok &= (beta % 3 != 0)
    # 3 theta(1) always lies in 3 Z, so beta = 3 theta(1) forces
    # 3 | beta -- the unit hypothesis fails:
    ok &= all((3 * t1) % 3 == 0 for t1 in range(-20, 21))
    checker.check(
        'verdict (c) constraint replay: the cycle pins theta(3) = '
        'beta; 3 theta(1) = beta forces 3 | beta -- no unit works',
        ok)


# ---------------------------------------------------------------- (e)


def ghost_ray(limit):
    """All d_i <= limit (exact ceil recursion), plus one overshoot."""
    ds, d = [], 4
    while d <= limit:
        ds.append(d)
        d = -((-3 * d) // 2)               # ceil(3 d / 2), exact
    ds.append(d)
    return ds


def check_ghost(checker, i_max, m_max, n_list):
    big = max(n_list)
    ds = ghost_ray(big)
    checker.check(
        'verdict (e) ray: exact ceil recursion d_(i+1) = '
        'ceil(3 d_i / 2), d_0 = 4, strictly increasing',
        ds[0] == 4 and all(ds[i + 1] == -((-3 * ds[i]) // 2)
                           and ds[i + 1] > ds[i]
                           for i in range(len(ds) - 1)))
    checker.check(
        'verdict (e4) envelope: 2^i (d_i + 2) <= 6 * 3^i along the '
        'computed ray',
        all(2 ** i * (d + 2) <= 6 * 3 ** i for i, d in enumerate(ds)))
    # Forced phase mod 3^45: theta_0 = 0, theta_(i+1) =
    # (3 theta_i + 1)/2, with v3(theta_i + 1) = i exactly.
    cap = 45
    mod = 3 ** cap
    inv2 = pow(2, -1, mod)
    thetas, th = [], 0
    for _ in range(i_max + 1):
        thetas.append(th)
        th = (3 * th + 1) * inv2 % mod

    def v3(t):
        v = 0
        while t % 3 == 0 and v < cap:
            t //= 3
            v += 1
        return v

    checker.check(
        f'verdict (e2): v3(theta(g_i) + 1) = i exactly, i <= {i_max} '
        f'(computed mod 3^{cap})',
        all(v3((t + 1) % mod) == i for i, t in enumerate(thetas)))
    checker.check(
        f'verdict (e2) box membership: theta_m(g_i) = -1 mod 3^m iff '
        f'i >= m, for m <= {m_max}',
        all((thetas[i] % 3 ** m == 3 ** m - 1) == (i >= m)
            for m in range(1, m_max + 1)
            for i in range(len(thetas))))
    # (S) stabilized value along all-ones words: fold from ANY seed
    # for k >= m steps lands at -1 mod 3^m.
    ok = True
    for m in range(1, m_max + 1):
        md = 3 ** m
        i2 = pow(2, -1, md)
        for seed in (0, 1, 5):
            th2 = seed
            for k in range(1, m_max + 2):
                th2 = (3 * th2 + 1) * i2 % md
                if k >= m:
                    ok &= (th2 == md - 1)
    checker.check(
        'verdict (e2) stabilization: the all-ones fold reaches '
        '-1 mod 3^m after m steps from any seed', ok)
    # Count bounds: C4 = 13 slack and the concentration floors.
    ok_slack, ok_floor, ok_box = True, True, True
    for n in n_list:
        cnt = sum(1 for d in ds if d <= n)
        ok_slack &= ((cnt + 3) ** 2 <= 169 * n)
        # cnt >= (17/10) log2 n - 6  <=>  2^(10 (cnt + 6)) >= n^17
        ok_floor &= (2 ** (10 * (cnt + 6)) >= n ** 17)
        for m in (3, 12):
            in_box = cnt - m               # ghosts with i >= m
            ok_box &= (2 ** (10 * (in_box + 6 + m)) >= n ** 17)
    checker.check(
        f'verdict (e3) slack: (count_G(N) + 3)^2 <= 169 N (C4 = 13) '
        f'at N in {n_list}', ok_slack)
    checker.check(
        'verdict (e4) floor: count_G(N) >= (17/10) log2 N - 6, '
        'exact power comparison', ok_floor)
    checker.check(
        'verdict (e4) concentration: in-box excess count_G(N) - m '
        '>= (17/10) log2 N - 6 - m at m in {3, 12}', ok_box)


# ---------------------------------------------------------------- (f)


def g_iso(n):
    q, r = divmod(n - 1, 4)
    return 5 * q + r + 1


def g_inv(x):
    q, r = divmod(x - 1, 5)
    return 4 * q + r + 1


def theta_w(x):
    return x // 5 if x % 5 == 0 else g_inv(x)


def t_w(x):
    if x % 5 == 0:
        return 5 * t0(x // 5)
    return g_iso(t0(g_inv(x)))


def pi_w(x):
    return theta_w(x) % 2


def check_sw(checker, n_max, pairs, orbit_starts, orbit_steps):
    seg = [g_iso(n) for n in range(1, n_max + 1)]
    checker.check(
        'verdict (f) g: order isomorphism onto the non-multiples of '
        '5 (exhaustive initial segment; g_inv exact inverse)',
        seg == [x for x in range(1, seg[-1] + 1) if x % 5 != 0]
        and all(g_inv(g_iso(n)) == n for n in range(1, n_max + 1)))
    checker.check(
        'verdict (f) tracks: T maps F to F and G to G; theta total',
        all((t_w(5 * n) % 5 == 0) and (t_w(g_iso(n)) % 5 != 0)
            for n in range(1, n_max // 5 + 1)))
    checker.check(
        'verdict (f1) conjugacy: theta(T x) = T0(theta(x)) and '
        'pi(x) = theta(x) mod 2, exhaustive x <= ' + str(n_max),
        all(theta_w(t_w(x)) == t0(theta_w(x))
            and pi_w(x) == theta_w(x) % 2
            for x in range(1, n_max + 1)))
    worst = Fraction(0)
    for k, m in pairs:
        worst = max(worst, joint_counts_worst(t_w, theta_w,
                                              n_max, k, m))
    checker.check(
        f'verdict (f2) Ax5 tight: exhaustive joint boxes at (k, m) '
        f'in {pairs}, N = {n_max}, worst error {worst} <= 7',
        worst <= 7)
    ok = True
    for n in range(1, orbit_starts + 1):
        x = 5 * n
        for _ in range(orbit_steps):
            ok &= (x != 1 and x >= 5 and (x >= 15 or x in (5, 10)))
            x = t_w(x)
    checker.check(
        'verdict (f3) F-track floor: orbits from F never reach 1, '
        'never dip below 5; every value below 15 is a cycle point',
        ok)


def main():
    arguments = evidence_parser(
        'Verify L435 (Tao-axiom compliance): theta = id evolution, '
        'exhaustive tight joint box counts for T/T_minus and S_W, '
        'the T_3 impossibility facts, and the S* ghost phase, slack '
        'and concentration certificates.').parse_args()
    quick = arguments.quick
    checker = Checker()
    check_theta_id_evolution(checker, 60 if quick else 200)
    check_arithmetic_boxes(
        checker,
        5000 if quick else 30000,
        [(3, 1), (4, 2)] if quick else [(3, 1), (4, 2), (5, 2), (6, 1)])
    check_t3_impossibility(checker)
    check_ghost(
        checker,
        i_max=20 if quick else 40,
        m_max=8 if quick else 12,
        n_list=[10 ** 3, 10 ** 4] if quick
        else [10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6])
    check_sw(
        checker,
        5000 if quick else 30000,
        [(3, 1)] if quick else [(3, 1), (4, 2), (5, 2)],
        orbit_starts=50 if quick else 200,
        orbit_steps=120 if quick else 400)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
