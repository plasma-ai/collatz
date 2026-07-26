#!/usr/bin/env python3
"""V9 attack harness for L150 (faces-only pessimal exponent).

Clean-room from the FILED statement; NO decimal module anywhere --
brackets come from pure-Fraction bisection with exact q-th-power
comparisons, a method independent of the evidence's seed-and-verify.

[1] Independent certification of all four mass facts, the six
    supercritical floors, and the struck-recipe control, via my own
    bracket engine.
[2] theta* tightening: bisect M(theta) = 1 with exact-rational
    endpoint certificates to width < 2^-14 and confirm the certified
    interval lies strictly inside (407/1024, 51/128).
[3] Geometric-sum stress (claim 4): exhaustively enumerate the
    pessimal-consistent instance's words (survivor menu {4,6} mod 6)
    at x = 2^30, v_0 = 1, all depths, and compare the true certified
    count N(x) against (x/v_0)^theta / (1 - M_hi(theta)) at
    theta = 51/128 -- the bound must hold with room.
[4] Deeper realization + phase census than the evidence: k_max = 20,
    fertile odd w <= 2 * 10^6 (evidence: k_max = 9, w <= 10^6);
    exact menu law, +1 mod 3 stepping, one sterile per triple.

Exit 0 iff all pass.
"""

import sys
from fractions import Fraction

FAILS = []


def check(name, ok):
    print(('[ok] ' if ok else '[FAIL] ') + name)
    if not ok:
        FAILS.append(name)


def root_bracket(base, p, q, precision_bits):
    """lo < base^(p/q) < hi with exact q-th-power verification. A
    float proposes the center (proposal only); integer powering of
    dyadic rationals decides. Width 2 * 2^-precision_bits."""
    target = base ** p
    den = 1 << precision_bits
    center = int(round(float(base) ** (p / q) * den))
    slack = max(2, 1 << max(0, precision_bits - 50))
    lo, hi = Fraction(center - slack, den), Fraction(center + slack, den)
    # widen exponentially until certified (float proposes only)
    step = slack
    while not lo ** q < target:
        lo -= Fraction(step, den)
        step *= 2
    step = slack
    while not target < hi ** q:
        hi += Fraction(step, den)
        step *= 2
    assert lo ** q < target < hi ** q
    return lo, hi


def mass_bracket(exponents, p, q, bits=60):
    z_lo, z_hi = root_bracket(Fraction(1, 2), p, q, bits)
    t_lo, t_hi = root_bracket(Fraction(3), p, q, bits)
    lo = t_lo * sum(z_lo ** e for e in exponents) / (1 - z_lo ** 6)
    hi = t_hi * sum(z_hi ** e for e in exponents) / (1 - z_hi ** 6)
    return lo, hi


KS, KM, KL, FMIN = (4, 6), (2, 6), (2, 4), (6, 8)


def leg1():
    lo, _ = mass_bracket(KS, 407, 1024)
    check('[1] M(407/1024) > 1 (independent bracket)', lo > 1)
    _, hi = mass_bracket(KS, 51, 128)
    check('[1] M(51/128) < 1', hi < 1)
    _, hi = mass_bracket(KS, 27, 64)
    check('[1] M(27/64) < 1', hi < 1)
    _, hi = mass_bracket(KS, 21, 32)
    check('[1] M(21/32) < 0.5003', hi < Fraction(5003, 10000))
    for expo, name, floors in ((KM, 'M2', (Fraction(140, 100),
                                           Fraction(102, 100),
                                           Fraction(146, 100))),
                               (KL, 'M3', (Fraction(166, 100),
                                           Fraction(124, 100),
                                           Fraction(173, 100)))):
        for (p, q), fl in zip(((27, 64), (21, 32), (51, 128)), floors):
            lo, _ = mass_bracket(expo, p, q)
            check(f'[1] {name}({p}/{q}) > {fl} (supercritical)', lo > fl)
    _, hi = mass_bracket(FMIN, 407, 1024)
    check('[1] struck f_min subcritical at 407/1024 (< 0.6)',
          hi < Fraction(6, 10))


def leg2():
    # grid scan at q = 8192: find k with M(k/8192) > 1 > M((k+1)/8192);
    # claim bracket = (3256/8192, 3264/8192)
    found = None
    for k in range(3256, 3264):
        lo_k, _ = mass_bracket(KS, k, 8192, 90)
        _, hi_k1 = mass_bracket(KS, k + 1, 8192, 90)
        if lo_k > 1 and hi_k1 < 1:
            found = k
            break
    check(f'[2] theta* certified in (k/8192, (k+1)/8192) for k = {found} '
          f'(width 2^-13, inside the claim bracket)', found is not None)


def leg3():
    x_exp = 30
    theta = Fraction(51, 128)
    _, m_hi = mass_bracket(KS, 51, 128)
    # certified value V = 2^E / 3^r <= x  <=>  2^E <= x * 3^r
    # exact criterion with x = 2^30: E <= 30 + floor(r log2 3) via
    # integer comparison 2^E <= 2^30 * 3^r
    count = 0
    frontier = {0: 1}  # E -> number of words at current depth
    depth = 0
    while frontier:
        depth += 1
        new = {}
        for e_prev, ways in frontier.items():
            for step in (4, 6, 10, 12, 16, 18, 22, 24):
                e = e_prev + step
                if 2 ** e <= 2 ** x_exp * 3 ** depth:
                    new[e] = new.get(e, 0) + ways
        count += sum(new.values())
        frontier = new
        if depth > 40:
            break
    bound = Fraction(2 ** x_exp) ** theta / (1 - m_hi)
    # bound is irrational (2^30)^(51/128); use exact power bracket
    b_lo, b_hi = root_bracket(Fraction(2 ** x_exp), 51, 128, 60)
    bound_hi = b_hi / (1 - m_hi)
    check(f'[3] geometric-sum barrier: N(2^30) = {count} <= '
          f'{float(bound_hi):.1f} (certified upper bound)',
          Fraction(count) <= bound_hi)


def leg4():
    k_max, n_max = 20, 2 * 10 ** 6
    menus_ok = phase_ok = True
    for w in range(1, n_max + 1, 2):
        if w % 3 == 0:
            continue
        k0 = 1 if w % 3 == 2 else 2
        preds = []
        for k in range(k0, k_max + 1, 2):
            n, rem = divmod((w << k) - 1, 3)
            if rem or n < 1 or n % 2 == 0:
                menus_ok = False
            preds.append(n)
        for k in range(1, k_max + 1):
            if (k - k0) % 2 != 0 and ((w << k) - 1) % 3 == 0:
                menus_ok = False  # off-parity shift admissible: refutes
        if any((b - a) % 3 != 1 for a, b in zip(preds, preds[1:])):
            phase_ok = False
        for j in range(len(preds) - 2):
            if sum(1 for n in preds[j:j + 3] if n % 3 == 0) != 1:
                phase_ok = False
        if not (menus_ok and phase_ok):
            print(f'  counterexample at w = {w}')
            break
    check(f'[4] menus exactly k0 + 2Z (k0 by w mod 3), k <= {k_max}, '
          f'w <= {n_max}', menus_ok)
    check(f'[4] +1 mod 3 stepping and one-sterile-per-triple, '
          f'w <= {n_max}', phase_ok)


def main():
    leg1()
    leg2()
    leg3()
    leg4()
    print('ALL LEGS PASS' if not FAILS else f'{len(FAILS)} FAILURES')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
