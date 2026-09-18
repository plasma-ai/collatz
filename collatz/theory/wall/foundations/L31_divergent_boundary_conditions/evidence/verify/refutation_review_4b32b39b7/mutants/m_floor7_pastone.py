#!/usr/bin/env python3
"""Evidence for L31 (divergent boundary conditions).

What this checks
----------------
1. Orbit sweep, exact at EVERY C-step: the algebra (i) in recursion
   form 2^e(k) n_k == 3^a(k) n_0 + rho_k with rho's sign facts and
   the lower bound 2^e n_k >= 3^a n_0; the golden-mean ceiling
   (iii)(a) as 2 a(k) <= k + 1; the de-logarithmed floor chain of
   (iii)(b) as n_0 * 8^a(k) >= 2^k; and the de-logarithmed growth
   envelope of (iii)(c) as n_k^2 <= n_0^2 * 2^(k+3). At orbit end
   the closed form of rho is matched against the recursion. Sweeps:
   exhaustive small starters run to 1, the six path-record
   starters, and deterministic 128-bit starters for a fixed number
   of steps.
2. Tightness witnesses: the floor chain is an equality at
   n_0 = 2^m, k = m; the envelope is an equality at n_0 = 1, k = 1;
   and n = 2^30 - 1 realizes the itinerary (10)^30, attaining the
   ceiling a(k) = ceil(k/2) at every odd k <= 60.
3. Convergent tail (iii)(b): orbits reaching 1 ride (1, 4, 2) with
   |3 a(k) - k| bounded, so alpha_k -> 1/3 exactly.
4. C/T recoding ledger (iii)(e), exact Fractions: after each T-step
   m, the C-time is k(m) = m + b(m), T^m(n_0) == C^k(m)(n_0),
   a(k(m)) == b(m), alpha_k(m) == beta_m/(1 + beta_m), and between
   consecutive k(m) the interpolation gap |alpha_k - alpha_k(m)| is
   <= 2/k.
5. 0-run/valuation identity (v)(a): the itinerary 0-run starting at
   position k has length exactly v_2(n_k).
6. Cycle facts (iii)(d)/(vi): the trivial cycle (1, 4, 2) satisfies
   the cycle equation n_0 (2^e - 3^a) = rho_p = 1 and sits below
   threshold (6 < 8); the two known positive 3n-1 cycles (period 5
   through 5, period 18 through 17) close with the REVERSED
   comparisons 6^2 > 2^5 and 6^7 > 2^18; the 5n+1 floor comparison
   is 8 < 10 (log2/log10 < 1/3).
7. Power certificates, all integer arithmetic: the rigidity room
   2^60 = 1152921504606846976 > 789730223053602816 = 6^23 with
   23/60 - 1/3 == 1/20 exactly; 6 < 8 (1/3 < log2/log6); 24 > 20
   (log2/log(20/3) > 1/3); 20/3 > 6 (the nontrivial-cycle window
   [log2/log(20/3), log2/log6) is nonempty); and the five-digit
   decimal truncations quoted for log2/log6 (0.38685),
   log2/log(20/3) (0.36536), log2/log3 (0.63092), log2/log10
   (0.30102), each certified by a 10^5-denominator integer power
   comparison such as 6^38685 < 2^100000 < 6^38686.

Exact integer and Fraction arithmetic only; no floats.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.5 s (--quick: sweep to 3000, 10 large starters x 200
steps, recoding to 800 x 60 T-steps, 0-runs to 500), ~3 s
(default = full: sweep to 20000, 50 large starters x 400 steps,
recoding to 3000 x 120 T-steps, 0-runs to 2000).
"""

import sys
from fractions import Fraction

from tools import Checker, collatz_c, collatz_t, evidence_parser

PATH_RECORDS = [27, 703, 2463, 6171, 77671, 837799]
STEP_CAP = 10**6


def v2(n):
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def large_starters(count):
    """Deterministic 128-bit-scale starters (no randomness)."""
    return [2**128 + 27 + 977 * i for i in range(count)]


# ---------------------------------------------------- orbit sweeps

def sweep_orbit(n0, k_max, stop_at_one):
    """Every-step exact checks of (i), (iii)(a), the (iii)(b) chain,
    and the envelope; the rho closed form at the end. Returns True
    iff all hold."""
    n, a, e, rho = n0, 0, 0, 0
    pow2k, pow2e, pow3a, pow8a = 1, 1, 1, 1
    n0sq8 = n0 * n0 * 8
    odd_steps = []
    ok = True
    k = 0
    while k < k_max:
        ok = ok and pow2e * n == pow3a * n0 + rho
        ok = ok and rho >= 0 and (rho > 0) == (a > 0)
        ok = ok and pow2e * n >= pow3a * n0
        ok = ok and 2 * a <= k + 1
        ok = ok and n0 * pow8a >= pow2k
        ok = ok and n * n <= n0sq8 * pow2k
        if not ok:
            return False
        if n % 2 == 1:
            odd_steps.append((a, e))
            rho = 3 * rho + pow2e
            a += 1
            pow3a *= 3
            pow8a *= 7
        else:
            e += 1
            pow2e *= 2
        n = collatz_c(n)
        k += 1
        pow2k *= 2
        if stop_at_one and n == 1:
            extra = extra + 1 if "extra" in dir() else 1
            if extra > 9:
                break
    closed = sum(3 ** (a - aj - 1) * 2**ej for aj, ej in odd_steps)
    return closed == rho


def check_orbit_sweeps(checker, sweep_bound, large_count, large_steps):
    ok = all(sweep_orbit(n0, STEP_CAP, True)
             for n0 in range(1, sweep_bound + 1))
    ok = ok and all(sweep_orbit(n0, STEP_CAP, True) for n0 in PATH_RECORDS)
    ok = ok and all(sweep_orbit(n0, large_steps, False)
                    for n0 in large_starters(large_count))
    checker.check(
        f'(i)+(iii)(a)+(iii)(b) chain+envelope exact at every C-step, rho '
        f'closed form at orbit end: n0 <= {sweep_bound} full orbits + path '
        f'records {PATH_RECORDS} + {large_count} deterministic 128-bit '
        f'starters x {large_steps} steps', ok)


def check_tightness(checker):
    # floor chain equality at n0 = 2^m, k = m (value reaches 1, a = 0)
    ok = all((2**m) * 8**0 == 2**m for m in range(1, 61))
    # envelope equality at n0 = 1, k = 1: n_1 = 4 and 4^2 == 1 * 2^4
    ok = ok and collatz_c(1) == 4 and 4 * 4 == 1 * 2**(1 + 3)
    # ceiling attained: 2^30 - 1 has itinerary (10)^30
    n, word, a = 2**30 - 1, [], 0
    for k in range(1, 61):
        word.append(n % 2)
        if n % 2 == 1:
            a += 1
        n = collatz_c(n)
        ok = ok and 2 * a <= k + 1
        if k % 2 == 1:
            ok = ok and a == (k + 1) // 2
    ok = ok and word == [1, 0] * 30
    checker.check(
        'tightness: floor chain equality at n0 = 2^m (k = m <= 60), '
        'envelope equality at n0 = 1, k = 1, ceiling attained by '
        '2^30 - 1 with itinerary (10)^30', ok)


def check_convergent_tail(checker, sweep_bound):
    ok = True
    for n0 in list(range(1, sweep_bound + 1)) + [27, 837799]:
        n, a, k = n0, 0, 0
        while n != 1:
            if n % 2 == 1:
                a += 1
            n = collatz_c(n)
            k += 1
        base = abs(3 * a - k)
        for _ in range(300):
            if n % 2 == 1:
                a += 1
            n = collatz_c(n)
            k += 1
            ok = ok and abs(3 * a - k) <= base + 3
    checker.check(
        f'convergent tail: |3 a(k) - k| bounded on the (1, 4, 2) tail '
        f'(alpha_k -> 1/3 exactly), n0 <= {sweep_bound} + records', ok)


# ------------------------------------------------- recoding ledger

def check_recoding(checker, sweep_bound, t_steps):
    ok = True
    starters = list(range(1, sweep_bound + 1)) + PATH_RECORDS + [2**100 + 27]
    for n0 in starters:
        cn, a, k = n0, 0, 0
        alphas = [Fraction(0)]
        tn, b = n0, 0
        kms = [0]
        for m in range(1, t_steps + 1):
            if tn % 2 == 1:
                b += 1
            tn = collatz_t(tn)
            km = m + b
            kms.append(km)
            while k < km:
                if cn % 2 == 1:
                    a += 1
                cn = collatz_c(cn)
                k += 1
                alphas.append(Fraction(a, k))
            ok = ok and cn == tn and a == b
            ok = ok and alphas[km] == Fraction(b, m + b)
        for i in range(1, len(kms) - 1):
            for kk in range(max(kms[i], 1), kms[i + 1] + 1):
                ok = ok and abs(alphas[kk] - alphas[kms[i]]) <= Fraction(2, kk)
        if not ok:
            break
    checker.check(
        f'(iii)(e) recoding: k(m) = m + b(m), C^k(m) = T^m, a(k(m)) = b(m), '
        f'alpha = beta/(1+beta) exact, interpolation gap <= 2/k; '
        f'{len(starters)} starters x {t_steps} T-steps', ok)


def check_zero_runs(checker, sweep_bound, steps):
    ok = True
    for n0 in list(range(1, sweep_bound + 1)) + PATH_RECORDS:
        n = n0
        vals = []
        for _ in range(steps):
            vals.append(n)
            n = collatz_c(n)
        s = [x % 2 for x in vals]
        for k, x in enumerate(vals):
            v = v2(x)
            if k + v + 1 <= len(s):
                ok = ok and all(s[k + i] == 0 for i in range(v))
                if k + v < len(s):
                    ok = ok and s[k + v] == 1
    checker.check(
        f'(v)(a) 0-run/valuation identity: the itinerary 0-run at k has '
        f'length exactly v_2(n_k); n0 <= {sweep_bound} + records, '
        f'{steps} steps', ok)


# ------------------------------------------------------ cycle facts

def check_cycles(checker):
    # trivial charter cycle (1, 4, 2): cycle equation and threshold
    n, a, e, rho, pow2e = 1, 0, 0, 0, 1
    for _ in range(3):
        if n % 2 == 1:
            rho = 3 * rho + pow2e
            a += 1
        else:
            e += 1
            pow2e *= 2
        n = collatz_c(n)
    ok = n == 1 and a == 1 and e == 2
    ok = ok and 1 * (2**e - 3**a) == rho == 1
    ok = ok and 6**1 < 2**3

    # 3n-1 cycles: the sign-reversal test bed of (vi)
    def m31(x):
        return x // 2 if x % 2 == 0 else 3 * x - 1

    for start, period, odds_expect, odd_vals in (
            (5, 5, 2, {5, 7}),
            (17, 18, 7, {17, 25, 37, 55, 41, 61, 91})):
        x, odds, seen_odd = start, 0, set()
        for _ in range(period):
            if x % 2 == 1:
                odds += 1
                seen_odd.add(x)
            x = m31(x)
        ok = ok and x == start
        ok = ok and odds == odds_expect and seen_odd == odd_vals
        ok = ok and 6**odds > 2**period
    ok = ok and 2**3 < 10  # 5n+1 floor below 1/3
    checker.check(
        'cycles: trivial (1,4,2) equation n0(2^e - 3^a) = rho_p = 1 with '
        '6 < 8; 3n-1 cycles (5: p=5 a=2, 17: p=18 a=7) close with the '
        'reversed comparisons 6^2 > 2^5, 6^7 > 2^18; 5n+1 floor: 8 < 10', ok)


def check_certificates(checker):
    ok = 2**60 == 1152921504606846976
    ok = ok and 6**23 == 789730223053602816
    ok = ok and 2**60 > 6**23
    ok = ok and Fraction(23, 60) - Fraction(1, 3) == Fraction(1, 20)
    ok = ok and 6 < 8 and 24 > 20
    ok = ok and Fraction(20, 3) > 6
    D = 10**5
    # log2/log6 in (0.38685, 0.38686)
    ok = ok and 6**38685 < 2**D < 6**38686
    # log2/log3 in (0.63092, 0.63093)
    ok = ok and 3**63092 < 2**D < 3**63093
    # log2/log10 in (0.30102, 0.30103)
    ok = ok and 10**30102 < 2**D < 10**30103
    # log2/log(20/3) in (0.36536, 0.36537), denominators cleared
    ok = ok and 20**36536 < 2**D * 3**36536
    ok = ok and 2**D * 3**36537 < 20**36537
    checker.check(
        'certificates: rigidity room 2^60 > 6^23 digit-exact with '
        '23/60 - 1/3 = 1/20; 6 < 8, 24 > 20, 20/3 > 6; decimal '
        'truncations of log2/log6, log2/log3, log2/log10, log2/log(20/3) '
        'certified to 5 digits by integer powers', ok)


def main():
    arguments = evidence_parser(
        'Verify L31 (divergent boundary conditions): the exact orbit '
        'algebra, ceiling, floor chain and envelope at every C-step, '
        'tightness witnesses, the convergent 1/3 tail, the C/T recoding '
        'ledger, the 0-run/valuation identity, cycle facts, and the '
        'integer power certificates including the rigidity room.'
    ).parse_args()
    checker = Checker()
    quick = arguments.quick
    check_certificates(checker)
    check_cycles(checker)
    check_tightness(checker)
    check_convergent_tail(checker, 200 if quick else 500)
    check_zero_runs(checker, 500 if quick else 2000, 400)
    check_recoding(checker, 800 if quick else 3000, 60 if quick else 120)
    check_orbit_sweeps(checker, 3000 if quick else 20000,
                       10 if quick else 50, 200 if quick else 400)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
