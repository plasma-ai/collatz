#!/usr/bin/env python3
"""Evidence for L6 (cycle algebra package).

What this checks
----------------
1. (i) Composition formula 2^n x_n = 3^k x_0 + d rho(s) on seeded
   random words and random Q_odd starting points, both signs, with
   rho computed from its definition and cross-checked against the
   shared tools implementation (word_affine with b = d).
2. (ii) Fixed point: x_0(s, d) = d rho(s) / (2^n - 3^k) agrees with
   the shared realizer and the s-driven n-step return closes.
3. (iii) Realization, exhaustively for every word of length <= 10
   (quick: <= 8) and both signs: x_0(s, d) is in Q_odd, every
   iterate is in Q_odd, and the genuine parity-driven orbit follows
   s exactly and returns after n steps.
4. (iv) Integrality fixtures: (1, 0) with d = +1 gives 1; the parity
   words of the cycles through -1, -5, -17 (d = +1) reproduce their
   start values; the d = -1 mirrors reproduce 1, 5, 17;
   rho(s_-17) = 17 (3^7 - 2^11); divisibility (2^n - 3^k) | rho holds
   exactly on all fixtures.
5. (v) Product form and pinch on the trivial cycle (3 < 4 <= 4,
   equality case), the non-minimal traversal (1,0,1,0) with
   2^4 = (3 + 1)^2, and the cousin flip: the d = -1 17-cycle has
   2^n = prod (3 - 1/x_j) exactly with (n, k) = (11, 7) and
   2^11 < 3^7.
6. (vi) Dead-test logic: monotonicity in n on a grid; certified fast
   path implies the exact test wherever it fires (sampled grid); the
   master-corollary sweep -- for V = 2^68 and 2^71, the dead test at
   (n_min(k), k) kills every column k <= 10^4 (quick) / 10^5 (full),
   with n_min(k) from the certified enclosure and exact-integer
   fallback for any ambiguous case (none expected).
7. (vii) Bridge on all four known T_{+1}-cycles: expansion gives a
   valid C-cycle with N = n + k, K = k odd elements, elements =
   T-elements plus intermediates, pairwise-distinct values (the
   minimality-transfer collision is checked explicitly), min
   preserved on the positive cycle, and the negative-min trap on the
   -17 cycle (T-min -136, C-min -272); trivial maps to trivial
   ({1, 2} <-> {1, 4, 2}).
8. Mutation falsifiability: corrupting rho's recurrence (2^j -> 2^n)
   breaks the composition formula; corrupting the dead test's
   constant ((3V+1) -> (3V+10)) revives a dead fixture column.

Exact integer and Fraction arithmetic only; enclosures are certified
rationals (no floats anywhere). Deterministic (seeded). Exit 0 iff
all checks pass.

Runtime: ~5 s quick, ~40 s full (the k <= 10^5 sweep).
"""

import random
import sys
from fractions import Fraction

from tools import (Checker, evidence_parser, log2_enclosure, realizer,
                   word_affine)


def q_odd(x):
    """Membership in Q_odd: odd denominator in lowest terms."""
    return Fraction(x).denominator % 2 == 1


def is_odd(x):
    """Parity of x in Q_odd = parity of its numerator."""
    return Fraction(x).numerator % 2 == 1


def t_step_d(x, d):
    """Generalized-sign shortcut map T_d on Q_odd."""
    x = Fraction(x)
    return (3 * x + d) / 2 if is_odd(x) else x / 2


def driven_step(x, bit, d):
    """The s-driven step: apply branch ``bit`` regardless of parity."""
    x = Fraction(x)
    return (3 * x + d) / 2 if bit else x / 2


def rho(word):
    """rho(s) = sum over j with s_j = 1 of 3^{a_j} 2^j."""
    total = 0
    for j, bit in enumerate(word):
        if bit:
            a_j = sum(word[j + 1:])
            total += 3 ** a_j * 2 ** j
    return total


def fixed_point(word, d):
    n, k = len(word), sum(word)
    return Fraction(d * rho(word), 2 ** n - 3 ** k)


def check_composition(checker, rng):
    ok = True
    for _ in range(200):
        n = rng.randint(1, 24)
        word = tuple(rng.randint(0, 1) for _ in range(n))
        d = rng.choice((1, -1))
        x0 = Fraction(rng.randint(-999, 999), 2 * rng.randint(0, 499) + 1)
        x = x0
        for bit in word:
            x = driven_step(x, bit, d)
        k = sum(word)
        if 2 ** n * x != 3 ** k * x0 + d * rho(word):
            ok = False
        a, rho_tools = word_affine(word, b=d)
        if a != k or rho_tools != d * rho(word):
            ok = False
    checker.check(
        '(i) composition formula 2^n x_n = 3^k x_0 + d rho(s) on 200 '
        'seeded random words, both signs, rho cross-checked against '
        'tools.word_affine', ok)


def check_fixed_point(checker, rng):
    ok = True
    for _ in range(100):
        n = rng.randint(1, 20)
        word = tuple(rng.randint(0, 1) for _ in range(n))
        if 2 ** n == 3 ** sum(word):
            continue
        d = rng.choice((1, -1))
        x0 = fixed_point(word, d)
        if x0 != realizer(word, b=d):
            ok = False
        x = x0
        for bit in word:
            x = driven_step(x, bit, d)
        if x != x0:
            ok = False
    checker.check(
        '(ii) fixed point x_0(s, d) = d rho / (2^n - 3^k) matches '
        'tools.realizer and the s-driven return closes (100 words)', ok)


def check_realization(checker, max_len):
    ok, count = True, 0
    for n in range(1, max_len + 1):
        for bits in range(2 ** n):
            word = tuple((bits >> j) & 1 for j in range(n))
            for d in (1, -1):
                x0 = fixed_point(word, d)
                if not q_odd(x0):
                    ok = False
                x = x0
                for bit in word:
                    if int(is_odd(x)) != bit or not q_odd(x):
                        ok = False
                    x = t_step_d(x, d)
                if x != x0:
                    ok = False
                count += 1
    checker.check(
        f'(iii) realization, exhaustive: every word of length '
        f'<= {max_len}, both signs ({count} orbits): x_0 in Q_odd, '
        f'parity-driven orbit follows s and returns', ok)


def t_cycle_from(x0):
    """The integer T_{+1}-cycle through x0 in traversal order."""
    cycle, x = [x0], t_step_d(x0, 1)
    while x != x0:
        cycle.append(int(x))
        x = t_step_d(x, 1)
    return cycle


def parity_word_of(cycle):
    return tuple(int(x % 2 != 0) for x in cycle)


def check_integrality(checker):
    checker.check(
        '(iv) fixture: word (1, 0) with d = +1 realizes 1',
        fixed_point((1, 0), 1) == 1)
    ok = True
    for x0 in (-1, -5, -17):
        cycle = t_cycle_from(x0)
        word = parity_word_of(cycle)
        n, k = len(word), sum(word)
        if fixed_point(word, 1) != x0:
            ok = False
        if fixed_point(word, -1) != -x0:
            ok = False
        if rho(word) % (2 ** n - 3 ** k) != 0:
            ok = False
    checker.check(
        '(iv) the -1, -5, -17 cycles and their d = -1 mirrors through '
        '1, 5, 17 all reproduce their start values, with '
        '(2^n - 3^k) | rho exactly', ok)
    word_17 = parity_word_of(t_cycle_from(-17))
    checker.check(
        '(iv) rho(s_-17) = 17 (3^7 - 2^11) (the 3^k > 2^n sign that '
        'makes negatives work)',
        rho(word_17) == 17 * (3 ** 7 - 2 ** 11))


def check_pinch(checker):
    cycle = t_cycle_from(1)
    n, k, x_min = len(cycle), sum(parity_word_of(cycle)), min(cycle)
    product = Fraction(1)
    for x in cycle:
        if x % 2 != 0:
            product *= 3 + Fraction(1, x)
    checker.check(
        '(v) product form and pinch on {1, 2}: 2^n = prod (3 + 1/x_j) '
        'and 3^k < 2^n <= (3 + 1/x_min)^k with equality (trivial '
        'cycle)',
        product == 2 ** n and 3 ** k < 2 ** n
        and Fraction(2 ** n) == (3 + Fraction(1, x_min)) ** k)
    checker.check(
        '(v) non-minimal traversal (1, 0, 1, 0): 2^4 = (3 + 1)^2 '
        '(equality without k = 1)',
        2 ** 4 == (3 + 1) ** 2
        and fixed_point((1, 0, 1, 0), 1) == 1)
    mirror = [-x for x in t_cycle_from(-17)]
    n17 = len(mirror)
    k17 = sum(1 for x in mirror if x % 2 != 0)
    product = Fraction(1)
    for x in mirror:
        if x % 2 != 0:
            product *= 3 - Fraction(1, x)
    checker.check(
        '(v) cousin flip on the d = -1 17-cycle: 2^n = prod (3 - '
        '1/x_j), (n, k) = (11, 7), 2^11 < 3^7',
        product == 2 ** n17 and (n17, k17) == (11, 7)
        and 2 ** 11 < 3 ** 7)


def ln2_lower(terms=64):
    """Exact rational lower bound for ln 2 from ln 2 = sum 1/(i 2^i)."""
    return sum(Fraction(1, i * 2 ** i) for i in range(1, terms + 1))


def dead_exact(v, n, k):
    return (3 * v + 1) ** k <= v ** k * 2 ** n


def check_dead_test(checker, k_max):
    grid = [(6, 2), (10, 5), (20, 12), (40, 25)]
    checker.check(
        '(vi) monotonicity in n on a grid: deadness at (n, k) '
        'persists at (n + 1, k)',
        all(not dead_exact(100, n, k) or dead_exact(100, n + 1, k)
            for n, k in grid))
    theta_lo, theta_hi = log2_enclosure(3, 200)
    ln2_lo = ln2_lower()
    ok_fastpath = True
    for v in (2 ** 20, 2 ** 68):
        eps_hi = Fraction(1, 3 * v) / ln2_lo
        for n, k in grid:
            if n >= k * (theta_hi + eps_hi) and not dead_exact(v, n, k):
                ok_fastpath = False
    checker.check(
        '(vi) certified fast path implies the exact test on the '
        'sampled grid (interval-dead => dead)', ok_fastpath)
    checker.check(
        '(vi) single-candidate-column hypothesis k*eps_V < 1 holds '
        f'over the whole sweep (k <= {k_max}, V in {{2^68, 2^71}})',
        all(k_max * (Fraction(1, 3 * v) / ln2_lo) < 1
            for v in (2 ** 68, 2 ** 71)))
    live, fallbacks = [], 0
    for v in (2 ** 68, 2 ** 71):
        eps_hi = Fraction(1, 3 * v) / ln2_lo
        bound_hi = theta_hi + eps_hi
        for k in range(1, k_max + 1):
            lo_floor = (k * theta_lo).numerator // (k * theta_lo).denominator
            hi_floor = (k * theta_hi).numerator // (k * theta_hi).denominator
            if lo_floor != hi_floor:
                live.append((v, k, 'unresolved n_min'))
                continue
            n_min = lo_floor + 1
            if n_min >= k * bound_hi:
                continue
            fallbacks += 1
            if not dead_exact(v, n_min, k):
                live.append((v, k, 'live'))
    checker.check(
        f'(vi) master-corollary sweep: the dead test at (n_min(k), k) '
        f'kills every column k <= {k_max} at V = 2^68 and 2^71 '
        f'({fallbacks} exact fallbacks)',
        not live, detail=f'exceptions: {live[:5]}' if live else None)


def c_step_d(x, d):
    return 3 * x + d if x % 2 != 0 else x // 2


def expand_to_c(cycle, d):
    """Expand a T_d-cycle (traversal order) to its C_d-cycle."""
    expanded = []
    for x in cycle:
        expanded.append(x)
        if x % 2 != 0:
            expanded.append(3 * x + d)
    return expanded


def check_bridge(checker):
    ok = True
    for x0 in (1, -1, -5, -17):
        cycle = t_cycle_from(x0)
        n = len(cycle)
        k = sum(1 for x in cycle if x % 2 != 0)
        c_cycle = expand_to_c(cycle, 1)
        big_n, big_k = len(c_cycle), sum(
            1 for x in c_cycle if x % 2 != 0)
        if big_n != n + k or big_k != k:
            ok = False
        if len(set(c_cycle)) != len(c_cycle):
            ok = False
        for i, x in enumerate(c_cycle):
            if c_step_d(x, 1) != c_cycle[(i + 1) % big_n]:
                ok = False
        if set(c_cycle) - set(cycle) != {3 * x + 1 for x in cycle
                                         if x % 2 != 0}:
            ok = False
    checker.check(
        '(vii) bridge on all four known cycles: expansion is a valid '
        'C-cycle, N = n + k, K = k, elements = T-elements plus '
        'intermediates, pairwise distinct (minimality transfers)', ok)
    checker.check(
        '(vii) positive min preserved and trivial maps to trivial: '
        '{1, 2} expands to {1, 4, 2} with min 1',
        sorted(expand_to_c(t_cycle_from(1), 1)) == [1, 2, 4]
        and min(expand_to_c(t_cycle_from(1), 1)) == min(t_cycle_from(1)))
    t17 = t_cycle_from(-17)
    c17 = expand_to_c(t17, 1)
    checker.check(
        '(vii) negative-min trap on the -17 cycle: T-min -136, C-min '
        '-272 = 3 (-91) + 1 (an intermediate)',
        min(t17) == -136 and min(c17) == -272
        and -272 == 3 * -91 + 1 and -91 in t17)


def check_mutation(checker, rng):
    word = tuple(rng.randint(0, 1) for _ in range(12))
    while sum(word) == 0:
        word = tuple(rng.randint(0, 1) for _ in range(12))
    n, k = len(word), sum(word)
    corrupted = sum(3 ** sum(word[j + 1:]) * 2 ** n
                    for j, bit in enumerate(word) if bit)
    x0 = fixed_point(word, 1)
    x = x0
    for bit in word:
        x = driven_step(x, bit, 1)
    checker.check(
        'mutation: corrupting rho\'s 2^j to 2^n breaks the '
        'composition formula',
        2 ** n * x != 3 ** k * x0 + corrupted
        or corrupted == rho(word))
    v, kk = 100, 25
    n_dead = next(n for n in range(1, 200) if dead_exact(v, n, kk))
    checker.check(
        'mutation: corrupting the dead test constant (3V + 1 -> '
        '3V + 10) revives the first dead (n, k) at V = 100, k = 25',
        (3 * v + 10) ** kk > v ** kk * 2 ** n_dead)


def main():
    args = evidence_parser(
        'Verify L6 (cycle algebra package): composition, fixed point, '
        'exhaustive realization, integrality fixtures, pinch and '
        'cousin flip, certified dead-test sweep, and the C<->T '
        'bridge.').parse_args()
    rng = random.Random(6)
    checker = Checker()
    check_composition(checker, rng)
    check_fixed_point(checker, rng)
    check_realization(checker, 8 if args.quick else 10)
    check_integrality(checker)
    check_pinch(checker)
    check_dead_test(checker, 10 ** 4 if args.quick else 10 ** 5)
    check_bridge(checker)
    check_mutation(checker, rng)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
