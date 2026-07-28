#!/usr/bin/env python3
"""Leg C -- robustness theorem (ii) mechanics and frontier (iv) arithmetic.

Instance-level attacks on the load-bearing quantifier: "E contains no
AP-tail => every killer layer keeps survivors above every bound". Two
E shapes, both containing no AP-tail, one of density 0 and one of density
1/2 (stressing that the hypothesis class is not a sparsity class):

  E1 = {x : nu2(x+1) >= bitlen(x) // 3}   (growing threshold, density-0
       family; author's uses // 4 and per-dyadic-block AP counting --
       this one uses a different parameter and a direct definitional scan)
  E2 = {x : popcount(x) odd}              (Thue-Morse odious numbers,
       density 1/2)

plus the frontier arithmetic: deep-tail schedule exact costs and the
(C3)/(C4)-only escape floor 2 * 2^-(K+T0). Exact integer/Fraction
arithmetic only; no floats.

Would-fail inputs: a layer whose survivors off E1/E2 are bounded (the
theorem's realization hypothesis failing), a deep-tail cost differing
from the closed form, or a jump-tail floor differing from 2 * 2^-(K+T0).
"""

import sys
from fractions import Fraction

FAILURES = []


def check(name, ok):
    print(f"{'PASS' if ok else 'FAIL'}  {name}")
    if not ok:
        FAILURES.append(name)


def nu2(n):
    assert n > 0
    return (n & -n).bit_length() - 1


def in_e1(x):
    return nu2(x + 1) >= x.bit_length() // 3


def in_e2(x):
    return x.bit_count() % 2 == 1


def climb(t, w):
    return (1 << t) * (2 * w + 1) - 1


def main():
    # C1: E1 has small, shrinking density on nested windows (exact
    # definitional scan, no per-block AP arithmetic).
    counts = {}
    for L in (12, 14, 16, 18):
        counts[L] = sum(1 for x in range(1, (1 << L) + 1) if in_e1(x))
    dens = {L: Fraction(counts[L], 1 << L) for L in counts}
    check(
        "C1 E1 density exact scan: strictly shrinking along 2^12..2^18, "
        "halved from 2^12 to 2^18, below 1/30",
        dens[14] < dens[12] and dens[16] < dens[14]
        and dens[18] < dens[16]
        and dens[18] < dens[12] / 2
        and dens[18] < Fraction(1, 30),
    )

    # C2: per layer t, E1 catches exactly the finite bitlen-prefix.
    ok = True
    for t in (3, 5, 8):
        for x in (climb(t, w) for w in range(0, 1 << 10)):
            ok &= in_e1(x) == (x.bit_length() <= 3 * t + 2)
    check(
        "C2 E1 on CLIMB layer t is exactly the finite prefix "
        "{bitlen <= 3t+2} (the named failed escape's mechanism)", ok,
    )

    # C3: survivors above every bound, off E1: explicit deep members.
    ok = True
    for t in (3, 5, 8):
        for bits in (60, 130, 400):
            w = 1 << (bits - t - 1)
            x = climb(t, w)
            ok &= x > 1 << (bits - 1)
            ok &= nu2(x + 1) == t
            ok &= not in_e1(x)
    check(
        "C3 CLIMB layer survivors off E1 above 2^59, 2^129, 2^399 "
        "(unbounded-survivor witnesses, exact)", ok,
    )

    # C4: survivors above bounds off E2 (density-1/2 E), every layer:
    # bounded search over w, fail-loud cap.
    ok = True
    for t in (3, 5, 9):
        for bits in (60, 130):
            base_w = 1 << (bits - t - 1)
            found = None
            for j in range(64):
                x = climb(t, base_w + j)
                if not in_e2(x):
                    found = x
                    break
            if found is None:
                ok = False
            else:
                ok &= found > 1 << (bits - 1)
                ok &= nu2(found + 1) == t
    check(
        "C4 CLIMB layer survivors off E2 (density 1/2, no AP-tail) "
        "above 2^59 and 2^129, found within 64 tries", ok,
    )

    # C5: E2 contains no tail of sampled APs: both popcount parities
    # occur arbitrarily high in every sampled class (witnesses above
    # 2^99).
    ok = True
    for (a, M) in ((7, 8), (0, 32), (31, 32), (5, 1024)):
        for parity in (0, 1):
            found = False
            for j in range(4096):
                x = (1 << 100) + a + M * j
                if x % M == a and x.bit_count() % 2 == parity:
                    found = True
                    break
            ok &= found
    check(
        "C5 E2 hypothesis instance: sampled AP-tails contain both "
        "parities above 2^100 (E2 contains no sampled AP-tail)", ok,
    )

    # C6: deep-tail schedule cost, exact enumeration at (K, m) = (2, 0):
    # already covered per-window in leg A (A6); here the symbolic side:
    # monotone decrease and arbitrarily small.
    K = 2
    def cost(T):
        return Fraction(2, 1 << T) + Fraction(2, 1 << (K + T))
    ok = all(cost(T + 1) < cost(T) for T in range(8, 60))
    ok &= cost(43) < Fraction(1, 1 << 40)
    ok &= all(cost(T) > 0 for T in range(8, 60))
    check(
        "C6 deep-tail cost: positive, strictly decreasing, below 2^-40 "
        "at T = 43 (exact Fractions)", ok,
    )

    # C7: the (C3)/(C4)-only floor: tails of both jump unions from T0,
    # exact enumerated density = 2 * 2^-(K+T0).
    ok = True
    K = 2
    for T0 in (9, 11):
        N = 1 << (K + T0 + 3)
        cnt = 0
        for x in range(1, N + 1):
            v = nu2(x)
            if v == K and nu2((x >> K) + 1) >= T0:
                cnt += 1
            elif v == K - 1 and nu2(3 * (x >> (K - 1)) + 1) >= T0 + 1:
                cnt += 1
        ok &= Fraction(cnt, N) == 2 * Fraction(1, 1 << (K + T0))
    check(
        "C7 (C3)/(C4)-only escape floor: both jump-union tails from "
        "depth T0 have exact density 2 * 2^-(K+T0)", ok,
    )

    # C8: AP-tail positivity instance: exact count on [x*, x* + kM].
    ok = True
    for (a, M, xstar, k) in ((7, 8, 1 << 20, 1000), (129, 256, 1 << 30, 500)):
        cnt = sum(
            1 for x in range(xstar, xstar + k * M + 1) if x % M == a % M
        )
        ok &= cnt >= k - 1 > 0
    check(
        "C8 AP-tail positivity: exact counts >= k - 1 on k-period "
        "windows (lower density 1/M mechanism)", ok,
    )

    if FAILURES:
        print(f"\nleg_c: {len(FAILURES)} FAILURE(S)")
        return 1
    print("\nleg_c: all checks pass")
    return 0


if __name__ == "__main__":
    sys.exit(main())
