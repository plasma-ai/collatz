#!/usr/bin/env python3
"""Machine evidence for L492 (survival spectral gap).

The claim: for every k, c5 2^k <= N5(k) <= 2^k while N3(k)^65 <= R^k
with R = 65^65/(24^24 41^41) < 2^65, and the per-level separation
(2^65/R)^(1/65) > 6721/6500. All quantities are recomputed here from
the definitions -- including c5 through the full L493 pipeline -- so
this script's green is independent of any other claim's artifacts.
Exact integer and Fraction arithmetic only; no floats, no randomness.

  leg A  anchor integer inequalities: I1: 3^41 < 2^65 (so
         theta_3 = log_3 2 > 41/65 > 1/2), I3: 2^30 < 5^13 (so
         theta_5 = log_5 2 < 13/30 < 1/2), and I2:
         65^65 < 2^65 24^24 41^41 (so R < 2^65), with the gap
         integer 2^65 24^24 41^41 - 65^65 printed in full;
  leg B  separation: 2^65 24^24 41^41 6500^65 > 65^65 6721^65 by
         direct integer cross-multiplication (the 65th-power form of
         (2^65/R)^(1/65) > 6721/6500);
  leg C  c5 recomputed through the full L493 pipeline (DP to 600,
         weight laws, census, tail, gate) -- the pipeline's own gate
         D < f(600) is asserted here too;
  leg D  per-level bounds: N3 and N5 recomputed by the L47 recursion
         and cross-checked against an independent ones-count DP;
         then c5 2^k <= N5(k) <= 2^k and
         N3(k)^65 (24^24 41^41)^k <= 65^(65k) at EVERY k <= KMAX;
  leg E  test vectors: exact N3(k), N5(k) printed at
         k in {10, 20, 30, 40} (reader anchors; zero evidentiary
         weight beyond leg D's assertions);
  leg F  mutation falsifiability: (F1) the tightened separation
         threshold 26/25 must FAIL the leg-B comparison; (F2) a
         swapped-matrix mutation of the m = 3 DP must be DETECTED by
         the ones-count cross-check.

Usage:
    python3 main.py           # full mode:  KMAX = 600
    python3 main.py --quick   # quick mode: KMAX = 200

Exit 0 = all legs green. Measured runtime: --quick ~0.1 s, full
~0.5 s (Python 3.13; leg D's 65th powers at large k dominate).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

arguments = evidence_parser(
    'Verify L492: the certified m = 3 vs m = 5 survival gap -- anchor '
    'inequalities, separation certificate, c5 pipeline, and per-level '
    'bounds.').parse_args()
KMAX = 200 if arguments.quick else 600
checker = Checker()


def nu_table(m, k):
    """nu_m(1..k) by direct power loop: least a with m^a > 2^j."""
    nu = [None]
    a, mpow = 0, 1
    for j in range(1, k + 1):
        while mpow <= (1 << j):
            a += 1
            mpow *= m
        nu.append(a)
    return nu


def cocycle_counts(nu, k):
    """Excess vectors g_1..g_k (L47 recursion); returns (g, N)."""
    g = [None, (1,)]
    for j in range(1, k):
        v = g[j]
        if nu[j + 1] - nu[j] == 1:
            new = tuple((v[e + 1] if e + 1 < len(v) else 0) + v[e]
                        for e in range(len(v)))
        else:
            new = tuple((v[e] if e < len(v) else 0)
                        + (v[e - 1] if 0 <= e - 1 < len(v) else 0)
                        for e in range(len(v) + 1))
        g.append(new)
    return g, [None] + [sum(v) for v in g[1:]]


def ones_count_dp(nu, k):
    """Independent DP: level -> {ones-count: surviving word count}."""
    tables = [None, {1: 1}]
    for j in range(1, k):
        new = {}
        for a, cnt in tables[j].items():
            for x in (0, 1):
                if a + x >= nu[j + 1]:
                    new[a + x] = new.get(a + x, 0) + cnt
        tables.append(new)
    return tables


# leg A: anchor inequalities
checker.check('A: I1: 3^41 < 2^65', 3 ** 41 < 2 ** 65)
checker.check('A: I3: 2^30 < 5^13', 2 ** 30 < 5 ** 13)
lhs = 65 ** 65
rhs = 2 ** 65 * 24 ** 24 * 41 ** 41
checker.check('A: I2: 65^65 < 2^65 24^24 41^41 (R < 2^65)', lhs < rhs)
print(f'  gap integer 2^65 24^24 41^41 - 65^65 = {rhs - lhs}')

# leg B: separation by integer cross-multiplication
checker.check('B: 2^65 24^24 41^41 6500^65 > 65^65 6721^65 '
              '(separation > 6721/6500 per level)',
              rhs * 6500 ** 65 > lhs * 6721 ** 65)

# leg C: c5 through the full L493 pipeline
nu5 = nu_table(5, 600)
g5, N5 = cocycle_counts(nu5, 600)
f600 = Fraction(N5[600], 1 << 600)
C = Fraction(17, 13)
V600 = sum(Fraction(g5[600][e], 1) * C ** (-e)
           for e in range(len(g5[600])))
W600 = V600 / (1 << 600)
X = Fraction(15 ** 30, 17 ** 17 * 13 ** 13)
B = [Fraction(15, 17) ** L * C ** ((13 * L + 29) // 30)
     for L in range(30)]
S13 = sum(sorted(B, reverse=True)[:13])
D = (W600 / 2) * S13 / (1 - X)
checker.check('C: the L493 gate D < f(600) reproduces', D < f600)
c5 = f600 - D
checker.check('C: c5 > 0', c5 > 0)

# leg D: per-level bounds up to KMAX, with independent cross-check
nu3 = nu_table(3, KMAX)
g3, N3 = cocycle_counts(nu3, KMAX)
dp3 = ones_count_dp(nu3, KMAX)
dp5 = ones_count_dp(nu5, KMAX)
checker.check(f'D: ones-count DP reproduces N3 and N5 at every '
              f'k <= {KMAX}',
              all(sum(dp3[k].values()) == N3[k]
                  and sum(dp5[k].values()) == N5[k]
                  for k in range(1, KMAX + 1)))
checker.check(f'D: c5 2^k <= N5(k) <= 2^k at every k <= {KMAX}',
              all(c5 * (1 << k) <= N5[k] <= (1 << k)
                  for k in range(1, KMAX + 1)))
factor = 24 ** 24 * 41 ** 41
ok_r = True
rk_num = 1  # 65^(65k), maintained incrementally
rk_den = 1  # (24^24 41^41)^k
step_num = 65 ** 65
for k in range(1, KMAX + 1):
    rk_num *= step_num
    rk_den *= factor
    if N3[k] ** 65 * rk_den > rk_num:
        ok_r = False
        break
checker.check(f'D: N3(k)^65 <= R^k (as integers) at every k <= {KMAX}',
              ok_r)

# leg E: test vectors
for k in (10, 20, 30, 40):
    if k <= KMAX:
        print(f'  test vector k = {k}: N3 = {N3[k]}, N5 = {N5[k]}')

# leg F1: tightened separation threshold must fail
checker.check('F1: mutated separation threshold 26/25 FAILS '
              '(the certificate is not slack to 4 percent)',
              not (rhs * 25 ** 65 > lhs * 26 ** 65))

# leg F2: swapped-matrix DP mutation is detected
jump = next(j for j in range(2, KMAX + 1) if nu3[j] - nu3[j - 1] == 1)
mut = [None, (1,)]
for j in range(1, KMAX):
    v = mut[j]
    s = nu3[j + 1] - nu3[j]
    if j + 1 == jump:
        s = 1 - s
    if s == 1:
        new = tuple((v[e + 1] if e + 1 < len(v) else 0) + v[e]
                    for e in range(len(v)))
    else:
        new = tuple((v[e] if e < len(v) else 0)
                    + (v[e - 1] if 0 <= e - 1 < len(v) else 0)
                    for e in range(len(v) + 1))
    mut.append(new)
checker.check('F2: swapped-matrix mutation of the m = 3 DP is '
              'DETECTED by the ones-count cross-check',
              any(sum(mut[k]) != N3[k] for k in range(1, KMAX + 1)))

sys.exit(checker.finish())
