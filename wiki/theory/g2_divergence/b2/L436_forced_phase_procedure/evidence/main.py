#!/usr/bin/env python3
"""Evidence for L436 (forced-phase procedure).

What this checks
----------------
1. Certificate arithmetic, instance (1, 5): the forward orbit
   7 -> 13 -> 20 -> 10 -> 5 -> 8 -> 4 -> 2 -> 1 with the branch
   bookkeeping of the statement, the cycle {1, 2} with forced
   q(1) = 1 and q(2) = 2, the forced chain q = id along
   2, 4, 8, 5, 10, 20, 13 (exact divisions), and the refutation
   valuation v3(2 q(13) - 1) = v3(25) = 0.
2. Certificate arithmetic, instance (1, 7): the forward orbit
   25 -> 38 -> 19 -> 32 -> ... -> 1, both genuine odd preimages of
   38 (25 via b1 and 23 via b3), the forced values q(32) = 32,
   q(19) = 21 (departure from the identity), q(38) = 42, and the
   refutation valuation v3(2 q(38) - 1) = v3(83) = 0.
3. Forced-tree BFS, both instances: propagate the forced rational
   q from the cycle through 1 outward (even edges double, genuine
   odd edges apply (2q - 1)/3, a zero numerator is LEGAL and never
   booked as a contradiction), collecting every genuine odd edge
   whose numerator has v3 <= 0. Checks: contradictions exist, the
   first in BFS order is the certificate edge (y = 7 resp.
   y = 25), and the certificate edge is among them.
4. Sweep statistics (reported, not load-bearing): contradiction
   edge and node counts at the documented depth.

Exact integer/rational arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.05 s (--quick, depth 12), ~0.3 s (default = full,
depth 25 -- the documented sweep depth).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser


def v3(n: Any) -> Any:
    """3-adic valuation of a nonzero integer."""
    if not (n != 0):
        raise AssertionError('check failed: n != 0')
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


def v3_frac(x: Any) -> Any:
    """3-adic valuation of a nonzero Fraction."""
    return v3(x.numerator) - v3(x.denominator)


def make_t(b1: Any, b3: Any) -> Any:
    """Compute make t."""

    def t(n: Any) -> Any:
        if n % 2 == 0:
            return n // 2
        return (3 * n + (b1 if n % 4 == 1 else b3)) // 2

    return t


def fold_word(word: Any) -> Any:
    """(A, R, k) with theta_after = (A theta + R)/2^k at beta = 1."""
    A, R, k = 1, 0, 0
    for bit in word:
        if bit == 1:
            A, R = 3 * A, 3 * R + 2**k
        k += 1
    return A, R, k


def forced_tree(b1: Any, b3: Any, max_depth: Any, max_nodes: Any = 100000) -> Any:
    """BFS the backward tree of the cycle through 1, propagating the forced q = theta/beta (exact Fractions).

    Returns (cycle, q, contradictions): contradictions lists (y, z, q_z) for genuine odd preimage edges y -> z with numerator != 0 and v3 <= 0.
    """
    t = make_t(b1, b3)
    seen, x = {}, 1
    while x not in seen:
        seen[x] = len(seen)
        x = t(x)
    cycle = [n for n, i in sorted(seen.items(), key=lambda s: s[1]) if i >= seen[x]]
    word = [n % 2 for n in cycle]
    A, R, k = fold_word(word)
    q = {cycle[0]: Fraction(R, 2**k - A)}
    for n in cycle:
        nxt = t(n)
        if nxt not in q:
            q[nxt] = q[n] / 2 if n % 2 == 0 else (3 * q[n] + 1) / 2
    frontier, contradictions, depth = list(q), [], 0
    while frontier and depth < max_depth and len(q) < max_nodes:
        nxt_frontier = []
        for z in frontier:
            if 2 * z not in q:
                q[2 * z] = 2 * q[z]
                nxt_frontier.append(2 * z)
            for r, b in ((1, b1), (3, b3)):
                if (2 * z - b) % 3 == 0:
                    y = (2 * z - b) // 3
                    if y >= 1 and y % 4 == r and y not in q:
                        numerator = 2 * q[z] - 1
                        # numerator == 0: theta(y) = 0 in Z_3 -- LEGAL
                        if numerator != 0 and v3_frac(numerator) < 1:
                            contradictions.append((y, z, q[z]))
                        else:
                            q[y] = numerator / 3
                            nxt_frontier.append(y)
        frontier, depth = nxt_frontier, depth + 1
    return cycle, q, contradictions


def check_instance_15(checker: Checker, depth: Any) -> Any:
    """Check instance 15."""
    t = make_t(1, 5)
    orbit, y = [7], 7
    while y != 1 and len(orbit) < 12:
        y = t(y)
        orbit.append(y)
    checker.check(
        '(1,5) certificate orbit 7,13,20,10,5,8,4,2,1 (branch '
        'bookkeeping: T(7) via b3, T(13) via b1)',
        orbit == [7, 13, 20, 10, 5, 8, 4, 2, 1]
        and t(7) == (3 * 7 + 5) // 2
        and t(13) == (3 * 13 + 1) // 2,
    )
    cycle, q, contradictions = forced_tree(1, 5, depth)
    checker.check(
        '(1,5) cycle through 1 is {1,2}; forced q(1) = 1, q(2) = 2',
        sorted(cycle) == [1, 2] and q[1] == 1 and q[2] == 2,
    )
    checker.check(
        '(1,5) forced q = id along 2,4,8,5,10,20,13 (exact divisions'
        ' (16-1)/3 = 5, (40-1)/3 = 13)',
        all(q.get(n) == n for n in (2, 4, 8, 5, 10, 20, 13)),
    )
    edges = [(a, b) for a, b, _ in contradictions]
    checker.check(
        '(1,5) refutation edge 7 -> 13 found; v3(2 q(13) - 1) = '
        'v3(25) = 0 < 1 -- Ax4 refuted for every (theta, beta)',
        (7, 13) in edges and v3(2 * 13 - 1) == 0,
    )
    checker.check(
        '(1,5) first contradiction in BFS order is the certificate edge y = 7',
        bool(contradictions) and contradictions[0][0] == 7,
    )
    return len(q), len(contradictions)


def check_instance_17(checker: Checker, depth: Any) -> Any:
    """Check instance 17."""
    t = make_t(1, 7)
    checker.check(
        '(1,7) certificate arithmetic: T(25) = T(23) = 38 -> 19 -> '
        '32 -> 16 (both odd preimages of 38 genuine)',
        t(25) == 38 and t(23) == 38 and t(38) == 19 and t(19) == 32 and t(32) == 16,
    )
    cycle, q, contradictions = forced_tree(1, 7, depth)
    checker.check(
        '(1,7) forced chain q(32) = 32, q(19) = 21 != 19 (legal '
        'departure, v3(63) = 2), q(38) = 42',
        sorted(cycle) == [1, 2]
        and q.get(32) == 32
        and q.get(19) == 21
        and q.get(38) == 42
        and v3(63) == 2,
    )
    edges = [(a, b) for a, b, _ in contradictions]
    checker.check(
        '(1,7) refutation edges 25 -> 38 and 23 -> 38 found; '
        'v3(2 q(38) - 1) = v3(83) = 0 < 1 -- Ax4 refuted',
        (25, 38) in edges and (23, 38) in edges and v3(2 * 42 - 1) == 0,
    )
    checker.check(
        '(1,7) first contradiction in BFS order is the certificate edge y = 25',
        bool(contradictions) and contradictions[0][0] == 25,
    )
    return len(q), len(contradictions)


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L436 (forced-phase procedure): certificate '
        'arithmetic and forced-tree decision runs for the j = 2 '
        'mixed-offset instances (1,5) and (1,7).'
    ).parse_args()
    depth = 12 if arguments.quick else 25
    checker = Checker()
    nodes_15, contras_15 = check_instance_15(checker, depth)
    nodes_17, contras_17 = check_instance_17(checker, depth)
    print(
        f'  sweep at depth {depth} (observations, not part of the '
        f'theorem): (1,5) {contras_15} contradiction edges / '
        f'{nodes_15} forced nodes; (1,7) {contras_17} / {nodes_17}'
    )
    if not arguments.quick:
        checker.check(
            'documented depth-25 sweep statistics reproduced: (1,5) '
            '99 edges / 1815 nodes, (1,7) 742 edges / 3603 nodes',
            (contras_15, nodes_15) == (99, 1815)
            and (contras_17, nodes_17) == (742, 3603),
        )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
