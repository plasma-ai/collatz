#!/usr/bin/env python3
"""Reviewer's independent recount of N3(k) for L21 clause (i).

Route A (orbit enumeration, vectorized): iterate the actual shortcut
map T on every n in [2^20, 2^21) with numpy int64, track the odd-step
count a_j, and mark survival at level j by a_j >= t_j where
t_j = min{a : 3^a > 2^j} is precomputed by exact integer comparison.
N3(k) for every k <= 20 is read off one pass: the number of n
surviving through level k, divided by 2^(20-k) (each class mod 2^k
has exactly 2^(20-k) representatives in the window). This route uses
the map, not parity words, so it also exercises the class-word
correspondence, and it never runs the author's forward DP.

Route B (backward memoized recursion, bit_length primitive): g(j, a)
= number of surviving completions of a surviving state (j, a) to
length k; N3(k) = g(0, 0). The test 3^a > 2^j is evaluated as
(3^a).bit_length() > j, which is equivalent because 3^a != 2^j for
j >= 1 (and at j = 0, bit_length(1) = 1 > 0 while 1 > 1 is false --
the level-0 boundary is never tested by either route, as the
statement's intended range is 1 <= j <= k).

Route C: the partition identity 2^k = N3(k) + sum_{j<=k} FD(j) 2^(k-j)
with FD(j) the number of classes mod 2^j first dipping at j, both
sides computed from Route B tables.

Also: exact truncations, trailing zeros of N3(40), Beatty list.
"""

import sys
from functools import lru_cache

import numpy as np

K20 = 20
K40 = 40


def thresholds(kmax):
    """t_j = min{a >= 0 : 3^a > 2^j} for j = 0..kmax, by exact comparison."""
    t = []
    for j in range(kmax + 1):
        a = 0
        while 3 ** a <= 2 ** j:
            a += 1
        t.append(a)
    return t


def route_a_orbits(k):
    t = thresholds(k)
    n = np.arange(2 ** k, 2 ** (k + 1), dtype=np.int64)
    v = n.copy()
    a = np.zeros_like(v)
    alive = np.ones(v.shape, dtype=bool)
    counts = {}
    words = np.zeros_like(v)  # LSB-first parity word packed as an integer
    for j in range(1, k + 1):
        parity = v & 1
        words |= parity << (j - 1)
        a += parity
        v = np.where(parity == 1, (3 * v + 1) >> 1, v >> 1)
        alive &= a >= t[j]
        survivors = int(alive.sum())
        assert survivors % 2 ** (k - j) == 0, (j, survivors)
        counts[j] = survivors // 2 ** (k - j)
    # Terras bijection at level k: all 2^k words distinct across the window
    distinct_words = len(np.unique(words))
    return counts, distinct_words, int(v.max())


def route_b_backward(k):
    @lru_cache(maxsize=None)
    def g(j, a):
        if j == k:
            return 1
        total = 0
        for bit in (0, 1):
            a2 = a + bit
            if (3 ** a2).bit_length() > j + 1:
                total += g(j + 1, a2)
        return total

    return g(0, 0), g


def route_b_tables(kmax):
    """Forward tables f_j(a) computed with the bit_length primitive, for FD."""
    f = [{0: 1}]
    for j in range(1, kmax + 1):
        nxt = {}
        for a, c in f[j - 1].items():
            for bit in (0, 1):
                a2 = a + bit
                if (3 ** a2).bit_length() > j:
                    nxt[a2] = nxt.get(a2, 0) + c
        f.append(nxt)
    return f


def main():
    ok = True

    def check(name, cond):
        nonlocal ok
        print(f"  [{'ok' if cond else 'FAIL'}] {name}")
        ok = ok and cond

    # Route A
    counts_a, distinct, vmax = route_a_orbits(K20)
    print(f"Route A: max orbit value {vmax} (int64 safe: {vmax < 2**62})")
    check(f"Route A: Terras bijection at k = {K20}: {distinct} distinct words of 2^{K20}",
          distinct == 2 ** K20)
    check("Route A: N3(20) = 27328", counts_a[20] == 27328)
    print("  Route A N3(k), k = 1..20:", [counts_a[k] for k in range(1, K20 + 1)])

    # Route B
    n40, _ = route_b_backward(K40)
    n20, _ = route_b_backward(K20)
    check("Route B: N3(20) = 27328", n20 == 27328)
    check("Route B: N3(40) = 6402835000", n40 == 6402835000)
    tables = route_b_tables(K40)
    n3 = [sum(tables[j].values()) for j in range(K40 + 1)]
    check("Route A == Route B for every k <= 20",
          all(counts_a[k] == n3[k] for k in range(1, K20 + 1)))
    check("Route B tables agree with backward recursion at k = 20, 40",
          n3[20] == n20 and n3[40] == n40)
    check("nonemptiness N3(k) >= 1 for all 1 <= k <= 40",
          all(n3[k] >= 1 for k in range(1, K40 + 1)))
    check("all-ones class survives: f_k(k) == 1 for all 1 <= k <= 40",
          all(tables[k].get(k, 0) == 1 for k in range(1, K40 + 1)))

    # Route C: partition identity
    fd = {}
    for j in range(1, K40 + 1):
        dipping = [a for a in tables[j - 1] if (3 ** a).bit_length() == j]
        assert len(dipping) <= 1
        fd[j] = tables[j - 1][dipping[0]] if dipping else 0
    identity = all(
        2 ** k == n3[k] + sum(fd[j] * 2 ** (k - j) for j in range(1, k + 1))
        for k in range(1, K40 + 1))
    check("Route C: 2^k = N3(k) + sum FD(j) 2^(k-j) for all k <= 40", identity)
    print("  FD(j) for j = 1..30:", [fd[j] for j in range(1, 31)])
    check("FD(j) > 0 exactly at Beatty levels j <= 40",
          {j for j in range(1, K40 + 1) if fd[j] > 0}
          == {(3 ** a).bit_length() for a in range(0, 30)
              if (3 ** a).bit_length() <= K40})

    # Truncations (exact rational arithmetic)
    from fractions import Fraction
    fr20 = Fraction(27328, 2 ** 20)
    fr40 = Fraction(6402835000, 2 ** 40)
    print(f"  27328/2^20 = {fr20} = exact decimal {27328 / 2**20!r}")
    check("truncation of N3(20)/2^20 to 8 digits is 0.02606201",
          (27328 * 10 ** 8) // 2 ** 20 == 2606201)
    check("exact decimal of 27328/2^20 is 0.02606201171875",
          Fraction('0.02606201171875') == fr20)
    print(f"  6402835000/2^40 = {fr40}; 10^12 * fr40 floor = {(6402835000 * 10**12) // 2**40}")
    check("truncation of N3(40)/2^40 to 8 digits is 0.00582334",
          (6402835000 * 10 ** 8) // 2 ** 40 == 582334)
    check("N3(40) ends in exactly three zeros", 6402835000 % 1000 == 0
          and 6402835000 % 10000 != 0)

    # Beatty list in the statement
    listed = [1, 2, 4, 5, 7, 8, 10, 12, 13, 15, 16, 18, 20, 21, 23, 24, 26, 27, 29]
    computed = [(3 ** a).bit_length() for a in range(len(listed))]
    check(f"Beatty list matches bit_length(3^a), a = 0..{len(listed)-1}",
          computed == listed)
    import math
    check("floor(a log2 3) + 1 (float) agrees with bit_length(3^a) for a <= 2000",
          all(math.floor(a * math.log2(3)) + 1 == (3 ** a).bit_length()
              for a in range(0, 2001)))

    print("ALL PASS" if ok else "SOME FAIL")
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
