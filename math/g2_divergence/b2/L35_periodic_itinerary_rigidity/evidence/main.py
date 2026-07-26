#!/usr/bin/env python3
"""Evidence for L35 (periodic itinerary rigidity).

What this checks
----------------
1. Block composition: for every word of length p <= 7 and each test
   system (T with b = +1, T_minus with b = -1, a mixed j = 2
   system), the composed affine map along the word equals
   (3^a x + R)/2^p with integer R, verified against direct
   iteration at points whose itinerary realizes the word.
2. The case dichotomy is exhaustive and 3^a = 2^p never occurs
   (checked for all (a, p) with p <= 60).
3. v2-drop rigidity demo: at a rigidity-case block (3^a > 2^p),
   the exact 2-adic valuation of y_t - c drops by exactly p per
   block along genuine orbits started off the fixed point, until
   the valuation budget is spent (Fractions, exact).
4. Cycle recovery: enumerating all words of length p <= 11, the
   fixed-point formula c = R/(2^p - 3^a) recovers exactly the known
   cycles -- {1, 2} for T; {1}, {5, 7, 10}, and the 11-cycle at 17
   for T_minus -- as the integer fixed points whose actual
   itinerary matches their word; no others exist at these lengths.
5. Escape hunt: every orbit from n <= 3118 stabilizes (enters a
   cycle) for T, T_minus, and the mixed j = 2 system -- no
   divergent orbit, a fortiori none with eventually periodic
   itinerary, exists in the tested range.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.3 s (default = full; the cost is the
escape hunt's step budget and the p <= 11 word enumeration).
"""

import sys
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser, v2

# ------------------------------------------------------ Level-M steps

T_PLUS = (1, {1: 1})
T_MINUS = (1, {1: -1})
J2_MIXED = (2, {1: 1, 3: 5})

SYSTEMS = (('T (+1)', T_PLUS), ('T_minus (-1)', T_MINUS),
           ('j = 2 mixed', J2_MIXED))


def tb_step(n, system):
    j, b = system
    if n % 2 == 0:
        return n // 2
    return (3 * n + b[n % 2 ** j]) // 2


def word_affine_tb(word, system):
    """Compose the block maps along a refined-itinerary word
    (residues mod 2^j): returns (a, R, p) with the composite
    F(x) = (3^a x + R)/2^p."""
    j, b = system
    a, R, p = 0, 0, 0
    for r in word:
        if r % 2 == 0:
            p += 1                      # x -> x/2
        else:
            a, R, p = a + 1, 3 * R + b[r % 2 ** j] * 2 ** p, p + 1
    return a, R, p


def refined_word(n, k, system):
    j, _ = system
    out = []
    for _ in range(k):
        out.append(n % 2 ** j)
        n = tb_step(n, system)
    return tuple(out)


# --------------------------------------------------------------- main

def main():
    arguments = evidence_parser(
        'Verify the machinery of L35: block affine composition, the '
        'case dichotomy, the exact v2-drop, cycle recovery from '
        'periodic words, and the escape hunt on three Level-M '
        'systems.').parse_args()
    checker = Checker()

    # -- leg 1: block composition against direct iteration -- for
    # every start n and length p, the affine map composed from n's
    # realized word reproduces T_b^p(n) exactly
    p_max = 5 if arguments.quick else 7
    ok = True
    for name, system in SYSTEMS:
        j, _ = system
        for p in range(1, p_max + 1):
            for n in range(1, 2 ** (p + j) + 1):
                word = refined_word(n, p, system)
                a, R, q = word_affine_tb(word, system)
                m = n
                for _ in range(p):
                    m = tb_step(m, system)
                if q != p or (3 ** a * n + R) % 2 ** p != 0 or \
                        (3 ** a * n + R) // 2 ** p != m:
                    ok = False
    checker.check(f'block composition F = (3^a x + R)/2^p exact along '
                  f'every realized word, p <= {p_max}, three systems', ok)

    # -- leg 2: 3^a = 2^p never (parity)
    checker.check('3^a = 2^p impossible for p <= 60, a <= 40',
                  all(3 ** a != 2 ** p
                      for p in range(1, 61) for a in range(0, 41)))

    # -- leg 3: exact v2-drop at a rigidity block
    # word (1, 1) for T: a = 2, p = 2, 9 > 4, F(x) = (9x + 5)/4,
    # c = -5/5 = -1; v2(y - c) = v2(y + 1) drops by 2 per block
    a, R, p = word_affine_tb((1, 1), T_PLUS)
    D = 3 ** a - 2 ** p
    c = Fraction(-R, D)
    checker.check('rigidity block (1,1) on T: a = 2, p = 2, c = -1',
                  (a, R, p) == (2, 5, 2) and D == 5 and c == -1)
    y = Fraction(2 ** 10 - 1)  # v2(y + 1) = 10: five blocks of budget
    drops = []
    for _ in range(5):
        y_next = (3 ** a * y + R) / 2 ** p
        drops.append(v2((y - c).numerator) - v2((y_next - c).numerator))
        y = y_next
    checker.check('v2(y_t - c) drops by exactly p = 2 per block, 5 blocks',
                  drops == [2, 2, 2, 2, 2])

    # -- leg 4: cycle recovery from periodic words (p = 11 needed to
    # see the 11-cycle; cheap, so both modes run the full length)
    p_cycles = 11
    expected = {'T (+1)': {frozenset({1, 2})},
                'T_minus (-1)': {frozenset({1}), frozenset({5, 7, 10}),
                                 frozenset({17, 25, 37, 55, 82, 41, 61,
                                            91, 136, 68, 34})}}
    for name, system in (SYSTEMS[0], SYSTEMS[1]):
        found = set()
        for p in range(1, p_cycles + 1):
            for word in product((0, 1), repeat=p):
                a, R, q = word_affine_tb(word, system)
                denominator = 2 ** p - 3 ** a
                if denominator == 0 or R % denominator != 0:
                    continue
                c = R // denominator
                if c >= 1 and refined_word(c, p, system) == word:
                    orbit = {c}
                    m = tb_step(c, system)
                    while m != c:
                        orbit.add(m)
                        m = tb_step(m, system)
                    found.add(frozenset(orbit))
        checker.check(f'cycle recovery for {name}: words of p <= '
                      f'{p_cycles} yield exactly the known cycles',
                      found == expected[name])

    # -- leg 5: escape hunt
    n_max = 1000 if arguments.quick else 3118
    step_cap = 10 ** 5
    for name, system in SYSTEMS:
        stabilized = True
        for n in range(1, n_max + 1):
            seen = set()
            m = n
            for _ in range(step_cap):
                if m in seen:
                    break
                seen.add(m)
                m = tb_step(m, system)
            else:
                stabilized = False
        checker.check(f'escape hunt for {name}: all orbits n <= {n_max} '
                      'enter a cycle (no divergence in range)', stabilized)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
