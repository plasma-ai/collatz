#!/usr/bin/env python3
"""Grader re-derivation for the cycle-4 L115 grade (exact integers only).

Route: the driving word from integer powers (nu_m(j) = least a with
m^a > 2^j), the length-L windows collected from the ACTUAL word for
j < 6000, column sums by pushing each unit vector forward through the
truncated DP, then:
  1. the window count equals L + 1 (m = 3, L = 512; m = 5, L = 256);
  2. the recorded lower/upper certificates at m = 3, E in {2, 4, 5, 6, 12}
     and m = 5, E in {2, 4} pass on the occurring windows, and the
     certified-set uppers are below 19/10;
  3. P(18409) holds, P(18408) fails, and 19 * 500^2 > 20 * 483^2;
  4. the part (ii) chain theorems hold against the true S_E(k), k <= 200,
     at small L (4, 6, 8), E in {1, 2, 3, 5}, for every passing rational
     of a test ladder (a failing chain argument would show here);
  5. m = 5, E = 32, L = 256: 2/1 passes, 511/256 fails, 1999/1000 passes,
     1998/1000 fails (the claim's own units for the statement's
     parenthetical "L = 256 is too short to separate from 2").
Rerun from the repository root:
    uv run --no-sync python \
      wiki/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_4/grader_check.py
Exit 0 iff 1-4 pass; item 5 prints its four exact outcomes and also
requires them to be (True, False, True, False). Runtime under a minute.
"""
import sys
from fractions import Fraction


def nus(m, K):
    out, a, p = [], 0, 1
    for j in range(1, K + 1):
        while p <= (1 << j):
            a += 1
            p *= m
        out.append(a)
    return out  # out[j-1] = nu(j)


def svec(m, K):
    nu = nus(m, K)
    return {j: nu[j - 1] - nu[j - 2] for j in range(2, K + 1)}


def step(g, s, E):
    if s == 0:
        return [g[e] + (g[e - 1] if e >= 1 else 0) for e in range(E + 1)]
    return [g[e] + (g[e + 1] if e + 1 <= E else 0) for e in range(E + 1)]


def colsums(block, E):
    cs = []
    for e0 in range(E + 1):
        g = [0] * (E + 1)
        g[e0] = 1
        for s in block:
            g = step(g, s, E)
        cs.append(sum(g))
    return cs


def S_table(m, K, E, s):
    g = [1] + [0] * E
    out = {1: 1}
    for j in range(2, K + 1):
        g = step(g, s[j], E)
        out[j] = sum(g)
    return out


def P(J):
    return (19 ** J * 10 ** 512 * 500 ** (2 * J)
            >= 2 * 20 ** J * 19 ** 512 * 483 ** (2 * J))


CERTS3 = {2: ((5, 3), (7, 4)), 4: ((9, 5), (28, 15)), 5: ((28, 15), (17, 9)),
          6: ((15, 8), (243, 128)), 12: ((19, 10), (39, 20))}
CERTS5 = {2: ((7, 4), (9, 5)), 4: ((15, 8), (39, 20))}


def main():
    ok = True
    W = 6000
    for m, L, certs in ((3, 512, CERTS3), (5, 256, CERTS5)):
        s = svec(m, W + L + 1)
        wins = {tuple(s[j + i] for i in range(1, L + 1))
                for j in range(1, W + 1)}
        print(f'm={m} L={L}: {len(wins)} distinct windows for j <= {W}')
        ok &= len(wins) == L + 1
        for E, ((ln, ld), (un, ud)) in certs.items():
            cs = [c for w in wins for c in colsums(w, E)]
            mn, mx = min(cs), max(cs)
            lo_ok, up_ok = mn * ld ** L > ln ** L, mx * ud ** L < un ** L
            print(f'  E={E}: lower {ln}/{ld} {lo_ok}; upper {un}/{ud} {up_ok}')
            ok &= lo_ok and up_ok
            if m == 3 and E in (2, 4, 5, 6):
                ok &= 10 * un < 19 * ud
    print('P(18409), P(18408):', P(18409), P(18408))
    ok &= P(18409) and not P(18408) and 19 * 500 ** 2 > 20 * 483 ** 2
    ladder = [Fraction(n, d) for n, d in
              ((2, 1), (39, 20), (19, 10), (17, 9), (15, 8), (9, 5), (7, 4),
               (5, 3), (8, 5), (3, 2), (7, 5), (5, 4), (6, 5), (11, 10),
               (101, 100))]
    for m in (3, 5):
        s = svec(m, 4000)
        for L in (4, 6, 8):
            wins = {tuple(s[j + i] for i in range(1, L + 1))
                    for j in range(1, 3000)}
            for E in (1, 2, 3, 5):
                mn = min(min(colsums(w, E)) for w in wins)
                mx = max(max(colsums(w, E)) for w in wins)
                St = S_table(m, 200, E, s)
                for q in ladder:
                    n_, d_ = q.numerator, q.denominator
                    if q > 1 and mn * d_ ** L > n_ ** L:
                        ok &= all(St[k] >= q ** (k - L) for k in St)
                    if 1 < q <= 2 and mx * d_ ** L < n_ ** L:
                        ok &= all(St[k] <= (2 / q) ** L * q ** k for k in St)
    print('chain theorems vs true S_E(k), k <= 200, small L:', ok)
    m, L, E = 5, 256, 32
    s = svec(m, W + L + 1)
    wins = {tuple(s[j + i] for i in range(1, L + 1)) for j in range(1, W + 1)}
    mx = max(max(colsums(w, E)) for w in wins)
    v = (mx < 2 ** L, mx * 256 ** L < 511 ** L,
         mx * 1000 ** L < 1999 ** L, mx * 1000 ** L < 1998 ** L)
    print('m=5 E=32 L=256 upper passes: 2/1, 511/256, 1999/1000, '
          '1998/1000 =', v)
    ok &= v == (True, False, True, False)
    print('ALL OK' if ok else 'FAIL')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
