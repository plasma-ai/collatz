#!/usr/bin/env python3
"""Evidence for L2 (cycle equation + admissibility).

What this checks
----------------
1. Orbit formula (Lemma A), formal version: on seeded random parity
   words (length <= 40) and random rational starting points, the
   affine iterates land exactly on (3^a x + rho) / 2^n with (a, rho)
   from the shared ``tools`` word calculus. Exact Fractions.
2. Orbit formula against true orbits: for a range of positive
   starting points, the tools parity word of the true shortcut orbit
   satisfies T^k(n) = (3^a n + rho) / 2^k.
3. Cycle equation on all four known T-cycles ({1, 2} and the
   negative cycles through -1, -5, -17): x_0 (2^n - 3^k) = rho_n,
   with rho_n computed both by the recurrence and as the explicit
   sum over positions, sum_i 3^(k-i) 2^(q_i).
4. Consequences (a) and (b) on the fixtures: k >= 1 everywhere;
   2^n > 3^k on the positive cycle, 2^n < 3^k on all three negative
   ones; and all-even words have realizer 0 (the k = 0 degeneration).
5. Consequence (c) exhaustively: for every n <= N and every
   admissible position set (all C(n, k) subsets for all k), the rho
   bounds hold, with equality on the left/right exactly at the
   all-first/all-last position sets, and the factorization identity
   sum_i 3^(k-i) 2^(i-1) = 3^k - 2^k holds for all k <= N.
   N = 10 (--quick), 12 (full).
6. Consequence (d): the positive fixture rotated to its minimum has
   an odd minimum, q_1 = 0, and the value formula with the
   transported bounds.
7. The _proof.md remark (integrality forces parity match): every
   nonzero integral realizer over all words of length <= 12 (--quick)
   / 14 (full) is parity-faithful -- its true iterate parities equal
   the word -- and realizers exist in both signs ((1, 0) gives 1,
   (1, 1, 0) gives -5).
8. Mutation falsifiability: perturbing rho by 1 must break the cycle
   equation on every fixture.

Exact integer and Fraction arithmetic only; the single random leg is
seeded and deterministic. Negative-side shortcut steps are local (the
tools maps guard the positive domain). Exit 0 iff all checks pass.

Runtime: < 1 s (both --quick and the default full ranges).
"""

import random
import sys
from fractions import Fraction
from itertools import combinations, product

from tools import (
    Checker,
    evidence_parser,
    parity_word,
    realizer,
    t_step,
    word_affine,
)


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


def rho_positions(word):
    """rho as the explicit position sum: sum_i 3^(k-i) 2^(q_i)."""
    positions = [i for i, v in enumerate(word) if v]
    k = len(positions)
    return sum(3 ** (k - i) * 2 ** positions[i - 1]
               for i in range(1, k + 1))


def check_orbit_formula_formal(checker, trials):
    rng = random.Random(20260723)
    for _ in range(trials):
        n = rng.randint(1, 40)
        word = tuple(rng.randint(0, 1) for _ in range(n))
        x = Fraction(rng.randint(-10 ** 6, 10 ** 6), rng.randint(1, 999))
        y = x
        for v in word:
            y = (3 ** v * y + v) / 2
        a, rho = word_affine(word)
        if y != (3 ** a * x + rho) / 2 ** n:
            checker.check('orbit formula (formal, random words)', False,
                          detail=f'word {word}, start {x}')
            return
    checker.check(
        f'orbit formula (formal): {trials} seeded random words over '
        f'random rational starts', True)


def check_orbit_formula_true_orbits(checker, limit):
    for n in range(1, limit + 1):
        for k in (1, 5, 20):
            word = parity_word(n, k)
            a, rho = word_affine(word)
            x = n
            for _ in range(k):
                x = t_step(x)
            if Fraction(3 ** a * n + rho, 2 ** k) != x:
                checker.check('orbit formula (true orbits)', False,
                              detail=f'start {n}, prefix {k}')
                return
    checker.check(
        f'orbit formula (true orbits): starts 1..{limit}, prefixes '
        f'k in {{1, 5, 20}}', True)


def check_cycle_equation(checker):
    for x0 in (1, -1, -5, -17):
        cycle = t_cycle_from(x0)
        n = len(cycle)
        word = tuple(abs(x) % 2 for x in cycle)
        a, rho = word_affine(word)
        k = a
        ok_equation = x0 * (2 ** n - 3 ** k) == rho
        ok_positions = rho == rho_positions(word)
        checker.check(
            f'cycle equation on the cycle through {x0}: '
            f'x_0 (2^{n} - 3^{k}) = rho, both rho forms',
            ok_equation and ok_positions,
            detail=f'rho = {rho}')
        checker.check(
            f'consequences (a)+(b) on the cycle through {x0}: k >= 1 '
            f'and the 2^n vs 3^k comparison matches the sign',
            k >= 1 and ((2 ** n > 3 ** k) if x0 > 0 else
                        (2 ** n < 3 ** k)))


def check_k_zero_degeneration(checker):
    ok = all(realizer((0,) * n) == 0 for n in range(1, 16))
    checker.check(
        'k = 0 degeneration: all-even words have realizer 0 '
        '(no cycle on the nonzero integers)', ok)


def check_rho_bounds_exhaustive(checker, max_n):
    checker.check(
        f'factorization identity sum_i 3^(k-i) 2^(i-1) = 3^k - 2^k '
        f'for k <= {max_n}',
        all(sum(3 ** (k - i) * 2 ** (i - 1) for i in range(1, k + 1))
            == 3 ** k - 2 ** k for k in range(1, max_n + 1)))
    for n in range(1, max_n + 1):
        for k in range(1, n + 1):
            lower = 3 ** k - 2 ** k
            upper = 2 ** (n - k) * lower
            first = tuple(range(k))
            last = tuple(range(n - k, n))
            for positions in combinations(range(n), k):
                rho = sum(3 ** (k - i) * 2 ** positions[i - 1]
                          for i in range(1, k + 1))
                if not lower <= rho <= upper:
                    checker.check('rho bounds (exhaustive)', False,
                                  detail=f'n={n} k={k} q={positions}')
                    return
                if (rho == lower) != (positions == first):
                    checker.check('rho lower sharpness', False,
                                  detail=f'n={n} k={k} q={positions}')
                    return
                if (rho == upper) != (positions == last):
                    checker.check('rho upper sharpness', False,
                                  detail=f'n={n} k={k} q={positions}')
                    return
    checker.check(
        f'rho bounds + both sharpness characterizations, exhaustive '
        f'over every admissible position set, n <= {max_n}', True)


def check_min_normalization(checker):
    cycle = t_cycle_from(1)
    x_min = min(cycle)
    start = cycle.index(x_min)
    rotated = cycle[start:] + cycle[:start]
    word = tuple(x % 2 for x in rotated)
    n = len(rotated)
    a, rho = word_affine(word)
    lower = 3 ** a - 2 ** a
    upper = 2 ** (n - a) * lower
    checker.check(
        'minimum normalization on {1, 2}: odd minimum, q_1 = 0, value '
        'formula within the transported bounds',
        x_min % 2 == 1 and word[0] == 1
        and x_min * (2 ** n - 3 ** a) == rho
        and lower <= rho <= upper)


def check_integral_realizers(checker, max_n):
    integral, faithful = 0, 0
    signs = set()
    for n in range(1, max_n + 1):
        for word in product((0, 1), repeat=n):
            a = sum(word)
            if 2 ** n == 3 ** a:
                continue
            x = realizer(word)
            if x.denominator != 1 or x == 0:
                continue
            integral += 1
            signs.add(1 if x > 0 else -1)
            x0 = int(x)
            iterate, true_word = x0, []
            for _ in range(n):
                true_word.append(abs(iterate) % 2)
                iterate = t_step_z(iterate)
            if tuple(true_word) == word:
                faithful += 1
    checker.check(
        f'integrality forces parity match: all {integral} nonzero '
        f'integral realizers with word length <= {max_n} are '
        f'parity-faithful', integral == faithful and integral > 0,
        detail=f'{faithful}/{integral} faithful')
    checker.check(
        'integral realizers exist in both signs (the sign gap is real)',
        signs == {1, -1})


def check_mutation(checker):
    ok = True
    for x0 in (1, -1, -5, -17):
        cycle = t_cycle_from(x0)
        n = len(cycle)
        word = tuple(abs(x) % 2 for x in cycle)
        a, rho = word_affine(word)
        if x0 * (2 ** n - 3 ** a) == rho + 1:
            ok = False
    checker.check(
        'mutation: rho + 1 breaks the cycle equation on every fixture',
        ok)


def main():
    arguments = evidence_parser(
        'Verify L2 (cycle equation + admissibility): orbit formula, '
        'cycle equation, exhaustive rho bounds, minimum normalization, '
        'integral-realizer scan.').parse_args()
    checker = Checker()
    quick = arguments.quick
    check_orbit_formula_formal(checker, trials=100 if quick else 500)
    check_orbit_formula_true_orbits(checker, limit=200 if quick else 1000)
    check_cycle_equation(checker)
    check_k_zero_degeneration(checker)
    check_rho_bounds_exhaustive(checker, max_n=10 if quick else 12)
    check_min_normalization(checker)
    check_integral_realizers(checker, max_n=12 if quick else 14)
    check_mutation(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
