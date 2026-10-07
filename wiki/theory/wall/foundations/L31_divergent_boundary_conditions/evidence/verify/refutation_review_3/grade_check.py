#!/usr/bin/env python3
"""Grader cross-checks for the L31 refutation-charge review 3.

Run from the repository root (standard library only, about 15 s):

    python3 wiki/theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_3/grade_check.py

Exits 0 iff every check holds. Route: the cycle equation of (i),
n_0 (2^e - q^a) = rho_p, solved for every cyclically golden-mean parity
word up to a period bound (q n + c charter-style maps: C with p <= 24,
3n-1 and 5n+1 with p <= 20), each solution confirmed by running the map.
This finds cycles from parity words, not from starting points, so it is
structurally different from both the evidence program and the reviewer's
leg 5. It checks that every C-cycle found has 2^e > 3^a and p <= 3a and
lies on (1, 4, 2); every 3n-1 cycle has 3^a > 2^e; every 5n+1 cycle has
2^e > 5^a. It also recomputes from actual orbits (n_0 <= 4096,
k <= 400) the equality sets of the floor chain n_0 8^a(k) >= 2^k
(exactly {(2^m, m + 3j)}) and of the envelope n_k^2 <= n_0^2 2^(k+3)
(exactly {(1, 1)}), the ceiling 2 a(k) <= k + 1, the one-step bound
|alpha_k - alpha_(k-1)| <= 1/(k-1) behind the (iii)(e) interpolation,
and the integer constants of (iv) and (vi).
"""
import sys
from fractions import Fraction
from itertools import product
import math

def words(p):
    # golden-mean-free words for 3n+-1 / 5n+1 charter maps: no 11, cyclically
    for w in product((0, 1), repeat=p):
        if any(w[i] and w[(i + 1) % p] for i in range(p)):
            continue
        yield w

def cycle_solutions(q, c, pmax):
    # n0 * 2^e = q^a n0 + rho, rho_{k+1} = q rho + c 2^e at odd steps
    sols = set()
    for p in range(1, pmax + 1):
        for w in words(p):
            a = sum(w); e = p - a
            if a == 0:
                continue
            rho = 0; ee = 0
            for bit in w:
                if bit:
                    rho = q * rho + c * 2 ** ee
                else:
                    ee += 1
            den = 2 ** e - q ** a
            if den == 0 or rho % den:
                continue
            n0 = rho // den
            if n0 <= 0:
                continue
            # verify parity word is realised
            n = n0; ok = True
            for bit in w:
                if n % 2 != bit:
                    ok = False; break
                n = n // 2 if n % 2 == 0 else q * n + c
            if ok and n == n0:
                sols.add((p, a, n0))
    return sols

ok = True
c_sols = cycle_solutions(3, 1, 24)
mins = {}
for p, a, n0 in c_sols:
    ok &= 2 ** (p - a) > 3 ** a and p <= 3 * a
print('C cycle-equation solutions p<=24 (p,a,n0):', sorted(c_sols)[:6], '...', len(c_sols))
ok &= {n0 for _, _, n0 in c_sols} <= {1, 2, 4}
m_sols = cycle_solutions(3, -1, 20)
odd_starts = sorted({(p, a, n0) for p, a, n0 in m_sols if n0 % 2 == 1 and p <= 18})
print('3n-1 odd-start solutions p<=18:', odd_starts)
for p, a, n0 in m_sols:
    ok &= 3 ** a > 2 ** (p - a)
f_sols = cycle_solutions(5, 1, 20)
print('5n+1 odd-start solutions p<=20:', sorted({(p, a, n0) for p, a, n0 in f_sols if n0 % 2}))
for p, a, n0 in f_sols:
    ok &= 2 ** (p - a) > 5 ** a
# floor chain equality set and envelope maximum, n0 <= 4096, k <= 400
eq = set(); env_eq = set()
for n0 in range(1, 4097):
    n, a = n0, 0
    for k in range(0, 401):
        if n0 * 8 ** a == 2 ** k: eq.add((n0, k))
        ok &= n0 * 8 ** a >= 2 ** k
        if n * n == n0 * n0 * 2 ** (k + 3): env_eq.add((n0, k))
        ok &= n * n <= n0 * n0 * 2 ** (k + 3)
        ok &= 2 * a <= k + 1
        if n % 2: a += 1
        n = n // 2 if n % 2 == 0 else 3 * n + 1
pred = {(2 ** m, m + 3 * j) for m in range(13) for j in range(200) if m + 3 * j <= 400}
ok &= eq == pred and env_eq == {(1, 1)}
print('floor equality set == {(2^m, m+3j)}:', eq == pred, 'envelope equality:', sorted(env_eq))
# interpolation bound between C-times k(m) (sharper: <= 1/k)
for n0 in range(1, 3001):
    n, a, k = n0, 0, 0
    pref = []
    while k < 300:
        pref.append(a); a += n % 2; n = n // 2 if n % 2 == 0 else 3 * n + 1; k += 1
    pref.append(a)
    for k in range(2, 300):
        ok &= abs(Fraction(pref[k], k) - Fraction(pref[k - 1], k - 1)) <= Fraction(1, k - 1)
# constants
ok &= 2 ** 60 == 1152921504606846976 and 6 ** 23 == 789730223053602816
ok &= 3 ** 1 * 2 * Fraction(10, 9) == Fraction(20, 3) and Fraction(20, 3) < 8
ok &= 6 ** 2 == 36 and 2 ** 5 == 32 and 6 ** 7 == 279936 and 2 ** 18 == 262144
print('ALL OK' if ok else 'FAIL')
sys.exit(0 if ok else 1)
