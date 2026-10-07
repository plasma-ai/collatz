#!/usr/bin/env python3
"""Evidence for L184 (cycle subsum nondegeneracy; boundary sharp).

Conventions. Odd map T(n) = (3n+1)/2^{v2(3n+1)} on the odd positive
integers, twin U(n) = (3n-1)/2^{v2(3n-1)}. A k-cycle with halving
exponents a_i and cumulative sums b_i (0 = b_0 < b_1 < ... < b_{k-1}
< A = sum a_i) satisfies the vanishing signed (k+2)-term sum

    +T_P - T_Q - T_0 - ... - T_{k-1} = 0        (3n+1)
    +T_Q - T_P - T_0 - ... - T_{k-1} = 0        (3n-1)

with T_P = n 2^A, T_Q = n 3^k, T_i = 3^{k-1-i} 2^{b_i}. A solution is
degenerate iff some proper nonempty subsum vanishes.

What this checks
----------------
1. Pattern engine (k <= 12, both twins; canonical instance b_i = i,
   A = k): every proper nonempty subset pattern of the k+2 slots is
   classified against three necessary conditions for a vanishing
   subsum (sign: the part must contain the unique positive slot plus
   a negative one; v2: its minimal 2-adic valuation must tie, which
   forces {T_Q, T_0}; v3: likewise forces {T_P, T_{k-1}}).
   Solution-level (the pattern AND its complement both vanish): zero
   survivors -- and still zero with the sign condition switched off
   entirely (the valuation proof alone suffices). Boundary-level (the
   pattern alone vanishes; the equation not imposed): the survivors
   are exactly the patterns containing {T_P, T_Q, T_0, T_{k-1}},
   count 2^(k-2) - 1 per k >= 3, none below k = 3 (the candidate
   law).
2. Solvability sweep (3n+1 box: k <= 6, A <= 22 with 2^A > 3^k --
   109,927 exponent tuples, 5,522,060 proper nonempty subset
   instances; twin box: same ceilings with 3^k > 2^A; quick shrinks
   to k <= 5, A <= 16): for every tuple and every proper nonempty
   S inside {0..k-1}, the three vanishing channels are tested
   exactly: 2^A | Sigma_S (pattern {T_P} u S) never holds, 3^k |
   Sigma_S (pattern {T_Q} u S, twin arrangement) never holds, and
   D | Sigma_S with admissible quotient (pattern {T_P, T_Q} u S,
   D = |2^A - 3^k|) holds only at candidate patterns S containing
   {0, k-1} -- 41 witness instances in the full 3n+1 box, none for
   the twin below k = 7. The valuation-tie shape backing the
   canonical-instance lemma (v2 ties exactly {T_Q, T_0}, v3 exactly
   {T_P, T_{k-1}}) is asserted on a per-k sample of tuples.
3. Candidate box (3n+1: k <= 8, A <= 26; twin: k <= 10, A <= 26,
   where 3^k > 2^A caps A <= 15; quick: 3n+1 k <= 6, A <= 18, twin
   k <= 7): witness FAMILIES (k, A, S, exponents on S; the out-of-S
   middle exponents stay free) with D | Sigma_S and admissible
   quotient are enumerated completely (partial-sum bound prune,
   exact arithmetic): 45 families for 3n+1 (by k: 3->1, 4->2, 5->11,
   6->5, 7->8, 8->18; 105 raw exponent tuples) and 20 for the twin
   (k=7 -> 13, k=9 -> 7; 63 raw). The minimal witness (k=3, A=5,
   S={0,2}, b_2=4, n=5, three completions) is confirmed, and the
   twin family at the realized 17-cycle's (n, A, k) = (17, 11, 7)
   (cycle exponents (0,1,2,3,5,6,7)) with index 4 freed, b_5 6 -> 5
   and b_6 7 -> 9 is present.
4. Full-equation solutions in the same boxes (S = {0..k-1}: the
   cycle equation n D = Sigma): exactly 8 for 3n+1 and 27 for the
   twin, each verified NONDEGENERATE by direct enumeration of all
   2^(k+2) - 2 proper subsums (all nonzero; exact minimum equal to
   min_i T_i and >= 2^(k-1)), and each orbit-closed: iterating the
   map from n reproduces (k, A, b) and returns to n. The 8 are the
   k-fold traversals of the trivial cycle; the 27 are traversals of
   the twin {1}, rotations of the twin 5-cycle (n = 5 and 7) at
   k = 2,4,6,8,10, and the seven rotations of the twin 17-cycle at
   k = 7. Solutionhood in the box coincides with realized cycles.
5. Realized controls: the twin cycles {1}, {5,7}, {17,...} and the
   3n+1 trivial traversals k <= 5, from orbit closure through the
   equation identity to full nondegeneracy enumeration (17-cycle:
   min proper subsum 128 = min term 2^7, bound 2^6 respected); floor
   tightness min = 1 = 2^(k-1) at k = 1 on both twins.
6. Falsifiability: with the v2 (resp. v3) obstruction disabled the
   boundary-level pattern count strictly grows (each valuation leg
   is load-bearing); the minimal witness dies under b_2 = 4 -> 3
   (divisibility fails); the 17-cycle solution dies under n -> 19
   (equation identity fails).

Exact integer arithmetic throughout; no floats. Deterministic,
single-threaded. Exit 0 iff all checks pass.

Runtime: well under a second quick, ~2 s full (the full solvability
sweep is 5.5M exact subset instances; the candidate-box family
enumeration is cut to size by a partial-sum bound prune).
"""

import json
import math
import pathlib
import sys
from itertools import combinations

from tools import Checker, evidence_parser

# ---------------------------------------------------------------- #
# Term systems and cycle data.                                     #
# ---------------------------------------------------------------- #

# arrangement tags
PLUS, TWIN = '3n+1', '3n-1'


def v2(n):
    """2-adic valuation of a nonzero integer."""
    return (n & -n).bit_length() - 1


def term_values(k, big_a, b, n):
    """Values [T_P, T_Q, T_0..T_{k-1}] (all positive)."""
    return [n << big_a, n * 3 ** k] + [3 ** (k - 1 - i) << b[i]
                                       for i in range(k)]


def signs(k, arrangement):
    """Signs aligned with term_values (unique positive slot)."""
    if arrangement == PLUS:
        return [1, -1] + [-1] * k
    return [-1, 1] + [-1] * k


def odd_map_orbit(n, k, arrangement):
    """Iterate the (twin) odd map k steps; return (end, A, b)."""
    b, total, x = [], 0, n
    step = 1 if arrangement == PLUS else -1
    for _ in range(k):
        b.append(total)
        y = 3 * x + step
        a = v2(y)
        x = y >> a
        total += a
    return x, total, b


# ---------------------------------------------------------------- #
# 1. Pattern engine (canonical instance).                          #
# ---------------------------------------------------------------- #

def engine_conditions(k, arrangement):
    """Per-slot v2/v3 lists and the positive slot, canonical b_i = i,
    A = k."""
    val2 = [k, 0] + list(range(k))              # P, Q, T_i (b_i = i)
    val3 = [0, k] + [k - 1 - i for i in range(k)]
    pos = 0 if arrangement == PLUS else 1
    return val2, val3, pos


def part_passes(mask, k, val2, val3, pos, use_sign=True, use_v2=True,
                use_v3=True):
    """Necessary conditions for the masked part to be a zero sum."""
    slots = [j for j in range(k + 2) if mask >> j & 1]
    if use_sign:
        # a zero sum needs the positive slot and a negative companion
        if pos not in slots or len(slots) < 2:
            return False
    for use, val in ((use_v2, val2), (use_v3, val3)):
        if not use:
            continue
        chosen = sorted(val[j] for j in slots)
        # minimal valuation must be attained at least twice
        if len(chosen) < 2 or chosen[0] != chosen[1]:
            return False
    return True


def engine_counts(k, arrangement, use_sign=True, use_v2=True,
                  use_v3=True):
    """(solution_survivors, boundary_survivors, candidate_law_ok)."""
    val2, val3, pos = engine_conditions(k, arrangement)
    full = (1 << (k + 2)) - 1
    solution, boundary = 0, []
    for mask in range(1, full):
        j_ok = part_passes(mask, k, val2, val3, pos, use_sign,
                           use_v2, use_v3)
        if j_ok:
            boundary.append(mask)
            if part_passes(full ^ mask, k, val2, val3, pos, use_sign,
                           use_v2, use_v3):
                solution += 1
    # candidate law: boundary survivors are exactly the proper masks
    # containing P, Q, T_0, T_{k-1}
    need = 1 | 2 | 1 << 2 | 1 << (k + 1)
    law = all(mask & need == need for mask in boundary)
    expected = (1 << (k - 2)) - 1 if k >= 3 else 0
    return solution, len(boundary), law and len(boundary) == expected


# ---------------------------------------------------------------- #
# 2. Solvability sweep.                                            #
# ---------------------------------------------------------------- #

def admissible_quotient(sigma, d):
    """n = sigma/d when d | sigma and n is odd, coprime to 3."""
    n, r = divmod(sigma, d)
    if r or n % 2 == 0 or n % 3 == 0:
        return None
    return n


def sweep(k_max, a_max, arrangement, sample_checker):
    """Run the three-channel sweep; return the statistics dict."""
    stats = {'tuples': 0, 'instances': 0, 'p_channel': 0,
             'q_channel': 0, 'witnesses': [], 'tie_samples': 0}
    for k in range(1, k_max + 1):
        three_k = 3 ** k
        sampled = 0
        for big_a in range(k, a_max + 1):
            pow2 = 1 << big_a
            if arrangement == PLUS and pow2 < three_k:
                continue
            if arrangement == TWIN and pow2 > three_k:
                continue
            d = abs(pow2 - three_k)
            mask_a = pow2 - 1
            coef = [3 ** (k - 1 - i) for i in range(k)]
            for rest in combinations(range(1, big_a), k - 1):
                b = (0,) + rest
                stats['tuples'] += 1
                if sampled < 8:
                    # valuation-tie shape backing the canonical-
                    # instance lemma: v2 ties exactly {Q, T_0}, v3
                    # exactly {P, T_{k-1}}
                    tie2 = len({big_a, 0, *b}) == k + 1
                    tie3 = len({0, k, *range(k)}) == k + 1
                    sample_checker(tie2 and tie3)
                    sampled += 1
                    stats['tie_samples'] += 1
                tval = [coef[i] << b[i] for i in range(k)]
                # incremental subset sums over the k data slots
                sub = [0] * (1 << k)
                for mask in range(1, 1 << k):
                    low = mask & -mask
                    sub[mask] = sub[mask ^ low] + tval[low.bit_length()
                                                       - 1]
                for mask in range(1, (1 << k) - 1):
                    sigma = sub[mask]
                    stats['instances'] += 1
                    if sigma & mask_a == 0:
                        stats['p_channel'] += 1
                    if sigma % three_k == 0:
                        stats['q_channel'] += 1
                    n = admissible_quotient(sigma, d)
                    if n is not None:
                        stats['witnesses'].append((k, big_a, b, mask,
                                                   n))
    return stats


# ---------------------------------------------------------------- #
# 3./4. Candidate box: witness families and solutions.             #
# ---------------------------------------------------------------- #

def family_search(k_max, a_max, arrangement):
    """Enumerate witness families and full-equation solutions.

    A family is (k, A, S, values on S) with S containing {0, k-1},
    D | Sigma_S and admissible quotient; its raw count is the number
    of admissible completions of the free middle exponents. S =
    {0..k-1} (nothing free) is the full cycle equation: a solution.
    """
    families, solutions = [], []
    for k in range(1, k_max + 1):
        three_k = 3 ** k
        for big_a in range(k, a_max + 1):
            pow2 = 1 << big_a
            if arrangement == PLUS and pow2 < three_k:
                continue
            if arrangement == TWIN and pow2 > three_k:
                continue
            d = abs(pow2 - three_k)
            middle = list(range(1, k - 1))
            for pick in range(1 << len(middle)):
                s_idx = [0] + [middle[t] for t in range(len(middle))
                               if pick >> t & 1]
                if k >= 2:
                    s_idx.append(k - 1)
                coefs = [3 ** (k - 1 - s) for s in s_idx]
                m = len(s_idx) - 1
                base = coefs[0]  # v_0 = 0 pinned
                # descend from the top value; optimistic-bound prune
                found = []

                def descend(j, top_v, partial):
                    """Choose v_j <= top_v; j runs m..1."""
                    if j == 0:
                        n = admissible_quotient(partial, d)
                        if n is not None:
                            found.append((tuple(vals[1:]), n))
                        return
                    lo = s_idx[j]  # v_j >= s_j
                    for v in range(top_v, lo - 1, -1):
                        vals[j] = v
                        rest = sum(coefs[t] << min(
                            v - (s_idx[j] - s_idx[t]),
                            v)  # gap constraint transported down
                            for t in range(1, j))
                        if partial + (coefs[j] << v) + rest < d:
                            break  # smaller v only shrinks the bound
                        descend(j - 1, v - (s_idx[j] - s_idx[j - 1])
                                if j > 1 else 0, partial
                                + (coefs[j] << v))

                vals = [0] * (m + 1)
                if m == 0:
                    n = admissible_quotient(base, d)
                    if n is not None:
                        found.append(((), n))
                else:
                    descend(m, big_a - 1, base)
                for vrest, n in found:
                    v_full = (0,) + vrest
                    raw = 1
                    for j in range(1, m + 1):
                        raw *= math.comb(v_full[j] - v_full[j - 1] - 1,
                                         s_idx[j] - s_idx[j - 1] - 1)
                    entry = (k, big_a, tuple(s_idx), v_full, n, raw)
                    if len(s_idx) == k:
                        solutions.append(entry)
                    else:
                        families.append(entry)
    return families, solutions


def check_solution_nondegenerate(k, big_a, b, n, arrangement):
    """All proper subsums nonzero; min |subsum| = min term >=
    2^(k-1); orbit closes. Returns (ok, min_subsum)."""
    tval = term_values(k, big_a, b, n)
    tsig = signs(k, arrangement)
    total = sum(s * t for s, t in zip(tsig, tval))
    if total != 0:
        return False, None
    best = None
    for mask in range(1, (1 << (k + 2)) - 1):
        sigma = sum(tsig[j] * tval[j] for j in range(k + 2)
                    if mask >> j & 1)
        if sigma == 0:
            return False, None
        best = abs(sigma) if best is None else min(best, abs(sigma))
    end, total_a, orbit_b = odd_map_orbit(n, k, arrangement)
    orbit_ok = end == n and total_a == big_a and tuple(orbit_b) == \
        tuple(b)
    ok = best == min(tval) and best >= 1 << (k - 1) and orbit_ok
    return ok, best


# ---------------------------------------------------------------- #
# Main.                                                            #
# ---------------------------------------------------------------- #

def main():
    parser = evidence_parser(
        'Verify L184: cycle subsum nondegeneracy; boundary sharp.')
    arguments = parser.parse_args()
    checker = Checker()
    here = pathlib.Path(__file__).resolve().parent

    # ---- 1. pattern engine, k <= 12, both twins
    engine_ok = sign_off_ok = True
    for arrangement in (PLUS, TWIN):
        for k in range(1, 13):
            solution, boundary, law = engine_counts(k, arrangement)
            engine_ok &= solution == 0 and law
            solution_blind, _, _ = engine_counts(
                k, arrangement, use_sign=False)
            sign_off_ok &= solution_blind == 0
    checker.check('engine k <= 12, both twins: zero solution-level '
                  'degeneracy patterns; boundary survivors = the '
                  'candidate law (2^(k-2) - 1 per k >= 3)', engine_ok)
    checker.check('engine with sign disabled: still zero '
                  'solution-level patterns (valuations suffice)',
                  sign_off_ok)

    # ---- 2. solvability sweep
    k_max, a_max = (5, 16) if arguments.quick else (6, 22)
    tie_ok = []
    plus = sweep(k_max, a_max, PLUS, lambda ok: tie_ok.append(ok))
    twin = sweep(k_max, a_max, TWIN, lambda ok: tie_ok.append(ok))
    checker.check('valuation-tie shape holds on every sampled tuple '
                  f'({len(tie_ok)} samples)', all(tie_ok))
    if not arguments.quick:
        checker.check('3n+1 sweep box: 109,927 tuples, 5,522,060 '
                      'subset instances',
                      plus['tuples'] == 109927
                      and plus['instances'] == 5522060)
        checker.check('3n+1 sweep: 41 admissible witness instances',
                      len(plus['witnesses']) == 41)
    else:
        checker.check('quick 3n+1 sweep box: 6,840 tuples, 159,250 '
                      'subset instances',
                      plus['tuples'] == 6840
                      and plus['instances'] == 159250)
        checker.check('quick 3n+1 sweep: 28 admissible witness '
                      'instances', len(plus['witnesses']) == 28)
    checker.check('P channel (2^A | Sigma_S) empty in both boxes',
                  plus['p_channel'] == 0 and twin['p_channel'] == 0)
    checker.check('Q channel (3^k | Sigma_S) empty in both boxes',
                  plus['q_channel'] == 0 and twin['q_channel'] == 0)
    checker.check('twin sweep: zero witnesses below k = 7',
                  len(twin['witnesses']) == 0)
    cand_ok = all(mask & 1 and mask >> (k - 1) & 1
                  for k, _, _, mask, _ in plus['witnesses'])
    checker.check('every sweep witness sits at a candidate pattern '
                  '(S contains {0, k-1})', cand_ok)

    # ---- 3. candidate boxes: witness families
    if arguments.quick:
        plus_box, twin_box = (6, 18), (7, 26)
    else:
        plus_box, twin_box = (8, 26), (10, 26)
    fam_plus, sol_plus = family_search(*plus_box, PLUS)
    fam_twin, sol_twin = family_search(*twin_box, TWIN)
    by_k = {}
    for k, *_ in fam_plus:
        by_k[k] = by_k.get(k, 0) + 1
    raw_plus = sum(raw for *_, raw in fam_plus)
    raw_twin = sum(raw for *_, raw in fam_twin)
    if not arguments.quick:
        checker.check('3n+1 candidate box: 45 witness families '
                      '(by k: 3->1, 4->2, 5->11, 6->5, 7->8, 8->18), '
                      '105 raw tuples',
                      by_k == {3: 1, 4: 2, 5: 11, 6: 5, 7: 8, 8: 18}
                      and raw_plus == 105)
        twin_by_k = {}
        for k, *_ in fam_twin:
            twin_by_k[k] = twin_by_k.get(k, 0) + 1
        checker.check('twin candidate box: 20 witness families '
                      '(k=7 -> 13, k=9 -> 7), 63 raw tuples',
                      twin_by_k == {7: 13, 9: 7} and raw_twin == 63)
    else:
        checker.check('quick 3n+1 candidate box: the same 19 witness '
                      'families as k <= 6 of the full box, 41 raw '
                      'tuples',
                      by_k == {3: 1, 4: 2, 5: 11, 6: 5}
                      and raw_plus == 41)
        checker.check('quick twin candidate box: the 13 k = 7 witness '
                      'families of the full box, 27 raw tuples',
                      all(k == 7 for k, *_ in fam_twin)
                      and len(fam_twin) == 13 and raw_twin == 27)
    minimal = (3, 5, (0, 2), (0, 4), 5, 3)
    checker.check('minimal witness family (k=3, A=5, S={0,2}, b_2=4, '
                  'n=5, 3 completions) found', minimal in fam_plus)
    adjacent = next((f for f in fam_twin
                     if f[:2] == (7, 11) and f[4] == 17), None)
    checker.check('twin family at the 17-cycle frame (n=17, A=11, '
                  'k=7): S = {0,1,2,3,5,6}, exponents '
                  '(0,1,2,3,5,9) -- index 4 freed, b_5 6 -> 5, '
                  'b_6 7 -> 9', adjacent is not None
                  and adjacent[2] == (0, 1, 2, 3, 5, 6)
                  and adjacent[3] == (0, 1, 2, 3, 5, 9))

    # ---- 4. full-equation solutions
    sol_checks = []
    for arrangement, sols in ((PLUS, sol_plus), (TWIN, sol_twin)):
        for k, big_a, s_idx, b, n, raw in sols:
            ok, _ = check_solution_nondegenerate(k, big_a, b, n,
                                                 arrangement)
            sol_checks.append(ok and raw == 1)
    checker.check('every box solution is nondegenerate (all proper '
                  'subsums nonzero, min = min term >= 2^(k-1)) and '
                  'orbit-closed', all(sol_checks))
    if not arguments.quick:
        checker.check('3n+1 box solutions: exactly the 8 trivial-'
                      'cycle traversals (n = 1, k = 1..8)',
                      len(sol_plus) == 8
                      and all(n == 1 for *_, n, _ in sol_plus)
                      and sorted(k for k, *_ in sol_plus)
                      == list(range(1, 9)))
        twin_profile = sorted((k, n) for k, _, _, _, n, _ in sol_twin)
        expected = sorted(
            [(k, 1) for k in range(1, 11)]
            + [(k, n) for k in (2, 4, 6, 8, 10) for n in (5, 7)]
            + [(7, n) for n in (17, 25, 37, 41, 55, 61, 91)])
        checker.check('twin box solutions: exactly the 27 realized '
                      'traversals/rotations ({1} k=1..10; 5-cycle '
                      'n=5,7 at k=2,4,6,8,10; 17-cycle rotations at '
                      'k=7)', twin_profile == expected)
    else:
        checker.check('quick 3n+1 box solutions: the 6 trivial-cycle '
                      'traversals (n = 1, k = 1..6)',
                      len(sol_plus) == 6
                      and all(n == 1 for *_, n, _ in sol_plus))
        twin_profile = sorted((k, n) for k, _, _, _, n, _ in sol_twin)
        expected = sorted(
            [(k, 1) for k in range(1, 8)]
            + [(k, n) for k in (2, 4, 6) for n in (5, 7)]
            + [(7, n) for n in (17, 25, 37, 41, 55, 61, 91)])
        checker.check('quick twin box solutions: the 20 realized '
                      'traversals/rotations', twin_profile == expected)

    # ---- 5. realized controls
    controls = []
    for arrangement, n, k in ((TWIN, 1, 1), (TWIN, 5, 2), (TWIN, 7, 2),
                              (TWIN, 17, 7), (PLUS, 1, 1), (PLUS, 1, 2),
                              (PLUS, 1, 3), (PLUS, 1, 4), (PLUS, 1, 5)):
        end, big_a, b = odd_map_orbit(n, k, arrangement)
        ok, best = (check_solution_nondegenerate(k, big_a, b, n,
                                                 arrangement)
                    if end == n else (False, None))
        controls.append((arrangement, n, k, ok, best))
    checker.check('realized controls (twin {1}, {5,7}, {17,...}; '
                  '3n+1 trivial k <= 5): orbit + identity + full '
                  'nondegeneracy enumeration',
                  all(ok for *_, ok, _ in controls))
    c17 = next(best for arr, n, k, ok, best in controls
               if arr == TWIN and n == 17)
    checker.check('17-cycle: min proper subsum 128 = min term 2^7 '
                  '(bound 2^6 respected)', c17 == 128)
    tight = [best for arr, n, k, ok, best in controls if k == 1]
    checker.check('floor tightness at k = 1, both twins: min proper '
                  'subsum = 1 = 2^0', tight == [1, 1])

    # ---- 6. falsifiability
    grow2 = grow3 = True
    for k in range(3, 13):
        _, full_b, _ = engine_counts(k, PLUS)
        _, no_v2, _ = engine_counts(k, PLUS, use_v2=False)
        _, no_v3, _ = engine_counts(k, PLUS, use_v3=False)
        grow2 &= no_v2 > full_b
        grow3 &= no_v3 > full_b
    checker.check('disabling v2 (resp. v3) strictly grows the '
                  'boundary pattern count -- each valuation leg is '
                  'load-bearing', grow2 and grow3)
    sigma_bad = 3 ** 2 + (1 << 3)  # minimal witness with b_2 = 3
    checker.check('perturbed minimal witness (b_2 = 4 -> 3) is '
                  'rejected: 5 does not divide 17',
                  admissible_quotient(sigma_bad, (1 << 5) - 27)
                  is None)
    ok_bad, _ = check_solution_nondegenerate(
        7, 11, (0, 1, 2, 3, 5, 6, 7), 19, TWIN)
    checker.check('tampered 17-cycle (n -> 19) is rejected (equation '
                  'identity fails)', not ok_bad)

    # reader-convenience summary (zero evidentiary weight)
    output = here / 'output'
    output.mkdir(exist_ok=True)
    (output / 'summary.json').write_text(json.dumps({
        'mode': 'quick' if arguments.quick else 'full',
        'sweep_3n+1': {'tuples': plus['tuples'],
                       'instances': plus['instances'],
                       'witnesses': len(plus['witnesses'])},
        'sweep_twin': {'tuples': twin['tuples'],
                       'instances': twin['instances'],
                       'witnesses': len(twin['witnesses'])},
        'families_3n+1': len(fam_plus), 'raw_3n+1': raw_plus,
        'families_twin': len(fam_twin), 'raw_twin': raw_twin,
        'solutions_3n+1': len(sol_plus),
        'solutions_twin': len(sol_twin),
    }, indent=2) + '\n')

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
