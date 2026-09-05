#!/usr/bin/env python3
"""Evidence for L91 (certificate-family validity decidable).

What this checks
----------------
1. Part (i) inputs, exactly: ties m^a = 2^n are impossible (checked
   on a grid; the parity proof is _proof.md sec. 1); the defining
   inequalities of t(a) (2^{a+t-1} <= m^a < 2^{a+t}) at a <= 60 for
   m = 3, 5; the exact Bernoulli form 2 * 3^a >= (2 + a) * 2^a for
   a < 200; and the Nerode separation witnesses: for every pair
   a < a' <= 45 with t(a) < t(a'), the word 1^a 0^{t(a)} is valid
   while 1^{a'} 0^{t(a)} violates (m = 3 and m = 5).
2. The decision procedure of _proof.md sec. 3 (short-path DP +
   layered exact Bellman-Ford with positive-cycle extraction and
   fail-closed witness re-verification) against a fixed battery:
   the j = 1 boundary words; the single-word family 10111
   (violating: 81 >= 32); the (1100)* verdict FLIP between m = 3
   (valid) and m = 5 (invalid) on the same automaton; the trie of
   ALL valid words of length <= 8 (quick) / <= 12 (full; 6423
   words) and the first-dip subfamily (57 words at length <= 12) --
   valid by construction, the procedure must agree; the m = 5
   dip-word trie at length <= 10; the empty-word-only acceptor
   (metadata, never a violation); the pure-cycle (1110)* with
   initial = accepting (nonempty-witness edge case); near-critical
   cycles at the log2(3) convergents ((12,19) and (19,30) expanding
   vs (11,18) and (18,29) contracting); and a chain whose only
   violation has length exactly q - 1 (the case-(a) boundary).
3. The pump case 0^5 (110)*: INVALID, and (full) its SHORTEST
   violating word has length EXACTLY 95 (exact-length DP: nothing
   at <= 94, hit at 95) -- invisible to bounded search of practical
   depth, seen only through the cycle-reduction theorem.
4. Dual-decider fuzz: seeded deterministic random NFAs (300 quick /
   2400 full; q <= 6; m in {3, 5, 7}): the procedure agrees with an
   independent decider from a different algorithm family (own
   short-path scan + exhaustive simple-cycle enumeration); every
   INVALID witness re-verifies from scratch (own NFA simulation +
   the dip inequality); every VALID verdict survives an
   exact-length language sweep to length 14 (quick) / 20 (full).
5. Mutation falsifiability: a corrupted witness (non-accepted word,
   or an accepted valid word) is rejected by witness verification;
   a bounded-search decider capped below length q - 1 wrongly
   passes the boundary chain and the exact-length DP catches the
   false VALID.

Exact integer arithmetic only; deterministic (fixed fuzz seed).
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.2 s (default = full).
"""

import random
import sys
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tools import Checker, evidence_parser
from util.nfa_validity import (chain_nfa, decide, independent_violation,
                               is_violating, loop_nfa, make_nfa, random_nfa,
                               shortest_violation, simulate, trie_nfa)

VALID_WORD_COUNTS = {8: 405, 12: 6423}
FIRST_DIP_COUNTS = {8: 15, 12: 57}


def t_of(a, m):
    """The unique t >= 0 with 2^{a+t-1} <= m^a < 2^{a+t} (a >= 1)."""
    t = 0
    while m ** a >= 2 ** (a + t):
        t += 1
    return t


def check_part_i(checker):
    ok = all(m ** a != 2 ** n
             for m in (3, 5) for a in range(1, 121) for n in range(1, 200))
    checker.check('ties impossible on the grid: m^a != 2^n '
                  '(m = 3, 5; a <= 120; n < 200)', ok)
    ok = True
    for m in (3, 5):
        for a in range(1, 61):
            t = t_of(a, m)
            if not (2 ** (a + t - 1) <= m ** a < 2 ** (a + t)):
                ok = False
    checker.check('t(a) defining inequalities 2^{a+t-1} <= m^a < 2^{a+t} '
                  '(m = 3, 5; a <= 60)', ok)
    checker.check('exact Bernoulli form 2 * 3^a >= (2 + a) * 2^a (a < 200)',
                  all(2 * 3 ** a >= (2 + a) * 2 ** a for a in range(200)))
    ok = True
    pairs = 0
    for m in (3, 5):
        for a in range(1, 46):
            for a2 in range(a + 1, 46):
                t, t2 = t_of(a, m), t_of(a2, m)
                if t >= t2:
                    continue
                pairs += 1
                valid_word = (1,) * a + (0,) * t
                violating_word = (1,) * a2 + (0,) * t
                if is_violating(valid_word, m):
                    ok = False
                if not is_violating(violating_word, m):
                    ok = False
    checker.check(f'Nerode separation: 1^a 0^t(a) valid, 1^a\' 0^t(a) '
                  f'violating whenever t(a) < t(a\') '
                  f'(m = 3, 5; a < a\' <= 45; {pairs} pairs)',
                  ok and pairs > 1000)


def valid_words_to(jmax, m=3):
    return [w for j in range(1, jmax + 1)
            for w in product((0, 1), repeat=j)
            if m ** sum(w) < 2 ** j]


def first_dip_words_to(jmax, m=3):
    words = []
    for j in range(1, jmax + 1):
        for w in product((0, 1), repeat=j):
            if m ** sum(w) >= 2 ** j:
                continue
            if any(m ** sum(w[:i]) < 2 ** i for i in range(1, j)):
                continue
            words.append(w)
    return words


def expect(checker, name, nfa, m, want_valid, want_empty=False):
    valid, witness, empty, _q = decide(nfa, m)
    ok = valid == want_valid and empty == want_empty
    if not valid:
        ok = ok and simulate(nfa, witness) and is_violating(witness, m)
    checker.check(name, ok)


def check_battery(checker, quick):
    expect(checker, 'j = 1 boundary: family {0} valid (1 < 2), '
           'family {1} invalid (m >= 2)', chain_nfa((0,)), 3, True)
    expect(checker, 'j = 1 boundary: single odd step violates',
           chain_nfa((1,)), 3, False)
    expect(checker, 'single-word family 10111 invalid (81 >= 32)',
           chain_nfa((1, 0, 1, 1, 1)), 3, False)
    flip = loop_nfa((), (1, 1, 0, 0))
    expect(checker, '(1100)* valid at m = 3 (cycle ratio 9/16 < 1)',
           flip, 3, True, want_empty=True)
    expect(checker, '(1100)* INVALID at m = 5 on the SAME automaton '
           '(25/16 > 1): the verdict flip', flip, 5, False,
           want_empty=True)

    jmax = 8 if quick else 12
    words = valid_words_to(jmax)
    checker.check(f'dip-word census: {VALID_WORD_COUNTS[jmax]} valid words '
                  f'of length <= {jmax}',
                  len(words) == VALID_WORD_COUNTS[jmax])
    expect(checker, f'trie of all valid words, length <= {jmax}: '
           f'procedure says VALID', trie_nfa(words), 3, True)
    first_dips = first_dip_words_to(jmax)
    checker.check(f'first-dip census: {FIRST_DIP_COUNTS[jmax]} words of '
                  f'length <= {jmax}',
                  len(first_dips) == FIRST_DIP_COUNTS[jmax])
    expect(checker, f'first-dip trie, length <= {jmax}: VALID',
           trie_nfa(first_dips), 3, True)
    if not quick:
        expect(checker, 'm = 5 dip-word trie, length <= 10: VALID under '
               'm = 5', trie_nfa(valid_words_to(10, m=5)), 5, True)

    expect(checker, 'empty-word-only acceptor: VALID vacuously, '
           'accepts_empty reported as metadata',
           make_nfa(1, [], [0], [0]), 3, True, want_empty=True)
    expect(checker, 'pure cycle (1110)* with initial = accepting: INVALID '
           'with a nonempty witness (27 > 16 per turn)',
           loop_nfa((), (1, 1, 1, 0)), 3, False, want_empty=True)

    expect(checker, 'near-critical cycle (ones, length) = (12, 19): '
           'INVALID (3^12 > 2^19, log2(3) convergent edge)',
           loop_nfa((), (1,) * 12 + (0,) * 7), 3, False, want_empty=True)
    expect(checker, 'contracting neighbor (11, 18): VALID (3^11 < 2^18)',
           loop_nfa((), (1,) * 11 + (0,) * 7), 3, True, want_empty=True)
    expect(checker, 'near-critical cycle (19, 30): INVALID (3^19 > 2^30)',
           loop_nfa((), (1,) * 19 + (0,) * 11), 3, False, want_empty=True)
    expect(checker, 'contracting neighbor (18, 29): VALID (3^18 < 2^29)',
           loop_nfa((), (1,) * 18 + (0,) * 11), 3, True, want_empty=True)

    boundary = chain_nfa((1,) * 5)
    valid, witness, _empty, q = decide(boundary, 3)
    checker.check('boundary chain 1^5 (q = 6): INVALID with the violation '
                  'at length exactly q - 1',
                  not valid and len(witness) == q - 1)


def check_pump(checker, quick):
    pump = loop_nfa((0,) * 5, (1, 1, 0))
    valid, witness, _empty, _q = decide(pump, 3)
    checker.check('pump case 0^5 (110)*: INVALID (cycle ratio 9/8 > 1) '
                  'with a verified witness',
                  not valid and simulate(pump, witness)
                  and is_violating(witness, 3))
    if not quick:
        checker.check('pump case: shortest violation has length EXACTLY 95 '
                      '(exact-length DP: none at <= 94, hit at 95)',
                      shortest_violation(pump, 3, 94) is None
                      and shortest_violation(pump, 3, 95) == 95)


def check_fuzz(checker, quick):
    rng = random.Random(20260723)
    count = 300 if quick else 2400
    sweep = 14 if quick else 20
    agree = witnesses_ok = valid_survive = True
    invalid_count = 0
    for i in range(count):
        m = (3, 5, 7)[i % 3]
        nfa = random_nfa(rng)
        valid, witness, _empty, _q = decide(nfa, m)
        if valid == independent_violation(nfa, m):
            agree = False
        if not valid:
            invalid_count += 1
            if not (simulate(nfa, witness) and is_violating(witness, m)):
                witnesses_ok = False
        elif shortest_violation(nfa, m, sweep) is not None:
            valid_survive = False
    checker.check(f'fuzz {count} seeded NFAs (m in 3, 5, 7): procedure '
                  f'agrees with the independent simple-cycle decider '
                  f'({invalid_count} INVALID)',
                  agree and 0 < invalid_count < count)
    checker.check('fuzz: every INVALID witness re-verifies from scratch',
                  witnesses_ok)
    checker.check(f'fuzz: every VALID verdict survives the exact-length '
                  f'language sweep to length {sweep}', valid_survive)


def check_mutations(checker):
    flip = loop_nfa((), (1, 1, 0, 0))
    checker.check('mutation: non-accepted word 0 is rejected as a witness '
                  'against (1100)* at m = 5',
                  not (simulate(flip, (0,)) and is_violating((0,), 5)))
    checker.check('mutation: the accepted VALID word 1100 is rejected as a '
                  'witness at m = 3',
                  not (simulate(flip, (1, 1, 0, 0))
                       and is_violating((1, 1, 0, 0), 3)))
    boundary = chain_nfa((1,) * 5)
    _valid, _witness, _empty, q = decide(boundary, 3)
    crippled_says_valid = shortest_violation(boundary, 3, q - 2) is None
    caught = shortest_violation(boundary, 3, q - 1) == q - 1
    checker.check('mutation: a search capped below q - 1 wrongly passes '
                  'the boundary chain; the full-depth DP catches the false '
                  'VALID', crippled_says_valid and caught)


def main():
    arguments = evidence_parser(
        'Verify L91: certificate-family validity is decidable; the '
        'valid-word language is not regular.').parse_args()
    checker = Checker()
    quick = arguments.quick
    check_part_i(checker)
    check_battery(checker, quick)
    check_pump(checker, quick)
    check_fuzz(checker, quick)
    check_mutations(checker)
    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
