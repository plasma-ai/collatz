#!/usr/bin/env python3
"""Grader legs for the L325 refutation review.

Two parts.

M. Mutation tests of the reviewer's ``independent_check.py``. Each
   mutation breaks one mathematical relation a leg tests. The mutated
   program runs from standard input (no file is written) and must exit
   nonzero with that leg marked FAIL. A leg that survives its mutation
   would be decoration.

K. The grader's own checks of the report's attacks and weakest steps,
   by routes the reviewer did not use:
   K1  per-term bounds behind the (1) <=> (2) constants, anchored to
       60-digit decimal logarithms, by the rational bounds
       2t/(2+t) <= ln(1+t) <= t(2+t)/(2(1+t));
   K2  the extremal ratio S_p / ln P_p in the claim's own units: over all
       positive odd inputs, and over the class of (c) (pairwise distinct
       odd points, so no odd point equals 1);
   K3  the reading of x_{s_0} in (e): the prepended-halving mechanism of
       finding F2 on a concrete orbit, with the full pre-cycle product
       standing in for P_inf (a finite analogue, not a counterexample);
   K4  the window ledger of (e) by affine composition
       (2^N n_k = 3^O n_{s_0} + c), linked to the product P_win, with the
       tameness equivalence and P_win below the orbit's whole product;
   K5  the mod-3 lemma (b) by a Syracuse step built on the lowest set bit,
       over every start n <= 10^5, even starts included;
   K6  the context caps quoted in Conventions: the packing facts behind
       the L63 and L326 forms and the constants they need.

Exact integer/Fraction arithmetic in every verdict path. Decimal
logarithms (60 digits, correctly rounded by the decimal module) appear only
as anchors with explicit margins. Deterministic. Exit 0 iff every check
passes.

Usage (at nice 10; standard library only):
    python3 -I -B grade_legs.py <path to the reviewer's independent_check.py>

Runtime: about 35 s; the seven mutated reruns take about 20 s of it.
"""

import subprocess
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 60
REVIEWER = sys.argv[1]
FAILURES = []
COUNT = [0]


def check(name, ok, detail=''):
    """Record and print one named check."""
    COUNT[0] += 1
    if not ok:
        FAILURES.append(name)
    suffix = f' -- {detail}' if detail else ''
    print(f"  [{'ok' if ok else 'FAIL'}] {name}{suffix}")


# ---------------------------------------------------------------------
# M. mutation tests of the reviewer's legs
# ---------------------------------------------------------------------
print('M. mutation tests of the reviewer legs')
original = open(REVIEWER, encoding='utf-8').read()
MUTATIONS = [
    # (leg, what the mutation asserts, old text, new text)
    ('A2', 'congruence with the two residues swapped',
     'if x % 3 != (1 if v % 2 == 0 else 2):',
     'if x % 3 != (2 if v % 2 == 0 else 1):'),
    ('B1', '(I1) with 3^(p+1) for 3^p',
     'xp * 2**e_p * prod_3x != 3**p * x0 * prod_3x1',
     'xp * 2**e_p * prod_3x != 3**(p + 1) * x0 * prod_3x1'),
    ('C1', 'lower constant 31/10 for 3',
     'if not 3 * l_hi <= S_lo:',
     'if not 31 * l_hi <= 10 * S_lo:'),
    ('C2', 'upper constant 17/5 for 18/5',
     'if not 5 * S_hi <= 18 * l_lo:',
     'if not 5 * S_hi <= 17 * l_lo:'),
    ('D1', 'upper dyadic weight 2^-(j+1) for 2^-j',
     'upper = sum(Fraction(c, 2**b) for b, c in blocks.items())',
     'upper = sum(Fraction(c, 2 ** (b + 1)) for b, c in blocks.items())'),
    ('E1', 'ledger with P_win inverted',
     'if traj[k] * 2**big_n * den != traj[s0] * 3**odd * num:',
     'if traj[k] * 2**big_n * num != traj[s0] * 3**odd * den:'),
    ('F1', 'odd-point bound replaced by the T-clock bound',
     'oddpoint_bound = pts[s0][1] * 2**w * p_win',
     'oddpoint_bound = traj[s0] * 2**w * p_win'),
]
for leg, label, old, new in MUTATIONS:
    if original.count(old) != 1:
        check(f'{leg} mutation site is unique', False, f'{original.count(old)} sites')
        continue
    run = subprocess.run(
        [sys.executable, '-I', '-B', '-'], input=original.replace(old, new),
        capture_output=True, text=True,
    )
    failed = [line for line in run.stdout.splitlines() if line.startswith('  [FAIL]')]
    hit = any(line.startswith(f'  [FAIL] {leg} ') for line in failed)
    check(f'{leg} fails under mutation: {label}', run.returncode == 1 and hit,
          f'exit {run.returncode}; failing legs: '
          + ', '.join(line.split()[1] for line in failed))

# ---------------------------------------------------------------------
# primitives (the grader's own)
# ---------------------------------------------------------------------


def syracuse(x):
    """Return (next odd point, valuation) using the lowest set bit."""
    m = 3 * x + 1
    v = (m & -m).bit_length() - 1
    return m >> v, v


def t_orbit_to_one(n):
    """T-values n_0 = n, n_1, ... up to the first value 1 (inclusive)."""
    values = [n]
    while values[-1] != 1:
        x = values[-1]
        values.append(x // 2 if x % 2 == 0 else (3 * x + 1) // 2)
    return values


def dln(q):
    """60-digit decimal natural log of a Fraction."""
    return (Decimal(q.numerator) / Decimal(q.denominator)).ln()


# ---------------------------------------------------------------------
# K1. per-term bounds behind the constants
# ---------------------------------------------------------------------
print('K1. per-term bounds behind 3 ln P_p <= S_p <= (18/5) ln P_p')
# Each odd point contributes t = 1/(3x) in (0, 1/3] to S_p / 3 and
# ln(1 + t) to ln P_p, so the bracket follows termwise from
# (5/6) t <= ln(1 + t) <= t. Route used here: 2t/(2+t) <= ln(1+t) and
# 2t/(2+t) >= (5/6) t  <=>  t <= 2/5, which holds on (0, 1/3].
ok_route, ok_anchor, worst = True, True, None
for x in list(range(1, 2000, 2)) + [10**k + 1 for k in range(4, 40, 3)]:
    t = Fraction(1, 3 * x)
    pade_lo = 2 * t / (2 + t)
    pade_hi = t * (2 + t) / (2 * (1 + t))
    # exact: (5/6) t <= 2t/(2+t) and t(2+t)/(2(1+t)) <= t
    if not (Fraction(5, 6) * t <= pade_lo and pade_hi <= t):
        ok_route = False
    # anchors: the rational bounds bracket the 60-digit logarithm. The
    # bracket is about t^3/6 wide, so it is resolvable at 60 digits only
    # while t^3 is far above 10^-58; anchor x <= 10^6 (t^3 > 10^-21)
    if x > 10**6:
        continue
    log = dln(1 + t)
    lo = Decimal(pade_lo.numerator) / Decimal(pade_lo.denominator)
    hi = Decimal(pade_hi.numerator) / Decimal(pade_hi.denominator)
    if not (lo <= log <= hi):
        ok_anchor = False
    margin = (lo - Decimal(5 * t.numerator) / Decimal(6 * t.denominator)) / (
        Decimal(t.numerator) / Decimal(t.denominator))
    worst = margin if worst is None or margin < worst else worst
check('K1 (5/6)t <= 2t/(2+t) and t(2+t)/(2(1+t)) <= t, exact, 1012 odd x', ok_route)
check('K1 rational bounds bracket ln(1+t) at 60 digits, sampled x <= 10^6', ok_anchor,
      f'smallest relative margin of 2t/(2+t) over (5/6)t: {float(worst):.4f} (at x = 1)')

# ---------------------------------------------------------------------
# K2. the extremal ratio in the claim's own units
# ---------------------------------------------------------------------
print('K2. extremal ratio S_p / ln P_p')
# By the mediant inequality the ratio of the sums is at most the largest
# termwise ratio 3t/ln(1+t), with equality exactly when every term
# attains it; 3t/ln(1+t) increases in t. Over all positive odd inputs the
# supremum is 1/ln(4/3) (t = 1/3, x = 1), attained by every all-ones
# prefix (1, 1, ..., 1), not only the one-term prefix.
t = Fraction(1, 3)
inv_hi = 1 / (2 * t / (2 + t))             # 1/ln(4/3) <= 7/2
inv_lo = 1 / (t * (2 + t) / (2 * (1 + t)))  # 1/ln(4/3) >= 24/7
check('K2 24/7 <= 1/ln(4/3) <= 7/2, so 17/5 < sup < 18/5 (exact)',
      inv_lo == Fraction(24, 7) and inv_hi == Fraction(7, 2)
      and Fraction(17, 5) < inv_lo and inv_hi < Fraction(18, 5),
      f'decimal anchor 1/ln(4/3) = {1 / dln(Fraction(4, 3)):.12f}')
# exact: on the prefix (1, ..., 1) of length p, S_p = p and P_p = (4/3)^p,
# so S_p / ln P_p = p / (p ln(4/3)) = 1/ln(4/3) for every p >= 1
same = True
for p in range(1, 8):
    s_p, p_p = Fraction(0), Fraction(1)
    for _ in range(p):
        s_p += Fraction(1, 1)
        p_p *= 1 + Fraction(1, 3)
    same &= s_p == p and p_p == Fraction(4, 3) ** p
check('K2 every all-ones prefix (1, ..., 1) has ratio exactly 1/ln(4/3)', same,
      'the supremum is attained at p = 1, 2, 3, ...; the report says only p = 1')
# In the class of (c) no odd point equals 1 (an orbit through 1 repeats
# it), so t <= 1/9 and 3t/ln(1+t) <= 3t / (2t/(2+t)) = 3 + 3t/2 <= 19/6.
one_repeats = syracuse(1) == (1, 2)
check('K2 in the class of (c) the ratio is below 19/6 < 18/5 (x >= 3)',
      one_repeats and 3 + Fraction(3, 2) * Fraction(1, 9) == Fraction(19, 6)
      and Fraction(19, 6) < Fraction(18, 5),
      'odd point 1 maps to 1, so pairwise distinct odd points exclude it')
# The infimum 3 is approached as x grows and never attained (ln(1+t) < t):
# the one-term ratio (1/x) / ln(1 + 1/(3x)) exceeds 3 by about 1/(2x).
x = 10**6 + 1
gap = (Decimal(1) / x) / dln(1 + Fraction(1, 3 * x)) - 3
check('K2 infimum 3 is approached (x = 10^6 + 1 gives 0 < ratio - 3 < 10^-6) '
      'and not attained', Decimal(0) < gap < Decimal(10) ** -6,
      f'ratio - 3 = {gap:.3e}')

# ---------------------------------------------------------------------
# K3. reading of x_{s_0} in (e): prepended halvings
# ---------------------------------------------------------------------
print('K3. reading of x_(s0) in clause (e)')
# Orbit of 27 to 1; P_pre = product over its odd points before 1. Start
# at n = 2^m * 27: s_0 = 0, k = 1 is W-tame for W >= -1 (O = 0, N = 1);
# the tame value is 2^(m-1) * 27. The T-clock bound n_0 2^W P_win holds;
# the odd-point bound x_0 2^W P_pre (x_0 = 27) fails for large m. On a
# divergent orbit with finite P_inf the same mechanism defeats the
# odd-point reading of the parenthetical; no such orbit is known.
points, x = [27], 27
while x != 1:
    x, _ = syracuse(x)
    points.append(x)
p_pre = Fraction(1)
for x in points[:-1]:
    p_pre *= 1 + Fraction(1, 3 * x)
for w in (0, 3):
    tclock_always, first_fail, fails_after = True, None, True
    for m in range(1, 41):
        n0 = 2**m * 27
        traj = t_orbit_to_one(n0)
        # s_0 = 0, k = 1: O = 0 (n0 even), N = 1, P_win = 1; tame iff 1 <= 2^(1+W)
        tame = 1 <= 2 ** (1 + w)
        tclock_always &= tame and traj[1] <= n0 * 2**w
        oddpoint_holds = traj[1] <= 27 * 2**w * p_pre
        if not oddpoint_holds and first_fail is None:
            first_fail = m
        if first_fail is not None and oddpoint_holds:
            fails_after = False
    check(f'K3 W = {w}: T-clock bound holds for m <= 40; odd-point bound fails '
          'from some m on', tclock_always and first_fail is not None and fails_after,
          f'P_pre = {float(p_pre):.6f}; odd-point bound fails from m = {first_fail}')

# ---------------------------------------------------------------------
# K4. window ledger by affine composition
# ---------------------------------------------------------------------
print('K4. window ledger of (e) by affine composition')
ok_affine, ok_link, ok_tame, ok_sub = True, True, True, True
windows, tame_count, wild_count = 0, 0, 0
seeds = list(range(1, 301)) + [2**40 * 27, 2**61 - 1, 10**30 + 7]
for n in seeds:
    traj = t_orbit_to_one(n)
    # whole product over every odd time before the final 1
    p_total = Fraction(1)
    for value in traj[:-1]:
        if value % 2:
            p_total *= 1 + Fraction(1, 3 * value)
    step = 1 if n <= 300 else 7
    for s0 in range(0, len(traj) - 1, step):
        big_o, big_n, c = 0, 0, 0
        p_win = Fraction(1)
        for k in range(s0 + 1, len(traj)):
            value = traj[k - 1]
            if value % 2:
                c = 3 * c + 2**big_n
                big_o += 1
                p_win *= 1 + Fraction(1, 3 * value)
            big_n += 1
            windows += 1
            base = 3**big_o * traj[s0]
            if 2**big_n * traj[k] != base + c:
                ok_affine = False
            if p_win != Fraction(base + c, base):
                ok_link = False
            if not p_win <= p_total:
                ok_sub = False
            for w_num, w_den in ((-2, 1), (-1, 1), (0, 1), (1, 1), (3, 1),
                                 (1, 2), (3, 2)):
                # W = w_num / w_den; compare 2^(w_den * ...) powers exactly
                tame = 3 ** (w_den * big_o) <= 2 ** (w_den * big_n + w_num) \
                    if w_den * big_n + w_num >= 0 else False
                lhs = (traj[k] * base) ** w_den
                rhs_num = (traj[s0] * (base + c)) ** w_den
                bound = (lhs * 2 ** max(0, -w_num) <= rhs_num * 2 ** max(0, w_num))
                if tame != bound:
                    ok_tame = False
                tame_count += tame
                wild_count += not tame
check(f'K4 2^N n_k = 3^O n_(s0) + c on {windows} windows', ok_affine)
check('K4 P_win = (3^O n_(s0) + c) / (3^O n_(s0)), exact', ok_link)
check('K4 P_win <= whole product over the orbit (sub-product)', ok_sub)
check('K4 W-tame <=> n_k <= n_(s0) 2^W P_win, W in {-2,-1,0,1,3,1/2,3/2}',
      ok_tame and tame_count > 0 and wild_count > 0,
      f'{tame_count} tame, {wild_count} non-tame')

# ---------------------------------------------------------------------
# K5. mod-3 lemma by lowest-set-bit Syracuse
# ---------------------------------------------------------------------
print('K5. mod-3 lemma (b)')
ok_cong, ok_first, odd_points = True, True, 0
for n in range(1, 10**5 + 1):
    x = n >> ((n & -n).bit_length() - 1)  # first odd point x_0
    while x != 1:
        x, v = syracuse(x)
        odd_points += 1
        if x % 3 != (1 if v % 2 == 0 else 2):
            ok_cong = False
        if x % 3 == 0:
            ok_first = False
check(f'K5 x_j == (-1)^(v_(j-1)) mod 3 on {odd_points} odd points, n <= 10^5',
      ok_cong)
check('K5 no odd point after x_0 is divisible by 3 (even starts included)', ok_first)

# ---------------------------------------------------------------------
# K6. context caps quoted in Conventions
# ---------------------------------------------------------------------
print('K6. context caps (Conventions paragraph)')
# The i-th smallest of q distinct odd positive integers is >= 2i - 1, and
# the i-th smallest odd non-multiple of 3 is >= 3i - 2 (6m+1 = 3i-2 at
# i = 2m+1, 6m-1 = 3i-1 at i = 2m). Sum comparison with integrals gives
# ln P <= 1/3 + (1/6) ln(2q-1) and, sieved, ln P <= ln(10/9) + 1/3 +
# (1/9) ln(3q-2). The L63 form needs 1/3 + (ln 2)/6 < 1/2, i.e. ln 2 < 1.
sieved, c = [], 1
while len(sieved) < 10**5:
    if c % 3:
        sieved.append(c)
    c += 2
check('K6 i-th odd non-multiple of 3 >= 3i - 2, i <= 10^5',
      all(value >= 3 * i - 2 for i, value in enumerate(sieved, start=1)))
check('K6 1/3 + (ln 2)/6 < 1/2 (L63 form for p >= 1)',
      Fraction(1, 3) + Fraction(7, 10) / 6 < Fraction(1, 2)
      and dln(Fraction(2)) < Decimal('0.7'))
check('K6 rate 1/9 = (2/3)(1/6): "cuts that log rate by a further 1/3"',
      Fraction(1, 9) == Fraction(2, 3) * Fraction(1, 6))
# sum comparison sum_{i=2..q} 1/(3i-2) <= (1/3) ln(3q-2), sampled exactly
# against 60-digit logs
ok_int, harmonic = True, Fraction(0)
for q in range(2, 3001):
    harmonic += Fraction(1, 3 * q - 2)
    if q % 250 == 0 or q < 20:
        if Decimal(harmonic.numerator) / Decimal(harmonic.denominator) > dln(
                Fraction(3 * q - 2)) / 3:
            ok_int = False
check('K6 sum_(i=2..q) 1/(3i-2) <= (1/3) ln(3q-2), sampled q <= 3000', ok_int)

print()
if FAILURES:
    print(f'FAILURES ({len(FAILURES)} of {COUNT[0]}): ' + ', '.join(FAILURES))
    sys.exit(1)
print(f'ALL GRADER LEGS PASS ({COUNT[0]} checks)')
sys.exit(0)
