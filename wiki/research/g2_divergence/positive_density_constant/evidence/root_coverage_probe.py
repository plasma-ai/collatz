#!/usr/bin/env python3
# evidence: entry
"""Least depth at which the bounded-letter tree from 1 meets every unit class mod 3^K, K <= 14.

From the repository root: uv run --no-sync python <this path> [--quick].
The default run checks K = 1, ..., 14; --quick checks K = 1, ..., 10. Measured
cost: under ten seconds and under 3 GB of memory for the default run, about
a second for --quick.

Objects. A letter is an integer a in {1, ..., 6}. A node x has the child
(2^a x - 1)/3 for each letter a at which that value is an integer prime to 3.
The tree from 1 is the tree of these children with the loop at the root
removed: the letter 2 returns 1 to itself, so the root keeps its one other
child 5, and every later node has exactly two children. A node of depth d is
a positive odd integer prime to 3 whose d-th Syracuse iterate is 1.

Checked clauses.
(a) Node count. For every depth d from 1 to the run's largest depth, the
    tree has exactly 2^(d-1) nodes of depth d.
(b) RC(K, L) and minimality. For each (K, L) in the table DEPTHS, the nodes of
    depth at most L meet every unit class mod 3^K, and the nodes of depth at
    most L - 1 miss at least one.
(c) Cross-check with exact integers. For K <= 6 the same least depths come out
    of the tree enumerated as Python integers with no reduction, and every
    node of depth d <= 12 so enumerated is odd, prime to 3, and has d-th
    Syracuse iterate 1.

Reduction to a finite check. A child mod 3^(j-1) is determined by its parent
mod 3^j, since the division by 3 consumes one digit. Clause (b) follows the
nodes of depth d as residues mod 3^(M-d) with M = K + L for the largest pair
of the run, so every node of depth at most L is known mod 3^K exactly.

Arithmetic: exact int64 numpy arrays. A residue below 3^39 is doubled and
reduced once per letter, so no product exceeds 2^63; Python integers in
clause (c). tools.Checker for the exit protocol.

Printed observations (finite K only, no asymptotic claim): for each K the
number of unit classes still missed at depth L - 1, and the least d with
2^d >= N log N for N = 2 3^(K-1) classes, the depth at which 2^d independent
uniform draws cover N classes on average.

Limits: finite K only. Nothing here proves RC(K, L) for any K >= 15, and the
table's growth, near 2K, is an observation.
"""

from __future__ import annotations

import math

import numpy as np

from tools import Checker, evidence_parser


DEPTHS = ((1, 1), (2, 4), (3, 6), (4, 8), (5, 10), (6, 12), (7, 14), (8, 16), (9, 18), (10, 19),
          (11, 21), (12, 23), (13, 24), (14, 26))
EXACT_K = 6


def children(nodes: np.ndarray, modulus: int) -> np.ndarray:
    """Return the children mod modulus/3 of the nodes, given as residues mod modulus."""
    kids = []
    current = nodes
    for _ in range(6):
        current = (2 * current) % modulus
        child = (current[current % 3 == 1] - 1) // 3
        kids.append(child[child % 3 != 0])
    return np.concatenate(kids)


def residue_run(pairs: tuple[tuple[int, int], ...]) -> tuple[list[int], dict[int, int], dict[int, int]]:
    """Follow the tree from 1 by residues; return node counts, first full depths and last deficits.

    The node counts are indexed by depth from 1. For each K of the pairs, the
    first full depth is the least d at which the nodes of depth at most d meet
    every unit class mod 3^K, and the last deficit is the number of unit
    classes missed at depth d - 1.
    """
    top_k, top_depth = pairs[-1]
    digits = top_k + top_depth
    seen = {K: np.zeros(3**K, dtype=bool) for K, _ in pairs}
    for K in seen:
        seen[K][1] = True
    missing = {K: 2 * 3 ** (K - 1) - 1 for K in seen}
    first_full: dict[int, int] = {}
    deficit: dict[int, int] = {}
    counts = []
    nodes = np.array([5], dtype=np.int64)
    for depth in range(1, top_depth + 1):
        if depth > 1:
            nodes = children(nodes, 3 ** (digits - depth + 1))
        counts.append(len(nodes))
        for K in seen:
            if K in first_full:
                continue
            before = missing[K]
            seen[K][nodes % 3**K] = True
            missing[K] = 2 * 3 ** (K - 1) - int(seen[K].sum())
            if missing[K] == 0:
                first_full[K] = depth
                deficit[K] = before
    return counts, first_full, deficit


def exact_run(top_k: int, top_depth: int) -> tuple[dict[int, int], bool]:
    """Enumerate the tree from 1 as integers; return first full depths and whether every node is sound."""
    levels = [[5]]
    for _ in range(top_depth - 1):
        level = []
        for x in levels[-1]:
            for a in range(1, 7):
                numerator = (x << a) - 1
                if numerator % 3 == 0 and (numerator // 3) % 3 != 0:
                    level.append(numerator // 3)
        levels.append(level)
    sound = True
    for depth, level in enumerate(levels, start=1):
        for x in level:
            y = x
            for _ in range(depth):
                y = 3 * y + 1
                y //= y & -y
            sound &= x % 2 == 1 and x % 3 != 0 and y == 1
    first_full = {}
    for K in range(1, top_k + 1):
        covered = {1}
        for depth, level in enumerate(levels, start=1):
            covered.update(x % 3**K for x in level)
            if len(covered) == 2 * 3 ** (K - 1):
                first_full[K] = depth
                break
    return first_full, sound


def main() -> int:
    """Run the declared checks and return the exit code."""
    args = evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    pairs = tuple((K, L) for K, L in DEPTHS if K <= (10 if args.quick else 14))
    counts, first_full, deficit = residue_run(pairs)
    checker.check(f'(a) the tree from 1 has 2^(d-1) nodes at every depth d <= {len(counts)}',
                  counts == [2 ** (d - 1) for d in range(1, len(counts) + 1)])
    print(' K   least L   missed at L - 1   draws depth')
    for K, L in pairs:
        classes = 2 * 3 ** (K - 1)
        draws = math.ceil(math.log2(classes * math.log(classes)))
        found = first_full.get(K)
        checker.check(f'(b) K={K}: the nodes of depth at most {L} meet all {classes} unit classes, and not at depth {L - 1}',
                      found == L, f'first full depth {found}')
        print(f'{K:2d}   {found!s:>7}   {deficit.get(K)!s:>15}   {draws:11d}')
    exact_full, sound = exact_run(EXACT_K, dict(DEPTHS)[EXACT_K])
    checker.check(f'(c) exact integers give the same least depths for K <= {EXACT_K}',
                  exact_full == {K: L for K, L in DEPTHS if K <= EXACT_K}, f'exact depths {exact_full}')
    checker.check('(c) every exactly enumerated node is odd, prime to 3 and reaches 1 in its depth', sound)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
