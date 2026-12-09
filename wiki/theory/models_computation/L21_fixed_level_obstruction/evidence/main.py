#!/usr/bin/env python3
"""Evidence for L21 (fixed-level obstruction, exact).

What this checks
----------------
1. Survivor DP (_proof.md Step 1), recomputed from scratch: exact
   counts N3(k) with anchor values N3(20) = 27,328 and (full mode)
   N3(40) = 6,402,835,000, both with their exact 8-digit truncated
   fractions; nonemptiness at EVERY level in range, witness-first
   (the all-ones word passes 3^j > 2^j at every j); the cousin
   counts N5(20) / N5(40) from the same DP at multiplier 5.
2. Dip law (_proof.md Step 2), structurally: across every survivor
   state at every level in range, appending parity 1 NEVER dips
   (zero exceptions); realized first-dip levels equal
   {bit_length(3^a)} — the integer form of the Beatty set
   floor(a log2 3) + 1 — exactly, including j = 1; the dipping
   ones-count a is unique per level.
3. First-dip census: an independent survivor-tree DFS carrying
   exact (a, rho, residue) state reproduces the DP's per-level
   first-dip counts FD(j) = f_{j-1}(a_j) at every level j <= 10
   (quick) / j <= 16 (full).
4. Thresholds (_proof.md Step 3): for EVERY first-dip class in the
   DFS range, d_p = 2^j - 3^{a_p} > 0 and the members straddling
   N_p = floor(rho_p / d_p) + 1 behave exactly as the threshold
   form demands — the first member >= N_p descends at j
   (T^j(n) < n by the exact affine value), the last member < N_p
   does not; plus the n = 1 realization (class 1 mod 4, j = 2,
   d = 1, rho = 1, n d = rho exactly; chi(1) = 2, sigma(1)
   undefined).
5. Mutation falsifiability: (a) a DP whose survival test sits at
   the parent level (3^a > 2^{j-1}, a transcription slip) MUST
   desynchronize the N3(20) anchor;
   (b) a shifted dip law {bit_length(3^a) - 1} MUST disagree with
   the realized dip levels.

Exact integer arithmetic only. Deterministic (no sampling). Built
on the shared ``tools`` harness. Exit 0 iff all checks pass.

Runtime: ~0.07 s (--quick), ~0.1 s (default = full).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tools import (Checker, coefficient_stopping_time, evidence_parser,
                   prefix_affine, stopping_time)

# Anchors: (count, exact 8-digit truncated fraction numerator), i.e.
# count * 10^8 // 2^k.
N3_ANCHORS = {20: (27328, 2606201), 40: (6402835000, 582334)}
N5_ANCHORS = {20: (232912, 22212219), 40: (215787786144, 19625784)}


def survivor_dp(kmax, multiplier, level_shift=0):
    """Run the survivor DP to level kmax.

    Returns (tables, append1_dips, realized_dips): tables[j] maps
    ones-count a to the number of surviving length-j words f_j(a);
    append1_dips counts extensions by parity 1 that fail the level
    test (the dip law says zero for multiplier 3); realized_dips is
    the set of levels where some surviving word first dips by
    appending 0. level_shift=1 mutates the survival test to the
    parent level, m^a > 2^{j-1} -- a transcription slip (for the
    mutation leg).
    """
    tables = [{0: 1}]
    append1_dips = 0
    realized_dips = set()
    for j in range(1, kmax + 1):
        nxt = {}
        for a, count in tables[j - 1].items():
            for bit in (0, 1):
                a2 = a + bit
                survives = multiplier ** a2 > 2 ** (j - level_shift)
                if survives:
                    nxt[a2] = nxt.get(a2, 0) + count
                elif bit == 1:
                    append1_dips += count
                else:
                    realized_dips.add(j)
        tables.append(nxt)
    return tables, append1_dips, realized_dips


def first_dip_classes(jmax):
    """DFS the survivor tree with exact (a, rho, residue) state.

    Yields (j, residue, a, rho) for every residue class mod 2^j
    first dipping at some level j <= jmax.
    """
    stack = [(0, 0, 0, 0)]  # (j, residue, a, rho)
    while stack:
        j, residue, a, rho = stack.pop()
        if j == jmax:
            continue
        # Extend the class word by parity bit at step j+1: of the two
        # classes r mod 2^{j+1} refining residue mod 2^j (r in
        # {residue, residue + 2^j}), the one whose step-(j+1) parity
        # is bit -- the parity of T^j(r) = (3^a r + rho)/2^j decides.
        for bit in (0, 1):
            if bit == 0:
                a2, rho2 = a, rho
            else:
                a2, rho2 = a + 1, 3 * rho + 2 ** j
            res2 = None
            for r in (residue, residue + 2 ** j):
                value = 3 ** a * r + rho
                if value % (2 ** j) != 0:
                    raise AssertionError(f'non-divisible affine value at j={j}, r={r}')
                if (value // 2 ** j) % 2 == bit:
                    res2 = r
                    break
            if res2 is None:
                continue
            if 3 ** a2 > 2 ** (j + 1):
                stack.append((j + 1, res2, a2, rho2))
            elif bit == 0:
                yield (j + 1, res2, a2, rho2)


def orbit_value(n, j):
    """Exact T^j(n) via the affine identity, with divisibility check."""
    _, a, rho = prefix_affine(n, j)
    value = 3 ** a * n + rho
    if value % 2 ** j != 0:
        raise AssertionError(f'non-divisible affine value at n={n}, j={j}')
    return value // 2 ** j


def check_counts(checker, kmax):
    tables, append1, realized = survivor_dp(kmax, 3)
    counts = [sum(tables[j].values()) for j in range(kmax + 1)]
    for k, (count, frac) in N3_ANCHORS.items():
        if k > kmax:
            continue
        checker.check(f'N3({k}) = {count}', counts[k] == count)
        checker.check(f'N3({k}) 8-digit truncation exact = 0.{frac:08d}',
                      count * 10 ** 8 // 2 ** k == frac)
    checker.check(f'nonemptiness: N3(k) >= 1 for every k <= {kmax}',
                  all(counts[k] >= 1 for k in range(1, kmax + 1)))
    checker.check(f'all-ones witness: 3^j > 2^j for every j <= {kmax}',
                  all(3 ** j > 2 ** j for j in range(1, kmax + 1)))
    checker.check('dip law: appending 1 to a survivor never dips '
                  f'(zero exceptions to k = {kmax})', append1 == 0)
    beatty = {(3 ** a).bit_length() for a in range(kmax + 1)}
    checker.check(f'realized first-dip levels to {kmax} are exactly '
                  'the Beatty levels bit_length(3^a)',
                  realized == {j for j in beatty if j <= kmax})
    uniqueness = all(
        len([a for a in range(j + 1)
             if 2 ** (j - 1) <= 3 ** a < 2 ** j]) <= 1
        for j in range(1, kmax + 1))
    checker.check('the dipping ones-count a is unique per level',
                  uniqueness)
    n5_tables, _, _ = survivor_dp(kmax, 5)
    n5_counts = [sum(n5_tables[j].values()) for j in range(kmax + 1)]
    for k, (count, frac) in N5_ANCHORS.items():
        if k > kmax:
            continue
        checker.check(f'N5({k}) = {count} with exact truncation '
                      f'0.{frac:08d}',
                      n5_counts[k] == count
                      and count * 10 ** 8 // 2 ** k == frac)
    return tables


def check_first_dip_census(checker, tables, jmax):
    per_level = {}
    for j, _, _, _ in first_dip_classes(jmax):
        per_level[j] = per_level.get(j, 0) + 1
    predicted = {}
    for j in range(1, jmax + 1):
        dipping = [a for a in range(j + 1)
                   if 2 ** (j - 1) <= 3 ** a < 2 ** j]
        if dipping:
            count = tables[j - 1].get(dipping[0], 0)
            if count:
                predicted[j] = count
    checker.check(f'first-dip census: DFS per-level counts equal the '
                  f'DP prediction f_(j-1)(a_j) for every j <= {jmax}',
                  per_level == predicted)


def check_thresholds(checker, jmax):
    audited = 0
    clean = True
    for j, residue, a, rho in first_dip_classes(jmax):
        d = 2 ** j - 3 ** a
        if d <= 0:
            clean = False
            break
        threshold = rho // d + 1
        # First member >= threshold and last member < threshold.
        if threshold > residue:
            above = residue + (
                (threshold - residue + 2 ** j - 1) // 2 ** j) * 2 ** j
        else:
            above = residue
        if above == 0:
            above = 2 ** j
        below = above - 2 ** j
        if orbit_value(above, j) >= above:
            clean = False
            break
        if below >= 1 and orbit_value(below, j) < below:
            clean = False
            break
        audited += 1
    checker.check(f'threshold form on every first-dip class to '
                  f'j = {jmax} ({audited} classes): d_p > 0 and the '
                  'members straddling N_p behave exactly', clean)
    _, a1, rho1 = prefix_affine(1, 2)
    checker.check('n = 1 realization: class 1 mod 4, j = 2, a = 1, '
                  'rho = 1, d = 1, n d = rho exactly',
                  a1 == 1 and rho1 == 1 and 2 ** 2 - 3 ** a1 == 1
                  and 1 * (2 ** 2 - 3 ** a1) == rho1)
    checker.check('chi(1) = 2 and sigma(1) undefined',
                  coefficient_stopping_time(1, max_steps=100) == 2
                  and stopping_time(1, max_steps=100) is None)


def check_mutations(checker):
    mutant_tables, _, _ = survivor_dp(20, 3, level_shift=1)
    mutant_n3 = sum(mutant_tables[20].values())
    checker.check('mutation: parent-level survival test (3^a > 2^(j-1)) '
                  'desynchronizes the N3(20) anchor',
                  mutant_n3 != N3_ANCHORS[20][0])
    _, _, realized = survivor_dp(20, 3)
    shifted = {(3 ** a).bit_length() - 1 for a in range(21)}
    checker.check('mutation: shifted dip law bit_length(3^a) - 1 '
                  'disagrees with the realized dip levels',
                  realized != {j for j in shifted if 1 <= j <= 20})


def main():
    arguments = evidence_parser('Verify L21: fixed-level obstruction, '
                                'exact.').parse_args()
    checker = Checker()
    quick = arguments.quick

    tables = check_counts(checker, 20 if quick else 40)
    check_first_dip_census(checker, tables, 10 if quick else 16)
    check_thresholds(checker, 10 if quick else 16)
    check_mutations(checker)

    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
