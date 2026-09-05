#!/usr/bin/env python3
"""Evidence for L59 (unipotent transfer-matrix identity).

What this checks
----------------
1. DP == enumeration on the reference range: for the rungs
   (n_min(k), k) and (n_min(k) + 1, k), 2 <= k <= 14
   (n_min(k) = min{n : 2^n > 3^k}), and every prime p | 2^n - 3^k
   with p not in {2, 3} -- exactly 45 rung-prime pairs -- the O(nkp)
   group-ring dynamic program of claim (c) and a brute-force
   enumeration of all C(n-1, k-1) admissible pinned parity vectors
   produce the SAME full residue distribution (c_r)_r of
   rho(q) = sum 3^{k-i} 2^{q_i} mod p, entrywise, each summing to
   C(n-1, k-1). --quick restricts to k <= 8 (21 pairs).
2. Third implementation, small rungs: the naive k x k matrix product
   over the group ring Z[Z/p] (claims (b)/(c) read literally, no DP
   shortcut) reproduces the same distribution on every reference
   pair with k <= 5.
3. Weight-independence (sign-indifference witness): the unpinned
   identity (a) is checked over Z with collision-free weights
   (distinct primes as superdiagonal values) for every (n, k) with
   k <= n <= 7: corner entry of the unipotent product equals the
   nested-sum enumeration as exact integers. The identity never
   consults the 3n+1 sign; any analog system's weights satisfy it
   verbatim.

Exact integer arithmetic only. Deterministic. Built on the shared
``tools`` harness (Checker transcript, standard --quick flag).

Runtime: ~0.1 s (--quick), ~9 s (default = full; the k = 13, 14
enumerations dominate).
"""

import sys
from itertools import combinations
from math import comb

from tools import Checker, evidence_parser

FULL_K = 14
QUICK_K = 8
PAIR_COUNT_FULL = 45
PAIR_COUNT_QUICK = 21


def n_min(k):
    """min{n : 2^n > 3^k}."""
    return (3**k).bit_length()


def small_primes(x):
    """Distinct prime factors of x by trial division (x < 2^25 here)."""
    out, d = set(), 2
    while d * d <= x:
        while x % d == 0:
            out.add(d)
            x //= d
        d += 1
    if x > 1:
        out.add(x)
    return out


def reference_pairs(k_max):
    """(n, k, p) triples of the reference rung-prime range."""
    for k in range(2, k_max + 1):
        for n in (n_min(k), n_min(k) + 1):
            for p in sorted(small_primes(2**n - 3**k) - {2, 3}):
                yield n, k, p


def rho_values(n, k):
    """Exact rho(q) over all admissible pinned vectors (q_1 = 0)."""
    weights = [3 ** (k - i) for i in range(1, k + 1)]
    pow2 = [2**t for t in range(n)]
    base = weights[0]
    return [base + sum(w * pow2[t] for w, t in zip(weights[1:], rest))
            for rest in combinations(range(1, n), k - 1)]


def distribution_dp(n, k, p):
    """Residue distribution of rho mod p by the O(nkp) group-ring DP:
    f[i][r] = ways to place slots 1..i on scanned positions with
    partial sum == r (mod p); slot 1 pinned at position 0."""
    f = [[0] * p for _ in range(k + 1)]
    f[1][pow(3, k - 1, p)] = 1
    pow2 = 1
    for q in range(1, n):
        pow2 = (pow2 * 2) % p
        for i in range(min(q + 1, k), 1, -1):
            w = (pow(3, k - i, p) * pow2) % p
            row, prev = f[i], f[i - 1]
            for r in range(p):
                c = prev[r]
                if c:
                    row[(r + w) % p] += c
    return f[k]


def distribution_matrix(n, k, p):
    """Residue distribution by the naive pinned matrix product over
    Z[Z/p]: k x k unipotent bidiagonal matrices with group-ring
    entries (integer coefficient vectors of length p), multiplied
    with no DP shortcut; the (0, k-1) entry times e_{3^{k-1}} is the
    distribution."""
    zero = tuple([0] * p)
    one = tuple([1] + [0] * (p - 1))

    def basis(c):
        v = [0] * p
        v[c % p] = 1
        return tuple(v)

    def add(u, v):
        return tuple(a + b for a, b in zip(u, v))

    def mul(u, v):
        w = [0] * p
        for i, a in enumerate(u):
            if a:
                for j, b in enumerate(v):
                    if b:
                        w[(i + j) % p] += a * b
        return tuple(w)

    prod = [[one if i == j else zero for j in range(k)] for i in range(k)]
    for q in range(1, n):
        m = [[one if i == j else zero for j in range(k)] for i in range(k)]
        for j in range(k - 1):
            m[j][j + 1] = basis(3 ** (k - (j + 2)) * 2**q)
        new = [[zero] * k for _ in range(k)]
        for i in range(k):
            for j in range(k):
                acc = zero
                for t in range(k):
                    acc = add(acc, mul(prod[i][t], m[t][j]))
                new[i][j] = acc
        prod = new
    return list(mul(prod[0][k - 1], basis(3 ** (k - 1))))


def unpinned_identity_holds(n, k):
    """Check claim (a) over Z with collision-free weights: assign the
    (slot j, position q) weight the (j*n + q)-th odd prime; compare
    the corner entry of the unipotent product against the nested-sum
    enumeration, as exact integers."""
    primes, x = [], 3
    while len(primes) < k * n:
        if all(x % r for r in primes):
            primes.append(x)
        x += 2

    def weight(j, q):  # slot j (1-based), position q
        return primes[(j - 1) * n + q]

    # corner entry of M_0 ... M_{n-1}, (k+1) x (k+1) over Z
    prod = [[1 if i == j else 0 for j in range(k + 1)]
            for i in range(k + 1)]
    for q in range(n):
        m = [[1 if i == j else 0 for j in range(k + 1)]
             for i in range(k + 1)]
        for j in range(k):
            m[j][j + 1] = weight(j + 1, q)
        prod = [[sum(prod[i][t] * m[t][j] for t in range(k + 1))
                 for j in range(k + 1)] for i in range(k + 1)]
    corner = prod[0][k]

    nested = 0
    for ts in combinations(range(n), k):
        term = 1
        for j, t in enumerate(ts, start=1):
            term *= weight(j, t)
        nested += term
    return corner == nested


def main():
    arguments = evidence_parser(
        'Verify L59: transfer-matrix DP == enumeration on the '
        'reference rung-prime pairs, naive group-ring product on '
        'small rungs, and the arbitrary-weights ring identity.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()

    k_max = QUICK_K if quick else FULL_K
    expect_pairs = PAIR_COUNT_QUICK if quick else PAIR_COUNT_FULL

    pairs = list(reference_pairs(k_max))
    checker.check(f'reference range yields exactly {expect_pairs} '
                  f'rung-prime pairs (k <= {k_max})',
                  len(pairs) == expect_pairs)

    all_match, all_sum = True, True
    enum_cache = {}
    for n, k, p in pairs:
        dp = distribution_dp(n, k, p)
        if (n, k) not in enum_cache:
            enum_cache[n, k] = rho_values(n, k)
        enum = [0] * p
        for v in enum_cache[n, k]:
            enum[v % p] += 1
        if dp != enum:
            all_match = False
            break
        if sum(dp) != comb(n - 1, k - 1):
            all_sum = False
            break
    checker.check('DP residue distribution == enumeration '
                  'distribution entrywise on every rung-prime pair',
                  all_match)
    checker.check('every distribution sums to C(n-1, k-1)', all_sum)

    small = [(n, k, p) for n, k, p in pairs if k <= 5]
    matrix_ok = all(
        distribution_matrix(n, k, p) == distribution_dp(n, k, p)
        for n, k, p in small)
    checker.check('naive group-ring matrix product == DP on all '
                  f'{len(small)} small-rung pairs (k <= 5)', matrix_ok)

    weights_ok = all(unpinned_identity_holds(n, k)
                     for n in range(1, 8) for k in range(1, n + 1))
    checker.check('unpinned identity (a) over Z with collision-free '
                  'arbitrary weights, all k <= n <= 7', weights_ok)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
