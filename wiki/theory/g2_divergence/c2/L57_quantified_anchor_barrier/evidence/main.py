#!/usr/bin/env python3
"""Evidence for L57 (quantified anchor barrier).

What this checks
----------------
1. Anchored-model congruence/minimality facts (_proof.md Theorem 2,
   Lemma 3): for each level k, the floor base b_k = 3^k - 1 is
   positive, == -1 (mod 3^k), a unit (== 2 mod 3); its negation
   class is 1 (-b_k == 1 mod 3^k); b_k reduces to the floor at every
   lower level (b_k mod 3^k' = 3^k' - 1 for k' <= k); and 3^k - 1 is
   the smallest positive integer == -1 (mod 3^k), by exhaustive scan.
2. Cycle ground truth (Lemma 1): Z_1, Z_5, Z_17 are single
   T_{-1}-cycles, hence invariant, and pairwise disjoint.
3. Orbit facts behind sharpness and union necessity: the forward
   -1 orbit of 26 reaches the cycle {5, 7, 10} without visiting 1
   (so the base-1 pullback fails the sharp k = 3 anchor), and the
   forward -1 orbits of 8 and 26 are disjoint (so no single base
   serves the union witness at S = {2, 3}).
4. Witness-ray clearance (Lemma 5, Theorem 6): numerically, no
   b_k = 2^j * 17 in the swept range; algebraically, the all-k
   argument's ingredients -- ord(3 mod 17) = 16 and 5 | 3^k - 1
   whenever 4 | k -- and, per level swept, no element of Z_17
   congruent to 2 mod 3 is of the form 3^k - 1.
5. Dilation companion identity (Lemma 8): u = 2*3^(k-1) - 1 is odd,
   1 <= u < b_k, and T_{+1}(u) = b_k.
6. Small-x censuses (Lemma 8 scope discussion), by per-candidate
   forward-orbit membership (exact; bounded backward search is
   unsound for censuses): tree_{+1}(8) cap [1, 8] = {3, 5, 6, 7, 8};
   tree_{-1}(8) cap [1, 16] = {8, 11, 15, 16}; the minimum element
   of tree_{-1}(8) congruent to 1 mod 9 within [1, 64] is 64; and
   #(tree_{-1}(8) cap [1, 64]) = 17.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.05 s (--quick: k <= 6), ~0.2 s (default = full: k <= 12,
ray sweep j <= 200, algebraic sweep k <= 64).
"""

import sys

from tools import Checker, evidence_parser

Z_1 = (1,)
Z_5 = (5, 7, 10)
Z_17 = (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34)


def t(n, eps):
    """The shortcut map T_eps."""
    return n // 2 if n % 2 == 0 else (3 * n + eps) // 2


def forward_orbit(n, eps, limit=100_000):
    """The forward T_eps orbit of n as a list, stopped at first repeat."""
    seen, orbit = set(), []
    while n not in seen and len(orbit) < limit:
        seen.add(n)
        orbit.append(n)
        n = t(n, eps)
    return orbit


def in_tree(n, b, eps):
    """Membership n in tree_eps(b) by forward-orbit search (exact)."""
    seen = set()
    while n not in seen:
        if n == b:
            return True
        seen.add(n)
        n = t(n, eps)
    return False


def main():
    arguments = evidence_parser(
        'Verify L57: floor-base congruences and minimality, cycle '
        'invariance, orbit disjointness, witness-ray clearance, the '
        'dilation companion identity, and the small-x censuses.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()
    kmax = 6 if quick else 12

    # leg 1: floor-base congruence and minimality facts
    for k in range(1, kmax + 1):
        b = 3 ** k - 1
        checker.check(
            f'k={k}: b_k = 3^k - 1 > 0, == -1 mod 3^k, unit (== 2 mod 3), '
            f'negation class 1',
            b > 0 and b % 3 ** k == 3 ** k - 1 and b % 3 == 2
            and (-b) % 3 ** k == 1)
        checker.check(
            f'k={k}: b_k reduces to the floor at every lower level',
            all(b % 3 ** j == 3 ** j - 1 for j in range(1, k + 1)))
    for k in range(1, min(kmax, 8) + 1):
        floor = 3 ** k - 1
        checker.check(
            f'k={k}: 3^k - 1 is the smallest positive integer == -1 '
            f'mod 3^k (exhaustive scan)',
            all(m % 3 ** k != 3 ** k - 1 for m in range(1, floor)))

    # leg 2: cycle ground truth
    for name, cyc in (('Z_1', Z_1), ('Z_5', Z_5), ('Z_17', Z_17)):
        checker.check(
            f'{name} is a single T_-1 cycle (invariant, correct length)',
            all(t(cyc[i], -1) == cyc[(i + 1) % len(cyc)]
                for i in range(len(cyc))))
    checker.check(
        'Z_1, Z_5, Z_17 pairwise disjoint',
        not (set(Z_1) & set(Z_5)) and not (set(Z_1) & set(Z_17))
        and not (set(Z_5) & set(Z_17)))

    # leg 3: sharpness and union-necessity orbit facts
    orbit_26 = forward_orbit(26, -1)
    checker.check(
        'forward -1 orbit of 26 reaches Z_5 and never visits 1 '
        '(base-1 pullback fails the sharp k=3 anchor)',
        1 not in orbit_26 and set(orbit_26) & set(Z_5) != set())
    orbit_8 = forward_orbit(8, -1)
    checker.check(
        'forward -1 orbits of 8 and 26 are disjoint (union necessity '
        'at S = {2, 3})',
        not set(orbit_8) & set(orbit_26))
    checker.check(
        'orbit of 8 is {8, 4, 2, 1} + Z_1; orbit of 26 is '
        '{26, 13, 19, 28, 14, 7} + Z_5',
        set(orbit_8) == {8, 4, 2, 1}
        and set(orbit_26) == {26, 13, 19, 28, 14, 7, 5, 10})

    # leg 4: witness-ray clearance
    jmax = 60 if quick else 200
    checker.check(
        f'no 3^k - 1 equals 2^j * 17 (numeric sweep k <= {kmax}, '
        f'j <= {jmax})',
        all(3 ** k - 1 != 2 ** j * 17
            for k in range(1, kmax + 1) for j in range(jmax + 1)))
    order = next(d for d in range(1, 17) if pow(3, d, 17) == 1)
    checker.check('ord(3 mod 17) = 16 (Lemma 5 ingredient)', order == 16)
    alg_kmax = 16 if quick else 64
    checker.check(
        f'5 divides 3^k - 1 whenever 4 | k (k <= {alg_kmax}; Lemma 5 '
        f'ingredient), and 5 never divides 2^j * 17',
        all((3 ** k - 1) % 5 == 0 for k in range(4, alg_kmax + 1, 4))
        and 17 % 5 != 0 and 2 % 5 != 0)
    checker.check(
        f'no element of Z_17 congruent to 2 mod 3 is of the form '
        f'3^k - 1 (k <= {kmax}; Theorem 6 finite check)',
        all(z != 3 ** k - 1 for z in Z_17 if z % 3 == 2
            for k in range(1, kmax + 1)))

    # leg 5: dilation companion identity
    for k in range(1, min(kmax, 8) + 1):
        b = 3 ** k - 1
        u = 2 * 3 ** (k - 1) - 1
        checker.check(
            f'k={k}: u = 2*3^(k-1) - 1 is odd, 1 <= u < b_k, and '
            f'T_+1(u) = b_k',
            u % 2 == 1 and 1 <= u < b and t(u, +1) == b)

    # leg 6: small-x censuses by forward-orbit membership
    checker.check(
        'tree_+1(8) cap [1, 8] = {3, 5, 6, 7, 8}',
        {n for n in range(1, 9) if in_tree(n, 8, +1)} == {3, 5, 6, 7, 8})
    tree_m8 = {n for n in range(1, 65) if in_tree(n, 8, -1)}
    checker.check(
        'tree_-1(8) cap [1, 16] = {8, 11, 15, 16}',
        {n for n in tree_m8 if n <= 16} == {8, 11, 15, 16})
    checker.check(
        'min element of tree_-1(8) congruent to 1 mod 9 in [1, 64] '
        'is 64 (direct-reading class-1 minimum)',
        min(n for n in tree_m8 if n % 9 == 1) == 64)
    checker.check(
        '#(tree_-1(8) cap [1, 64]) = 17',
        len(tree_m8) == 17)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
