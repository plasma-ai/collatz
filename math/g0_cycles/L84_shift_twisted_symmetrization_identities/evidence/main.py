#!/usr/bin/env python3
"""Evidence for L84 (shift-twisted symmetrization identities).

What this checks
----------------
All objects are elements of the group ring Z[Z/p], represented as
exact integer coefficient vectors of length p; equality is entrywise.

1. Gap decomposition (i): the ordered k-slot sum E_k(a_1..a_k)
   computed by direct enumeration equals the ray sum
   Sigma_{|g| <= n-1} P_{n-|g|}(c(g)) over anchored staircase
   coefficients, for k in {2, 3, 4}, a battery of primes and window
   lengths, staircase weights t*3^{k-i} and arbitrary weights,
   including degenerate pairs a + b == 0 (mod p).
2. Symmetrization identities (ii) at k = 2 and k = 3: the
   partition-lattice identities E_2(a,b) + E_2(b,a) + P(a+b) =
   P(a)P(b) and the S_3 analog, with group-ring products computed
   by convolution -- every collision term stays inside the family
   {P_L(c)}.
3. Mirror form (iii) at k = 2: E_2(a,b) and E_2(b,a) as the two
   directions of the single two-sided coefficient ray c_g = a + 2^g b
   (left-anchored windows for g >= 1, right-anchored for -g).
4. Spike corollary and avoider criterion (iv):
   - N_0^unpinned = Sigma_{c(g)=0} (n - |g|) and N_0^pinned =
     #{g : c(g) = 0} against enumeration, staircase weights;
   - the k = 2 closed form N_0 = Sigma_{2^g = -3 (p), 1<=g<=n-1}
     (n - g) on a (p, n) battery;
   - witness batteries: p = 17 order obstruction (-3 not in <2>,
     avoids every window length checked), p = 13 range obstruction
     (2 primitive root, ind_2(-3) = 10: zero hits through n = 10,
     FIRST hit exactly at n = 11), p = 5 hits every n >= 2;
   - avoider rungs at their tight window n = n_min(k): pinned and
     unpinned enumeration == ray count == unpinned O(nkp) DP
     [0]-coefficient == 0, with binomial checksums, for
     (k, p) in {(3,5), (4,47), (5,13)} (--quick) plus
     {(7,83), (8,233), (11,7727)} (full), and strictly positive
     counts on the hitting controls (7,23), (8,7), (11,11).

Exact integer arithmetic only. Deterministic. Built on the shared
``tools`` harness (Checker transcript, standard --quick flag).

Runtime: well under a second in both modes (~0.1 s --quick,
~0.2 s full).
"""

import sys
from itertools import combinations, permutations
from math import comb

from tools import Checker, evidence_parser

QUICK_PRIMES = (5, 7, 11, 13)
FULL_PRIMES = (5, 7, 11, 13, 101, 233)
QUICK_LENGTHS = (2, 3, 5, 8)
FULL_LENGTHS = (2, 3, 5, 8, 11)
AVOIDERS_QUICK = ((3, 5), (4, 47), (5, 13))
AVOIDERS_FULL = ((7, 83), (8, 233), (11, 7727))
HITTING_CONTROLS = ((7, 23), (8, 7), (11, 11))


def n_min(k):
    """min{n : 2^n > 3^k} (the tight window length at k)."""
    return (3**k).bit_length()


def staircase(k, t=1):
    """Cycle-equation staircase weights (a_1, ..., a_k) = t * 3^{k-i}."""
    return tuple(t * 3 ** (k - i) for i in range(1, k + 1))


def window(c, length, p, start=0):
    """P_L(c; s) = Sigma_{q=s}^{s+L-1} [c * 2^q] as a vector."""
    v = [0] * p
    x = (c * pow(2, start, p)) % p
    for _ in range(length):
        v[x] += 1
        x = (2 * x) % p
    return v


def convolve(u, v, p):
    """Group-ring product in Z[Z/p] (cyclic convolution of vectors)."""
    w = [0] * p
    for i, a in enumerate(u):
        if a:
            for j, b in enumerate(v):
                if b:
                    w[(i + j) % p] += a * b
    return w


def vec_sum(vectors, p):
    total = [0] * p
    for v in vectors:
        for i, a in enumerate(v):
            total[i] += a
    return total


def ek_enum(n, k, weights, p):
    """E_k(a_1..a_k) by direct enumeration over 0 <= q_1 < ... < q_k <= n-1."""
    pow2 = [pow(2, q, p) for q in range(n)]
    v = [0] * p
    for qs in combinations(range(n), k):
        v[sum(a * pow2[q] for a, q in zip(weights, qs)) % p] += 1
    return v


def gap_classes(n, k, weights, p):
    """(c(g), |g|) over all gap classes: anchored cumulative positions
    0 = G_1 < G_2 < ... < G_k <= n-1."""
    pow2 = [pow(2, q, p) for q in range(n)]
    out = []
    for rest in combinations(range(1, n), k - 1):
        c = (weights[0] + sum(a * pow2[g] for a, g in
                              zip(weights[1:], rest))) % p
        out.append((c, rest[-1] if rest else 0))
    return out


def ek_rays(n, k, weights, p):
    """E_k by the gap decomposition (i): ray sum of anchored windows."""
    return vec_sum((window(c, n - span, p)
                    for c, span in gap_classes(n, k, weights, p)), p)


def n0_unpinned_dp(n, k, weights, p):
    """[0]-coefficient of E_k by an O(nkp) unpinned DP (no slot pinned):
    scan positions, f[i][r] = ways to fill slots 1..i so far."""
    f = [[0] * p for _ in range(k + 1)]
    f[0][0] = 1
    for q in range(n):
        pow2 = pow(2, q, p)
        for i in range(min(q + 1, k), 0, -1):
            w = (weights[i - 1] * pow2) % p
            row, prev = f[i], f[i - 1]
            for r in range(p):
                c = prev[r]
                if c:
                    row[(r + w) % p] += c
    return f[k][0], sum(f[k])


def k2_closed_form(p, n):
    """Sigma_{1 <= g <= n-1, 2^g = -3 (mod p)} (n - g)."""
    total, x = 0, 1
    for g in range(1, n):
        x = (2 * x) % p
        if x == (-3) % p:
            total += n - g
    return total


def doubling_orbit(p):
    """<2> mod p as a set."""
    orbit, x = set(), 1
    while x not in orbit:
        orbit.add(x)
        x = (2 * x) % p
    return orbit


def main():
    arguments = evidence_parser(
        'Verify L84: gap decomposition, k = 2/3 symmetrization and '
        'mirror identities in Z[Z/p], the spike corollary, and the '
        'two-sided avoider criterion with its witnesses.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()

    primes = QUICK_PRIMES if quick else FULL_PRIMES
    lengths = QUICK_LENGTHS if quick else FULL_LENGTHS

    # 1. gap decomposition (i): enumeration == ray sum
    decomposition_ok, cases = True, 0
    for p in primes:
        for n in lengths:
            for k in (2, 3, 4):
                if n < k:
                    continue
                weight_sets = [staircase(k), staircase(k, 2),
                               tuple(range(5, 5 + k))]
                if k == 2:
                    weight_sets.append((1, p - 1))  # degenerate a+b=0
                for weights in weight_sets:
                    if ek_enum(n, k, weights, p) != \
                            ek_rays(n, k, weights, p):
                        decomposition_ok = False
                    cases += 1
    checker.check('gap decomposition (i): E_k == anchored ray sum on '
                  f'all {cases} (p, n, k, weights) cases',
                  decomposition_ok)

    # 2. symmetrization identities (ii) at k = 2, 3
    sym2_ok, sym3_ok = True, True
    for p in primes:
        for n in lengths:
            for a, b, c in ((1, 2, 3), (3, 1, 4), (2, p - 2, 5)):
                pa, pb, pc = (window(x, n, p) for x in (a, b, c))
                lhs2 = vec_sum([ek_enum(n, 2, (a, b), p),
                                ek_enum(n, 2, (b, a), p),
                                window(a + b, n, p)], p)
                if lhs2 != convolve(pa, pb, p):
                    sym2_ok = False
                if n < 3:
                    continue
                lhs3 = vec_sum([ek_enum(n, 3, sigma, p) for sigma in
                                permutations((a, b, c))], p)
                rhs3 = [x - y - z - w + 2 * u for x, y, z, w, u in zip(
                    convolve(convolve(pa, pb, p), pc, p),
                    convolve(window(a + b, n, p), pc, p),
                    convolve(window(a + c, n, p), pb, p),
                    convolve(window(b + c, n, p), pa, p),
                    window(a + b + c, n, p))]
                if lhs3 != rhs3:
                    sym3_ok = False
    checker.check('symmetrization (ii) at k = 2: E_2(a,b) + E_2(b,a) '
                  '+ P(a+b) == P(a) P(b)', sym2_ok)
    checker.check('symmetrization (ii) at k = 3: S_3 sum == '
                  'partition-lattice expression', sym3_ok)

    # 3. mirror form (iii): both ray directions
    mirror_ok = True
    for p in primes:
        for n in lengths:
            for a, b in ((1, 2), (3, 5), (1, p - 1)):
                fwd = vec_sum(
                    (window((a + pow(2, g, p) * b) % p, n - g, p)
                     for g in range(1, n)), p)
                rev = vec_sum(
                    (window((a + pow(2, -g, p) * b) % p, n - g, p,
                            start=g) for g in range(1, n)), p)
                if fwd != ek_enum(n, 2, (a, b), p) or \
                        rev != ek_enum(n, 2, (b, a), p):
                    mirror_ok = False
    checker.check('mirror form (iii): E_2(a,b) / E_2(b,a) == the two '
                  'directions of the ray c_g = a + 2^g b', mirror_ok)

    # 4a. spike corollary: N_0 from vanishing anchored coefficients
    spike_ok = True
    for p in primes:
        for n in lengths:
            for k in (2, 3):
                if n < k:
                    continue
                weights = staircase(k)
                classes = gap_classes(n, k, weights, p)
                unpinned = sum(n - span for c, span in classes if c == 0)
                pinned = sum(1 for c, _ in classes if c == 0)
                if unpinned != ek_enum(n, k, weights, p)[0]:
                    spike_ok = False
                pinned_enum = sum(
                    1 for qs in combinations(range(1, n), k - 1)
                    if (weights[0] + sum(a * pow(2, q, p) for a, q in
                                         zip(weights[1:], qs))) % p == 0)
                if pinned != pinned_enum:
                    spike_ok = False
    checker.check('spike corollary (iv): N_0 unpinned == ray slack '
                  'sum and N_0 pinned == vanishing-shape count',
                  spike_ok)

    closed_ok = all(
        k2_closed_form(p, n) == ek_enum(n, 2, staircase(2), p)[0]
        for p in (5, 7, 11, 13, 17, 23, 101) for n in (2, 5, 11))
    checker.check('k = 2 closed form on the 21-pair (p, n) battery',
                  closed_ok)

    # 4b. two-sided avoider criterion witnesses
    checker.check('p = 17 order obstruction: -3 not in <2> mod 17',
                  (-3) % 17 not in doubling_orbit(17))
    checker.check('p = 17 avoids every k = 2 window length n <= 12',
                  all(k2_closed_form(17, n) == 0 for n in range(2, 13)))
    orbit13 = doubling_orbit(13)
    checker.check('p = 13 range obstruction setup: 2 is a primitive '
                  'root mod 13 and -3 IS in <2>',
                  len(orbit13) == 12 and (-3) % 13 in orbit13)
    checker.check('p = 13: zero k = 2 hits through n = 10, first hit '
                  'exactly at n = 11 (sharp)',
                  all(k2_closed_form(13, n) == 0 for n in range(2, 11))
                  and k2_closed_form(13, 11) > 0)
    checker.check('p = 5 hit control: strictly positive N_0 at every '
                  'window length 2 <= n <= 12',
                  all(k2_closed_form(5, n) > 0 for n in range(2, 13)))

    # 4c. avoider rungs at tight windows; hitting-prime controls
    rungs = AVOIDERS_QUICK if quick else AVOIDERS_QUICK + AVOIDERS_FULL
    avoid_ok = True
    for k, p in rungs:
        n = n_min(k)
        weights = staircase(k)
        classes = gap_classes(n, k, weights, p)
        ray_unpinned = sum(n - span for c, span in classes if c == 0)
        ray_pinned = sum(1 for c, _ in classes if c == 0)
        enum = ek_enum(n, k, weights, p)
        dp_zero, dp_total = n0_unpinned_dp(n, k, weights, p)
        if not (ray_unpinned == enum[0] == dp_zero == 0
                and ray_pinned == 0
                and sum(enum) == dp_total == comb(n, k)
                and len(classes) == comb(n - 1, k - 1)):
            avoid_ok = False
    checker.check('avoider rungs at tight n = n_min(k): enumeration '
                  '== ray count == DP [0]-coefficient == 0 with '
                  f'binomial checksums, {len(rungs)} rungs', avoid_ok)

    controls_ok = all(
        n0_unpinned_dp(n_min(k), k, staircase(k), p)[0] > 0
        for k, p in HITTING_CONTROLS)
    checker.check('hitting-prime controls (7,23), (8,7), (11,11): '
                  'strictly positive N_0 at tight n', controls_ok)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
