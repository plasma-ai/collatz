#!/usr/bin/env python3
"""Structural and constant checks for L13644 (ClassGroupsAndFields.lean)."""

from __future__ import annotations

import itertools
import sys

from tools import Checker, evidence_parser


def tower(height: int, x: int) -> int:
    """Compute base-2 exponential tower(height, x) for small inputs."""
    val = x
    for _ in range(height):
        val = 1 << val
    return val


def cycle_lengths(perm: tuple[int, ...]) -> list[int]:
    """Return lengths of all disjoint cycles (including 1-cycles) of perm."""
    n = len(perm)
    seen = [False] * n
    lengths: list[int] = []
    for i in range(n):
        if not seen[i]:
            length = 0
            cur = i
            while not seen[cur]:
                seen[cur] = True
                cur = perm[cur]
                length += 1
            lengths.append(length)
    return lengths


def perm_index(perm: tuple[int, ...]) -> int:
    """Compute sum_{c >= 2} (c - 1) over nontrivial cycle lengths."""
    return sum(c - 1 for c in cycle_lengths(perm) if c >= 2)


def main(argv: list[str] | None = None) -> int:
    """Run structural checks for L13644 and return process exit code."""
    parser = evidence_parser(
        'Check L13644 (ClassGroupsAndFields.lean) helper identities and constants.'
    )
    parser.parse_args(argv)

    chk = Checker()

    # 1. Small tower(h, x) checks.
    tower_ok = (
        tower(0, 5) == 5
        and tower(1, 3) == 8
        and tower(2, 2) == 16
        and tower(3, 1) == 16
        and tower(3, 2) == 65536
    )
    chk.check('Base-2 exponential tower small-value checks', tower_ok)

    # 2. Exhaustive permutation-index identity on S_3 and S_4.
    idx_ok = True
    for d in (3, 4):
        for perm in itertools.permutations(range(d)):
            lens = cycle_lengths(perm)
            ind = perm_index(perm)
            if ind != d - len(lens):
                idx_ok = False
            is_id = perm == tuple(range(d))
            if (ind == 0) != is_id:
                idx_ok = False
            if not is_id and ind < 1:
                idx_ok = False
    chk.check(
        'Exhaustive permutation index = d - #orbits and index >= 1 on S_3, S_4',
        idx_ok,
    )

    # 3. Malle invariant a(G): a(S_3) = 1, a(S_4) = 1, a(A_4) = 2.
    a4_indices = [
        perm_index(p)
        for p in itertools.permutations(range(4))
        if p != (0, 1, 2, 3) and perm_index(p) % 2 == 0
    ]
    chk.check(
        'Malle invariant a(A_4) = 2 (11 nontrivial even permutations, all index 2)',
        len(a4_indices) == 11 and min(a4_indices) == 2 and max(a4_indices) == 2,
    )

    # 4. Inner-argument instantiations of C_5(d, g) and C_6(g).
    c5_inner_0_0 = (1 << (7 * (0 + 4) ** 4)) * (0 + 1) ** 6
    c5_inner_1_0 = (1 << (7 * (1 + 4) ** 4)) * (0 + 1) ** 6
    c6_inner_0 = (0 + 2) ** 27
    c6_inner_1 = (1 + 2) ** 27
    const_ok = (
        c5_inner_0_0 == (1 << 1792)
        and c5_inner_1_0 == (1 << 4375)
        and c5_inner_1_0 > c5_inner_0_0
        and c6_inner_0 == (1 << 27)
        and c6_inner_1 == 3**27
        and c6_inner_1 > c6_inner_0
    )
    chk.check(
        'Exact inner arguments of C_5(d, g) and C_6(g) at small (d, g)',
        const_ok,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
