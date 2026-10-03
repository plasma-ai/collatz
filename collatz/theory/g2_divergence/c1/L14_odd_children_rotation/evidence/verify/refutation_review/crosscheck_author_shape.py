#!/usr/bin/env python3
"""Cross-check the author's tree_shape (mod-6 rule) against the reviewer's
direct C-inversion shape, and attack sufficiency with large random m.

Imports the frozen author program read-only (PYTHONDONTWRITEBYTECODE=1).

Filed copy: the author program is the repository's evidence/main.py two
folders up (byte-identical to the frozen extraction as of 2026-09-18), `tools`
resolves from the repository root, and independent_leg.py sits beside this
file; all three are located from this file's own path. Mechanical path
maintenance at filing; the checks are unchanged."""

import importlib.util
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPOSITORY_ROOT = os.path.abspath(os.path.join(HERE, *(['..'] * 8)))
AUTHOR_MAIN = os.path.join(HERE, '..', '..', 'main.py')
sys.path.insert(0, REPOSITORY_ROOT)
spec = importlib.util.spec_from_file_location('author_main', AUTHOR_MAIN)
author = importlib.util.module_from_spec(spec)
spec.loader.exec_module(author)

sys.path.insert(0, HERE)
import independent_leg as mine  # noqa: E402

ok = True
# 1. author's tuple shape vs my frozenset shape, as sets, m <= 3000, D <= 8
for D in range(1, 9):
    for m in range(1, 3001):
        if set(author.tree_shape(m, D)) != set(mine.shape(m, D)):
            ok = False
            print('shape mismatch at', m, D)
            break
print('[', 'ok' if ok else 'FAIL', '] author tree_shape == direct C-inversion shape as word sets, m <= 3000, D <= 8')

# 2. random large m: shape(m, D) == shape(m mod 2*3^J, D) for D <= 10
rng = random.Random(14)
ok2 = True
for _ in range(20000):
    D = rng.randint(1, 10)
    M = 2 * 3 ** mine.J(D)
    m = rng.randrange(1, 10 ** 12)
    r = m % M or M
    if mine.shape(m, D) != mine.shape(r, D):
        ok2 = False
        print('sufficiency counterexample?', m, D)
        break
print('[', 'ok' if ok2 else 'FAIL', '] 20000 random m < 10^12, D <= 10: shape(m) == shape(m mod 2*3^J)')

# 3. the author's brute-force k bound: every child with k <= 20 appears, and
#    the count formula (k_max - eps)//2 + 1 equals the number of admissible k <= 20
ok3 = True
for u in range(1, 5000, 2):
    if u % 3 == 0:
        continue
    e = author.eps(u, 1)
    admissible = [k for k in range(1, 21) if (2 ** k * u - 1) % 3 == 0]
    ok3 &= admissible == list(range(e, 21, 2))
    ok3 &= len(admissible) == (20 - e) // 2 + 1
print('[', 'ok' if ok3 else 'FAIL', '] admissible k <= 20 are exactly eps, eps+2, ..., and the count formula matches')

# 4. the author's witness leg really uses the coarser modulus 2*3^(J-1) for D = 2..6
ok4 = True
for D in range(2, 7):
    coarse = 2 * 3 ** (author.j_exponent(D) - 1)
    found = any(author.tree_shape(m, D) != author.tree_shape(m + coarse, D) for m in range(1, 20 * coarse))
    ok4 &= found
print('[', 'ok' if ok4 else 'FAIL', '] author witness search at 2*3^(J-1) finds a pair for each D = 2..6')
# and NOT for D = 1 (the loop starts at 2): the coverage gap
print('  author witness loop range:', list(range(2, 7)), '-- D = 1 not covered by the author program')
print('  D = 1 hand witness: shape(2,1) =', sorted(mine.shape(2, 1)), ' shape(4,1) =', sorted(mine.shape(4, 1)),
      ' (2 == 4 mod 2*3^0)')

sys.exit(0 if (ok and ok2 and ok3 and ok4) else 1)
