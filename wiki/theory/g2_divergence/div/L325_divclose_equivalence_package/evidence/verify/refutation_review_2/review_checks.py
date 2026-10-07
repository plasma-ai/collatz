#!/usr/bin/env python3
"""Independent reviewer legs for the second refutation-charge review of L325.

Written by the reviewer, not the author. Every leg walks the T-clock
directly (T(x) = (3x+1)/2 for odd x, x/2 for even x) and reads the odd
points, valuations and windows off that walk; the author's program
uses the Syracuse step helper instead. Verdict paths use exact integers
and Fractions; the logarithm brackets are certified rational enclosures
from the alternating series of ln(1+t), with the term count fixed in
advance and checked against the series remainder.

Legs
----
A. Mod-3 lemma (b) on the T-clock: every start n in [1, B] (even and
   odd), first 400 T-steps; each odd value after the first equals
   (-1)^v (mod 3) with v = 1 + (even steps before it), and no odd value
   after the first is divisible by 3. Negative control: the rule
   x_j == +1 (mod 3) fails somewhere in the same sweep.
B. Identities (I1), (I2) exact on long T-clock prefixes of seeded
   random 256-bit starts; y_p strictly increasing.
C. Constants of (c): sympy identities t - t^2/2 - (5/6)t = t(1-3t)/6
   and d/dt[ln(1+t) - t + t^2/2] = t^2/(1+t); certified rational
   enclosures of ln P_p give 3 ln P_p <= sum 1/x_j <= (18/5) ln P_p on
   every prefix; the per-term ratio (1/x)/ln(1+1/(3x)) is enclosed in
   (3, 1/ln(4/3)] with 1/ln(4/3) < 3.477 < 18/5 (the upper constant is
   valid but not optimal; the lower one is approached, never attained).
   Negative control: the constant 6/7 in place of 5/6 fails at t = 1/3.
D. Dyadic bracket of (c)(5) with block index found by explicit search
   2^j <= x < 2^(j+1): sum V_j 2^-(j+1) < sum 1/x <= sum V_j 2^-j on
   every prefix of the random orbits. Negative control: an off-by-one
   block index breaks the right inequality.
E. Window ledger and W-tame bound of (e) over ALL pairs s_0 < k of
   shorter prefixes, W in {-2, 0, 1, 3}: x_k 2^N = x_(s_0) 3^(O_k) P_win
   exactly, every W-tame k has x_k <= x_(s_0) 2^W P_win, and P_win is
   strictly below the product over a longer containing prefix.
F. Quantifier illustration for (e): with the base time s_0 left free
   (s_0 = k - 1), every k that follows an even step is 0-tame, so under
   that reading tame times are as frequent as even steps; the claim
   needs s_0 fixed, as its bound x_(s_0) 2^W P_inf shows.

Rerun from the repository root:

    uv run --no-sync python wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_2/review_checks.py

Add --quick for reduced ranges. Exit 0 iff every leg passes. Output
of the full run is kept beside this file as review_checks_output.txt.
"""

import random
import sys
from fractions import Fraction

import sympy

QUICK = '--quick' in sys.argv
results = []


def check(name, ok):
    results.append((name, ok))
    print(f'  [{"ok" if ok else "FAIL"}] {name}')


def t_step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def walk(n, steps):
    """T-clock trajectory n = x(0), x(1), ..., x(steps)."""
    out = [n]
    for _ in range(steps):
        out.append(t_step(out[-1]))
    return out


def odd_points_from_walk(traj):
    """Odd points and valuations read off a T-clock walk. A valuation
    v_j is 1 (the halving inside the odd step) plus the even steps
    before the next odd value; only completed valuations are returned."""
    points, vals, count = [], [], None
    for x in traj:
        if x % 2:
            if count is not None:
                vals.append(count)
            points.append(x)
            count = 1
        elif count is not None:
            count += 1
    return points[: len(vals) + 1], vals


# -- A. mod-3 lemma on the T-clock ------------------------------------
bound = 3000 if QUICK else 30000
ok, control_fails = True, False
for n in range(1, bound + 1):
    points, vals = odd_points_from_walk(walk(n, 400))
    for j in range(1, len(points)):
        want = 1 if vals[j - 1] % 2 == 0 else 2
        if points[j] % 3 != want or points[j] % 3 == 0:
            ok = False
        if points[j] % 3 != 1:
            control_fails = True
check(f'A (b) x_j == (-1)^v_(j-1) mod 3, T-clock, all n <= {bound}', ok)
check('A negative control: x_j == +1 mod 3 rule fails', control_fails)

# -- B. identities (I1), (I2) ------------------------------------------
rng = random.Random(325)
seeds = [rng.getrandbits(256) | 1 for _ in range(4 if QUICK else 12)]
steps_b = 600 if QUICK else 3000
ok1, ok2 = True, True
orbit_points = []
for seed in seeds:
    points, vals = odd_points_from_walk(walk(seed, steps_b))
    orbit_points.append(points)
    x0, e, prod, rsum, y_prev = points[0], 0, Fraction(1), Fraction(0), None
    for p in range(len(points)):
        y = Fraction(points[p] * 2**e, 3**p)
        if 2**e * points[p] != 3**p * x0 * prod:
            ok1 = False
        if y != x0 + rsum / 3 or (y_prev is not None and y <= y_prev):
            ok2 = False
        y_prev = y
        if p < len(vals):
            rsum += Fraction(2**e, 3**p)  # 1/R_p
            prod *= 1 + Fraction(1, 3 * points[p])
            e += vals[p]
check('B (I1) 2^e_p x_p = 3^p x_0 P_p exact, random 256-bit starts', ok1)
check('B (I2) y_p = x_0 + (1/3) sum_(j<p) 1/R_j, strictly increasing', ok2)

# -- C. constants of (c) -----------------------------------------------
t = sympy.symbols('t', positive=True)
ident = sympy.expand(t - t**2 / 2 - sympy.Rational(5, 6) * t - t * (1 - 3 * t) / 6)
deriv = sympy.simplify(
    sympy.diff(sympy.log(1 + t) - t + t**2 / 2, t) - t**2 / (1 + t)
)
check('C sympy: t - t^2/2 - (5/6)t == t(1-3t)/6', ident == 0)
check('C sympy: d/dt[ln(1+t) - t + t^2/2] == t^2/(1+t) >= 0', deriv == 0)

TERMS = 40  # (1/3)^41/41 < 10^-20: remainder far below every margin used


def ln1p_bracket(q):
    """Certified [lo, hi] for ln(1+q), 0 < q <= 1/3, from alternating
    partial sums of even and odd length (the series terms decrease)."""
    s, partial = Fraction(0), []
    for m in range(1, TERMS + 2):
        s += Fraction((-1) ** (m + 1)) * q**m / m
        partial.append(s)
    lo = partial[TERMS - 1] if TERMS % 2 == 0 else partial[TERMS]
    hi = partial[TERMS] if TERMS % 2 == 0 else partial[TERMS - 1]
    assert lo <= hi
    return lo, hi


ok, ok_term = True, True
for points in orbit_points[:4]:
    log_lo, log_hi, recip = Fraction(0), Fraction(0), Fraction(0)
    for x in points[:60]:
        q = Fraction(1, 3 * x)
        lo, hi = ln1p_bracket(q)
        log_lo, log_hi, recip = log_lo + lo, log_hi + hi, recip + Fraction(1, x)
        if not (3 * log_hi <= recip <= Fraction(18, 5) * log_lo):
            ok = False
for x in range(1, 200):
    lo, hi = ln1p_bracket(Fraction(1, 3 * x))
    # ratio (1/x)/ln(1+1/(3x)) strictly above 3 and at most 1/ln(4/3)
    if not (Fraction(1, x) > 3 * hi and Fraction(1, x) < Fraction(18, 5) * lo):
        ok_term = False
lo43, hi43 = ln1p_bracket(Fraction(1, 3))
check('C 3 ln P_p <= sum 1/x_j <= (18/5) ln P_p, certified, all prefixes', ok)
check('C per-term ratio in (3, 18/5) for x = 1..199, certified', ok_term)
check(
    'C optimal upper constant 1/ln(4/3) in [3.476, 3.477] < 18/5',
    Fraction(3476, 1000) <= 1 / hi43 and 1 / lo43 <= Fraction(3477, 1000),
)
q = Fraction(1, 3)
check(
    'C negative control: t - t^2/2 >= (6/7)t fails at t = 1/3',
    q - q * q / 2 < Fraction(6, 7) * q,
)
check('C (5/6) attained with equality at t = 1/3', q - q * q / 2 == Fraction(5, 6) * q)

# -- D. dyadic bracket ---------------------------------------------------


def block(x):
    j = 0
    while not (2**j <= x < 2 ** (j + 1)):
        j += 1
    return j


ok, control_breaks = True, False
for points in orbit_points:
    pts = points[:400]
    if len(set(pts)) != len(pts):
        ok = False
    lower = upper = recip = shifted = Fraction(0)
    for x in pts:
        j = block(x)
        lower += Fraction(1, 2 ** (j + 1))
        upper += Fraction(1, 2**j)
        shifted += Fraction(1, 2 ** (j + 1))  # off-by-one block index
        recip += Fraction(1, x)
        if not (lower < recip <= upper):
            ok = False
    if not recip <= shifted:
        control_breaks = True
check('D sum V_j 2^-(j+1) < sum 1/x <= sum V_j 2^-j, every prefix', ok)
check('D negative control: off-by-one block index breaks the bracket', control_breaks)

# -- E. window ledger and W-tame bound over all pairs ----------------------
ok_ledger, ok_tame, ok_strict, tame_seen = True, True, True, 0
pair_seeds = seeds[:2] + [27, 97, 871]
horizon = 80 if QUICK else 160
for seed in pair_seeds:
    traj = walk(seed, horizon + 40)
    # product over the longer prefix [0, horizon + 40), which holds odd
    # values outside every window below
    outer = Fraction(1)
    for y in traj[: horizon + 40]:
        if y % 2:
            outer *= 1 + Fraction(1, 3 * y)
    for s0 in range(horizon):
        p_win, odd = Fraction(1), 0
        for k in range(s0 + 1, horizon + 1):
            x = traj[k - 1]
            if x % 2:
                odd += 1
                p_win *= 1 + Fraction(1, 3 * x)
            n_steps = k - s0
            if traj[k] * 2**n_steps != traj[s0] * 3**odd * p_win:
                ok_ledger = False
            if not p_win < outer:
                ok_strict = False
            for w in (-2, 0, 1, 3):
                if Fraction(3**odd) <= Fraction(2) ** (n_steps + w):
                    tame_seen += 1
                    if traj[k] > traj[s0] * Fraction(2) ** w * p_win:
                        ok_tame = False
check('E ledger x_k 2^N = x_(s0) 3^O_k P_win, all pairs s0 < k', ok_ledger)
check(f'E every W-tame k has x_k <= x_(s0) 2^W P_win ({tame_seen} tame pairs)', ok_tame)
check('E P_win strictly below a containing longer prefix product', ok_strict)

# -- F. quantifier witness (illustration) -------------------------------------
# Under the free reading (s0 = k - 1 allowed) a time k is 0-tame exactly
# when step k - 1 is even, so the tame count equals the even-step count,
# which grows without bound on every orbit. This leg illustrates the
# reading; its failing input would be an even step that is not 0-tame.
ok, counts = True, []
for seed in seeds[:4]:
    traj = walk(seed, 400)
    even_steps = sum(1 for x in traj[:-1] if x % 2 == 0)
    free_tame = sum(
        1 for k in range(1, len(traj)) if 3 ** (traj[k - 1] % 2) <= 2**1
    )
    counts.append(free_tame)
    if free_tame != even_steps or even_steps == 0:
        ok = False
check(f'F free-s0 reading: 0-tame times = even steps, counts {counts}', ok)

failed = [name for name, passed in results if not passed]
print(
    f'ALL LEGS PASS ({len(results)} checks)'
    if not failed
    else f'FAILURES: {", ".join(failed)}'
)
sys.exit(1 if failed else 0)
