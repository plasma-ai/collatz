#!/usr/bin/env python3
"""V9 attack harness for L161 (refuted-as-stated honesty audit).

Independent engine (float-proposes, exact-q-th-powering decides; no
decimal module — shared with my L150 harness, different architecture
from the filed evidence).

[1] The four f_min certificates + the two canonical endpoints, my
    own brackets.
[2] Gap identity as a POLYNOMIAL identity: (z^4+z^6) - (z^6+z^8) ==
    z^4(1-z^4) exactly in Q[z] (coefficient comparison), stronger
    than pointwise checks.
[3] Exhaustive placement-minimum over ALL 3^9 placements of the
    first 9 triples (one deeper than the evidence's 3^8), both
    groupings, at z = 2^-theta brackets for theta = 147/512:
    truncated f_min <= f_P <= f_max termwise.
[4] Independent tightening of the SUB-INVENTORY crossing: grid scan
    at q = 8192 inside (293/1024, 147/512) = (2344/8192, 2352/8192)
    — pin theta*_min to width 2^-13. Confirms the surviving reading
    with 8x the claimed precision.
[5] Disjointness + strict-above: 147/512 < 407/1024 and my L150
    theta* pin (3262/8192) lies strictly above my theta*_min pin.

Exit 0 iff all pass.
"""

import sys
from fractions import Fraction
from itertools import product

FAILS = []


def check(name, ok):
    print(('[ok] ' if ok else '[FAIL] ') + name)
    if not ok:
        FAILS.append(name)


def root_bracket(base, p, q, precision_bits=60):
    target = base ** p
    den = 1 << precision_bits
    center = int(round(float(base) ** (p / q) * den))
    slack = max(2, 1 << max(0, precision_bits - 50))
    lo, hi = Fraction(center - slack, den), Fraction(center + slack, den)
    step = slack
    while not lo ** q < target:
        lo -= Fraction(step, den)
        step *= 2
    step = slack
    while not target < hi ** q:
        hi += Fraction(step, den)
        step *= 2
    return lo, hi


def mass_bracket(exponents, p, q, bits=60):
    z_lo, z_hi = root_bracket(Fraction(1, 2), p, q, bits)
    t_lo, t_hi = root_bracket(Fraction(3), p, q, bits)
    lo = t_lo * sum(z_lo ** e for e in exponents) / (1 - z_lo ** 6)
    hi = t_hi * sum(z_hi ** e for e in exponents) / (1 - z_hi ** 6)
    return lo, hi


FMIN, FMAX = (6, 8), (4, 6)


def leg1():
    lo, _ = mass_bracket(FMIN, 293, 1024)
    check('[1] M_min(293/1024) > 1', lo > 1)
    _, hi = mass_bracket(FMIN, 147, 512)
    check('[1] M_min(147/512) < 1', hi < 1)
    _, hi = mass_bracket(FMIN, 27, 64)
    check('[1] M_min(27/64) < 1', hi < 1)
    _, hi = mass_bracket(FMIN, 21, 32)
    check('[1] M_min(21/32) < 1', hi < 1)
    lo, _ = mass_bracket(FMAX, 407, 1024)
    check('[1] canonical M(407/1024) > 1', lo > 1)
    _, hi = mass_bracket(FMAX, 51, 128)
    check('[1] canonical M(51/128) < 1', hi < 1)


def leg2():
    # polynomial identity in Q[z]: coefficients of both sides
    left = {4: 1, 6: 1}
    for e, c in {6: 1, 8: 1}.items():
        left[e] = left.get(e, 0) - c
    right = {4: 1, 8: -1}   # z^4(1 - z^4)
    left = {e: c for e, c in left.items() if c}
    check('[2] (z^4+z^6)-(z^6+z^8) == z^4(1-z^4) in Q[z]', left == right)


def leg3():
    z_lo, z_hi = root_bracket(Fraction(1, 2), 147, 512)
    for z in (z_lo, z_hi):
        for label, start in (('start-4', 4), ('canonical', 2)):
            triples = [(start + 6 * j, start + 6 * j + 2,
                        start + 6 * j + 4) for j in range(9)]
            fmin_t = sum(z ** b + z ** c for a, b, c in triples)
            fmax_t = sum(z ** a + z ** b for a, b, c in triples)
            ok = True
            for kills in product(range(3), repeat=9):
                fp = sum(sum(z ** s for i, s in enumerate(tr) if i != k)
                         for tr, k in zip(triples, kills))
                if not fmin_t <= fp <= fmax_t:
                    ok = False
                    break
            check(f'[3] {label} grouping: f_min <= f_P <= f_max over '
                  f'all 3^9 placements (z endpoint {float(z):.6f})', ok)


def leg4():
    found = None
    for k in range(2344, 2352):
        lo_k, _ = mass_bracket(FMIN, k, 8192, 90)
        _, hi_k1 = mass_bracket(FMIN, k + 1, 8192, 90)
        if lo_k > 1 and hi_k1 < 1:
            found = k
            break
    check(f'[4] theta*_min certified in (k/8192, (k+1)/8192), k = {found} '
          f'(width 2^-13, inside the claimed sub-inventory bracket)',
          found is not None)
    return found


def leg5(kmin):
    check('[5] disjointness: 147/512 < 407/1024',
          Fraction(147, 512) < Fraction(407, 1024))
    check('[5] strict order of the two crossings: theta*_min pin < '
          'theta* pin (2345ish < 3262)',
          kmin is not None and kmin + 1 < 3262)


def main():
    leg1()
    leg2()
    leg3()
    kmin = leg4()
    leg5(kmin)
    print('ALL LEGS PASS' if not FAILS else f'{len(FAILS)} FAILURES')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
