#!/usr/bin/env python3
"""Evidence for L29 (divergence dichotomy).

What this checks
----------------
1. Dichotomy shadow, bounded horn (i): the trivial cycle 1 -> 4 ->
   2 -> 1 closes, and every orbit with n_0 up to the sweep bound
   dips strictly below its start -- by ascending induction every
   orbit in range reaches 1, exercising bounded <=> eventually
   periodic. Consistency evidence only: the dichotomy quantifies
   over all orbits and is proved by pigeonhole; no finite sweep can
   touch the unbounded horn.
2. Congruence bridge of (iv), EXHAUSTIVE: for every level j up to
   the bound and every odd residue u mod 2^j, v_2(3u + 1) >= j iff
   u == -1/3 (mod 2^j), with -1/3 mod 2^j computed exactly as
   (-1) * 3^{-1} mod 2^j. This is the bridge "valuation unbounded
   iff odd terms accumulate at -1/3" restricted to one modulus
   level, checked at every level with no sampling.
3. Realizability of (iv): for every j <= 60 an explicit odd u > 0
   with v_2(3u + 1) EXACTLY j -- every valuation level is attained
   by positive integers, so the criterion is non-vacuous at every
   finite level.
4. Most-recent-odd valuation bookkeeping (the engine of the (iv)
   proof): along every orbit in the sweep (run to 1) plus assorted
   large starters, every even term after the first odd term is
   (3u + 1)/2^i for its most recent odd predecessor u with
   0 <= i < v_2(3u + 1), hence v_2(m) <= v_2(3u + 1); and each odd
   u is immediately followed by 3u + 1, realizing v_2(3u + 1).
5. Funnel point of (iv): the truncations x_N = -3^{-1} mod 2^N of
   -1/3 are odd, satisfy 3 x_N + 1 == 0 (mod 2^N) (i.e.
   C(-1/3) = 0 in Z_2), and are coherent (x_{N+1} == x_N mod 2^N),
   for N = 8, 16, ..., 256.
6. The cycle point -1 named on the claim page: C(-1) = -2 and
   C(-2) = -1 under the residue-branch formula (the {-1, -2}
   cycle, itinerary (10)^infinity).

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick: dichotomy sweep to 10^4, bridge levels
j <= 14, bookkeeping sweep to 500), ~0.3 s (default = full:
dichotomy sweep to 10^5, bridge j <= 18 exhaustive, bookkeeping
sweep to 2000 plus the large starters).
"""

import sys

from tools import Checker, collatz_c, evidence_parser, v2

# ------------------------------------------------------------- sweeps

LARGE_STARTERS = [27, 703, 26623, 837799, 2**40 + 1, 3**30 + 2, 2**100 + 27]


def dips_below_start(n0, max_steps=10**6):
    """Whether the C-orbit of n0 >= 2 reaches a value < n0."""
    n = n0
    for _ in range(max_steps):
        n = collatz_c(n)
        if n < n0:
            return True
    return False


def check_dichotomy_shadow(checker, bound):
    ok = all(dips_below_start(n0) for n0 in range(2, bound + 1))
    checker.check(
        f'dichotomy shadow: every 2 <= n_0 <= {bound} dips below its start '
        '(ascending induction: all reach 1)', ok)
    checker.check(
        'trivial cycle 1 -> 4 -> 2 -> 1 closes',
        collatz_c(collatz_c(collatz_c(1))) == 1)


def check_congruence_bridge(checker, j_max):
    cases = 0
    ok = True
    for j in range(1, j_max + 1):
        mod = 1 << j
        target = (-pow(3, -1, mod)) % mod  # the truncation of -1/3
        ok = ok and target % 2 == 1
        for u in range(1, mod, 2):
            ok = ok and ((v2(3 * u + 1) >= j) == (u == target))
            cases += 1
        if not ok:
            break
    checker.check(
        f'congruence bridge (exhaustive): v_2(3u+1) >= j <=> u == -1/3 '
        f'(mod 2^j), all odd u mod 2^j, j <= {j_max} ({cases} cases)', ok)


def check_realizability(checker, j_max):
    ok = True
    for j in range(1, j_max + 1):
        # solve 3u + 1 = 2^j * m with the smallest odd m making u integral
        m = 1
        while m % 2 == 0 or ((1 << j) * m - 1) % 3 != 0:
            m += 1
        u = ((1 << j) * m - 1) // 3
        ok = ok and u > 0 and u % 2 == 1 and v2(3 * u + 1) == j
    checker.check(
        f'realizability: odd u > 0 with v_2(3u+1) exactly j, '
        f'constructed for every j <= {j_max}', ok)


def orbit_bookkeeping_ok(n0, max_steps):
    """The most-recent-odd decomposition along one orbit (run to 1
    or to max_steps); returns (ok, even terms checked)."""
    n = n0
    last_odd = None
    checked = 0
    for _ in range(max_steps):
        if n % 2 == 1:
            last_odd = n
            if v2(3 * n + 1) < 1:
                return False, checked
        elif last_odd is not None:
            w = 3 * last_odd + 1
            vw = v2(w)
            i = vw - v2(n)
            if not (0 <= i < vw and n == w >> i):
                return False, checked
            checked += 1
        n = collatz_c(n)
        if n == 1:
            break
    return True, checked


def check_bookkeeping(checker, sweep_bound):
    starters = list(range(1, sweep_bound + 1)) + LARGE_STARTERS
    total = 0
    ok = True
    for n0 in starters:
        good, checked = orbit_bookkeeping_ok(n0, 5000)
        ok = ok and good
        total += checked
    checker.check(
        f'most-recent-odd bookkeeping: v_2(m) <= v_2(3u+1) with '
        f'm = (3u+1)/2^i along {len(starters)} orbits '
        f'({total} even terms checked)', ok)


def check_funnel_point(checker):
    ok = True
    prev = None
    for exp in range(8, 257, 8):
        mod = 1 << exp
        x = (-pow(3, -1, mod)) % mod
        ok = ok and x % 2 == 1 and (3 * x + 1) % mod == 0
        if prev is not None:
            prev_exp, prev_x = prev
            ok = ok and x % (1 << prev_exp) == prev_x
        prev = (exp, x)
    checker.check(
        'funnel point: -1/3 mod 2^N odd, 3x+1 == 0 mod 2^N '
        '(C(-1/3) = 0), coherent truncations, N = 8..256', ok)


def c_extended(n):
    """The residue-branch formula literally (the tools map is
    Z+-domain; the 2-adic extension applies the same formula)."""
    return 3 * n + 1 if n % 2 else n // 2


def check_cycle_point(checker):
    checker.check(
        'cycle point -1: C(-1) = -2 and C(-2) = -1 ({-1, -2} closes)',
        c_extended(-1) == -2 and c_extended(-2) == -1)


def main():
    arguments = evidence_parser(
        'Verify L29 (divergence dichotomy): the dichotomy shadow, the '
        'exhaustive congruence bridge and realizability of the '
        'degenerate-point criterion, the most-recent-odd valuation '
        'bookkeeping, and the funnel-point identities.').parse_args()
    checker = Checker()
    dichotomy_bound = 10**4 if arguments.quick else 10**5
    bridge_levels = 14 if arguments.quick else 18
    bookkeeping_bound = 500 if arguments.quick else 2000
    check_dichotomy_shadow(checker, dichotomy_bound)
    check_congruence_bridge(checker, bridge_levels)
    check_realizability(checker, 60)
    check_bookkeeping(checker, bookkeeping_bound)
    check_funnel_point(checker)
    check_cycle_point(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
