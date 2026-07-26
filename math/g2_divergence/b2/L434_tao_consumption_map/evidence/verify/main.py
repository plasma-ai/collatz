#!/usr/bin/env python3
"""V4 independent attack harness for L434 (Tao consumption map).

Legs (independent implementations, no evidence code reused):

A. T1 Step-1 identity -- the load-bearing bridge NOT machine-checked
   by the filed evidence: for every anchored word of length k+1 <= 15
   with a >= m+1 ones, theta_m(T^k x) computed by the direct phase
   fold equals F_m^beta(g_m, ..., g_1) (gaps read inward), for
   arbitrary theta_0 and beta in {1, 5}.
B. Exact FULL (untruncated) law of F_2^1(G) on Z/9 by the period-6
   method: 2^(-h) mod 9 = 5^h has order 6, and P(h = r mod 6) =
   2^(-r) * 64/63 exactly, so the full law is a finite 36-cell sum.
   Certify: mass exactly 0 on 3Z/9, mod-3 marginal exactly
   (0, 1/3, 2/3), TV(F_2, U) >= 1/3 EXACTLY (no truncation), and
   agreement with a truncated table within its tail.
C. The Step-3 duality: P(Bin(k, 1/2) < m) == P(G_1+...+G_m > k)
   exactly (Fractions), k <= 20, m <= 6.
D. Rotation invariance beyond the evidence's +/-1: exact truncated
   TV equal for beta in {1, 5, 7} at m <= 3.

Exit 0 iff no violation found (attack fails to kill).
"""

import sys
from fractions import Fraction
from itertools import product
from math import comb

MOD_CAP = 3 ** 9


def phase_fold(word, beta, theta0, mod):
    theta = theta0 % mod
    inv2 = pow(2, -1, mod)
    for bit in word:
        theta = (3 * theta + beta) * inv2 % mod if bit else \
            theta * inv2 % mod
    return theta


def f_functional(gaps, beta, m):
    """F_m^beta(gaps) from theta = 0 via the defining word."""
    word = []
    for g in gaps:
        word += [1] + [0] * (g - 1)
    return phase_fold(word, beta, 0, 3 ** m)


def leg_a(k_top=14):
    for k in range(2, k_top + 1):
        for bits in product((0, 1), repeat=k):
            word_k = list(bits)                 # V_k(x)
            full = word_k + [1]                 # anchored: pi(T^k x)=1
            ones = [i for i, b in enumerate(full) if b == 1]
            a = len(ones)
            for m in range(1, min(a - 1, 5) + 1):
                # last m+1 ones of the full word, gaps read inward:
                tail = ones[-(m + 1):]
                gaps_inward = [tail[j + 1] - tail[j]
                               for j in range(m)]          # g_m..g_1 rev
                g_rev = tuple(reversed(gaps_inward))        # (g_1..g_m)
                # claim: theta_m(T^k x) = F_m(g_m, ..., g_1) where
                # g_1 is the gap ending at the anchor. gaps_inward,
                # as built, is (i_{a-m}->i_{a-m+1}, ..., ->i_a=k) =
                # (g_m, ..., g_1) in the page's labels ALREADY.
                for beta in (1, 5):
                    want = f_functional(gaps_inward, beta, m)
                    for theta0 in (0, 23):
                        got = phase_fold(word_k, beta, theta0,
                                         MOD_CAP) % 3 ** m
                        if got != want:
                            # try the other reading to diagnose
                            alt = f_functional(g_rev, beta, m)
                            print(f'[KILL] leg A: word={bits} m={m} '
                                  f'beta={beta} theta0={theta0}: '
                                  f'fold={got} F(inward)={want} '
                                  f'F(outward)={alt}')
                            return False
    print(f'[ok] leg A: Step-1 identity theta_m(T^k x) = '
          f'F_m^beta(g_m..g_1), exhaustive anchored words k <= '
          f'{k_top}, m <= 5, beta in (1,5), theta_0-independent')
    return True


def leg_b():
    # full law of F_2^1 by residue classes of (h1, h2) mod 6
    weight = {r: Fraction(1, 2 ** r) * Fraction(64, 63)
              for r in range(1, 7)}
    assert sum(weight.values()) == 1
    law = [Fraction(0)] * 9
    for r1 in range(1, 7):
        for r2 in range(1, 7):
            value = (pow(5, r2, 9) + 3 * pow(5, r1 + r2, 9)) % 9
            law[value] += weight[r1] * weight[r2]
    if sum(law) != 1:
        print('[KILL] leg B: full law does not sum to 1')
        return False
    if any(law[c] != 0 for c in (0, 3, 6)):
        print(f'[KILL] leg B: mass on 3Z/9: {law[0]}, {law[3]}, {law[6]}')
        return False
    p1 = law[1] + law[4] + law[7]
    p2 = law[2] + law[5] + law[8]
    if (p1, p2) != (Fraction(1, 3), Fraction(2, 3)):
        print(f'[KILL] leg B: mod-3 marginal ({p1}, {p2}) != (1/3, 2/3)')
        return False
    tv = sum(abs(p - Fraction(1, 9)) for p in law) / 2
    if tv < Fraction(1, 3):
        print(f'[KILL] leg B: exact full TV(F_2, U) = {tv} < 1/3')
        return False
    # cross-check against a truncated enumeration (cutoff 30)
    trunc = [Fraction(0)] * 9
    tail = Fraction(1)
    for h1 in range(1, 29):
        for h2 in range(1, 31 - h1):
            p = Fraction(1, 2 ** (h1 + h2))
            trunc[f_functional((h1, h2), 1, 2)] += p
            tail -= p
    if any(abs(law[c] - trunc[c]) > tail for c in range(9)):
        print('[KILL] leg B: full law disagrees with truncation '
              'beyond tail')
        return False
    print(f'[ok] leg B: exact full m=2 law via period-6 method: '
          f'TV = {tv} (= {float(tv):.6f}) >= 1/3 exactly, unit '
          f'support exact, matches truncation within tail')
    return True


def leg_c():
    for k in range(1, 21):
        for m in range(1, 7):
            binom = sum(Fraction(comb(k, j), 2 ** k) for j in range(m))
            # P(sum of m iid Geom(1/2) > k): 1 - sum over tuples with
            # sum <= k = 1 - sum_{s=m..k} C(s-1, m-1) 2^(-s)
            geom = 1 - sum(Fraction(comb(s - 1, m - 1), 2 ** s)
                           for s in range(m, k + 1))
            if binom != geom:
                print(f'[KILL] leg C: duality fails at k={k} m={m}: '
                      f'{binom} vs {geom}')
                return False
    print('[ok] leg C: Bin/Geom duality exact for k <= 20, m <= 6')
    return True


def leg_d():
    for m in (1, 2, 3):
        mod = 3 ** m
        tvs = []
        for beta in (1, 5, 7):
            dist = [Fraction(0)] * mod
            for gaps in _tuples(m, 18):
                dist[f_functional(gaps, beta, m)] += \
                    Fraction(1, 2 ** sum(gaps))
            tvs.append(sum(abs(p - Fraction(1, mod)) for p in dist) / 2)
        if len(set(tvs)) != 1:
            print(f'[KILL] leg D: TV differs across unit betas at '
                  f'm={m}: {tvs}')
            return False
    print('[ok] leg D: truncated TV identical across beta in (1,5,7), '
          'm <= 3')
    return True


def _tuples(m, budget):
    if m == 0:
        yield ()
        return
    for g in range(1, budget - m + 2):
        for rest in _tuples(m - 1, budget - g):
            yield (g,) + rest


def main():
    ok = leg_a() and leg_b() and leg_c() and leg_d()
    print('ATTACK FAILED TO KILL' if ok else 'ATTACK SUCCEEDED (KILL)')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
