#!/usr/bin/env python3
"""Leg 4 — the c = 1 survival clause: cone admissibility, Delta R
along the whole coupled sequence, and the domination family.

The cone (L301 part (ii), the necessary-conditions cone L198 names):
alpha = 0; B1 >= 0; B0 >= 0; and GIVEN B1 = 0 also beta_{x-1} <= 0
and beta_{3x+1} <= 0. This leg (a) asserts the statement's two
interior points satisfy every cone constraint, (b) computes
Delta R = sum_u beta_u D_u exactly (alpha = 0 kills the Archimedean
term; gamma table taken identically 0) along the coupled c = 1
sequence for K = 4..2000 via direct valuations, asserting
Delta R <= -1 for both points, and (c) checks the statement's
domination clause on an ADVERSARIAL family: B1 > 0 with all other
betas at +1 (the worst admissible sign for domination) and a gamma
oscillation budget of 8, asserting -K B1 + (bounded reads) + 8 <= -1
for all K >= n0 with the explicit n0 it computes — a check that fails
if the LTE reads were not logarithmically bounded.

Exact arithmetic: integers only; valuations by repeated division.

Failing inputs: an interior point violating a cone constraint; a K
with Delta R > -1 for either point; a weight family with B1 > 0 whose
Delta R fails to go below -1 past the computed n0. MUTATE=1 flips
interior point 2 to beta_{3x+1} = +1 (cone-inadmissible under B1 = 0
and Delta R > 0) — the leg must exit nonzero.
"""

import os
import sys

FAIL = []
U = ('x', 'x+1', 'x-1', 'x+3', '3x+1')


def check(label, ok):
    print(('PASS ' if ok else 'FAIL ') + label)
    if not ok:
        FAIL.append(label)


def nu2(n):
    assert n != 0
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def in_cone(alpha, beta):
    if alpha != 0 or beta['x+1'] < 0 or beta['x'] < 0:
        return False
    if beta['x+1'] == 0 and (beta['x-1'] > 0 or beta['3x+1'] > 0):
        return False
    return True


def main():
    mutate = os.environ.get('MUTATE') == '1'
    KMAX = 2000

    p1 = {'x': 0, 'x+1': 1, 'x-1': 0, 'x+3': 0, '3x+1': 0}
    p2 = {'x': 0, 'x+1': 0, 'x-1': 0, 'x+3': 0,
          '3x+1': 1 if mutate else -1}
    check('interior point 1 (alpha=0, B1=1, rest 0) satisfies every '
          'cone constraint', in_cone(0, p1))
    check('interior point 2 (alpha=0, B1=0, beta_{3x+1}=-1, rest 0) '
          'satisfies every cone constraint (the forced direction '
          'beta_{3x+1} <= 0 given B1 = 0)', in_cone(0, p2))

    ok1 = ok2 = True
    pk, pk1 = 3 ** 4, 3 ** 5
    for K in range(4, KMAX + 1):
        # coupled member at window K: D over U_PRIMARY from valuations
        D = {'x': 0, 'x+1': -K, 'x-1': nu2(pk - 1),
             'x+3': nu2(pk + 1), '3x+1': nu2(pk1 - 1)}
        dr1 = sum(p1[u] * D[u] for u in U)
        dr2 = sum(p2[u] * D[u] for u in U)
        ok1 = ok1 and dr1 == -K <= -1
        ok2 = ok2 and dr2 <= -1
        pk, pk1 = pk1, pk1 * 3
    check(f'point 1: Delta R = -K <= -1 along the whole coupled '
          f'sequence, K = 4..{KMAX}', ok1)
    check(f'point 2: Delta R = -nu2(3^(K+1) - 1) <= -1 along the whole '
          f'coupled sequence, K = 4..{KMAX}', ok2)

    ok = True
    for B1 in (1, 2, 5):
        adv = {'x': 0, 'x+1': B1, 'x-1': 1, 'x+3': 1, '3x+1': 1}
        gamma_budget = 8
        # reads bounded by 2 + log2(K+1) each; 3 reads; need
        # -K B1 + 3(2 + log2(K+1)) + 8 <= -1. Compute n0 by exact
        # integer scan, then assert to KMAX.
        n0 = None
        pk, pk1 = 3 ** 4, 3 ** 5
        worst_after = []
        for K in range(4, KMAX + 1):
            D = {'x': 0, 'x+1': -K, 'x-1': nu2(pk - 1),
                 'x+3': nu2(pk + 1), '3x+1': nu2(pk1 - 1)}
            dr = sum(adv[u] * D[u] for u in U) + gamma_budget
            if dr <= -1:
                if n0 is None:
                    n0 = K
            else:
                n0 = None  # must dominate for ALL K past n0
            worst_after.append(dr)
            pk, pk1 = pk1, pk1 * 3
        ok = ok and n0 is not None and in_cone(0, adv)
        print(f'  domination family B1={B1}, other betas +1, gamma '
              f'budget 8: n0 = {n0} (Delta R <= -1 for every K in '
              f'[{n0}, {KMAX}])')
    check(f'domination: for B1 > 0 with adversarial +1 betas and gamma '
          f'budget 8, an explicit n0 exists with Delta R <= -1 for all '
          f'K in [n0, {KMAX}] — the -K B1 term dominates the bounded '
          'LTE/gamma terms', ok)

    print(f'\nleg4: {len(FAIL)} failing check(s)')
    sys.exit(1 if FAIL else 0)


if __name__ == '__main__':
    main()
