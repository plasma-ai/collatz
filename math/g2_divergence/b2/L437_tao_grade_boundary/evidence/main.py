#!/usr/bin/env python3
"""Evidence for L437 (Tao-grade boundary).

What this checks
----------------
1. (alpha-2)/(alpha-3) log-nullity inputs: the ghost ray satisfies
   d_i >= 4 (5/4)^i (integer power comparison) and the exact partial
   sums of 1/d_i stay below the geometric bound 5/4; a synthetic
   expanding ray's log measure is below rho/(A (rho - 1)) in exact
   rationals.
2. (alpha-3) convention bridge spot checks: min over the C-orbit
   equals min over the T-orbit; the T-orbit minimum is <= the
   Syracuse-orbit minimum (odd starts); the T-orbit of n contains
   the T-orbit of its odd part -- exhaustive on an initial segment.
3. (alpha-4) the m-variants S_W(m), m in {3, 5}, at full grade:
   phi_G/phi_F are parity-preserving order isomorphisms onto
   U_G = {x = 1 or 2 mod 4m} and its complement (exhaustive initial
   segment; the images partition Z_{>=1}); the index conjugacy
   T(phi(n)) = phi(T0(n)) and pi = index parity hold exactly; the
   true cycle is phi_G({1, 2}) = {1, 2} and the planted cycle is
   phi_F({1, 2}) = {3, 4}; exhaustive joint box counts satisfy
   |count(w, c, N) - N 2^(-k) 3^(-m')| <= 7 at sampled (k, m'),
   uniformly in m; F-track orbits stay in U_F (never = 1 or 2 mod
   4m, never reach 1); and #(U_F cap [1, N]) >= (1 - 1/m) N.
4. (beta-1)/(beta-2) kill arithmetic: the S* forced deviation
   count(1^k, N) - N 2^(-k) >= count_G(N) - 3 >= (17/10) log2 N - 9
   as exact power comparisons, exhaustively over the union's
   population at sampled k; and the periodic-ray phase engine for
   u = (1, 1, 0): the block fold is X -> (9 X + 5)/8, its unique
   fixed point in Z_3 is -5, and v3(theta_t + 5) = 2t + v3(theta_0
   + 5) exactly (computed mod 3^45) -- the joint-refinement remark's
   single-box mechanism.

Exact integer/rational arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.5 s (default = full).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def t0(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def collatz(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def syracuse(n):
    m = 3 * n + 1
    while m % 2 == 0:
        m //= 2
    return m


def orbit_min_to_one(step, n, cap=2000):
    """Min over the orbit segment from n to the first visit of 1
    (every start used below reaches 1 well within the cap; a cap hit
    returns None and fails the calling check)."""
    best = n
    for _ in range(cap):
        if n == 1:
            return best
        n = step(n)
        best = min(best, n)
    return None


def ghost_ray(limit):
    ds, d = [], 4
    while d <= limit:
        ds.append(d)
        d = -((-3 * d) // 2)
    return ds


# ------------------------------------------------------- log-nullity


def check_log_nullity(checker, n_big):
    ds = ghost_ray(n_big)
    checker.check(
        '(alpha-3) Step 1 input: d_i >= 4 (5/4)^i along the computed '
        'ray (integer powers)',
        all(d * 4 ** i >= 4 * 5 ** i for i, d in enumerate(ds)))
    partial = sum(Fraction(1, d) for d in ds)
    checker.check(
        '(alpha-3) Step 1: partial sums of 1/d_i below the geometric '
        'bound 5/4 (exact rationals)', partial < Fraction(5, 4))
    # Synthetic expanding ray s(y_i) = A rho^i with A = 2, rho = 3/2:
    # exact log measure below rho/(A (rho - 1)) = 3/2.
    a, rho = 2, Fraction(3, 2)
    total = sum(1 / (a * rho ** i) for i in range(200))
    checker.check(
        '(alpha-2) geometric ray log measure: partial sums below '
        'rho/(A (rho - 1)) on a synthetic ray (exact rationals)',
        total < rho / (a * (rho - 1)))


# -------------------------------------------------- convention bridge


def check_conventions(checker, n_max):
    ok_c = ok_syr = ok_odd = True
    for n in range(1, n_max + 1):
        t_min = orbit_min_to_one(t0, n)
        if t_min is None:
            ok_c = ok_syr = ok_odd = False
            break
        ok_c &= (orbit_min_to_one(collatz, n) == t_min)
        if n % 2 == 1:
            s_min = orbit_min_to_one(syracuse, n)
            ok_syr &= (s_min is not None and t_min <= s_min)
        m = n
        while m % 2 == 0:
            m //= 2
        m_min = orbit_min_to_one(t0, m)
        ok_odd &= (m_min is not None and t_min <= m_min)
    checker.check(
        '(alpha-3) Step 3 bridge: min over C-orbit == min over '
        'T-orbit, exhaustive initial segment', ok_c)
    checker.check(
        '(alpha-3) Step 3 bridge: T-orbit min <= Syracuse-orbit min '
        'at odd starts', ok_syr)
    checker.check(
        '(alpha-3) Step 3 bridge: T-orbit of n reaches the T-orbit '
        'of its odd part (min transfers)', ok_odd)


# ------------------------------------------------- S_W(m) full grade


def make_swm(m):
    period = 4 * m

    def phi_g(n):
        q, r = divmod(n - 1, 2)
        return period * q + r + 1

    def phi_f(n):
        q, r = divmod(n - 1, period - 2)
        return period * q + r + 3

    def in_ug(x):
        return x % period in (1, 2)

    def phi_f_inv(x):
        q, r = divmod(x - 1, period)
        return (period - 2) * q + r - 1

    def phi_g_inv(x):
        q, r = divmod(x - 1, period)
        return 2 * q + r + 1

    def theta(x):
        return phi_g_inv(x) if in_ug(x) else phi_f_inv(x)

    def t_w(x):
        n = theta(x)
        return phi_g(t0(n)) if in_ug(x) else phi_f(t0(n))

    return phi_g, phi_f, in_ug, theta, t_w


def check_swm(checker, m, n_max, pairs, orbit_starts, orbit_steps):
    phi_g, phi_f, in_ug, theta, t_w = make_swm(m)
    seg_g = [phi_g(n) for n in range(1, n_max + 1)]
    seg_f = [phi_f(n) for n in range(1, n_max + 1)]
    top = min(seg_g[-1], seg_f[-1])
    checker.check(
        f'(alpha-4) S_W({m}): phi_G/phi_F are parity-preserving '
        f'order isomorphisms; images partition Z (segment)',
        seg_g == [x for x in range(1, seg_g[-1] + 1) if in_ug(x)]
        and seg_f == [x for x in range(1, seg_f[-1] + 1)
                      if not in_ug(x)]
        and sorted(set(seg_g + seg_f) & set(range(1, top + 1)))
        == list(range(1, top + 1))
        and all(phi_g(n) % 2 == n % 2 == phi_f(n) % 2
                for n in range(1, n_max + 1)))
    checker.check(
        f'(alpha-4) S_W({m}): index conjugacy theta(T x) = '
        f'T0(theta(x)) and pi = index parity, exhaustive x <= {n_max}',
        all(theta(t_w(x)) == t0(theta(x)) for x in range(1, n_max + 1)))
    checker.check(
        f'(alpha-4) S_W({m}): true cycle phi_G({{1,2}}) = {{1,2}}, '
        f'planted cycle phi_F({{1,2}}) = {{3,4}}',
        (phi_g(1), phi_g(2)) == (1, 2) and (phi_f(1), phi_f(2)) == (3, 4)
        and t_w(3) == 4 and t_w(4) == 3 and t_w(1) == 2 and t_w(2) == 1)
    worst = Fraction(0)
    for k, mp in pairs:
        mod = 3 ** mp
        counts = {}
        for x in range(1, n_max + 1):
            y, bits = x, 0
            for _ in range(k):
                bits = (bits << 1) | (theta(y) % 2)
                y = t_w(y)
            counts[(bits, theta(x) % mod)] = counts.get(
                (bits, theta(x) % mod), 0) + 1
        main = Fraction(n_max, 2 ** k * mod)
        for w in range(2 ** k):
            for c in range(mod):
                worst = max(worst, abs(counts.get((w, c), 0) - main))
    checker.check(
        f'(alpha-4) S_W({m}): Ax5 joint boxes at {pairs}, '
        f'N = {n_max}, worst error {worst} <= 7 (uniform in m)',
        worst <= 7)
    ok = True
    for n in range(1, orbit_starts + 1):
        x = phi_f(n)
        for _ in range(orbit_steps):
            ok &= (not in_ug(x)) and x != 1
            x = t_w(x)
    checker.check(
        f'(alpha-4) S_W({m}): F-track orbits stay off U_G and never '
        f'reach 1', ok)
    checker.check(
        f'(alpha-4) S_W({m}): #(U_F cap [1, N]) >= (1 - 1/{m}) N at '
        f'sampled N',
        all(m * sum(1 for x in range(1, n + 1) if not in_ug(x))
            >= (m - 1) * n for n in (100, 1000, n_max)))


# ------------------------------------------------------ kill lemmas


def check_kill(checker, n_list, ks, block_steps):
    ds = ghost_ray(max(n_list))
    ok = True
    for n in n_list:
        cnt = sum(1 for d in ds if d <= n)
        for k in ks:
            # S* count(1^k, N): N-part all-ones words + all ghosts
            # with s <= N (itinerary 1^infinity). Deviation floor:
            # count - N 2^(-k) >= cnt - 3 >= (17/10) log2 N - 9.
            npart = sum(1 for x in range(1, n + 1)
                        if all_ones_word(x, k))
            dev = Fraction(npart + cnt) - Fraction(n, 2 ** k)
            ok &= dev >= cnt - 3
            ok &= 2 ** (10 * (cnt - 3 + 9)) >= n ** 17
    checker.check(
        '(beta-2) S* forced deviation: count(1^k, N) - N 2^(-k) >= '
        'count_G(N) - 3 >= (17/10) log2 N - 9 (exact powers)', ok)
    # Periodic-ray phase engine, u = (1, 1, 0): block fold
    # X -> (9 X + 5)/8 in Z_3, fixed point -5, v3(theta_t + 5)
    # = 2t + v3(theta_0 + 5).
    cap = 45
    mod = 3 ** cap
    inv2 = pow(2, -1, mod)
    inv8 = pow(8, -1, mod)

    def fold_block(x):
        x = (3 * x + 1) * inv2 % mod
        x = (3 * x + 1) * inv2 % mod
        return x * inv2 % mod

    def v3(t):
        v = 0
        while t % 3 == 0 and v < cap:
            t //= 3
            v += 1
        return v

    ok_fold = ok_v3 = True
    for seed in (0, 1, 7):
        th = seed
        for t in range(block_steps):
            ok_v3 &= (v3((th + 5) % mod)
                      == 2 * t + v3((seed + 5) % mod))
            nxt = fold_block(th)
            ok_fold &= (nxt == (9 * th + 5) * inv8 % mod)
            th = nxt
    checker.check(
        '(beta-1) joint remark, u = (1,1,0): block fold is '
        '(9 X + 5)/8; fixed point -5 (8 theta = 9 theta + 5)',
        ok_fold and (9 * (mod - 5) + 5) * inv8 % mod == mod - 5)
    checker.check(
        '(beta-1) joint remark: v3(theta_t + 5) = 2t + v3(theta_0 '
        '+ 5) exactly (mod 3^45)', ok_v3)


def all_ones_word(x, k):
    for _ in range(k):
        if x % 2 == 0:
            return False
        x = (3 * x + 1) // 2
    return True


def main():
    arguments = evidence_parser(
        'Verify L437 (Tao-grade boundary): log-nullity inputs, the '
        'convention bridge, S_W(m) full-grade checks at m in {3, 5}, '
        'the S* forced deviation, and the periodic-ray phase '
        'engine.').parse_args()
    quick = arguments.quick
    checker = Checker()
    check_log_nullity(checker, 10 ** 4 if quick else 10 ** 6)
    check_conventions(checker, 300 if quick else 2000)
    for m in (3, 5):
        check_swm(
            checker, m,
            4000 if quick else 30000,
            [(3, 1)] if quick else [(3, 1), (4, 2)],
            orbit_starts=30 if quick else 120,
            orbit_steps=100 if quick else 300)
    check_kill(
        checker,
        [10 ** 3, 10 ** 4] if quick else [10 ** 3, 10 ** 4, 10 ** 5],
        ks=[3, 6] if quick else [3, 6, 9],
        block_steps=10 if quick else 19)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
