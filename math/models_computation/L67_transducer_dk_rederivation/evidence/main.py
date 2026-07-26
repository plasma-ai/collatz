#!/usr/bin/env python3
"""Evidence for L67 (transducer D_k re-derivation).

What this checks
----------------
1. One-step carry automata: for each rig (3,+1), (3,-1), (5,+1), the
   relation automaton T_rel built from exact integer carries has the
   exact minimal size 9 / 9 / 11, and agrees with direct T-arithmetic
   exhaustively: (x, T(x)) accepted and (x, y) rejected for every
   wrong y in a window, x <= 2^8 (quick) / 2^11 (full).
2. Composition ladder and exact |R_j| table: R_1 = T_rel,
   R_{j+1} = R_j o T_rel (product over the shared track, subset
   construction, trailing-pad closure, minimization); minimal sizes
   equal 9, 29, 91, 275, 821, 2477 (m = 3, both signs of b) and
   11, 47, 207, 943, 4435 (m = 5) -- to j <= 3 / 3 / 2 (quick),
   j <= 6 / 6 / 5 (full = the certified iso horizons); and per j,
   R_j accepts (x, T^j(x)) and rejects (x, T^j(x)+1) on x <= 64.
3. Algebra-free vs algebra: per rig and per k up to the ladder
   horizon, D_k^A = minimized canonical restriction of
   union_{j <= k} proj_1(R_j cap LT) is isomorphic (equal minimized
   canonical BFS forms) to B_k, built independently from the
   parity-prefix affine data (class thresholds + trie/comparator).
4. Fresh oracle: D_k^A and B_k both agree with the direct T-orbit
   dip oracle on all n <= 2^10 (quick) / 2^13 (full), per k.
5. Growth-ratio brackets: the statement's ratio clause holds on the
   exact |R_j| table -- m = 5 successive ratios strictly increase
   from inside [4.27, 4.28) to inside (4.70, 4.71), and the m = 3
   ratios stay in [2.98, 3.23] with the last three within 0.03 of 3.
   Exact rational arithmetic (Fraction), no floats.
6. Mutation falsifiability: (a) T_rel with its start transition on
   letter (1,1) severed MUST fail the arithmetic check; (b) skipping
   the trailing-pad closure after composition MUST change accepted
   (x, T^2(x)) pairs -- proving the checks can catch a false machine.

Exact integer arithmetic only. Deterministic (no sampling). Built on
the shared ``tools`` harness; automata live in util/dfa.py (generic)
and util/rel.py (rig-specific + the independent algebra side).
Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick), ~28 s (default = full).
"""

import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tools import Checker, evidence_parser, t_step
from util.dfa import (accepts_word, canonical, complete,
                      compose_relations, minimize, n_states, pad_closure)
from util.rel import (PAD, bits, build_bk, in_dk, intersect, last_letter_one,
                      lt_rel, pair_word, proj_first, t_rel, union)

RIGS = ((3, 1), (3, -1), (5, 1))
TREL_SIZES = {(3, 1): 9, (3, -1): 9, (5, 1): 11}
RJ_TABLE = {(3, 1): (9, 29, 91, 275, 821, 2477),
            (3, -1): (9, 29, 91, 275, 821, 2477),
            (5, 1): (11, 47, 207, 943, 4435)}
FULL_HORIZON = {(3, 1): 6, (3, -1): 6, (5, 1): 5}
QUICK_HORIZON = {(3, 1): 3, (3, -1): 3, (5, 1): 2}


def rig_tag(m, b):
    return f'({m},{b:+d})'


def make_runner(machine):
    """Word-acceptance closure over the completed machine, built once
    (the oracle loops call it thousands of times)."""
    cm = complete(machine)
    trans, accepts = cm['trans'], cm['accepts']

    def run(word):
        s = cm['start']
        for a in word:
            s = trans[(s, a)]
        return s in accepts
    return run


def check_arithmetic(checker, rel, m, b, xmax, mutated=False):
    """T_rel vs direct T-arithmetic: right pairs accepted, wrong pairs
    in a +-2 window (and the doubled value) rejected. With ``mutated``
    the leg only counts mismatches and returns the count."""
    mismatches = 0
    for x in range(1, xmax + 1):
        y = t_step(x, m=m, b=b)
        if not accepts_word(rel, pair_word(x, y)):
            mismatches += 1
        for bad in (y - 2, y - 1, y + 1, y + 2, 2 * y):
            if bad >= 1 and bad != y:
                if accepts_word(rel, pair_word(x, bad)):
                    mismatches += 1
    if mutated:
        return mismatches
    checker.check(f'{rig_tag(m, b)}: T_rel = T-arithmetic, x <= {xmax}',
                  mismatches == 0, f'{mismatches} mismatches')
    return mismatches


def compose_step(r, t):
    """One ladder step: product over the shared track, subset
    construction, trailing-pad closure, minimization."""
    return minimize(pad_closure(compose_relations(r, t, (0, 1)), PAD))


def check_rig(checker, m, b, horizon, xmax, oracle_max):
    """Legs 1-4 for one rig, to ladder horizon ``horizon``."""
    tag = rig_tag(m, b)
    rel = t_rel(m, b)
    checker.check(f'{tag}: |T_rel|min = {TREL_SIZES[(m, b)]}',
                  n_states(rel) == TREL_SIZES[(m, b)],
                  f'got {n_states(rel)}')
    check_arithmetic(checker, rel, m, b, xmax)

    lt = lt_rel()
    filt = last_letter_one()
    r_j = rel
    u_k = None
    for j in range(1, horizon + 1):
        if j > 1:
            r_j = compose_step(r_j, rel)
        expected = RJ_TABLE[(m, b)][j - 1]
        checker.check(f'{tag}: |R_{j}|min = {expected}',
                      n_states(r_j) == expected,
                      f'got {n_states(r_j)}')
        run_rj = make_runner(r_j)
        rj_bad = 0
        for x in range(1, 65):
            z = x
            for _ in range(j):
                z = t_step(z, m=m, b=b)
            if not run_rj(pair_word(x, z)):
                rj_bad += 1
            if run_rj(pair_word(x, z + 1)):
                rj_bad += 1
        checker.check(f'{tag}: R_{j} = j-step T-arithmetic, x <= 64',
                      rj_bad == 0, f'{rj_bad} mismatches')
        s_j = minimize(proj_first(intersect(r_j, lt)))
        u_k = s_j if u_k is None else minimize(union(u_k, s_j))
        dka = minimize(intersect(u_k, filt))
        bk = minimize(build_bk(j, m, b))
        checker.check(f'{tag}: D_{j}^A isomorphic to B_{j}',
                      canonical(dka) == canonical(bk))
        run_dka = make_runner(dka)
        run_bk = make_runner(bk)
        oracle_bad = 0
        for n in range(1, oracle_max + 1):
            expect = in_dk(n, j, m, b)
            word = bits(n)
            if run_dka(word) != expect:
                oracle_bad += 1
            if run_bk(word) != expect:
                oracle_bad += 1
        checker.check(f'{tag}: D_{j}^A and B_{j} = orbit oracle, '
                      f'n <= {oracle_max}',
                      oracle_bad == 0, f'{oracle_bad} mismatches')
    return rel


def check_growth_ratios(checker):
    """Leg 5: the statement's growth-ratio clause on the exact table."""
    m5 = [Fraction(b, a) for a, b in zip(RJ_TABLE[(5, 1)],
                                         RJ_TABLE[(5, 1)][1:])]
    ok = all(r1 < r2 for r1, r2 in zip(m5, m5[1:]))
    ok = ok and Fraction(427, 100) <= m5[0] < Fraction(428, 100)
    ok = ok and Fraction(470, 100) < m5[-1] < Fraction(471, 100)
    checker.check('m=5 growth ratios climb strictly from x4.27 to x4.70 '
                  '(exact rationals on the |R_j| table)', ok)
    m3 = [Fraction(b, a) for a, b in zip(RJ_TABLE[(3, 1)],
                                         RJ_TABLE[(3, 1)][1:])]
    ok = all(Fraction(298, 100) <= r <= Fraction(323, 100) for r in m3)
    ok = ok and all(abs(r - 3) <= Fraction(3, 100) for r in m3[-3:])
    checker.check('m=3 growth ratios approach x3 (all in [2.98, 3.23]; '
                  'last three within 0.03 of 3)', ok)


def check_mutations(checker, rels, xmax):
    """Leg 5: both corruptions must be caught."""
    for (m, b), rel in rels.items():
        tag = rig_tag(m, b)
        broken = {'alphabet': rel['alphabet'], 'start': rel['start'],
                  'accepts': rel['accepts'],
                  'trans': {k: v for k, v in rel['trans'].items()
                            if k != (rel['start'], (1, 1))}}
        hits = check_arithmetic(checker, broken, m, b, xmax, mutated=True)
        checker.check(f'{tag}: corrupted one-step transition is caught',
                      hits > 0, 'mutation went undetected')

        r2 = compose_step(rel, rel)
        r2_nopad = minimize(compose_relations(rel, rel, (0, 1)))
        diffs = 0
        for x in range(1, xmax + 1):
            z = t_step(t_step(x, m=m, b=b), m=m, b=b)
            if (accepts_word(r2, pair_word(x, z))
                    != accepts_word(r2_nopad, pair_word(x, z))):
                diffs += 1
        checker.check(f'{tag}: skipped pad closure is caught',
                      diffs > 0, 'mutation went undetected')


def main():
    arguments = evidence_parser('Verify L67: algebra-free transducer '
                                're-derivation of the dipped sets '
                                'D_k.').parse_args()
    checker = Checker()
    quick = arguments.quick
    horizons = QUICK_HORIZON if quick else FULL_HORIZON
    xmax = 1 << 8 if quick else 1 << 11
    oracle_max = 1 << 10 if quick else 1 << 13

    rels = {}
    for (m, b) in RIGS:
        rels[(m, b)] = check_rig(checker, m, b, horizons[(m, b)],
                                 xmax, oracle_max)

    check_growth_ratios(checker)
    check_mutations(checker, rels, 1 << 8 if quick else 1 << 9)

    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
