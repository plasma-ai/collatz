#!/usr/bin/env python3
"""Leg D -- SIGMA/K1 fences: anchors, twin transport, density notions.

Route (disjoint from the author's): the author spot-checks the all-ones
word at ONE big member per (q, s). This leg characterizes the all-ones
class completely -- it enumerates ALL residues mod 2^s, computes each
class's parity word on two distinct big lifts (checking class-determinacy
en route), and verifies the all-ones set is EXACTLY the single predicted
residue -- for both signs c = +-1. Twin layer transport and the
logarithmic/Banach density mechanisms are checked by exact full-period /
shifted-window counting. Exact integer/Fraction arithmetic only.

Would-fail inputs: a second all-ones residue (or a missing one), a word
that differs between lifts of one class (word<->class determinacy
failing), unequal nu2(x+1)/nu2(x-1) layer counts on a full period, a
dyadic block whose class harmonic mass leaves (1/(2M), 1/M), or a window
count off the L/M band by more than 1.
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


def step(x, q, c):
    return x // 2 if x % 2 == 0 else (q * x + c) // 2


def word(x, k, q, c):
    out = []
    for _ in range(k):
        out.append(x % 2)
        x = step(x, q, c)
    return tuple(out)


def main():
    # D1: all-ones class, full characterization, both signs.
    ok = True
    for q in (3, 5, 9):
        inv = None
        for s in (3, 6, 9, 11):
            mod = 1 << s
            inv = pow(q - 2, -1, mod)
            for c, predicted in ((1, (-inv) % mod), (-1, inv % mod)):
                all_ones = []
                ones = tuple([1] * s)
                for a in range(mod):
                    w1 = word(a + (mod << 8), s, q, c)
                    w2 = word(a + (mod << 40) + mod * 17, s, q, c)
                    if w1 != w2:
                        ok = False
                    if w1 == ones:
                        all_ones.append(a)
                ok &= all_ones == [predicted]
    check(
        "D1 all-ones class mod 2^s is exactly {-(q-2)^(-1)} at c = +1 "
        "and {+(q-2)^(-1)} at c = -1 (q in {3,5,9}, s in {3,6,9,11}, "
        "all residues, two lifts each)", ok,
    )

    # D2: at q = 3 the anchors read -1 (committed) and +1 (twin).
    ok = True
    for s in (3, 6, 9, 11):
        mod = 1 << s
        ok &= (-pow(1, -1, mod)) % mod == mod - 1
        ok &= pow(1, -1, mod) % mod == 1
    check("D2 q = 3 anchors: -1 mod 2^s (c=+1) and +1 mod 2^s (twin)",
          ok)

    # D3: climb log-gain K(L_q - 1) > 0 by integer power comparison.
    ok = all(
        q ** K > 2 ** K
        for q in (3, 5, 9) for K in (1, 5, 12)
    )
    check("D3 climb log-gain: q^K > 2^K exactly (q in {3,5,9}, "
          "K in {1,5,12})", ok)

    # D4: twin transport: nu2(x+1)-layer and nu2(x-1)-layer counts agree
    # exactly on full periods.
    ok = True
    for t in (2, 6, 10):
        period = 1 << (t + 2)
        lo = period + 1
        hi = lo + 4 * period - 1
        plus = sum(1 for x in range(lo, hi + 1) if nu2(x + 1) == t)
        minus = sum(1 for x in range(lo, hi + 1) if nu2(x - 1) == t)
        ok &= plus == minus == (4 * period) >> (t + 1)
    check(
        "D4 twin transport: nu2(x+1) and nu2(x-1) layer counts equal "
        "exactly (full periods, t in {2,6,10})", ok,
    )

    # D5: logarithmic-density mechanism: on each dyadic block, the class
    # count is exactly 2^b/M, so the block harmonic mass lies in
    # (1/(2M), 1/M) -- uniform per block, forcing log density = 1/M.
    ok = True
    for (a, M) in ((7, 32), (0, 16), (129, 256)):
        for b in (10, 14, 18):
            lo, hi = 1 << b, (1 << (b + 1)) - 1
            cnt = sum(1 for x in range(lo, hi + 1) if x % M == a % M)
            ok &= cnt == (1 << b) // M
            # every member x has 2^b <= x < 2^(b+1), hence
            # cnt/2^(b+1) < mass < cnt/2^b, i.e. mass in (1/(2M), 1/M).
            ok &= Fraction(cnt, 1 << (b + 1)) == Fraction(1, 2 * M)
            ok &= Fraction(cnt, 1 << b) == Fraction(1, M)
    check(
        "D5 log-density mechanism: exact per-dyadic-block class counts "
        "2^b/M, bracketing block mass in (1/(2M), 1/M)", ok,
    )

    # D6: Banach mechanism: arbitrary shifted windows carry L/M +- 1.
    ok = True
    for (a, M) in ((7, 32), (5, 1024)):
        L = 3 * M + 17
        for start in (1, 1 << 20, (1 << 30) + 12345, (1 << 40) + 7):
            cnt = sum(
                1 for x in range(start, start + L) if x % M == a % M
            )
            ok &= abs(Fraction(cnt) - Fraction(L, M)) <= 1
    check(
        "D6 Banach mechanism: every sampled shifted window of length L "
        "carries L/M +- 1 members of the class", ok,
    )

    if FAILURES:
        print(f"\nleg_d: {len(FAILURES)} FAILURE(S)")
        return 1
    print("\nleg_d: all checks pass")
    return 0


if __name__ == "__main__":
    sys.exit(main())
