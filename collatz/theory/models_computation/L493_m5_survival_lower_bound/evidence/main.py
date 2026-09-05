#!/usr/bin/env python3
"""Machine evidence for L493 (m5 survival lower bound).

The claim: the m = 5 never-dip class fraction f(k) = N_5(k)/2^k is
non-increasing and f(k) >= c5 = f(600) - D > 0 for every k >= 1,
with D the exact weight-contraction tail bound at c = 17/13 and jump
census from 2^30 < 5^13. This script recomputes the entire
certificate from the definitions with exact integer and Fraction
arithmetic; no floats, no randomness.

  leg A  the DP to k0 = 600 (the L47 recursion at m = 5) with the
         death ledger verified at every level: f(j+1) = f(j) at
         non-jumps, f(j+1) = f(j) - g_j(0)/2^(j+1) at jumps; f
         non-increasing;
  leg B  the weight laws at c = 17/13, verified exactly at every
         level j < 600: V_(j+1) = (30/17) V_j at non-jumps,
         V_(j+1) <= (30/13) V_j at jumps, g_j(0) <= V_j;
  leg C  the census: I3 = [2^30 < 5^13] as an integer comparison;
         nu_5(k) = floor(k log_5 2) + 1 certified by the two-sided
         integer test 5^(nu-1) <= 2^k < 5^nu at every k <= 600; the
         window law 30*dnu <= 13L + 29 for every window (j, j+L]
         with j + L <= 600 and L <= LWIN, and dnu <= 13 for every
         30-window in range;
  leg D  the tail assembly: X = 15^30/(17^17 13^13) < 1 (integer
         cross-comparison), B(L+30) = X B(L) for L < 30, S13 = sum
         of the 13 largest B(r), D = (W_600/2) S13/(1 - X), the gate
         D < f(600) as an exact rational comparison, c5 = f(600) - D
         printed exactly, and f(k) >= c5 for every k <= 600;
  leg E  block-bound spot check: W_(j0+L) <= W_j0 B(L) exactly for
         j0 = 510 and every L <= 90 (finite consistency guard; the
         all-k claim rests on the census, not this range);
  leg F  mutation falsifiability: (F1) tightening the census to 12
         jumps per 30-window must be VIOLATED on the computed range
         (the 13 is sharp there); (F2) the sub-unit weight
         c = 13/17 must fail the mechanism (its non-jump factor
         does not contract: (1 + 1/c)/2 > 1).

Usage:
    python3 main.py           # full mode:  LWIN = 90, all windows
    python3 main.py --quick   # quick mode: LWIN = 40

Both modes run the full k0 = 600 pipeline (the base point is the
statement's). Exit 0 = all legs green. Measured runtime: --quick
~0.6 s, full ~0.6 s (Python 3.13; the DP is cheap and the modes
differ only in the window-law sweep).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

K0 = 600
C = Fraction(17, 13)

arguments = evidence_parser(
    'Verify L493: all-k positive m = 5 survival via the exact death '
    'ledger, weight contraction at c = 17/13, jump census from '
    '2^30 < 5^13, and exact base point k0 = 600.').parse_args()
LWIN = 40 if arguments.quick else 90
checker = Checker()

# nu_5 and the driving word to K0
nu = [None]
a, mpow = 0, 1
for j in range(1, K0 + 1):
    while mpow <= (1 << j):
        a += 1
        mpow *= 5
    nu.append(a)
jumps = [None, None] + [nu[j] - nu[j - 1] == 1 for j in range(2, K0 + 1)]
# jumps[j] == True iff level j is a jump level (s_j = 1)

# leg A: DP with death ledger
g = [None, (1,)]
for j in range(1, K0):
    v = g[j]
    if jumps[j + 1]:
        new = tuple((v[e + 1] if e + 1 < len(v) else 0) + v[e]
                    for e in range(len(v)))
    else:
        new = tuple((v[e] if e < len(v) else 0)
                    + (v[e - 1] if 0 <= e - 1 < len(v) else 0)
                    for e in range(len(v) + 1))
    g.append(new)
N = [None] + [sum(v) for v in g[1:]]
f = [None] + [Fraction(N[j], 1 << j) for j in range(1, K0 + 1)]
ok_ledger = all(
    (f[j + 1] == f[j] - Fraction(g[j][0], 1 << (j + 1)) if jumps[j + 1]
     else f[j + 1] == f[j])
    for j in range(1, K0))
checker.check(f'A: death ledger exact at every level j < {K0}', ok_ledger)
checker.check(f'A: f non-increasing on 1..{K0}',
              all(f[j + 1] <= f[j] for j in range(1, K0)))

# leg B: weight laws at c = 17/13
V = [None] + [sum(Fraction(v[e], 1) * C ** (-e) for e in range(len(v)))
              for v in g[1:]]
ok_weight = all(
    (V[j + 1] <= (1 + C) * V[j] if jumps[j + 1]
     else V[j + 1] == (1 + 1 / C) * V[j])
    for j in range(1, K0))
checker.check(f'B: V law exact at every level (= (30/17)V non-jump, '
              f'<= (30/13)V jump)', ok_weight)
checker.check('B: g_j(0) <= V_j at every level',
              all(Fraction(g[j][0], 1) <= V[j] for j in range(1, K0 + 1)))

# leg C: census
checker.check('C: I3: 2^30 < 5^13', 2 ** 30 < 5 ** 13)
checker.check(f'C: nu_5(k) = floor(k log_5 2) + 1 certified two-sided '
              f'at every k <= {K0}',
              all(5 ** (nu[k] - 1) <= (1 << k) < 5 ** nu[k]
                  for k in range(1, K0 + 1)))
jump_at = [False, False] + [jumps[j] for j in range(2, K0 + 1)]
prefix = [0]
for j in range(1, K0 + 1):
    prefix.append(prefix[-1] + (1 if j >= 2 and jump_at[j] else 0))
ok_win = all(
    30 * (prefix[j + L] - prefix[j]) <= 13 * L + 29
    for L in range(0, LWIN + 1) for j in range(1, K0 + 1 - L))
checker.check(f'C: window law 30*dnu <= 13L + 29 for every window with '
              f'L <= {LWIN} in range', ok_win)
count30 = [prefix[j + 30] - prefix[j] for j in range(1, K0 - 29)]
checker.check('C: every 30-window in range has <= 13 jumps',
              max(count30) <= 13)

# leg D: tail assembly and the gate
X = Fraction(15 ** 30, 17 ** 17 * 13 ** 13)
checker.check('D: X = 15^30/(17^17 13^13) < 1 (integer comparison)',
              15 ** 30 < 17 ** 17 * 13 ** 13)
B = [Fraction(15, 17) ** L * C ** ((13 * L + 29) // 30)
     for L in range(0, 91)]
checker.check('D: B(L+30) = X B(L) for L < 30',
              all(B[L + 30] == X * B[L] for L in range(0, 30)))
S13 = sum(sorted(B[:30], reverse=True)[:13])
W600 = V[K0] / (1 << K0)
D = (W600 / 2) * S13 / (1 - X)
checker.check('D: the gate D < f(600) (exact rational comparison)',
              D < f[K0])
c5 = f[K0] - D
checker.check('D: c5 > 0 and f(k) >= c5 for every k <= 600',
              c5 > 0 and all(f[k] >= c5 for k in range(1, K0 + 1)))
print(f'  c5 exact = {c5}')
print(f'  c5 display ~ {c5.numerator * 10**5 // c5.denominator} e-5')

# leg E: block-bound spot check at j0 = 510
j0 = 510
W = [None] + [V[j] / (1 << j) for j in range(1, K0 + 1)]
checker.check('E: W_(j0+L) <= W_j0 B(L) for j0 = 510, L <= 90',
              all(W[j0 + L] <= W[j0] * B[L] for L in range(0, 91)))

# leg F1: census tightened to 12 must be violated on range
checker.check('F1: mutated census (<= 12 per 30-window) is VIOLATED '
              'on the computed range', max(count30) == 13)

# leg F2: sub-unit weight fails the mechanism
c_bad = Fraction(13, 17)
checker.check('F2: weight c = 13/17 does not contract at non-jumps '
              '((1 + 1/c)/2 > 1)', (1 + 1 / c_bad) / 2 > 1)

sys.exit(checker.finish())
