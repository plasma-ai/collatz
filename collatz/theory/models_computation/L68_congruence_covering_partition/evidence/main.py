#!/usr/bin/env python3
"""Evidence for L68 (congruence-covering partition and ND_k layer).

What this checks
----------------
1. Enumeration with exact orbit data: per rig (3,+1), (3,-1), (5,+1),
   alive classes expand level-by-level to k <= 22 / 12 / 12 (full;
   12 / 10 / 10 quick), and every affine sibling instance
   T^j(c + 2^j) = T^j(c) + m^{a_j} with representative <= 2^14
   (quick 2^10) is asserted against direct T-orbit simulation.
2. Survivor counts (P4 anchors): N3(k) equals the recorded table for
   k <= 18 and 14990 / 27328 / 46611 / 93222 at k = 19..22; N5(k)
   matches its recorded prefix (k <= 12); (3,-1) layer-1 NUMERICS --
   first-dip vector, survivor counts, |ND_k|min -- are IDENTICAL to
   (3,+1) per k <= 12 (DC1), while the partitions DIFFER as set
   systems (DC2): the definitional first-dip-level classification
   disagrees on exactly 2 / 4 / 2048 residues at k = 2 / 3 / 12
   (witness: the residue 1 first-dips at level 2 under (3,+1) and
   never dips through k = 12 under (3,-1)), and ND_2 = {'11'} vs
   {'10'} already as languages.
3. Beatty staircase (P3): the levels j <= k with a nonempty first-dip
   set are exactly {j : exists a >= 0 with 2^(j-1) <= m^a < 2^j}.
4. Partition arithmetic (P2): sum_j g(j) 2^(k-j) + N(k) = 2^k exactly,
   at every level k, per rig.
5. ND_k automata (P1): minimal complete-DFA sizes by suffix-language
   hash-consing equal 3, 4, 5, 7, 10, 11, 15, 24, 25, 39, 40, 74,
   111, 112, 220, 322, 323, 582, 583, 1117, 1581, 1582 (m = 3,
   k = 1..22); exhaustive language check per rig for k <= 10 (quick
   8): membership in alive_k agrees with the definitional per-class
   drift oracle on ALL 2^k residues; at k = 6 an explicit DFA of the
   trie is Moore-minimized (generic machinery, complete-DFA/dead-sink
   convention) and its size and exact path counts at lengths k-1, k,
   k+1 (0 / N(k) / 0) cross-check the hash-consing.
6. Lattice DP (P4): an independent DP over (level, odd-step count) --
   no orbit values, no residue enumeration -- reproduces N(k) and
   g(j) exactly at every enumerated level, per rig; for m = 3 it runs
   to k = 40 (full) and pins N3(40) = 6,402,835,000 and the k = 40
   partition identity N(k) = 2^k - sum g(j) 2^(k-j).
7. Layer 2, sign-consuming (Q1/Q2): two b = +1 sweeps (m = 3 to
   k <= 18, m = 5 to 12; quick 10). (a) ALL classes mod 2^j with
   exact (a_j, rho_j): rho >= 0 always, no finite pieces exist, and
   the folded COVERAGE threshold (min over dip levels) is <= 1 with
   max exactly 1. (b) The statement's own predicate, per FIRST-DIP
   class at its first-dip level: lo(c) <= 1 with max exactly 1, the
   attainers being exactly the classes whose representative is a
   T^j fixed point ((1, 0) and (2, 1) for m = 3; (1, 0), (5, 1) and
   the two 5x+1-cycle classes (7, 17), (7, 13) for m = 5), and the
   sweep's class count equals sum g(j). For (3,-1) to k <= 12
   (quick 10) ray covering fails on finite pieces, on positive
   members: a piece entry is a (level, class) pair with d < 0,
   rho_j < 0 and a member of the class in [1, U]; exactly 48
   level-(j <= 12) piece entries (22 at j <= 10; per level 3:1,
   4:1, 5:1, 6:3, 7:3, 8:3, 9:5, 10:5, 11:18, 12:8), the first at
   level 3, class 2 mod 8, U = 9, beside 1,755 (401) pairs with
   U >= 1 and 1,767 (411) with the bare sign conditions; none of
   the entries lies in a class never-dipped through its level; a
   member-side sweep by direct orbit simulation of every n < 2^16
   (quick 2^14), which uses no affine data, finds exactly the same
   (level, class) pairs, and every such member is ray-covered at
   some drift-dip level <= 12.
8. Mutation falsifiability: (a) corrupting the drift condition to
   2^j > 2 m^{a_j} MUST break the survivor-count table; (b) deleting
   one alive leaf class MUST be caught by the exhaustive language
   check -- proving the checks can detect a false artifact.

Exact integer arithmetic only. Deterministic (no sampling). Built on
the shared ``tools`` harness; claim-local machinery in util/ndk.py,
generic automata in util/dfa.py. Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.6 s (default = full).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tools import Checker, evidence_parser, t_step
from util import dfa as dfa_module
from util.ndk import (class_dips, classify_residue, count_words, expand,
                      explicit_dfa, firstdip_lo, lattice_dp, layer2_sweep,
                      minimal_sizes, piece_members)

RIGS = ((3, 1), (3, -1), (5, 1))
N3_RECORDED = (1, 1, 2, 3, 4, 8, 13, 19, 38, 64, 128, 226, 367, 734,
               1295, 2114, 4228, 7495, 14990, 27328, 46611, 93222)
N3_40 = 6402835000
N5_RECORDED = (1, 2, 3, 6, 10, 20, 35, 70, 140, 266, 532, 1008)
ND3_MIN = (3, 4, 5, 7, 10, 11, 15, 24, 25, 39, 40, 74, 111, 112, 220,
           322, 323, 582, 583, 1117, 1581, 1582)
STAIRCASE = {3: {1, 2, 4, 5, 7, 8, 10, 12, 13, 15, 16, 18, 20, 21},
             5: {1, 3, 5, 7, 10, 12}}
# (3,-1) piece inventory at k <= K: piece entries (pairs with d < 0,
# rho < 0 and a member of the class in [1, U]), pairs with U >= 1 (a
# nonempty interval that need not meet the class), pairs with the bare
# sign conditions d < 0, rho < 0
PIECES_3M1 = {10: (22, 401, 411), 12: (48, 1755, 1767)}
PIECES_PER_LEVEL_3M1 = {3: 1, 4: 1, 5: 1, 6: 3, 7: 3, 8: 3, 9: 5, 10: 5,
                        11: 18, 12: 8}
FIRST_PIECE_3M1 = (3, 2, 9)
# lo = 1 attainers of the per-level first-dip sweep: exactly the
# first-dip classes whose representative is a T^j fixed point
# (T^j(c) = c; lo >= 1 iff T^j(c) >= c via c d - rho = 2^j (c - T^j(c)))
LO_ATTAINERS = {3: ((1, 0), (2, 1)),
                5: ((1, 0), (5, 1), (7, 17), (7, 13))}
# set-level partition diff (3,+1) vs (3,-1): residues mod 2^k whose
# definitional first-dip level differs between the b signs
PARTITION_DIFF = {2: 2, 3: 4, 12: 2048}


def rig_tag(m, b):
    return f'({m},{b:+d})'


def staircase(m, K):
    levels = set()
    a = 0
    while m ** a < (1 << K):
        j = (m ** a).bit_length()
        if j <= K:
            levels.add(j)
        a += 1
    return levels


def check_rig(checker, m, b, K, spot_limit, oracle_k):
    tag = rig_tag(m, b)
    alive, g, spot = expand(m, b, K, spot_limit)
    counts = [len(alive[k]) for k in range(1, K + 1)]

    bad = 0
    for rep, j, claimed in spot:
        n = rep
        for _ in range(j):
            n = t_step(n, m=m, b=b)
        if n != claimed:
            bad += 1
    checker.check(f'{tag}: affine sibling identity = direct orbit, '
                  f'{len(spot)} instances, rep <= {spot_limit}',
                  bad == 0, f'{bad} mismatches')

    recorded = N3_RECORDED if m == 3 else N5_RECORDED
    expected = recorded[:K]
    checker.check(f'{tag}: survivor counts N(k) match recorded, '
                  f'k <= {len(expected)}',
                  tuple(counts[:len(expected)]) == expected,
                  f'{counts[:len(expected)]} != {expected}')

    firstdip_levels = {j for j in range(1, K + 1) if g[j] > 0}
    checker.check(f'{tag}: first-dip levels = Beatty staircase, '
                  f'k <= {K}',
                  firstdip_levels == staircase(m, K),
                  f'{sorted(firstdip_levels)} != {sorted(staircase(m, K))}')

    partition_ok = all(
        sum(g[j] << (k - j) for j in range(1, k + 1)) + len(alive[k])
        == 1 << k for k in range(1, K + 1))
    checker.check(f'{tag}: partition arithmetic '
                  f'sum g(j) 2^(k-j) + N(k) = 2^k, k <= {K}',
                  partition_ok, 'covering/disjointness sum failed')

    sizes = minimal_sizes(alive, K)
    if m == 3:
        checker.check(f'{tag}: |ND_k|min sequence matches recorded, '
                      f'k <= {K}',
                      tuple(sizes) == ND3_MIN[:K],
                      f'{sizes} != {ND3_MIN[:K]}')

    oracle_bad = 0
    for k in (oracle_k,):
        for c in range(1 << k):
            if (c in alive[k]) == class_dips(c, k, m, b):
                oracle_bad += 1
    checker.check(f'{tag}: alive_k = definitional drift oracle on all '
                  f'2^{oracle_k} residues',
                  oracle_bad == 0, f'{oracle_bad} mismatches')

    k6 = min(6, K)
    machine = explicit_dfa(alive, k6, dfa_module)
    moore = dfa_module.n_states(dfa_module.minimize(machine))
    checker.check(f'{tag}: Moore minimization = hash-consed size at '
                  f'k = {k6}',
                  moore == sizes[k6 - 1], f'{moore} != {sizes[k6 - 1]}')
    path_counts = tuple(count_words(machine, length, dfa_module)
                        for length in (k6 - 1, k6, k6 + 1))
    checker.check(f'{tag}: path counts at lengths {k6}-1/{k6}/{k6}+1 '
                  f'= 0/N({k6})/0',
                  path_counts == (0, len(alive[k6]), 0),
                  f'{path_counts}')

    dp_K = 40 if (m == 3 and K > 12) else K
    N_dp, g_dp = lattice_dp(m, dp_K)
    checker.check(f'{tag}: lattice DP N(k), g(j) = enumeration, '
                  f'k <= {K}',
                  N_dp[1:K + 1] == counts and g_dp[:K + 1] == g[:K + 1],
                  'independent DP disagrees with enumeration')
    if dp_K == 40:
        identity = (1 << 40) - sum(g_dp[j] << (40 - j)
                                   for j in range(1, 41))
        checker.check(f'{tag}: DP N3(40) = {N3_40} and k = 40 '
                      f'partition identity',
                      N_dp[40] == N3_40 and identity == N3_40,
                      f'{N_dp[40]}, {identity}')

    return alive, g, counts, sizes


def check_layer2(checker, m, b, K, member_limit):
    tag = rig_tag(m, b)
    max_lo, entries, interval, bare, alive_entries, rho_neg = layer2_sweep(
        m, b, K)
    if b > 0:
        checker.check(f'{tag}: layer 2 rays only -- rho >= 0, zero '
                      f'pieces, max folded COVERAGE threshold = 1, '
                      f'k <= {K}',
                      (not rho_neg) and not entries and bare == 0
                      and max_lo == 1,
                      f'rho_neg={rho_neg} entries={len(entries)} '
                      f'bare={bare} lo={max_lo}')
        fd_lo, attainers, total, fd_rho_neg = firstdip_lo(m, b, K)
        expected = tuple(x for x in LO_ATTAINERS[m] if x[0] <= K)
        checker.check(f'{tag}: per-level first-dip lo(c) <= 1, max '
                      f'exactly 1, attainers = T^j fixed-point '
                      f'classes {expected}, rho >= 0, k <= {K}',
                      fd_lo == 1 and tuple(attainers) == expected
                      and not fd_rho_neg,
                      f'lo={fd_lo} attainers={attainers[:8]} '
                      f'rho_neg={fd_rho_neg}')
        return total
    else:
        n_entries, n_interval, n_bare = PIECES_3M1[K]
        per_level = {}
        for (j, _, _) in entries:
            per_level[j] = per_level.get(j, 0) + 1
        expected_levels = {j: n for j, n in PIECES_PER_LEVEL_3M1.items()
                           if j <= K}
        checker.check(f'{tag}: layer 2 ray covering fails on exactly '
                      f'{n_entries} piece entries at k <= {K} (d < 0, '
                      f'rho < 0, a member of the class in [1, U]), per '
                      f'level {expected_levels}, first at level 3, '
                      f'class 2 mod 8, U = 9',
                      len(entries) == n_entries
                      and per_level == expected_levels
                      and entries[:1] == [FIRST_PIECE_3M1],
                      f'entries={len(entries)} per_level={per_level} '
                      f'first={entries[:1]}')
        checker.check(f'{tag}: comparison counts -- {n_interval} pairs '
                      f'with U >= 1 and {n_bare} with the bare sign '
                      f'conditions d < 0, rho < 0, k <= {K}',
                      interval == n_interval and bare == n_bare,
                      f'interval={interval} bare={bare}')
        checker.check(f'{tag}: no piece entry lies in a class '
                      f'never-dipped through its level, k <= {K}',
                      alive_entries == 0,
                      f'{alive_entries} entries in never-dipped classes')
        bits = member_limit.bit_length() - 1
        pairs, uncovered, members = piece_members(m, b, K, member_limit)
        checker.check(f'{tag}: member-side sweep of every n < 2^{bits} '
                      f'by direct orbit finds exactly the piece entries '
                      f'as off-ray dipping (level, class) pairs',
                      pairs == {(j, c) for (j, c, _) in entries},
                      f'{len(pairs)} pairs vs {len(entries)} entries')
        checker.check(f'{tag}: every off-ray dipping member n < 2^{bits} '
                      f'is ray-covered at some drift-dip level <= {K}',
                      members > 0 and uncovered == 0,
                      f'members={members} uncovered={uncovered}')


def check_mutations(checker, m, b, alive, oracle_k):
    tag = rig_tag(m, b)
    K = 8
    mutated, _, _ = expand(m, b, K, 0, mutate_dip=True)
    diff = [k for k in range(1, K + 1)
            if len(mutated[k]) != N3_RECORDED[k - 1]]
    checker.check(f'{tag}: corrupted drift condition is caught '
                  f'(k <= {K})',
                  len(diff) > 0, 'mutation went undetected')

    k = oracle_k
    corrupt = dict(alive[k])
    del corrupt[max(corrupt)]
    detected = sum(1 for c in range(1 << k)
                   if (c in corrupt) == class_dips(c, k, m, b))
    checker.check(f'{tag}: deleted alive leaf is caught by the '
                  f'language check (k = {k})',
                  detected > 0, 'mutation went undetected')


def main():
    arguments = evidence_parser('Verify L68: congruence-covering '
                                'partition, ND_k automata, and the '
                                'sign-consuming layer 2.').parse_args()
    checker = Checker()
    quick = arguments.quick
    horizons = {(3, 1): 12 if quick else 22,
                (3, -1): 10 if quick else 12,
                (5, 1): 10 if quick else 12}
    layer2_horizons = {(3, 1): 10 if quick else 18,
                       (3, -1): 10 if quick else 12,
                       (5, 1): 10 if quick else 12}
    spot_limit = 1 << 10 if quick else 1 << 14
    oracle_k = 8 if quick else 10
    member_limit = 1 << 14 if quick else 1 << 16

    results = {}
    for (m, b) in RIGS:
        results[(m, b)] = check_rig(checker, m, b, horizons[(m, b)],
                                    spot_limit, oracle_k)
        total = check_layer2(checker, m, b, layer2_horizons[(m, b)],
                             member_limit)
        if b > 0:
            K2 = layer2_horizons[(m, b)]
            g = results[(m, b)][1]
            checker.check(f'{rig_tag(m, b)}: first-dip sweep count = '
                          f'sum g(j), j <= {K2}',
                          total == sum(g[1:K2 + 1]),
                          f'{total} != {sum(g[1:K2 + 1])}')

    k_dc1 = min(horizons[(3, 1)], horizons[(3, -1)])
    plus, minus = results[(3, 1)], results[(3, -1)]
    checker.check(f'DC1: (3,+1)/(3,-1) layer-1 NUMERICS identical -- '
                  f'g, N, |ND_k|min, k <= {k_dc1}',
                  plus[1][:k_dc1 + 1] == minus[1][:k_dc1 + 1]
                  and plus[2][:k_dc1] == minus[2][:k_dc1]
                  and plus[3][:k_dc1] == minus[3][:k_dc1],
                  'layer-1 numerics differ between the b signs')

    diff_counts = {}
    for k in sorted(PARTITION_DIFF):
        diff_counts[k] = sum(
            1 for c in range(1 << k)
            if classify_residue(c, k, 3, 1) != classify_residue(c, k, 3, -1))
    checker.check('DC2: (3,+1)/(3,-1) partitions DIFFER as set systems '
                  '-- definitional first-dip-level diff counts '
                  f'{PARTITION_DIFF} at k = 2/3/12, witness the residue 1 '
                  '(level 2 under (3,+1) vs never-dipped through k = 12 '
                  'under (3,-1))',
                  diff_counts == PARTITION_DIFF
                  and classify_residue(1, 2, 3, 1) == 2
                  and classify_residue(1, 2, 3, -1) == 0
                  and classify_residue(1, 12, 3, -1) == 0,
                  f'{diff_counts}')
    alive2 = {b: sorted(expand(3, b, 2, 0)[0][2]) for b in (1, -1)}
    checker.check('DC2: ND_2 languages differ -- alive_2 = {3} vs {1} '
                  "(words '11' vs '10')",
                  alive2[1] == [3] and alive2[-1] == [1],
                  f'{alive2}')

    check_mutations(checker, 3, 1, results[(3, 1)][0], oracle_k)

    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
