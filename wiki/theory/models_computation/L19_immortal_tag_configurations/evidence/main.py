#!/usr/bin/env python3
"""Evidence for L19 (immortal tag configurations).

What this checks
----------------
1. (i): the period-4 trace word-by-word, step^4(u) = u, minimality
   (no earlier iterate returns), all 4 iterates distinct.
2. (ii): the period-40 trace word-by-word against _proof.md's appendix,
   step^40(v) = v, minimality, all 40 iterates distinct.
3. Scope facts: on-cycle length sets {9, 10} and {9..17}; the minimal
   on-cycle words abcaaabca and aaabcbcaa.
4. (iv): every one of the 44 on-cycle words is outside R by BOTH
   independent testers (anchored regex, shape decomposition); every
   one satisfies crit-1 (internal a-block) or crit-2 (a-blocks at
   both ends, b/c between); the split is exactly 35 / 9, the 9
   crit-2-only words all on the period-40 cycle with v among them;
   and on an exhaustive corpus (length <= 8) each criterion implies
   non-membership in R.
5. Grounding of (iii)(b): for every k = 2..29, the run of D from a^k
   halts at the literal word "a" (direct simulation), and the T-orbit
   of k reaches 1 (T re-implemented from tools.core.maps).
6. (iii) census with tripwires: every nonempty word of length <= 9
   (quick) / <= 11 (full) resolves to halt / first-hit pure-a
   (2 <= k <= 29) / the two cycles; a third cycle or a guard hit
   raises. Immortal counts must be exactly {9: 486} (quick) /
   {9: 486, 10: 3888, 11: 10692} (full); word totals 29,523 /
   265,719; max first-hit k = 29 attained (full).
7. Empty-cycle-set control: the census run over length <= 8 with an
   EMPTY cycle set completes with zero immortals and no raise. No
   word of length <= 8 reaches a cycle, so the third-cycle wire never
   fires in this run: the control shows only that mortal words raise
   no false alarm, not that the wire catches a real cycle.
8. Mutation falsifiability: every single-letter substitution of u
   (20) fails step^4-return; every single-letter substitution of v
   (28) fails step^40-return; mirrored P(a) = cb, weakened
   P(c) = aa, and lazy P(b) = b each break the period-4 cycle.

Exact string/integer arithmetic only; deterministic. Built on the
shared ``tools`` harness (Checker transcript, standard --quick flag)
with T = collatz_t from tools.core.maps; the tag, R-membership, and
census machinery is claim-local in util/tag.py.

Runtime: ~0.1 s (--quick), ~0.4 s (default = full; the census
memoizes across start words).
"""

import sys
from itertools import product
from pathlib import Path

from tools import Checker, collatz_t, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))

from tag import (D_PRODUCTIONS, crit_both_ends, crit_internal_block,
                 cycle_words, in_r_regex, in_r_shapes, run_census, step)

U = 'aabcabcaaa'
U_TRACE = ['aabcabcaaa', 'bcabcaaabc', 'abcaaabca', 'caaabcabc']
V = 'a' * 9 + 'bc' + 'a' * 3
MIN4, MIN40 = 'abcaaabca', 'aaabcbcaa'

V_TRACE_TEXT = """
    aaaaaaaaabcaaa -> aaaaaaabcaaabc -> aaaaabcaaabcbc ->
    aaabcaaabcbcbc -> abcaaabcbcbcbc -> caaabcbcbcbcbc ->
    aabcbcbcbcbcaaa -> bcbcbcbcbcaaabc -> bcbcbcbcaaabca ->
    bcbcbcaaabcaa -> bcbcaaabcaaa -> bcaaabcaaaa -> aaabcaaaaa ->
    abcaaaaabc -> caaaaabcbc -> aaaabcbcaaa -> aabcbcaaabc ->
    bcbcaaabcbc -> bcaaabcbca -> aaabcbcaa -> abcbcaabc ->
    cbcaabcbc -> caabcbcaaa -> abcbcaaaaaa -> cbcaaaaaabc ->
    caaaaaabcaaa -> aaaaabcaaaaaa -> aaabcaaaaaabc -> abcaaaaaabcbc ->
    caaaaaabcbcbc -> aaaaabcbcbcaaa -> aaabcbcbcaaabc ->
    abcbcbcaaabcbc -> cbcbcaaabcbcbc -> cbcaaabcbcbcaaa ->
    caaabcbcbcaaaaaa -> aabcbcbcaaaaaaaaa -> bcbcbcaaaaaaaaabc ->
    bcbcaaaaaaaaabca -> bcaaaaaaaaabcaa -> aaaaaaaaabcaaa
"""
V_TRACE = [word.strip() for word in V_TRACE_TEXT.replace('\n', ' ')
           .split('->') if word.strip()]


def t_orbit_reaches_1(n, fuel=10**4):
    orbit = n
    for _ in range(fuel):
        if orbit == 1:
            return True
        orbit = collatz_t(orbit)
    return False


def returns_after(word, period, productions=D_PRODUCTIONS):
    """True iff step^period(word) == word with no earlier return."""
    current = word
    for index in range(period):
        current = step(current, productions)
        if current is None:
            return False
        if current == word:
            return index + 1 == period
    return False


def main():
    arguments = evidence_parser('Verify L19: two immortal cycles of D '
                                '(periods 4 and 40), the exhaustive census '
                                'to length 11, and R-avoidance of both '
                                'cycles.').parse_args()
    quick = arguments.quick
    checker = Checker()

    cyc4 = cycle_words(U, 4)
    checker.check('(i) period-4 trace exact, step^4(u) = u, minimal, '
                  '4 distinct iterates',
                  cyc4 == U_TRACE and returns_after(U, 4)
                  and len(set(cyc4)) == 4)

    cyc40 = cycle_words(V, 40)
    checker.check('(ii) period-40 trace matches the _proof.md appendix, '
                  'step^40(v) = v, minimal, 40 distinct iterates',
                  len(V_TRACE) == 41 and cyc40 == V_TRACE[:-1]
                  and V_TRACE[-1] == V and returns_after(V, 40)
                  and len(set(cyc40)) == 40)

    checker.check('scope facts: on-cycle lengths {9, 10} and 9..17, '
                  'minimal words on their cycles',
                  sorted(set(map(len, cyc4))) == [9, 10]
                  and sorted(set(map(len, cyc40))) == list(range(9, 18))
                  and MIN4 in cyc4 and MIN40 in cyc40
                  and min(cyc4, key=len) == MIN4
                  and min(cyc40, key=len) == MIN40)

    on_cycle = cyc4 + cyc40
    crit2_only = [word for word in on_cycle
                  if crit_both_ends(word) and not crit_internal_block(word)]
    checker.check('(iv) all 44 on-cycle words outside R (both testers); '
                  'crit-1/crit-2 split exactly 35/9; the 9 all on the '
                  '40-cycle, v among them',
                  len(on_cycle) == 44
                  and not any(in_r_regex(word) or in_r_shapes(word)
                              for word in on_cycle)
                  and all(crit_internal_block(word) or crit_both_ends(word)
                          for word in on_cycle)
                  and sum(crit_internal_block(word)
                          for word in on_cycle) == 35
                  and len(crit2_only) == 9
                  and all(word in cyc40 for word in crit2_only)
                  and V in crit2_only)

    corpus = [''.join(letters) for size in range(9)
              for letters in product('abc', repeat=size)]
    checker.check('criteria imply non-membership: no word of length <= 8 '
                  'satisfies a criterion AND lies in R; testers agree',
                  all(in_r_regex(word) == in_r_shapes(word)
                      for word in corpus)
                  and not any((crit_internal_block(word)
                               or crit_both_ends(word))
                              and in_r_regex(word) for word in corpus))

    def grounded(k):
        word = 'a' * k
        while len(word) >= 2:
            word = step(word)
        return word == 'a' and t_orbit_reaches_1(k)
    checker.check('grounding: D halts from a^k at word "a" and the '
                  'T-orbit of k reaches 1, for every k = 2..29',
                  all(grounded(k) for k in range(2, 30)))

    census_len = 9 if quick else 11
    expected = {9: 486} if quick else {9: 486, 10: 3888, 11: 10692}
    expected_total = sum(3 ** length
                         for length in range(1, census_len + 1))
    immortals, total, max_k = run_census(census_len, set(on_cycle))
    checker.check(f'(iii) census length <= {census_len}: {total} words, '
                  f'immortals {immortals}, max first-hit k = {max_k}, '
                  'zero tripwire hits',
                  immortals == expected and total == expected_total
                  and (quick or max_k == 29) and max_k <= 29)

    armed_immortals, armed_total, _ = run_census(8, set())
    checker.check('empty-cycle-set control: census length <= 8 with an '
                  'empty cycle set completes with zero immortals',
                  armed_immortals == {} and armed_total == 9840)

    u_mutants = [U[:index] + letter + U[index + 1:]
                 for index in range(len(U)) for letter in 'abc'
                 if letter != U[index]]
    checker.check('mutation detected: all 20 single-letter substitutions '
                  'of u fail step^4-return',
                  len(u_mutants) == 20
                  and not any(returns_after(mutant, 4)
                              for mutant in u_mutants))

    v_mutants = [V[:index] + letter + V[index + 1:]
                 for index in range(len(V)) for letter in 'abc'
                 if letter != V[index]]
    checker.check('mutation detected: all 28 single-letter substitutions '
                  'of v fail step^40-return',
                  len(v_mutants) == 28
                  and not any(returns_after(mutant, 40)
                              for mutant in v_mutants))

    mutations = {
        'mirrored P(a) = cb': {'a': 'cb', 'b': 'a', 'c': 'aaa'},
        'weakened P(c) = aa': {'a': 'bc', 'b': 'a', 'c': 'aa'},
        'lazy P(b) = b': {'a': 'bc', 'b': 'b', 'c': 'aaa'},
    }
    for label, productions in mutations.items():
        checker.check(f'mutation detected: {label} breaks the period-4 '
                      'cycle', cycle_words(U, 4, productions) != U_TRACE
                      or not returns_after(U, 4, productions))

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
