#!/usr/bin/env python3
"""Evidence for L118 (joint local blindness).

What this checks
----------------
1. Part A(i), exhaustive: residue classes mod 2^N biject with
   length-N parity words for every N = 1..12, and the class
   determines the word on ALL of Z (negative starts included).
2. Part A(ii), exhaustive: for a family of circuit patterns, the
   joint local system (run conditions at all m starts + gap
   coordinates with interior descent exactness + trailing run
   >= e_m, no closure), parity-word realization, and membership in
   one congruence class c(w) mod 2^n coincide over a full residue
   window -- one class and nothing more.
3. The one-bit refinement boundary (exhaustive): the all-equality
   variant carves exactly one class mod 2^{n+1} (half the
   cylinder), never the cylinder itself; smallest witness x = 5.
4. Part B: the ascending Fibonacci tower k = (2,3,5,8,13,21,34)
   is realized by explicit positive odd integers at three
   consecutive scales and at a ~2^40-fold scale, with ascending
   minima, run-start ratios converging to the word drift ratios,
   and the segment lower bound z_i >= 2^-n (x_0 + 1) - 1.
5. m-dependent blindness: for fixed m = 2 and m = 3 the drift
   spreads of the family k = (k_1, 1, ...) grow without bound and
   integer realizers track them.
6. Sign uniformity: the negative-side integer cycles (-1, -5, -17)
   realize their own parity words; a negative-start realizer
   satisfies the joint system.

Exact arithmetic only (int / fractions.Fraction; no floats).
Deterministic. Exit 0 iff all checks pass.

Runtime: < 1 s (--quick trims the exhaustive pattern family;
default runs all five patterns).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser
from tools.core.words import class_word, parity_word


def t_step_z(x):
    """Shortcut step on all of Z (the tools map guards positives)."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def word_of(x, n):
    """First n parities of x under T, valid for every integer x."""
    word = []
    for _ in range(n):
        word.append(x % 2)
        x = t_step_z(x)
    return tuple(word)


def v2(y):
    """2-adic valuation of a nonzero integer (sign-agnostic)."""
    return (y & -y).bit_length() - 1


def pattern_word(ks, es):
    """Parity word 1^{k_1} 0^{e_1} ... 1^{k_m} 0^{e_m}."""
    word = []
    for k, e in zip(ks, es):
        word += [1] * k + [0] * e
    return tuple(word)


def solve_class(word):
    """Constructive Part A: the class c mod 2^len(word) realizing word."""
    c = 0
    for j in range(1, len(word) + 1):
        for cand in (c, c + (1 << (j - 1))):
            if class_word(cand, j) == word[:j]:
                c = cand
                break
        else:
            raise AssertionError('bijection violated during solve')
    return c


def circuit_walk(x, ks, es):
    """Run starts (z_1..z_m) plus which joint conditions hold.

    Returns (z_list, trailing_equality) -- z_list is empty when a
    run condition or interior exactness fails; the trailing flag
    reports v_2(3^{k_m} u_m - 1) == e_m when the walk survives to
    the trailing run (the >= e_m clause is enforced for survival).
    """
    z_list = []
    z = x
    m = len(ks)
    for i, (k, e) in enumerate(zip(ks, es)):
        if z % 2 == 0 or v2(z + 1) != k:
            return [], False
        z_list.append(z)
        u = (z + 1) >> k
        y = 3 ** k * u - 1
        val = v2(y)
        if i < m - 1:
            if val != e:
                return [], False
            z = y >> e
        else:
            if val < e:
                return [], False
            return z_list, val == e
    return z_list, False


def main():
    parser = evidence_parser('Verify L118 joint local blindness: cylinder\n'
                             'normal form, one-bit refinement boundary, tower\n'
                             'realization, m-dependent blindness, sign uniformity.')
    args = parser.parse_args()
    checker = Checker()

    # 1. Part A(i): classes mod 2^N <-> length-N words, exhaustive
    checker.check(
        'bijection classes <-> words, exhaustive N = 1..12',
        all(len({class_word(r, n) for r in range(1 << n)}) == 1 << n
            for n in range(1, 13)))

    # the all-Z walker agrees with the tools word on positives
    checker.check(
        'all-Z parity walker matches tools parity_word',
        all(word_of(x, 20) == parity_word(x, 20)
            for x in range(1, 202, 2)))

    # sign-agnostic: the class determines the word on all of Z
    checker.check(
        'class determines word on all of Z (n = 6, exhaustive '
        'window incl. negatives)',
        all(word_of(x, 6) == class_word(x, 6)
            for x in range(-(1 << 9), 1 << 9)))

    # 2./3. Part A(ii) + refinement boundary, exhaustive per pattern
    patterns = [
        ((1,), (2,)),
        ((2, 1), (1, 2)),
        ((1, 1, 1), (1, 1, 1)),
        ((2, 3), (1, 1)),
        ((3, 2, 1), (1, 1, 2)),
    ]
    if args.quick:
        patterns = patterns[:2]
    for ks, es in patterns:
        word = pattern_word(ks, es)
        n = len(word)
        c = solve_class(word)
        window = range(1, 1 << (n + 3), 2)
        joint = set()
        equality = set()
        for x in window:
            z_list, trailing_eq = circuit_walk(x, ks, es)
            if z_list:
                joint.add(x)
                if trailing_eq:
                    equality.add(x)
        cylinder = {x for x in window if x % (1 << n) == c}
        realized = {x for x in window if word_of(x, n) == word}
        checker.check(
            f'pattern k={ks} e={es}: joint system == cylinder == '
            f'word realization ({len(cylinder)} members, exhaustive)',
            joint == cylinder == realized and len(cylinder) == 8)
        lifts = [x for x in (c, c + (1 << n)) if x in equality]
        checker.check(
            f'pattern k={ks} e={es}: all-equality variant is one '
            f'class mod 2^{n + 1} (strict one-bit refinement)',
            len(lifts) == 1
            and equality == {x for x in window
                             if x % (1 << (n + 1)) == lifts[0]}
            and len(equality) == 4)

    # smallest witness: x = 5 realizes "10" but fails trailing equality
    z_list, trailing_eq = circuit_walk(5, (1,), (1,))
    checker.check(
        'witness x = 5: realizes word 10, trailing v_2 = 3 != 1',
        z_list == [5] and not trailing_eq
        and v2(3 * 3 - 1) == 3 and word_of(5, 2) == (1, 0))

    # 4. Part B: tower realization at three consecutive scales
    tower_ks = (2, 3, 5, 8, 13, 21, 34)
    tower_es = (1,) * 7
    tower_word = pattern_word(tower_ks, tower_es)
    n = len(tower_word)
    c = solve_class(tower_word)
    lifts = [c, c + (1 << n), c + (1 << (n + 1))]
    profiles = []
    trailing_flags = []
    for x in lifts:
        z_list, trailing_eq = circuit_walk(x, tower_ks, tower_es)
        profiles.append(z_list)
        trailing_flags.append(trailing_eq)
    checker.check(
        'tower: realized at three consecutive scales with '
        'ascending minima',
        all(bool(z_list)
            and all(a < b for a, b in zip(z_list, z_list[1:]))
            and word_of(x, n) == tower_word
            for x, z_list in zip(lifts, profiles)))
    checker.check(
        'tower: trailing equality holds on exactly one class mod '
        '2^{n+1} (lift pattern [a, not a, a])',
        trailing_flags[0] == trailing_flags[2] != trailing_flags[1])

    big = c + (1 << n) * (1 << 40)
    z_big, _ = circuit_walk(big, tower_ks, tower_es)
    checker.check(
        'tower: realized at a ~2^40-fold larger scale',
        bool(z_big) and word_of(big, n) == tower_word)

    # ratio convergence toward the word drift ratios, and the
    # segment lower bound z_i >= 2^-n (x_0 + 1) - 1
    drift = [Fraction(3 ** k, 1 << (k + e))
             for k, e in zip(tower_ks, tower_es)]
    errors = []
    bounds_ok = True
    for j in (0, 20, 40):
        x = c + (1 << n) * (1 << j)
        z_list, _ = circuit_walk(x, tower_ks, tower_es)
        errors.append(max(abs(Fraction(z_list[i + 1], z_list[i]) - d)
                          for i, d in enumerate(drift[:-1])))
        bounds_ok = bounds_ok and all(
            z >= Fraction(x + 1, 1 << n) - 1 for z in z_list)
    checker.check(
        'tower: run-start ratios converge to drift ratios '
        '(errors strictly decrease across scales)',
        errors[0] > errors[1] > errors[2])
    checker.check(
        'tower: segment lower bound z_i >= 2^-n (x_0 + 1) - 1 at '
        'all scales', bounds_ok)
    z7, z1 = profiles[0][-1], profiles[0][0]
    checker.check(
        'tower: realized minima spread exceeds 10^6 '
        '(m-uniform bounds hopeless)', z7 > 10 ** 6 * z1)

    # 5. m-dependent blindness: fixed m = 2 and m = 3 families
    for m_pad in (0, 1):
        prev = Fraction(0)
        family_ok = True
        for k1 in (5, 10, 20, 40):
            ks = (k1, 1) + (1,) * m_pad
            es = (1, 1) + (1,) * m_pad
            word = pattern_word(ks, es)
            d = Fraction(3 ** k1, 1 << (k1 + 1))
            x = solve_class(word) + (1 << len(word)) * (1 << 10)
            z_list, _ = circuit_walk(x, ks, es)
            family_ok = family_ok and d > prev and bool(z_list) \
                and Fraction(z_list[1], z_list[0]) > d / 2
            prev = d
        checker.check(
            f'fixed m = {2 + m_pad}: drift spreads unbounded along '
            f'k_1 = 5..40 (last > 10^6) and integer realizers track '
            f'them', family_ok and prev > 10 ** 6)

    # 6. sign uniformity: cousin cycles realize their own words
    cousins_ok = True
    for start in (-1, -5, -17):
        x = start
        word = []
        for _ in range(100):
            word.append(x % 2)
            x = t_step_z(x)
            if x == start:
                break
        else:
            cousins_ok = False
            continue
        period = len(word)
        cousins_ok = cousins_ok and word_of(start, 2 * period) == \
            tuple(word) * 2
    checker.check(
        'cousin cycles -1, -5, -17 realize their own parity words',
        cousins_ok)

    # a negative-start realizer of a genuine multi-circuit pattern
    ks, es = (2, 3), (1, 1)
    word = pattern_word(ks, es)
    n = len(word)
    x_neg = solve_class(word) - (1 << (n + 1))
    z_list, _ = circuit_walk(x_neg, ks, es)
    checker.check(
        'negative-start realizer satisfies the joint system',
        x_neg < 0 and bool(z_list)
        and word_of(x_neg, n) == word)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
