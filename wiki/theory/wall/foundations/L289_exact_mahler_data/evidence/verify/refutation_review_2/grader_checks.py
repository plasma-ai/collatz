#!/usr/bin/env python3
"""Grader's checks for the second refutation review of L289.

Self-contained (standard library only, exact integers and Fractions).
Rerun from the repository root:

    python3 wiki/theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_2/grader_checks.py

Exit 0 iff every check prints [ok]. The grader's run is kept beside this
file as grader_checks.log.

Primitives differ from the reviewer's legs (iterated forward differences):
cylinder heads come from series division of the closed generating
function of statement (3), values come back from a head by binomial
inversion f(j) = sum_k binom(j,k) c_k, and U entries come from the
explicit finite-difference sum of statement (4).

  G1. F1 witness: for m <= 10 the head c_0..c_(2^m - 1) of 1_(2^m Z_2),
      read off the generating function, is (-1)^k; inverted, it forces
      f(0) = 1 and f(j) = 0 for 0 < j < 2^m, which no 2^m'-periodic
      function with m' < m satisfies; and for m <= 6, 300 random
      Q-valued locally constant functions of each level m' < m never
      carry that head (they fail it, as the argument says they must).
      Fails if the head differs or a lower-level function carries it.
  G2. F1 upper side: no finite head bounds the level from above (m' >= 2;
      at m' = 1 the sum is the constant 1).
  G3. F3: U_(0,m) = [m = 0]; for odd k <= 41, U_(k,3k+1) = 1; for even
      k >= 2, U_(k,m) = 0 for m > 3k - 2. Fails on any other value.
"""

import random
import sys
from fractions import Fraction
from math import comb

FAIL = []


def check(label, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {label}")
    if not ok:
        FAIL.append(label)


def C(n):
    return 3 * n + 1 if n % 2 else n // 2


def series_div(num, den, K):
    out = []
    for k in range(K + 1):
        acc = num[k] if k < len(num) else 0
        for i in range(1, min(k, len(den) - 1) + 1):
            acc -= den[i] * out[k - i]
        assert acc % den[0] == 0
        out.append(acc // den[0])
    return out


def cylinder_head(m, r, K):
    M = 2 ** m
    num = [0] * r + [comb(M - r - 1, i) for i in range(M - r)]
    den = [comb(M, i) for i in range(M)]          # (1+T)^M - T^M
    return series_div(num, den, K)


def values_from_head(c):
    return [sum(comb(j, k) * c[k] for k in range(j + 1)) for j in range(len(c))]


def head_of(vals, K):
    return [sum((-1) ** (k - j) * comb(k, j) * vals[j] for j in range(k + 1))
            for k in range(K + 1)]


def level(f, n):
    m = 0
    while any(f(j) != f(j % 2 ** m) for j in range(n)):
        m += 1
    return m


def g1():
    print("G1: a finite head forces level >= m (F1)")
    ok = True
    for m in range(1, 11):
        M = 2 ** m
        h = cylinder_head(m, 0, M - 1)
        ok = ok and h == [(-1) ** k for k in range(M)]
        v = values_from_head(h)
        ok = ok and v == [1] + [0] * (M - 1)
        for mp in range(m):
            ok = ok and v[2 ** mp] != v[0]
    check("head of 1_(2^m Z_2) is (-1)^k, k < 2^m; it forces f(0) = 1, "
          "f(j) = 0 for 0 < j < 2^m; no level m' < m fits (m <= 10)", ok)
    rng = random.Random(289)
    ok = True
    for m in range(1, 7):
        M = 2 ** m
        target = [(-1) ** k for k in range(M)]
        for mp in range(m):
            P = 2 ** mp
            for _ in range(300):
                tab = [Fraction(rng.randint(-9, 9), rng.randint(1, 9))
                       for _ in range(P)]
                vals = [tab[j % P] for j in range(M)]
                ok = ok and head_of(vals, M - 1) != target
    check("no random Q-valued function of level m' < m carries that head "
          "(m <= 6, 300 per level)", ok)


def g2():
    print("G2: no finite head bounds the level from above")
    ok = True
    for K in range(0, 20):
        for mp in range(2, 7):
            P = 2 ** mp
            if P <= K + 1:
                continue
            base = [1 if j % 2 == 0 else 0 for j in range(128)]
            bump = [base[j] + (1 if j % P == P - 1 else 0) for j in range(128)]
            ok = ok and head_of(base, K) == head_of(bump, K) \
                and level(lambda j: bump[j % 128], 128) == mp
    check("1_(2Z_2) and 1_(2Z_2) + 1_(2^m' - 1 + 2^m' Z_2) share c_0..c_K "
          "and the second has level m' (K < 20, 2 <= m' <= 6, 2^m' > K + 1)",
          ok)


def u_entry(k, m):
    return sum((-1) ** (k - j) * comb(k, j) * comb(C(j), m)
               for j in range(k + 1))


def g3():
    print("G3: windows of U (F3)")
    check("U_(0,m) = [m = 0] for m < 50 (C(0) = 0, so {c_0} is U-stable)",
          [u_entry(0, m) for m in range(50)] == [1] + [0] * 49)
    check("U_(k,3k+1) = 1 for odd k <= 41",
          all(u_entry(k, 3 * k + 1) == 1 for k in range(1, 42, 2)))
    check("U_(k,m) = 0 for m > 3k - 2 at even 2 <= k <= 40",
          all(u_entry(k, m) == 0 for k in range(2, 41, 2)
              for m in range(3 * k - 1, 3 * k + 6)))


def main():
    g1()
    g2()
    g3()
    if FAIL:
        print(f"{len(FAIL)} CHECK(S) FAILED")
        return 1
    print("ALL GRADER CHECKS PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
