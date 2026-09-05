#!/usr/bin/env python3
"""Evidence for L18 (regular over-approximation).

What this checks
----------------
1. Membership triangulation: three independently written deciders for
   R -- anchored regex, canonical shape parser, and constructive
   enumeration -- agree on ALL 3^L words over {a, b, c}.
   L <= 8 (quick), L <= 12 (full).
2. (alpha): a^n is in R (all three testers) for n = 0..200 (quick),
   n = 0..500 (full).
3. (beta)+(gamma): on EVERY word of R up to a length bound, the
   (gamma) parameter-table step equals the raw string step as WORDS
   and the successor is again in R; an uncovered canonical case
   raises; the halted words of R are exactly {'', 'a', 'c'} and 'b'
   is not in R. Lengths <= 16 (quick), <= 40 (full).
4. (delta): from every R-word up to the same length bound, the run
   reaches its FIRST pure-a word a^k (k >= 1) or halts at exactly the
   step count and landing word the phase analysis predicts from the
   canonical parameters.
5. Reachability replay: full runs from a^n stay inside R at every
   step until halting at 'a'. n = 2..64 (quick), n = 2..128 (full).
6. Mutation falsifiability: mirrored productions P(a) = cb and lazy
   P(b) = b MUST break closure on short R-words; weakened tripling
   P(c) = aa preserves closure (the third shape absorbs any pure-a
   production) but MUST break the (delta) descent counts; a corrupted
   table row (S3 appending i+2, not i+3) MUST be caught by the
   table-vs-stepper diff; the truncated language dropping the shape
   c(bc)*a* MUST fail closure.

Exact string/integer arithmetic only; deterministic. Built on the
shared ``tools`` harness (Checker transcript, standard --quick flag);
the tag and R machinery is claim-local in util/tag.py.

Runtime: ~2.0 s (--quick), ~6.6 s (default = full).
"""

import sys
from itertools import product
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))

from tag import (D_PRODUCTIONS, enumerate_r, in_r_regex, is_pure_a,
                 parse_canonical, predicted_descent, render, step_string,
                 table_step)


def r_words_up_to(max_len):
    """All members of R with length <= max_len, via the enumerator."""
    return sorted(enumerate_r(max_len), key=lambda w: (len(w), w))


def triangulate(max_len):
    """Legs 1: the three membership deciders agree on all 3^L words."""
    enumerated = enumerate_r(max_len)
    for length in range(max_len + 1):
        for letters in product('abc', repeat=length):
            word = ''.join(letters)
            regex, parser = in_r_regex(word), parse_canonical(word) is not None
            if not (regex == parser == (word in enumerated)):
                return word
    return None


def closure_defect(words):
    """Legs 3: table step == word step and closure, on given R-words."""
    for word in words:
        parse = parse_canonical(word)
        if parse is None or render(parse) != word:
            return ('bad parse', word)
        successor = table_step(parse)               # raises if uncovered
        if len(word) < 2:
            if successor != 'halted':
                return ('halted word steps', word)
            continue
        if successor == 'halted':
            return ('stepping word halted', word)
        via_table = render(successor)
        via_step = step_string(word)
        if via_table != via_step:
            return ('table != stepper', word, via_table, via_step)
        if not (in_r_regex(via_step) and parse_canonical(via_step)):
            return ('successor left R', word)
    return None


def descent_defect(words, productions=D_PRODUCTIONS):
    """Legs 4: (delta) exact predicted step counts, on given R-words."""
    for word in words:
        steps_predicted, landing = predicted_descent(parse_canonical(word))
        current, steps = word, 0
        while True:
            if is_pure_a(current) and len(current) >= 1:
                observed = ('pure', steps, len(current))
                break
            if len(current) < 2:
                observed = ('halt', steps)
                break
            current = step_string(current, productions)
            steps += 1
        if landing == 'halt':
            expected = ('halt', steps_predicted)
        else:
            expected = ('pure', steps_predicted, landing)
        if observed != expected:
            return (word, expected, observed)
    return None


def run_stays_in_r(n):
    """Legs 5: the full run from a^n stays in R and halts at 'a'."""
    word = 'a' * n
    while len(word) >= 2:
        word = step_string(word)
        if not in_r_regex(word):
            return False
    return word == 'a'


def closure_breaks(productions, words):
    """True iff some R-word steps OUTSIDE R under mutated productions."""
    return any(len(word) >= 2
               and not in_r_regex(step_string(word, productions))
               for word in words)


def corrupted_row_caught(words):
    """True iff the S3-row corruption (i+2 for i+3) diffs vs the stepper."""
    for word in words:
        parse = parse_canonical(word)
        if parse is None or len(word) < 2:
            continue
        shape, j, i = parse
        if shape == 'S3' and j >= 1:
            corrupted = render(('S3', j - 1, i + 2))
            if corrupted != step_string(word):
                return True
    return False


def truncated_language_fails(words):
    """True iff closure fails for R' = a*(bc)* U (bc)*a* (no 3rd shape)."""
    def in_truncated(word):
        parse = parse_canonical(word)
        return parse is not None and parse[0] in ('S1', 'S2')
    return any(in_truncated(word) and len(word) >= 2
               and not in_truncated(step_string(word))
               for word in words)


def main():
    arguments = evidence_parser('Verify L18: R = a*(bc)* U (bc)*a* U '
                                'c(bc)*a* is step-closed, contains the '
                                'encodings, and carries the exact (gamma) '
                                'parameter dynamics and (delta) descent '
                                'counts.').parse_args()
    quick = arguments.quick
    checker = Checker()

    l_xcheck = 8 if quick else 12
    bad = triangulate(l_xcheck)
    checker.check(f'membership triangulation, all words length <= '
                  f'{l_xcheck} (defect: {bad})', bad is None)

    n_alpha = 200 if quick else 500
    enumerated = enumerate_r(n_alpha)
    checker.check(f'(alpha) a^n in R by all three testers, n = 0..{n_alpha}',
                  all(in_r_regex('a' * n) and parse_canonical('a' * n)
                      and 'a' * n in enumerated
                      for n in range(n_alpha + 1)))

    l_close = 16 if quick else 40
    words = r_words_up_to(l_close)
    bad = closure_defect(words)
    checker.check(f'(beta)+(gamma) table == stepper and closure on '
                  f'{len(words)} R-words, length <= {l_close} '
                  f'(defect: {bad})', bad is None)

    halted = sorted(word for word in words if len(word) < 2 or
                    table_step(parse_canonical(word)) == 'halted')
    checker.check("halted words of R exactly ['', 'a', 'c']; 'b' not in R",
                  halted == ['', 'a', 'c'] and not in_r_regex('b')
                  and parse_canonical('b') is None)

    bad = descent_defect(words)
    checker.check(f'(delta) exact predicted descent on {len(words)} '
                  f'R-words, length <= {l_close} (defect: {bad})',
                  bad is None)

    n_run = 64 if quick else 128
    checker.check(f'full runs from a^n stay in R and halt at "a", '
                  f'n = 2..{n_run}',
                  all(run_stays_in_r(n) for n in range(2, n_run + 1)))

    short_words = r_words_up_to(12)
    checker.check('mutation detected: mirrored P(a) = cb breaks closure',
                  closure_breaks({'a': 'cb', 'b': 'a', 'c': 'aaa'},
                                 short_words))
    checker.check('mutation detected: lazy P(b) = b breaks closure',
                  closure_breaks({'a': 'bc', 'b': 'b', 'c': 'aaa'},
                                 short_words))
    checker.check('mutation detected: weakened P(c) = aa breaks the '
                  '(delta) descent counts',
                  descent_defect(short_words,
                                 {'a': 'bc', 'b': 'a', 'c': 'aa'})
                  is not None)
    checker.check('mutation detected: corrupted S3 row (i+2) caught by diff',
                  corrupted_row_caught(short_words))
    checker.check('mutation detected: truncated language (no c(bc)*a*) '
                  'fails closure', truncated_language_fails(short_words))

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
