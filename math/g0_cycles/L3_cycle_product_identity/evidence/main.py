#!/usr/bin/env python3
"""Evidence for L3 (cycle product identity).

What this checks
----------------
1. Product identity (i) as an exact Fraction identity,
   2^n / 3^k = prod (1 + 1/(3 x_j)) over odd elements, on all four
   known T-cycles ({1, 2} and the negative cycles through -1, -5,
   -17).
2. The multiplicative sharp form of (ii) on the positive fixture:
   3^k < 2^n <= 3^k (1 + 1/(3 x_min))^k, exact Fractions (the log
   form of (ii) follows by monotonicity; see _proof.md Remark 1).
3. The approximation form (iii) on the trivial cycle with certified
   rational enclosures: n/k - log_2 3 > 0 via the shared exact sign
   test, and n/k - log_2 3 < 1/(3 x_min log 2) via a log_2 3 lower
   bound (shared enclosure) against an ln 2 upper bound (exact
   series ln 2 = sum 1/(i 2^i) with tail bound < 1/((N+1) 2^N)).
4. The convergent window (iv) on the trivial cycle: the hypothesis
   k^2 <= x_min holds (1 <= 1, the borderline case), the sharper
   hypothesis 2 k^2 <= 3 x_min log 2 is certified via the ln 2 lower
   bound, the Legendre distance |n/k - log_2 3| < 1/(2 k^2) is
   certified via the enclosure, and the conclusion holds: 2/1 is a
   continued-fraction convergent of log_2 3, with the convergents
   computed from the certified enclosure (continued-fraction digits
   taken only while both interval endpoints agree).
5. The window-edge integer of the calibration note:
   isqrt(2^71) = 48592007999.
6. Sign flips (v) on all three negative cycles: every factor lies in
   [2/3, 1) exactly, the product is < 1, and 2^n < 3^k with the
   instance table 2 < 3, 8 < 9, 2048 < 2187.
7. Mutation falsifiability: corrupting the factor to 1 + 1/(2 x_j)
   must break the identity on every fixture.

Exact integer and Fraction arithmetic only; enclosures are certified
rationals (no floats anywhere). Deterministic. Negative-side shortcut
steps are local (the tools maps guard the positive domain). Exit 0
iff all checks pass.

Runtime: < 1 s.
"""

import math
import sys
from fractions import Fraction

from tools import Checker, evidence_parser, log2_enclosure, sign_log2_form


def t_step_z(x):
    """Shortcut map on nonzero integers (tools' t_step guards Z+)."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def t_cycle_from(x0):
    """The T-cycle through x0 in traversal order (x0 must be periodic)."""
    cycle = [x0]
    x = t_step_z(x0)
    while x != x0:
        cycle.append(x)
        x = t_step_z(x)
    return cycle


def ln2_enclosure(terms=64):
    """Exact (lo, hi) with lo <= ln 2 <= hi from ln 2 = sum 1/(i 2^i).

    The partial sum after N terms undershoots by the tail
    sum_{i>N} 1/(i 2^i) < (1/(N+1)) sum_{i>N} 2^-i = 1/((N+1) 2^N).
    """
    partial = sum(Fraction(1, i * 2 ** i) for i in range(1, terms + 1))
    return partial, partial + Fraction(1, (terms + 1) * 2 ** terms)


def convergents_from_enclosure(lo, hi, count):
    """The first continued-fraction convergents of the real enclosed in
    [lo, hi], taking digits only while both endpoints agree."""
    digits = []
    while len(digits) < count:
        floor_lo, floor_hi = lo.numerator // lo.denominator, \
            hi.numerator // hi.denominator
        if floor_lo != floor_hi:
            break
        digits.append(floor_lo)
        lo, hi = 1 / (hi - floor_lo), 1 / (lo - floor_lo)
    convergents = []
    h_prev, h = 1, digits[0]
    k_prev, k = 0, 1
    convergents.append(Fraction(h, k))
    for a in digits[1:]:
        h, h_prev = a * h + h_prev, h
        k, k_prev = a * k + k_prev, k
        convergents.append(Fraction(h, k))
    return convergents


def product_over_odds(cycle):
    product = Fraction(1)
    for x in cycle:
        if x % 2 != 0:
            product *= 1 + Fraction(1, 3 * x)
    return product


def check_product_identity(checker):
    for x0 in (1, -1, -5, -17):
        cycle = t_cycle_from(x0)
        n = len(cycle)
        k = sum(1 for x in cycle if x % 2 != 0)
        checker.check(
            f'product identity on the cycle through {x0}: '
            f'2^{n} / 3^{k} = prod (1 + 1/(3 x_j))',
            product_over_odds(cycle) == Fraction(2 ** n, 3 ** k))


def check_multiplicative_sharp_form(checker):
    cycle = t_cycle_from(1)
    n, x_min = len(cycle), min(cycle)
    k = sum(1 for x in cycle if x % 2 != 0)
    upper = 3 ** k * (1 + Fraction(1, 3 * x_min)) ** k
    checker.check(
        'multiplicative sharp form of (ii) on {1, 2}: '
        '3^k < 2^n <= 3^k (1 + 1/(3 x_min))^k',
        3 ** k < 2 ** n and Fraction(2 ** n) <= upper)


def check_approximation_form(checker):
    n, k, x_min = 2, 1, 1
    checker.check(
        'approximation form (iii), positivity: n/k - log_2 3 > 0 on '
        '{1, 2} (exact sign test)',
        sign_log2_form(Fraction(n, k), -1) == 1)
    lo_log23, _ = log2_enclosure(3, 80)
    _, hi_ln2 = ln2_enclosure()
    checker.check(
        'approximation form (iii), upper bound: n/k - log_2 3 < '
        '1/(3 x_min ln 2) on {1, 2} (certified enclosures)',
        Fraction(n, k) - lo_log23 < 1 / (3 * x_min * hi_ln2))


def check_convergent_window(checker):
    n, k, x_min = 2, 1, 1
    lo_log23, hi_log23 = log2_enclosure(3, 80)
    lo_ln2, _ = ln2_enclosure()
    checker.check(
        'convergent window (iv), hypotheses on {1, 2}: k^2 <= x_min '
        'and 2 k^2 <= 3 x_min ln 2 (certified)',
        k ** 2 <= x_min and 2 * k ** 2 <= 3 * x_min * lo_ln2)
    checker.check(
        'Legendre distance on {1, 2}: |n/k - log_2 3| < 1/(2 k^2) '
        '(certified enclosure)',
        Fraction(n, k) - lo_log23 < Fraction(1, 2 * k ** 2)
        and hi_log23 < Fraction(n, k))
    convergents = convergents_from_enclosure(lo_log23, hi_log23, 8)
    checker.check(
        'convergent conclusion: 2/1 is a continued-fraction convergent '
        'of log_2 3',
        Fraction(n, k) in convergents,
        detail=f'first convergents: {[str(c) for c in convergents]}')


def check_window_edge(checker):
    checker.check(
        'window edge at the 2^71 floor: isqrt(2^71) = 48592007999',
        math.isqrt(2 ** 71) == 48592007999)


def check_sign_flips(checker):
    expected = {-1: (1, 1), -5: (3, 2), -17: (11, 7)}
    for x0, (n_expected, k_expected) in expected.items():
        cycle = t_cycle_from(x0)
        n = len(cycle)
        k = sum(1 for x in cycle if x % 2 != 0)
        factors_in_range = all(
            Fraction(2, 3) <= 1 + Fraction(1, 3 * x) < 1
            for x in cycle if x % 2 != 0)
        checker.check(
            f'sign flip (v) on the cycle through {x0}: factors in '
            f'[2/3, 1), product < 1, 2^{n} < 3^{k}',
            (n, k) == (n_expected, k_expected) and factors_in_range
            and product_over_odds(cycle) < 1 and 2 ** n < 3 ** k)


def check_mutation(checker):
    ok = True
    for x0 in (1, -1, -5, -17):
        cycle = t_cycle_from(x0)
        n = len(cycle)
        k = sum(1 for x in cycle if x % 2 != 0)
        corrupted = Fraction(1)
        for x in cycle:
            if x % 2 != 0:
                corrupted *= 1 + Fraction(1, 2 * x)
        if corrupted == Fraction(2 ** n, 3 ** k):
            ok = False
    checker.check(
        'mutation: the corrupted factor 1 + 1/(2 x_j) breaks the '
        'identity on every fixture', ok)


def main():
    evidence_parser(
        'Verify L3 (cycle product identity): exact product identity, '
        'multiplicative sharp form, certified approximation and '
        'convergent checks, negative sign flips.').parse_args()
    checker = Checker()
    check_product_identity(checker)
    check_multiplicative_sharp_form(checker)
    check_approximation_form(checker)
    check_convergent_window(checker)
    check_window_edge(checker)
    check_sign_flips(checker)
    check_mutation(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
