#!/usr/bin/env python3
"""Evidence for L81 (power-law size floor on a nonempty bad set).

What this checks
----------------
The claim is conditional on B nonempty, so its B-side inequality
N_B(x) >= P_{m'}(x) rests on a hypothetical witness and is NOT
machine-checkable; everything else in the chain is, and is checked
here:

1. Bridge Step 1 (S_V-oddness forcing), exhaustively for even
   m <= N: T(m) = m/2 < m, so sigma_T(m) = 1 -- an even number can
   never lie in S_V.
2. Bridge Step 2 (fertility of the shifted root), exhaustively for
   odd m <= N: C(m) = 3m + 1, 3m + 1 == 1 (mod 3) (never sterile),
   3m + 1 is even, and 3m + 1 > 3m.
3. Bridge Step 3's load-bearing computation: the forward C-orbit of
   1 is exactly the 3-cycle 1 -> 4 -> 2 -> 1, so any C-iterate of 1
   lies in {1, 2, 4}.
4. The consumed L40 certificates as pure integer comparisons
   (2^14 <= 3^9 and 22^9 <= 2^80) -- the whole L40 floor reduces to
   these; re-checked here so this claim's chain is green standalone.
5. The theorem's inequality (iii), right half, end-to-end at real-x
   resolution: for a battery of odd m, with m' = 3m + 1, enumerate
   Pred(m') cap [1, X] by forward sweep and check
   P_{m'}(x) >= (1/4)(x/(3m+1))^(9/40) for ALL real x in [m', X]
   via the arrival-point reduction: P_{m'} is a step function
   jumping at the sorted arrivals p_1 < p_2 < ..., the floor is
   increasing, so the pure-integer check (4i)^40 (m')^9 >= p^9 at
   each consecutive arrival p > m' (plus the tail at X) covers
   every real x. Membership uses forward orbits (an undercount only
   makes the check harder, so passing is a-fortiori valid).
6. Battery hygiene: every shifted root in the battery is even and
   == 1 (mod 3) -- the even-root coverage of the consumed floor is
   exercised, not avoided (m = 1 puts the root at 4, inside the
   trivial cycle).

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick), ~2 s (default = full; the cost is the
forward-sweep enumeration of Pred(m') up to X = 2^18 per root).
"""

import sys

from tools import Checker, c_step, evidence_parser, t_step

# ------------------------------------------------------------- orbit


def reaches(n, target, cache, cap=10**4):
    """Does the C-orbit of n hit target? Memoized on orbit values.
    Exhaustion counts as False (undercount: a-fortiori valid for
    lower-bound checks)."""
    path = []
    v = n
    for _ in range(cap):
        if v == target:
            hit = True
            break
        if v in cache:
            hit = cache[v]
            break
        path.append(v)
        if v == 1 and target not in (1, 2, 4):
            hit = False
            break
        v = c_step(v)
    else:
        hit = False
    for u in path:
        cache[u] = hit
    return hit


def predecessor_arrivals(m, x_max):
    """Sorted list of Pred(m) cap [1, x_max] by forward sweep."""
    cache = {}
    return [n for n in range(1, x_max + 1) if reaches(n, m, cache)]


# ------------------------------------------------------------ checks


def check_bridge_oddness(checker, n_max):
    ok = all(t_step(m) == m // 2 and t_step(m) < m
             for m in range(2, n_max + 1, 2))
    checker.check(f'Step 1: even m has T(m) = m/2 < m (sigma_T = 1), '
                  f'm <= {n_max}', ok)


def check_bridge_fertility(checker, n_max):
    ok = True
    for m in range(1, n_max + 1, 2):
        mp = c_step(m)
        if mp != 3 * m + 1 or mp % 3 != 1 or mp % 2 != 0 or mp <= 3 * m:
            ok = False
            break
    checker.check(f'Step 2: odd m has C(m) = 3m+1 == 1 (mod 3), even, '
                  f'> 3m, m <= {n_max}', ok)


def check_trivial_cycle(checker):
    orbit = [1, c_step(1), c_step(c_step(1)), c_step(c_step(c_step(1)))]
    checker.check('Step 3: forward C-orbit of 1 is the cycle '
                  '1 -> 4 -> 2 -> 1',
                  orbit == [1, 4, 2, 1])


def check_consumed_certificates(checker):
    checker.check('consumed L40 Cert-1: 2^14 <= 3^9', 2**14 <= 3**9,
                  f'{2**14} <= {3**9}')
    checker.check('consumed L40 Cert-2: 22^9 <= 2^80', 22**9 <= 2**80)


def check_floor_at_shifted_roots(checker, witnesses, x_max):
    """Inequality (iii), right half:
    P_{m'}(x) >= (1/4)(x/(3m+1))^(9/40) for all real x in [m', X],
    m' = 3m + 1, via arrival points -- on [p_i, p_{i+1}) the count is
    the constant i and the floor is increasing, so it suffices that
    (4i)^40 (m')^9 >= p_{i+1}^9 at every consecutive pair with
    p_{i+1} > m', plus the tail at X."""
    for m in witnesses:
        mp = 3 * m + 1
        checker.check(f'battery hygiene: root 3*{m}+1 = {mp} is even '
                      'and == 1 (mod 3)', mp % 2 == 0 and mp % 3 == 1)
        arrivals = predecessor_arrivals(mp, x_max)
        ok = mp in arrivals  # P_{m'}(m') >= 1
        for i in range(1, len(arrivals)):
            if arrivals[i] <= mp:
                continue  # interval below the claim's range x >= m'
            if (4 * i) ** 40 * mp**9 < arrivals[i] ** 9:
                ok = False
                break
        if (4 * len(arrivals)) ** 40 * mp**9 < x_max**9:
            ok = False
        checker.check(f'floor (iii): all real x in [{mp}, {x_max}], '
                      f'root m\' = {mp} (P = {len(arrivals)})', ok)


def main():
    arguments = evidence_parser(
        'Verify L81: the machine-checkable chain of the power-law '
        'size floor on a nonempty bad set (bridge arithmetic, '
        'consumed certificates, end-to-end floor at shifted roots). '
        'The B-side inequality N_B >= P_{m\'} is conditional on a '
        'hypothetical bad element and is not machine-checkable.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()

    n_max = 10_000 if quick else 200_000
    witnesses = [1, 5, 7] if quick else [1, 5, 7, 11, 25, 995]
    x_max = 2**13 if quick else 2**18

    check_bridge_oddness(checker, n_max)
    check_bridge_fertility(checker, n_max)
    check_trivial_cycle(checker)
    check_consumed_certificates(checker)
    check_floor_at_shifted_roots(checker, witnesses, x_max)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
