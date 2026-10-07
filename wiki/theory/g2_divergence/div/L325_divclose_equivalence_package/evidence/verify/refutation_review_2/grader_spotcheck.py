#!/usr/bin/env python3
"""Grader's spot-check for the second refutation-charge review of L325.

Written by the grader, independent of the author's evidence/main.py and
of the reviewer's review_checks.py, on seeds neither program used. The
logarithm enclosures use the standard library's decimal ln at 80 digits
with an explicit error margin, a primitive neither earlier program uses.

Legs
----
1. Mod-3 lemma (b): for every odd x in (3*10^5, 4*10^5], the next odd
   point x' = (3x+1)/2^v satisfies x' == (-1)^v (mod 3); and along the
   first 200 odd points (or down to 1) of eight large seeds (up to
   10^30 scale).
2. Constants of (c): on every prefix of eight fresh orbits (up to 300
   odd points each, stopping at 1) 3 ln P_p <= sum 1/x_j <= (18/5) ln P_p with the
   decimal enclosure; the per-term ratio (1/x)/ln(1+1/(3x)) is at most
   1/ln(4/3) < 3.477 for x = 1..2000. Negative control: the upper
   constant 3.4 fails at x = 1.
3. (I1)/(I2) exact in Fractions on the same fresh orbits.
4. Dyadic bracket on every prefix: sum V_j 2^-(j+1) < sum 1/x <=
   sum V_j 2^-j, the block found by bit length.
5. Window ledger and W-tame bound of (e) on all pairs s_0 < k of four
   fresh T-trajectories (180 steps), W in {-1, 5/2, 4}, the half-integer
   W tested as 3^(2 O_k) <= 2^(2N + 5); each tame value is checked
   strictly below x_(s_0) 2^W P_(whole prefix).
6. Hand instance: seed 7, s_0 = 0, k = 3 (values 7, 11, 17, 26):
   26 * 2^3 = 7 * 3^3 * (22/21)(34/33)(52/51) = 208, and k = 3 is
   2-tame (27 <= 32) with 26 <= 28 * P_win.

Rerun from the repository root:

    uv run --no-sync python wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_2/grader_spotcheck.py

Exit 0 iff every leg passes. Output kept as grader_spotcheck.log.
"""

import random
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 80
EPS = Decimal(10) ** -70  # far above decimal ln's rounding error
results = []


def check(name, ok):
    results.append(ok)
    print(f'  [{"ok" if ok else "FAIL"}] {name}')


def syr(x):
    y, v = 3 * x + 1, 0
    while y % 2 == 0:
        y //= 2
        v += 1
    return y, v


def odd_orbit(x, count):
    """Odd points x_0, x_1, ... (at most count), stopping at 1 so that
    the points are pairwise distinct."""
    while x % 2 == 0:
        x //= 2
    points, vals = [x], []
    while points[-1] != 1 and len(points) < count:
        y, v = syr(points[-1])
        points.append(y)
        vals.append(v)
    return points, vals


def ln_bounds(x):
    """[lo, hi] for ln(1 + 1/(3x)) as Decimals."""
    val = (Decimal(1) + Decimal(1) / (Decimal(3) * Decimal(x))).ln()
    return val - EPS, val + EPS


# -- 1. mod-3 lemma ------------------------------------------------------
ok = True
for x in range(300001, 400001, 2):
    y, v = syr(x)
    if y % 3 != (1 if v % 2 == 0 else 2):
        ok = False
check('1 (b) one-step congruence, all odd x in (3e5, 4e5]', ok)
rng = random.Random(20261007)
seeds = [rng.getrandbits(100) | 1 for _ in range(6)] + [3**40 + 2, 10**30 + 7]
ok = True
for s in seeds:
    points, vals = odd_orbit(s, 200)
    for j in range(1, len(points)):
        if points[j] % 3 != (1 if vals[j - 1] % 2 == 0 else 2):
            ok = False
check('1 (b) congruence along the odd points of eight large seeds', ok)

# -- 2. constants ----------------------------------------------------------
ok = True
orbits = [odd_orbit(s, 300) for s in seeds]
for points, _ in orbits:
    lo = hi = Decimal(0)
    recip = Fraction(0)
    for x in points:
        a, b = ln_bounds(x)
        lo, hi, recip = lo + a, hi + b, recip + Fraction(1, x)
        r = Decimal(recip.numerator) / Decimal(recip.denominator)
        if not (3 * hi <= r <= Decimal(18) / 5 * lo):
            ok = False
check('2 (c) 3 ln P_p <= sum 1/x_j <= (18/5) ln P_p, every prefix', ok)
lo1, hi1 = ln_bounds(1)
top = 1 / lo1
ok = Decimal('3.476') < 1 / hi1 and top < Decimal('3.477')
for x in range(1, 2001):
    a, b = ln_bounds(x)
    ratio_hi = Decimal(1) / Decimal(x) / a
    ratio_lo = Decimal(1) / Decimal(x) / b
    if not (3 < ratio_lo and ratio_hi <= top + EPS * 10**6):
        ok = False
check('2 per-term ratio in (3, 1/ln(4/3)], 1/ln(4/3) in (3.476, 3.477)', ok)
check('2 negative control: upper constant 3.4 fails at x = 1',
      Decimal(1) > Decimal('3.4') * hi1)

# -- 3. identities (I1), (I2) ---------------------------------------------
ok = True
for points, vals in orbits:
    x0, e, prod, rsum = points[0], 0, Fraction(1), Fraction(0)
    for p in range(len(points)):
        if 2**e * points[p] != 3**p * x0 * prod:
            ok = False
        if Fraction(points[p] * 2**e, 3**p) != x0 + rsum / 3:
            ok = False
        if p < len(vals):
            rsum += Fraction(2**e, 3**p)
            prod *= 1 + Fraction(1, 3 * points[p])
            e += vals[p]
check('3 (I1) and (I2) exact on every prefix, eight fresh orbits', ok)

# -- 4. dyadic bracket ------------------------------------------------------
ok = True
for points, _ in orbits:
    if len(set(points)) != len(points):
        ok = False
    lower = upper = recip = Fraction(0)
    for x in points:
        j = x.bit_length() - 1
        lower += Fraction(1, 2 ** (j + 1))
        upper += Fraction(1, 2**j)
        recip += Fraction(1, x)
        if not (lower < recip <= upper):
            ok = False
check('4 (c)(5) dyadic bracket on every prefix', ok)

# -- 5. window ledger and tame bound -------------------------------------------
ok_l, ok_t, tame = True, True, 0
for s in seeds[:4]:
    traj = [s]
    for _ in range(180):
        x = traj[-1]
        traj.append((3 * x + 1) // 2 if x % 2 else x // 2)
    whole = Fraction(1)
    for x in traj:
        if x % 2:
            whole *= 1 + Fraction(1, 3 * x)
    for s0 in range(len(traj) - 1):
        pw, odd = Fraction(1), 0
        for k in range(s0 + 1, len(traj) - 1):
            x = traj[k - 1]
            if x % 2:
                odd += 1
                pw *= 1 + Fraction(1, 3 * x)
            n = k - s0
            if traj[k] * 2**n != traj[s0] * 3**odd * pw:
                ok_l = False
            for w2 in (-2, 5, 8):  # 2W for W = -1, 5/2, 4
                if 3 ** (2 * odd) <= Fraction(2) ** (2 * n + w2):
                    tame += 1
                    bound_sq = (traj[s0] ** 2) * Fraction(2) ** w2
                    if traj[k] ** 2 > bound_sq * pw**2:
                        ok_t = False
                    if not traj[k] ** 2 < bound_sq * whole**2:
                        ok_t = False
check('5 (e) ledger x_k 2^N = x_(s0) 3^O_k P_win, all pairs', ok_l)
check(f'5 (e) tame values <= x_(s0) 2^W P_win and < x_(s0) 2^W P ({tame} tame pairs)', ok_t)

# -- 6. hand instance ----------------------------------------------------------
pw = Fraction(22, 21) * Fraction(34, 33) * Fraction(52, 51)
check('6 hand instance seed 7: 26 * 8 = 7 * 27 * P_win = 208, 2-tame bound',
      26 * 8 == 7 * 27 * pw == 208 and 27 <= 2 ** (3 + 2) and 26 <= 28 * pw)

print('ALL LEGS PASS' if all(results) else 'FAILURES')
sys.exit(0 if all(results) else 1)
