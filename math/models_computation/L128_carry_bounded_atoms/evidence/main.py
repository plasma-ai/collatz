#!/usr/bin/env python3
"""Evidence for L128 (carry-bounded atoms).

What this checks
----------------
1. Frame identity: the Fraction f-map walk times 2^|w| equals the
   pure-integer carry recurrence rho_{i+1} = rho_i resp.
   m rho_i + b 2^i, for every word up to a length bound, all three
   rigs (3, +1), (3, -1), (5, +1).
2. Decision data (finite-data observations on the claim page): the
   per-g-depth effective-endpoint tables — binding boundaries of
   J_w straddled by reachable values — rebuilt from scratch by
   exact backward closure + forward Fraction BFS, match the
   recorded tables exactly (full: all nine (rig, C) cells at the
   recorded horizons; quick: the (3, +1) C = 1 cell at reduced
   horizons, where the count is exactly d per depth).
3. A/B sandwich (Lemma A1's proven direction, instantiated):
   atoms(binding) <= behavior signatures <= atoms(all endpoints)
   with the recorded equalities on the five cells small enough to
   run; the four skipped cells are verified to exceed the state cap
   (the skip is forced, not chosen).
4. Theorem D chains: per (rig, C), a chain of reachable values with
   K_cert = 15 (C = 1) resp. 41 (C in {2, 4}) points; every point
   re-reached by a PURE-INTEGER rho walk of its witness word, and
   every pair (i, j) re-decided by pure-integer walks of the full
   words prefix + separator — a word in W^(C) for exactly one of
   the two prefixes (105 resp. 820 pairs).
5. Lemma B: rho pairing rho(+1) = -rho(-1) and b-blind membership
   of W^(C), all words up to a length bound, m in {3, 5}.
6. Lemma C: the two-sided-margin implication verified exhaustively
   (consecutive reachable pairs; every pair where the two-sided
   hypothesis holds to depth 6 has no separating word of length
   <= 6, and the hypothesis is non-vacuous), and the REFUTED
   one-sided form's counterexample re-derived: at (3, +1) C = 1,
   r = 2/5, r' = 3/10, word "1" separates (images 11/10 dead vs
   19/20 live) while the one-sided hypothesis holds.
7. Lemma E instances: the four cycle certificates re-derived from
   the cycle integers — coding words, lambda = m^h / 2^k, the
   fixed-point identity r* = n0 (E1), phase limits equal to the
   cycle elements with sup |r| = the maximum cycle element for the
   b = +1 instances (E3), and the exact first-exit indices,
   including permanence (no exit) above the sup.
8. Lemma A2: endpoints are m-adic and never 0, reachable values
   are dyadic with 0 the only integer, and no reachable value
   equals an endpoint. (Instantiated at (3, +1), C = 1 as a
   corroborating leg; the lemma itself quantifies over all odd
   m >= 3 and is proved on the claim page.)
9. Mutation falsifiability: (a) a perturbed chain point fails the
   integer re-reach, (b) a separator replaced by an all-zeros word
   separates nothing, (c) a flipped cycle-word letter breaks the
   r* = n0 identity.

Exact integer / Fraction arithmetic only; deterministic. Built on
the shared ``tools`` harness; the builders under test live in
util/carry_atoms.py. Exit 0 iff all checks pass.

Runtime: ~0.4 s (--quick), ~23 s (default = full).
"""

import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tools import Checker, evidence_parser
from util.carry_atoms import (AB_STATE_MAX, SIG_DEPTH, SIG_LEVEL,
                              atom_classes, backward_endpoints,
                              binding, build_chain, cycle_word,
                              effective_table, f_step, first_exit,
                              forward_reach, sig_classes)

RIGS = ((3, 1), (3, -1), (5, 1))
CS = (1, 2, 4)
CHAIN_CAP = 40

# Recorded decision data: effective endpoints by g-depth 1..14 at
# forward level 18 (m = 3) resp. 14 (m = 5) — the claim page's
# tables, identical at (3, +1) and (3, -1) by Lemma B.
TABLE_M3 = {1: list(range(1, 15)),
            2: [1, 2, 3, 5, 7, 10, 13, 17, 22, 29, 38, 49, 63, 81],
            4: [1, 2, 4, 6, 10, 16, 26, 39, 59, 85,
                126, 187, 280, 414]}
TABLE_M5 = {1: list(range(1, 15)),
            2: [1, 3, 5, 7, 10, 13, 17, 21, 26, 32, 40, 50, 61, 75],
            4: [1, 3, 5, 9, 15, 22, 34, 50, 71, 103,
                144, 203, 290, 402]}
# Sandwich cells small enough to run: (m, b, C) -> (binding, sig,
# all); the remaining four cells exceed AB_STATE_MAX.
SANDWICH = {(3, 1, 1): (8, 8, 17), (3, -1, 1): (8, 8, 17),
            (5, 1, 1): (7, 7, 13), (5, 1, 2): (16, 16, 28),
            (5, 1, 4): (25, 25, 37)}
# Lemma E instances: name, m, b, n0, expected word, exits by C
# (0 = permanent), and for b = +1 the cycle elements (sup = max).
CYCLES = (
    ('trivial cycle', 3, 1, 1, (1, 0), {1: 5, 2: 0, 4: 0}, (1, 2)),
    ('cycle through 5', 3, -1, 5, (1, 1, 0), {1: 2, 2: 5, 4: 8},
     None),
    ('cycle through 17', 3, -1, 17,
     (1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0), {1: 2, 2: 3, 4: 4}, None),
    ('cycle through 13', 5, 1, 13, (1, 1, 1, 0, 0, 0, 0),
     {1: 2, 2: 3, 4: 3}, (13, 33, 83, 208, 104, 52, 26)),
)


def rho_walk(m, b, word):
    """Integer carries rho_0..rho_len along a word (_proof.md setup)."""
    rhos = [0]
    for i, letter in enumerate(word):
        rhos.append(rhos[-1] if letter == 0
                    else m * rhos[-1] + b * 2**i)
    return rhos


def in_wc(m, b, C, word):
    """Membership in W^(C) by the pure-integer carry walk."""
    return all(abs(rho) <= C * 2**i
               for i, rho in enumerate(rho_walk(m, b, word)))


def all_words(max_len):
    """Every word over {0, 1} of length 0..max_len."""
    for length in range(max_len + 1):
        for bits in range(2**length):
            yield tuple((bits >> i) & 1 for i in range(length))


def check_frame(checker, max_len):
    """Leg 1: Fraction walk times 2^|w| == integer recurrence."""
    for m, b in RIGS:
        agree = True
        for word in all_words(max_len):
            r = Fraction(0)
            for letter in word:
                r = f_step(r, letter, m, b)
            agree &= r * 2**len(word) == rho_walk(m, b, word)[-1]
        checker.check(f'({m}, {b:+d}): Fraction walk matches integer '
                      f'rho recurrence, |w| <= {max_len}', agree)


def check_chain(checker, tag, values, chain, matrix, C, m, b,
                expect_k=None, expect_pairs=None):
    """Leg 4: integer re-reach of every point, integer re-decision
    of every pair, expected sizes when recorded."""
    reached = True
    for r in chain:
        word = values[r][1]
        rhos = rho_walk(m, b, word)
        reached &= (Fraction(rhos[-1], 2**len(word)) == r
                    and in_wc(m, b, C, word))
    checker.check(f'{tag}: all {len(chain)} chain points re-reached '
                  'by integer rho walks (value and liveness)', reached)
    separated = len(matrix) == len(chain) * (len(chain) - 1) // 2
    for (i, j), sep in matrix.items():
        lo = values[chain[i]][1] + sep
        hi = values[chain[j]][1] + sep
        separated &= in_wc(m, b, C, lo) != in_wc(m, b, C, hi)
    checker.check(f'{tag}: every pair separated by a full-word '
                  f'integer walk ({len(matrix)} pairs)', separated)
    if expect_k is not None:
        checker.check(f'{tag}: K_cert = {expect_k} with '
                      f'{expect_pairs} certified pairs',
                      len(chain) == expect_k
                      and len(matrix) == expect_pairs)


def check_lemma_c(checker, values, C, m, b, depth):
    """Leg 6: two-sided-margin implication on consecutive reachable
    pairs, plus the refuted one-sided counterexample."""
    reach = sorted(values)
    pairs = [(reach[i], reach[i + 1]) for i in range(len(reach) - 1)]
    hyp_holds = 0
    implication = True
    for r, r2 in pairs:
        delta = r2 - r
        hyp, sep = True, False
        for word in all_words(depth):
            if not word:
                continue
            x, live = r, True
            for t, letter in enumerate(word, start=1):
                x = f_step(x, letter, m, b)
                if abs(abs(x) - C) <= Fraction(m, 2)**t * delta:
                    hyp = False
                if abs(x) > C:
                    live = False
                    break
            x2, live2 = r2, True
            for letter in word:
                x2 = f_step(x2, letter, m, b)
                if abs(x2) > C:
                    live2 = False
                    break
            sep |= live != live2
        if hyp:
            hyp_holds += 1
            implication &= not sep
    checker.check(f'(m={m}, C={C}): two-sided margin implies no '
                  f'separation to depth {depth} ({len(pairs)} '
                  f'consecutive pairs, hypothesis held on '
                  f'{hyp_holds})', implication and hyp_holds > 0)
    # Refuted one-sided form: r = 2/5, r' = 3/10, word "1" at
    # (3, +1), C = 1 — images 11/10 (dead) vs 19/20 (live), while
    # the live-images-only margin hypothesis is vacuously satisfied.
    r, r2, delta = Fraction(2, 5), Fraction(3, 10), Fraction(1, 10)
    image, image2 = f_step(r, 1, 3, 1), f_step(r2, 1, 3, 1)
    one_sided_ok = abs(image) > 1  # r-side image dead: no live image
    checker.check('counterexample to the one-sided form: word "1" '
                  'separates 2/5 (image 11/10, dead) from 3/10 '
                  '(image 19/20, live) under the one-sided '
                  'hypothesis',
                  image == Fraction(11, 10)
                  and image2 == Fraction(19, 20)
                  and abs(image) > 1 >= abs(image2) and one_sided_ok
                  and abs(abs(image) - 1) <= Fraction(3, 2) * delta)


def check_cycles(checker):
    """Leg 7: the four periodic-word certificates, re-derived."""
    for name, m, b, n0, per, exits, elements in CYCLES:
        word = cycle_word(n0, m, b)
        k, h = len(word), sum(word)
        lam = Fraction(m**h, 2**k)
        mu = Fraction(rho_walk(m, b, word)[-1], 2**k)
        checker.check(f'{name} ({m}, {b:+d}): coding word re-derived, '
                      f'lambda = {lam} on the correct side of 1 '
                      '(E3 sign law)',
                      word == per and (lam < 1) == (b > 0)
                      and mu != 0)
        if lam < 1:
            rstar = mu / (1 - lam)
            limits, x = [], rstar
            for letter in word:
                x = f_step(x, letter, m, b)
                limits.append(x)
            sup = max(elements)
            checker.check(f'{name}: r* = {n0} exactly (E1); phase '
                          'limits are the cycle elements; '
                          f'sup |r| = {sup} (E3)',
                          rstar == n0 and x == rstar
                          and sorted(limits) == sorted(elements)
                          and max(abs(v) for v in limits) == sup)
            permanent = first_exit(word, sup, m, b, cap=4000) == 0
            checker.check(f'{name}: permanent at C = {sup}',
                          permanent)
        exit_ok = all(first_exit(word, C, m, b, cap=4000) == e
                      for C, e in exits.items())
        checker.check(f'{name}: first-exit indices {exits}', exit_ok)


def check_a2(checker, values, eps, m, tag):
    """Leg 8: denominator dichotomy and zero exclusion."""
    def power_of(n, p):
        while n % p == 0:
            n //= p
        return n == 1
    m_adic = all(power_of(y.denominator, m) for y in eps)
    dyadic = all(power_of(r.denominator, 2) for r in values)
    integers = {r for r in values if r.denominator == 1}
    checker.check(f'{tag}: endpoints m-adic and never 0, reachables '
                  'dyadic with 0 the only integer, no coincidence',
                  m_adic and dyadic and Fraction(0) not in eps
                  and integers == {Fraction(0)}
                  and not set(values) & set(eps))


def check_mutations(checker, values, chain, matrix, C, m, b):
    """Leg 9: corrupted certificates must be rejected."""
    r = chain[0] + Fraction(1, 2**40)
    word = values[chain[0]][1]
    rhos = rho_walk(m, b, word)
    checker.check('mutation probe — perturbed chain point fails the '
                  'integer re-reach',
                  Fraction(rhos[-1], 2**len(word)) != r)
    (i, j), _ = sorted(matrix.items())[0]
    zeros = (0,) * 8
    lo = values[chain[i]][1] + zeros
    hi = values[chain[j]][1] + zeros
    checker.check('mutation probe — all-zeros separator separates '
                  'nothing', in_wc(m, b, C, lo) == in_wc(m, b, C, hi))
    word = list(cycle_word(5, 3, -1))
    word[1] = 0
    k, h = len(word), sum(word)
    mu = Fraction(rho_walk(3, -1, word)[-1], 2**k)
    lam = Fraction(3**h, 2**k)
    checker.check('mutation probe — flipped cycle-word letter breaks '
                  'r* = n0', mu / (1 - lam) != 5)


def run_cell(checker, m, b, C, lmax, dmax, expect=None,
             expect_k=None, expect_pairs=None):
    """One (rig, C) cell: table, sandwich (or forced skip), chain."""
    tag = f'({m}, {b:+d}) C={C}'
    values, truncated = forward_reach(C, m, b, lmax)
    eps = backward_endpoints(C, m, b, dmax)
    counts, eff = effective_table(values, eps, C, m, b, dmax)
    if expect is not None:
        checker.check(f'{tag}: effective-endpoint table by depth '
                      f'1..{dmax} matches the recorded counts '
                      '(no truncation)',
                      counts == expect and not truncated)
    cell = (m, b, C)
    if cell in SANDWICH and len(values) <= AB_STATE_MAX:
        small = {r for r, (lev, _) in values.items()
                 if lev <= SIG_LEVEL}
        n_sig = len(set(sig_classes(small, C, m, b,
                                    SIG_DEPTH).values()))
        bind_eps = {y: eps[y] for y in eps
                    if 1 <= eps[y][0] <= SIG_DEPTH and -C < y < C
                    and binding(y, tuple(reversed(eps[y][1])),
                                C, m, b)}
        n_bind = len(set(atom_classes(small, bind_eps, C,
                                      SIG_DEPTH).values()))
        n_all = len(set(atom_classes(small, eps, C,
                                     SIG_DEPTH).values()))
        checker.check(f'{tag}: A/B sandwich {SANDWICH[cell]} '
                      '(binding <= sig <= all, recorded equality)',
                      (n_bind, n_sig, n_all) == SANDWICH[cell]
                      and n_bind <= n_sig <= n_all)
    elif expect is not None:
        checker.check(f'{tag}: sandwich skip forced (state count '
                      f'{len(values)} exceeds {AB_STATE_MAX})',
                      cell not in SANDWICH
                      and len(values) > AB_STATE_MAX)
    chain, matrix = build_chain(values, eff, C, m, b, CHAIN_CAP)
    check_chain(checker, tag, values, chain, matrix, C, m, b,
                expect_k, expect_pairs)
    return values, eps, chain, matrix


def main():
    arguments = evidence_parser(
        'Verify L128: carry-bounded atoms — effective-endpoint '
        'tables, the A/B sandwich, certified Nerode chains, and the '
        'periodic carry law, re-decided by independent integer '
        'walks.'
    ).parse_args()
    checker = Checker()
    word_len = 8 if arguments.quick else 12

    check_frame(checker, word_len)
    if arguments.quick:
        values, eps, chain, matrix = run_cell(
            checker, 3, 1, 1, lmax=12, dmax=8)
        counts, _ = effective_table(values, eps, 1, 3, 1, 8)
        checker.check('(3, +1) C=1 (reduced horizons): effective '
                      'table is exactly d per depth, 1..8',
                      counts == list(range(1, 9)))
        small = {r for r, (lev, _) in values.items()
                 if lev <= SIG_LEVEL}
        n_sig = len(set(sig_classes(small, 1, 3, 1,
                                    SIG_DEPTH).values()))
        bind_eps = {y: eps[y] for y in eps
                    if 1 <= eps[y][0] <= SIG_DEPTH and -1 < y < 1
                    and binding(y, tuple(reversed(eps[y][1])),
                                1, 3, 1)}
        n_bind = len(set(atom_classes(small, bind_eps, 1,
                                      SIG_DEPTH).values()))
        n_all = len(set(atom_classes(small, eps, 1,
                                     SIG_DEPTH).values()))
        checker.check('(3, +1) C=1 (reduced horizons): A/B sandwich '
                      '8 <= 8 <= 17',
                      (n_bind, n_sig, n_all) == (8, 8, 17))
    else:
        for m, b in RIGS:
            lmax = 18 if m == 3 else 14
            table = TABLE_M3 if m == 3 else TABLE_M5
            for C in CS:
                expect_k = 15 if C == 1 else 41
                expect_pairs = 105 if C == 1 else 820
                cell = run_cell(checker, m, b, C, lmax, 14,
                                expect=table[C], expect_k=expect_k,
                                expect_pairs=expect_pairs)
                if (m, b, C) == (3, 1, 1):
                    values, eps, chain, matrix = cell

    check_lemma_c(checker,
                  dict(sorted(values.items())[:61]), 1, 3, 1,
                  depth=6)
    for m in (3, 5):
        pairing = True
        membership = True
        for word in all_words(word_len):
            plus, minus = rho_walk(m, 1, word), rho_walk(m, -1, word)
            pairing &= all(p == -q for p, q in zip(plus, minus))
            membership &= all(in_wc(m, 1, C, word)
                              == in_wc(m, -1, C, word) for C in CS)
        checker.check(f'm={m}: rho pairing rho(+1) = -rho(-1) and '
                      f'b-blind W^(C) membership, |w| <= {word_len}, '
                      f'C in {CS} (Lemma B)', pairing and membership)
    check_cycles(checker)
    check_a2(checker, values, eps, 3, '(3, +1) C=1')
    check_mutations(checker, values, chain, matrix, 1, 3, 1)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
