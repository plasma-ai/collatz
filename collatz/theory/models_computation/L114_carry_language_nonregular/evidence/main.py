#!/usr/bin/env python3
"""Evidence for L114 (carry language non-regular).

What this checks
----------------
1. Sign frame and b-pairing (_proof.md step 1): for every word up to a
   length bound and m in {3, 5}, the integer carries satisfy
   rho_i at b = +1 equals minus rho_i at b = -1, and membership in
   W^(C) is identical for b = +-1 at C in {1, 2, 4} — so the
   certificate grid below, run in the b-free s-frame, covers all
   four rigs including (5, -1).
2. Endpoint orbit (_proof.md step 3): per cell (m, C) in
   {3, 5} x {1, 2, 4}, the first n orbit endpoints have reduced
   denominator exactly m^t with t strictly increasing (infinitely
   many distinct endpoints, instantiated), and each is pinned
   SEMANTICALLY by a direct Fraction s-walk of its suffix word: the
   walk from e stays in [-C, C], the walk from e + 1/(4 den)
   leaves. No interval recursion is used in the check.
3. Gap prefixes (_proof.md step 4): each constructed prefix is live —
   its pure-integer carry walk satisfies |rho_i| <= C 2^i at both
   b = +1 and b = -1 — and its exact s-carry lies in its open gap.
4. Separation matrix (_proof.md step 5): for every pair i < j of the n
   fooling classes, the suffix u_{i+1} kills x_i and passes x_j,
   decided by pure-integer carry walks at both b signs — the full
   n(n-1)/2 matrix per cell, sharing no code with the builder.
5. Mutation falsifiability: (a) a prefix swapped for one whose
   carry misses its gap must fail the gap check, (b) two orbit
   suffixes swapped must break the separation matrix, (c) a bumped
   denominator exponent must fail the exact-denominator check.

Quick mode runs n = 8 classes per cell; full runs n = 24 (the
276-pair matrices) plus a 40-class extension cell at (3, C = 1)
demonstrating the mechanism beyond the standard horizon.

Exact integer / Fraction arithmetic only; deterministic. Built on
the shared ``tools`` harness; the builder under test lives in
util/fooling_family.py. Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.4 s (default = full).
"""

import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tools import Checker, evidence_parser
from util.fooling_family import build_family, s_step

MS = (3, 5)
CS = (1, 2, 4)


def rho_walk(m, b, word):
    """Integer carries rho_0..rho_len along a word (_proof.md setup)."""
    rhos = [0]
    for i, letter in enumerate(word):
        rhos.append(rhos[-1] if letter == '0' else m * rhos[-1] + b * 2**i)
    return rhos


def in_wc(m, b, C, word):
    """Membership in W^(C) by the pure-integer carry walk."""
    return all(abs(rho) <= C * 2**i
               for i, rho in enumerate(rho_walk(m, b, word)))


def all_words(max_len):
    """Every word over {0, 1} of length 0..max_len."""
    for length in range(max_len + 1):
        for bits in range(2**length):
            yield format(bits, f'0{length}b') if length else ''


def check_sign_frame(checker, max_len):
    """Leg 1: rho negation pairing and b-blind membership."""
    for m in MS:
        pairing = True
        membership = True
        for word in all_words(max_len):
            plus, minus = rho_walk(m, 1, word), rho_walk(m, -1, word)
            pairing &= all(p == -q for p, q in zip(plus, minus))
            membership &= all(in_wc(m, 1, C, word) == in_wc(m, -1, C, word)
                              for C in CS)
        checker.check(f'm={m}: rho pairing rho(+1) = -rho(-1), '
                      f'|w| <= {max_len}', pairing)
        checker.check(f'm={m}: W^(C) identical for b = +-1, C in {CS}, '
                      f'|w| <= {max_len}', membership)


def s_walk_stays(m, C, start, word):
    """Direct Fraction s-walk from `start`: stays in [-C, C]?"""
    value = start
    if abs(value) > C:
        return False
    for letter in word:
        value = s_step(m, value, letter)
        if abs(value) > C:
            return False
    return True


def check_orbit(checker, m, C, family):
    """Leg 2: exact denominators and semantic endpoint pinning."""
    entries = sorted(family['orbit'], key=lambda entry: entry['den_exp'])
    exact = all(entry['e'].denominator == m**entry['den_exp']
                and entry['den_exp'] >= 1
                and 0 < entry['e'] <= 1 for entry in entries)
    increasing = all(a['den_exp'] < b['den_exp']
                     for a, b in zip(entries, entries[1:]))
    distinct = len({entry['e'] for entry in entries}) == len(entries)
    checker.check(f'(m={m}, C={C}): endpoint denominators exactly m^t '
                  '(t >= 1, strictly increasing), endpoints pairwise '
                  'distinct', exact and increasing and distinct)
    pinned = all(
        s_walk_stays(m, C, entry['e'], entry['suffix'])
        and not s_walk_stays(
            m, C, entry['e'] + Fraction(1, 4 * entry['e'].denominator),
            entry['suffix'])
        for entry in entries)
    checker.check(f'(m={m}, C={C}): every endpoint semantically pinned '
                  '(walk from e stays, from e + 1/(4 den) leaves)', pinned)


def check_prefixes(checker, m, C, family):
    """Leg 3: prefix liveness (integer walks, both b) and gap placement."""
    live = all(in_wc(m, b, C, p['word'])
               for p in family['prefixes'] for b in (1, -1))
    checker.check(f'(m={m}, C={C}): all {len(family["prefixes"])} gap '
                  'prefixes live at b = +-1 (integer walk)', live)
    placed = all(p['gap_lo'] < p['carry'] < p['gap_hi']
                 for p in family['prefixes'])
    checker.check(f'(m={m}, C={C}): every prefix carry inside its open '
                  'gap', placed)


def separation_matrix_ok(m, C, family):
    """Leg 4 core: full pairwise separation by integer walks, both b."""
    prefixes, orbit = family['prefixes'], family['orbit']
    n = len(prefixes)
    for i in range(n):
        for j in range(i + 1, n):
            separator = orbit[i + 1]['suffix']
            for b in (1, -1):
                if in_wc(m, b, C, prefixes[i]['word'] + separator):
                    return False
                if not in_wc(m, b, C, prefixes[j]['word'] + separator):
                    return False
    return True


def check_mutations(checker, m, C, family):
    """Leg 5: corrupted certificates must be rejected."""
    # (a) A prefix whose carry misses its gap fails gap placement.
    corrupt = {'prefixes': [dict(family['prefixes'][0]),
                            *family['prefixes'][1:]]}
    corrupt['prefixes'][0]['carry'] = family['prefixes'][0]['gap_hi']
    caught_gap = not all(p['gap_lo'] < p['carry'] < p['gap_hi']
                         for p in corrupt['prefixes'])
    checker.check(f'(m={m}, C={C}): mutation probe — displaced prefix '
                  'carry is caught', caught_gap)
    # (b) Swapping two orbit suffixes breaks the separation matrix.
    swapped = {'prefixes': family['prefixes'],
               'orbit': [family['orbit'][1], family['orbit'][0],
                         *family['orbit'][2:]]}
    checker.check(f'(m={m}, C={C}): mutation probe — swapped separators '
                  'break the matrix', not separation_matrix_ok(m, C, swapped))
    # (c) A bumped denominator exponent fails the exact-denominator leg.
    bumped = dict(family['orbit'][0])
    bumped['den_exp'] += 1
    checker.check(f'(m={m}, C={C}): mutation probe — bumped denominator '
                  'exponent is caught',
                  bumped['e'].denominator != m**bumped['den_exp'])


def main():
    arguments = evidence_parser(
        'Verify L114: W^(C) is not regular — certified fooling families '
        'at every (m, C) cell, checked by independent integer walks.'
    ).parse_args()
    checker = Checker()
    classes = 8 if arguments.quick else 24
    word_len = 8 if arguments.quick else 12

    check_sign_frame(checker, word_len)
    for m in MS:
        for C in CS:
            family = build_family(m, C, classes)
            check_orbit(checker, m, C, family)
            check_prefixes(checker, m, C, family)
            checker.check(
                f'(m={m}, C={C}): full {classes * (classes - 1) // 2}-pair '
                'separation matrix by integer walks, b = +-1',
                separation_matrix_ok(m, C, family))
            check_mutations(checker, m, C, family)
    if not arguments.quick:
        extension = build_family(3, 1, 40)
        checker.check(
            'extension cell (m=3, C=1): 40-class family separates '
            '(780 pairs)', separation_matrix_ok(3, 1, extension))
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
