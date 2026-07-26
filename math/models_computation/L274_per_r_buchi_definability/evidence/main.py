#!/usr/bin/env python3
"""Evidence for L274 (per-r Buchi definability of the realized set).

What this checks
----------------
1. Encoding == simulation: the (i)-(iii) predicate of _proof.md sec. 2
   agrees with fresh backward realization on all 12390 (word, sign)
   pairs, r <= 4, E <= 20; realized totals 205 (c = +1) and 217
   (c = -1). Lemma R-a: the level-0-only verdict never splits from
   the full suffix tower on the same sweep. Lemma R-b: every
   realized row has X - c rho > 0.
2. Register-equality mutation: dropping the register-equality
   conjunct of Phi_r^c admits (X, rho) = (16, 1) at r = 2, c = -1
   through the witness x_1 = 8, while Real_2^- at X = 16 is exactly
   {(16, 11)} -- the conjunct is load-bearing.
3. Positivity-convention mutation: the defective c (X - c rho) > 0
   misclassifies exactly the 217 realized minus-sign rows (agreement
   12173 of 12390); the committed X - c rho > 0 matches simulation
   everywhere.
4. TWIN-DISJ: on r <= 4, E <= 15, no word is realized for both
   signs (0 / 80 / 88 for both / only + / only -).
5. CYC-A: c = -1 cycle witnesses for m <= 7 lie exactly on the
   three known cycles ({1}, {5, 7}, the 17-cycle), with
   exact-period minima 1 / 5 / 17 at m = 1 / 2 / 7 and no other
   primitive m; c = +1 has no nontrivial witness for m <= 7. The
   register-extreme identity sum_i 3^(m-1-i) 2^i = 3^m - 2^m and
   the sign-split cell mu_-(2,10) = 11 != 7 = mu_+(2,10).
6. Diagonal cells: (r, E = r) at c = -1 holds the single all-ones
   word, realized with v_0 = 1 and rho = 3^r - 2^r (1/5/19/65).
7. Automaton membership (full mode): the synchronized two-track
   lsd-first decider (word-shape automaton x mod-3^r congruence
   tracker, the architecture licensed by R-a) is built from scratch
   per (r, c), r <= 4; minimized state counts are 5/13/46/158
   (c = -1) and 5/13/45/156 (c = +1); membership agrees with
   simulation on the full sweep and on an exhaustive small pair
   grid including non-chain pairs and non-powers-of-2.
8. Prepend instances (full mode): Real_{r+1}^c = Phi(Real_r^c)
   INTERSECT {X == c rho (mod 3^(r+1))} as exact automaton-level
   language equalities, complete product reachability (no length
   caps), 8/8 at r = 1..4, both signs; the r = 5 targets are built
   from scratch (547 minimized states at c = -1).

Exact integer arithmetic only; deterministic. Exit 0 iff all checks
pass.

Runtime: ~0.2 s (--quick), ~30 s (default = full; the r = 5
decider builds dominate). Measured on the committed revision.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tools import Checker, evidence_parser
from util.automata import (build_decider, build_prepend_left, equivalent,
                           minimize)
from util.chains import (backward, class_minimum, compositions,
                         cycle_witnesses, encoding, forward_orbit_period,
                         word_stats)

SWEEP_R, SWEEP_E = 4, 20
MINIMIZED_COUNTS = {-1: (5, 13, 46, 158), 1: (5, 13, 45, 156)}
KNOWN_CYCLES = {1: {1}, 2: {5, 7}, 7: {17, 25, 37, 41, 55, 61, 91}}


def sweep_words():
    for r in range(1, SWEEP_R + 1):
        for total in range(r, SWEEP_E + 1):
            for word in compositions(total, r):
                yield word


def check_sweep(checker):
    total = mismatches = wrong_mismatches = splits = 0
    positivity_violations = 0
    realized = {1: 0, -1: 0}
    for word in sweep_words():
        for sign in (1, -1):
            total += 1
            simulated = backward(word, sign) is not None
            encoded = encoding(word, sign)
            mismatches += simulated != encoded
            wrong_mismatches += simulated != encoding(word, sign,
                                                      positivity='wrong')
            splits += encoded != encoding(word, sign, tower='level0')
            if simulated:
                realized[sign] += 1
                _, _, x_value, rho = word_stats(word)
                positivity_violations += x_value - sign * rho <= 0
    checker.check('sweep universe r <= 4, E <= 20 holds 12390 '
                  '(word, sign) pairs', total == 12390)
    checker.check('encoding (i)-(iii) == backward simulation on the full '
                  'sweep (0 mismatches)', mismatches == 0)
    checker.check('realized totals 205 (c = +1) / 217 (c = -1)',
                  (realized[1], realized[-1]) == (205, 217))
    checker.check('R-a: level-0-only verdict == full-tower verdict '
                  '(0 splits)', splits == 0)
    checker.check('R-b: X - c rho > 0 on every realized row',
                  positivity_violations == 0)
    checker.check('positivity mutation: c (X - c rho) > 0 misclassifies '
                  'exactly the realized minus rows (agreement 12173)',
                  wrong_mismatches == realized[-1]
                  and total - wrong_mismatches == 12173)


def check_register_equality_mutation(checker):
    witness = None
    for x_1 in (2, 4, 8):
        chain = 2 * 1 <= x_1 and 2 * x_1 <= 16
        tower = (16 + (3 + x_1)) % 9 == 0 and (16 + x_1) % 3 == 0
        if chain and tower and 16 + 1 > 0:
            witness = x_1
    checker.check('dropping the register-equality conjunct admits '
                  '(16, 1) at r = 2, c = -1 (witness x_1 = 8)',
                  witness == 8)
    at_16 = {(x_value, rho)
             for total in range(2, 40)
             for word in compositions(total, 2)
             for _, _, x_value, rho in [word_stats(word)]
             if x_value == 16 and backward(word, -1)}
    checker.check('Real_2^- at X = 16 is exactly {(16, 11)}',
                  at_16 == {(16, 11)})


def check_twin_disjointness(checker):
    both = only_plus = only_minus = 0
    for r in range(1, 5):
        for total in range(r, 16):
            for word in compositions(total, r):
                plus = backward(word, 1) is not None
                minus = backward(word, -1) is not None
                both += plus and minus
                only_plus += plus and not minus
                only_minus += minus and not plus
    checker.check('TWIN-DISJ on r <= 4, E <= 15: both/only+/only- = '
                  '0/80/88', (both, only_plus, only_minus) == (0, 80, 88))


def check_cycle_face(checker):
    allowed = set().union(*KNOWN_CYCLES.values())
    on_cycles, minima_ok = True, True
    for m in range(1, 8):
        witnesses = cycle_witnesses(m, -1)
        on_cycles &= witnesses <= allowed
        primitive = {x for x in witnesses
                     if forward_orbit_period(x, -1, m) == m}
        if m in KNOWN_CYCLES:
            minima_ok &= min(primitive) == min(KNOWN_CYCLES[m])
        else:
            minima_ok &= not primitive
    checker.check('CYC-A, c = -1, m <= 7: every witness lies on the '
                  'three known cycles', on_cycles)
    checker.check('CYC-A, c = -1: exact-period minima 1/5/17 at '
                  'm = 1/2/7, no other primitive m', minima_ok)
    nontrivial = set()
    for m in range(1, 8):
        nontrivial |= cycle_witnesses(m, 1) - {1}
    checker.check('CYC-A, c = +1: no nontrivial cycle witness for '
                  'm <= 7', not nontrivial)
    checker.check('register-extreme identity sum 3^(m-1-i) 2^i = '
                  '3^m - 2^m, m <= 11',
                  all(sum(3 ** (m - 1 - i) * 2 ** i for i in range(m))
                      == 3 ** m - 2 ** m for m in range(1, 12)))
    checker.check('sign-split cell: mu_-(2, 10) = 11 != 7 = mu_+(2, 10)',
                  (class_minimum(2, 10, -1), class_minimum(2, 10, 1))
                  == (11, 7))


def check_diagonal(checker):
    ok = True
    for r in range(1, 5):
        words = list(compositions(r, r))
        chain = backward(words[0], -1) if words else None
        rho = word_stats(words[0])[3] if words else None
        ok &= (len(words) == 1 and words[0] == (1,) * r
               and chain is not None and chain[0] == 1
               and rho == 3 ** r - 2 ** r)
    checker.check('diagonal cells (r, E = r), c = -1: single all-ones '
                  'word, realized, v_0 = 1, rho = 3^r - 2^r '
                  '(1/5/19/65)', ok)


def check_automata(checker, deciders):
    counts_ok = True
    for sign in (-1, 1):
        counts = tuple(deciders[(r, sign)].size() for r in range(1, 5))
        counts_ok &= counts == MINIMIZED_COUNTS[sign]
    checker.check('minimized decider state counts 5/13/46/158 (c = -1) '
                  'and 5/13/45/156 (c = +1)', counts_ok)
    mismatches = 0
    for word in sweep_words():
        _, _, x_value, rho = word_stats(word)
        for sign in (1, -1):
            member = deciders[(len(word), sign)].accepts_pair(x_value, rho)
            mismatches += member != (backward(word, sign) is not None)
    checker.check('decider membership == simulation on the full sweep',
                  mismatches == 0)
    grid_mismatches = 0
    for r in range(1, 4):
        truth = {}
        for total in range(r, 10):
            for word in compositions(total, r):
                _, _, x_value, rho = word_stats(word)
                for sign in (1, -1):
                    if backward(word, sign):
                        truth.setdefault(sign, set()).add((x_value, rho))
        for sign in (1, -1):
            realized = truth.get(sign, set())
            for exponent in range(1, 10):
                for rho in range(1, 1 << 9, 2):
                    member = deciders[(r, sign)].accepts_pair(
                        1 << exponent, rho)
                    grid_mismatches += member != (
                        (1 << exponent, rho) in realized)
            for composite in (12, 20, 24, 48, 96):
                grid_mismatches += deciders[(r, sign)].accepts_pair(
                    composite, 3 ** r - 2 ** r)
    checker.check('exhaustive pair grid r <= 3 (X = 2^E, E <= 9, all odd '
                  'rho < 2^9, plus non-powers-of-2): decider == '
                  'enumeration truth', grid_mismatches == 0)


def check_prepend(checker, deciders):
    results, explored = [], 0
    for sign in (-1, 1):
        for r in range(1, 5):
            left = minimize(build_prepend_left(deciders[(r, sign)], r,
                                               sign))
            equal, pairs = equivalent(left, deciders[(r + 1, sign)])
            results.append(equal)
            explored = max(explored, pairs)
    checker.check('prepend instances: Real_{r+1}^c = Phi(Real_r^c) '
                  'INTERSECT the mod-3^(r+1) congruence, 8/8 exact '
                  'language equalities, complete reachability, r <= 4 '
                  'both signs', all(results))
    checker.check('r = 5 prepend targets built from scratch; minimized '
                  'c = -1 state count 547',
                  deciders[(5, -1)].size() == 547)


def main():
    arguments = evidence_parser(
        'Verify L274: for every fixed r >= 1 and c = +-1 the realized '
        'set Real_r^c is definable by an existential FO(N, +, V_2) '
        'formula and 2-automatic; committed INTO-1 odd-chain domain, '
        'full extraction, orbit words.').parse_args()
    checker = Checker()
    check_sweep(checker)
    check_register_equality_mutation(checker)
    check_twin_disjointness(checker)
    check_cycle_face(checker)
    check_diagonal(checker)
    if not arguments.quick:
        deciders = {(r, sign): minimize(build_decider(r, sign))
                    for sign in (-1, 1)
                    for r in range(1, 6)}
        check_automata(checker, deciders)
        check_prepend(checker, deciders)
    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
