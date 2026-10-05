#!/usr/bin/env python3
"""Evidence for L69 (Terras coding relation not synchronized-regular).

What this checks
----------------
1. Ground truth (_proof.md, machine section): the extension-state
   machine reproduces R exactly -- for every class s in [0, 2^l),
   l <= 8 (quick) / 10 (full), the orbit-derived parity word is live
   with final state exactly (3^{a_l(s)}, T^l(s)), and every
   flipped-parity letter dies; plus the prefix identity
   T^l(s + 2^l t) = T^l(s) + 3^{a_l(s)} t for ALL integers t
   (exhaustive l <= 6, t in [-3, 3], including negative t).
2. Saturation (Lemma C2): reachable-state counts reduced mod 2^j
   never exceed the cap ord_{2^j}(3) * 2^j (= 2^{2j-2} for j >= 3)
   and attain it, cumulatively over lengths, first at exactly
   l = 2, 6, 8, 9 for j = 1..4 (quick; BFS to l = 9) plus
   l = 13, 22 for j = 5, 6 (full; BFS to l = 22); and
   ord_{2^j}(3) = 2^{j-2} for 3 <= j <= 8.
3. Exact depth-j Nerode resolution (Lemmas A + B): over ALL pairs of
   distinct states of live prefixes with l <= 5 (quick) / 7 (full)
   and congruence depth j0 <= 8, the least separating extension
   length is EXACTLY j0 -- never earlier (Lemma A), always found at
   j0 (Lemma B, tight).
4. Infinitude family (Lemma C1 + theorem): the all-ones prefixes
   P_m are live with state (3^m, 3^m - 1) for m <= 40 (quick) / 60
   (full), and for every pair m < m' <= 12 (quick) / 16 (full) the
   states differ at the predicted congruence depth
   d = v_2(3^{m'-m} - 1) + 1 and separate at exactly that depth --
   infinitely many Nerode classes, realized on a concrete family.
5. C2 assembly (the saturation construction, executed verbatim):
   for j = 3, 4 (quick) / 3..6 (full) and EVERY target alpha, the
   base family P'_m = 1^m 0 with m = m_0 + 2^{j-1} f carries a
   window landing on class 0 whose lift c_0 is affine in f with odd
   slope, sweeps all of Z/2^j, and preserves A = 3^alpha mod 2^j --
   every one of the 2^{2j-2} targets (alpha, omega) is hit.
6. Min-DFA growth of R_k: minimal complete-DFA sizes (dead state
   included) equal 3, 4, 7, 10, 14, 22, 33, 48, 69, 102, 155, 232,
   350, 514, 757, 1103 at k = 1..10 (quick) / 1..16 (full), by
   backward signature minimization on the leveled DAG; and the
   Theorem-2 prediction sum_l #(states at length l mod 2^{k-l}) + 2
   reproduces every minimized size -- two independent computations
   of the same numbers.
7. Mutation falsifiability: (a) a machine mutant whose odd step
   drops the +1 carry must disagree with the orbit-derived ground
   truth (mismatches > 0); (b) an off-by-one mutant of the
   congruence depth (j0 + 1 in place of j0) must make the
   "no separation before depth" check fail -- proving leg 3's
   Lemma-A search is non-vacuous.

Exact integer arithmetic only. Deterministic (no sampling). Built on
the shared ``tools`` harness; the state machine lives in
util/coding.py. Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~3.5 s (default = full).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tools import Checker, evidence_parser
from util.coding import (START, congruence_depth, forced_step, machine_step,
                         min_dfa_size_rk, reachable_by_length, separation_depth,
                         t_z)

MIN_DFA_SIZES = (3, 4, 7, 10, 14, 22, 33, 48, 69, 102, 155, 232, 350,
                 514, 757, 1103)                       # k = 1..16
SATURATION_LENGTHS = {1: 2, 2: 6, 3: 8, 4: 9, 5: 13, 6: 22}


def orbit_word(s, length):
    """Parity word of the class s mod 2^length, from the orbit of s."""
    word, x = [], s
    for _ in range(length):
        word.append(x & 1)
        x = t_z(x)
    return word, x


def orbit_state(s, length):
    """(3^{a_l(s)}, T^l(s)) computed directly from the orbit."""
    word, final = orbit_word(s, length)
    return (3 ** sum(word), final)


def check_ground_truth(checker, lmax, mutant_step=None):
    """Leg 1 (and leg 7a when mutant_step is given): machine vs orbit.

    Returns the number of mismatches instead of checking when
    mutant_step is set.
    """
    step = mutant_step or machine_step
    mismatches = 0
    for length in range(1, lmax + 1):
        for s in range(1 << length):
            word, _ = orbit_word(s, length)
            st = START
            for i, w in enumerate(word):
                t = (s >> i) & 1
                if step(st, t, 1 - w) is not None:
                    mismatches += 1              # flipped letter must die
                st = step(st, t, w)
                if st is None:
                    mismatches += 1              # true letter must live
                    break
            if st is not None and st != orbit_state(s, length):
                mismatches += 1                  # state must match orbit
    if mutant_step is not None:
        return mismatches
    checker.check(f'machine = orbit ground truth (all classes l <= {lmax}: '
                  f'live word, dead flips, state = (3^a, T^l(s)))',
                  mismatches == 0)
    ok = True
    for length in range(7):
        for s in range(1 << length):
            base = orbit_state(s, length)
            for t in range(-3, 4):
                _, final = orbit_word(s + (t << length), length)
                if final != base[1] + base[0] * t:
                    ok = False
    checker.check('prefix identity T^l(s + 2^l t) = T^l(s) + 3^a t for ALL '
                  'integers t (exhaustive l <= 6, t in [-3, 3])', ok)
    return None


def check_saturation(checker, levels, jmax):
    """Leg 2: cumulative mod-2^j counts respect and attain the cap."""
    ok_ord = all(pow(3, 1 << (j - 2), 1 << j) == 1
                 and pow(3, 1 << (j - 3), 1 << j) != 1
                 for j in range(3, 9))
    checker.check('ord_{2^j}(3) = 2^{j-2} for 3 <= j <= 8', ok_ord)
    ok = True
    for j in range(1, jmax + 1):
        cap = (2 if j == 1 else 8 if j == 2 else 1 << (2 * j - 2))
        mask = (1 << j) - 1
        seen, first = set(), None
        for length, states in enumerate(levels):
            seen |= {(a & mask, u & mask) for a, u in states}
            if len(seen) > cap:
                ok = False
            if first is None and len(seen) == cap:
                first = length
        if first != SATURATION_LENGTHS[j]:
            ok = False
    checker.check(f'mod-2^j saturation: caps ord_{{2^j}}(3) * 2^j never '
                  f'exceeded, attained first at l = '
                  f'{tuple(SATURATION_LENGTHS[j] for j in range(1, jmax + 1))} '
                  f'(j = 1..{jmax})', ok)


def exact_depth_failures(states, depth_shift=0, j0cap=8):
    """Pairs whose separation depth is not exactly j0 + depth_shift."""
    states = sorted(states)
    failures = 0
    for i, one in enumerate(states):
        for two in states[i + 1:]:
            j0 = congruence_depth(one, two)
            if j0 is None or j0 > j0cap:
                continue
            claimed = j0 + depth_shift
            found = separation_depth(one, two, claimed)
            if found != claimed:
                failures += 1
    return failures


def check_exact_depth(checker, levels, lmax):
    """Leg 3: separation depth == congruence depth, exhaustively."""
    states = set().union(*levels[:lmax + 1])
    npairs = len(states) * (len(states) - 1) // 2
    checker.check(f'exact depth-j resolution (Lemmas A + B): separation at '
                  f'EXACTLY the congruence depth on all {npairs} state pairs '
                  f'from l <= {lmax} (j0 <= 8)',
                  exact_depth_failures(states) == 0)
    return states


def check_all_ones(checker, mmax, mpair):
    """Leg 4: C1 family and the infinitude argument, realized."""
    ok = True
    st, family = START, [START]
    for _ in range(mmax):
        nxt = machine_step(st, 1, 1)
        if nxt is None:
            ok = False
            break
        st = nxt
        family.append(st)
    ok = ok and all(family[m] == (3 ** m, 3 ** m - 1)
                    for m in range(mmax + 1))
    checker.check(f'C1: all-ones prefixes live with state (3^m, 3^m - 1), '
                  f'm <= {mmax}', ok)
    ok = True
    for m in range(1, mpair + 1):
        for mp in range(m + 1, mpair + 1):
            diff = 3 ** (mp - m) - 1
            d = (diff & -diff).bit_length() - 1
            j0 = congruence_depth(family[m], family[mp])
            if j0 != d + 1:
                ok = False
            if separation_depth(family[m], family[mp], j0) != j0:
                ok = False
    checker.check(f'infinitude: P_m, P_m\' split at exactly '
                  f'v_2(3^{{m\'-m}} - 1) + 1 for all m < m\' <= {mpair}', ok)


def check_c2_assembly(checker, jmax):
    """Leg 5: the C2 lift-sweep construction hits every target."""
    mtop = (1 << (jmax - 2)) + (1 << (jmax - 1)) * ((1 << jmax) - 1)
    base = [None]                                # P'_m states, m >= 1
    st = machine_step(START, 1, 1)
    for _ in range(mtop):
        base.append(machine_step(st, 0, 0))
        st = machine_step(st, 1, 1)
    ok = True
    for j in range(3, jmax + 1):
        mod, half = 1 << j, 1 << (j - 1)
        for alpha in range(1 << (j - 2)):
            m0 = alpha if alpha >= 1 else 1 << (j - 2)
            lifts = []
            for f in range(mod):
                a_comp, u = base[m0 + half * f]
                delta0 = (-u * pow(a_comp, -1, mod)) % mod
                cur = (a_comp, u)
                for i in range(j):
                    w, cur = forced_step(cur, (delta0 >> i) & 1)
                    if w != 0:
                        ok = False               # window must be all-even
                if cur[0] != a_comp or cur[0] % mod != pow(3, alpha, mod):
                    ok = False                   # A preserved, == 3^alpha
                lifts.append(cur[1] % mod)
            slopes = {(lifts[f + 1] - lifts[f]) % mod
                      for f in range(mod - 1)}
            if len(slopes) != 1 or slopes.pop() % 2 == 0:
                ok = False                       # affine, odd slope
            if len(set(lifts)) != mod:
                ok = False                       # sweeps all of Z/2^j
    checker.check(f'C2 assembly: every target (alpha, omega) hit, lift '
                  f'affine with odd slope, A-class preserved (j = 3..{jmax}, '
                  f'all 2^{{2j-2}} targets per level)', ok)


def check_min_dfa(checker, levels, kmax):
    """Leg 6: minimized sizes match the table AND the Theorem-2 count."""
    ok = True
    for k in range(1, kmax + 1):
        size = min_dfa_size_rk(k, levels)
        predicted = 2 + sum(
            len({(a & ((1 << (k - l)) - 1), u & ((1 << (k - l)) - 1))
                 for a, u in levels[l]}) for l in range(k))
        if size != MIN_DFA_SIZES[k - 1] or predicted != size:
            ok = False
    checker.check(f'min-DFA(R_k) sizes = table (k = 1..{kmax}, up to '
                  f'{MIN_DFA_SIZES[kmax - 1]} states) and = the Theorem-2 '
                  f'class count, independently', ok)


def check_mutations(checker, states):
    """Leg 7: both mutants are caught."""

    def dropped_carry(state, t, w):
        a_comp, u = state
        x = a_comp * t + u
        if (x & 1) != w:
            return None
        if x % 2 == 0:
            return (a_comp, x // 2)
        return (3 * a_comp, (3 * x - 1) // 2)    # 3x - 1: carry dropped

    caught = check_ground_truth(None, 6, mutant_step=dropped_carry)
    checker.check(f'mutation (a): dropped-carry odd step caught by the '
                  f'ground-truth leg ({caught} mismatches > 0)', caught > 0)
    failures = exact_depth_failures(states, depth_shift=1, j0cap=6)
    checker.check(f'mutation (b): off-by-one congruence depth caught by the '
                  f'exact-depth leg ({failures} failures > 0)', failures > 0)


def main():
    arguments = evidence_parser('Verify L69: Terras coding relation not '
                                'synchronized-regular; exact depth-j Nerode '
                                'resolution.').parse_args()
    checker = Checker()
    quick = arguments.quick

    check_ground_truth(checker, 8 if quick else 10)
    levels = reachable_by_length(10 if quick else 22)
    check_saturation(checker, levels, 4 if quick else 6)
    states = check_exact_depth(checker, levels, 5 if quick else 7)
    check_all_ones(checker, 40 if quick else 60, 12 if quick else 16)
    check_c2_assembly(checker, 4 if quick else 6)
    check_min_dfa(checker, levels, 10 if quick else 16)
    check_mutations(checker, states)

    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
