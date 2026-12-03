#!/usr/bin/env python3
"""Exact checks of L13561 on the orbits of x -> ceil(3x/2).

Integer arithmetic throughout.

Checks:

1. Clause (a), the two walks: for 1 <= n <= 300 and 200 steps, the edge
   from x to V(x) has a = 1 at odd x and a = 0 at even x, and the edge
   from x + 1 to V(x) + 1 has a = 0 at odd x and a = -1 at even x.
2. Clause (a), the walks from 1: for 2 <= m <= 20000 the integer x nearest
   to 2m/3 has |2m - 3x| <= 1 and 1 <= x < m; and d(m), found by a search
   over the walks that stay at most m, is finite, with d(1) = 0 and
   d(2) = 1.
3. The construction of clauses (b) and (c): for 1 <= n <= 300 and J = 200,
   a cheapest walk from 1 to n followed by the orbit of n is a walk from 1
   with d(n) + O paid edges, and a cheapest walk from 1 to n + 1 followed
   by the orbit plus one is a walk from 1 with d(n + 1) + E paid edges,
   where O and E are the numbers of odd and of even terms among the first
   J terms of the orbit.
4. The data of the card: the orbit of 1 begins 1, 2, 3, 5, 8, 12, 18, 27,
   41, 62, and has 492, 5059 and 49998 odd terms among its first 10^3,
   10^4 and 10^5 terms; without --quick, 99873 among its first 200000,
   the least share of odd terms among the first J, for 1000 <= J <=
   200000, is 511/1043, and the least share of even terms is 830/1718.

The floor of clause (b) is negative for J below 2^1002, so no run can
compare it with an orbit; clause (c) is conditional. Checks 1 to 3 are of
the steps of the proof.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13561_ceiling_three_halves_orbit_parity_floors/evidence/main.py

Runtime: about two seconds; --quick takes under a second.
"""

from __future__ import annotations

import collections
import itertools
import sys
from fractions import Fraction

from tools import Checker, evidence_parser

FIRST_TERMS = (1, 2, 3, 5, 8, 12, 18, 27, 41, 62)
ODD_COUNTS = ((10**3, 492), (10**4, 5059), (10**5, 49998))
LONG_COUNT = (2 * 10**5, 99873)
LEAST_ODD = Fraction(511, 1043)
LEAST_EVEN = Fraction(830, 1718)


def ceiling_step(x: int) -> int:
    """Return ceil(3x/2)."""
    return (3 * x + 1) // 2


def cheapest_walks(limit: int) -> tuple[list[int], list[int]]:
    """Return d(m) and a predecessor on a cheapest walk from 1, for 1 <= m <= limit.

    An edge from x >= 2 ends at (3x + a)/2 >= x, and an edge from 1 ends at
    1 or 2, so a walk to m stays at most m.
    """
    far = limit + 1
    cost = [far] * (limit + 1)
    before = [0] * (limit + 1)
    cost[1] = 0
    queue = collections.deque([1])
    while queue:
        x = queue.popleft()
        for a in (0, -2, -1, 1, 2):
            if (3 * x + a) & 1:
                continue
            y = (3 * x + a) // 2
            if not 1 <= y <= limit:
                continue
            price = cost[x] + (a != 0)
            if price < cost[y]:
                cost[y] = price
                before[y] = x
                if a == 0:
                    queue.appendleft(y)
                else:
                    queue.append(y)
    return (cost, before)


def paid_edges(walk: list[int]) -> int | None:
    """Return the number of paid edges of a walk, or None if the sequence is not a walk."""
    paid = 0
    for x, y in itertools.pairwise(walk):
        a = 2 * y - 3 * x
        if abs(a) > 2 or y < 1:
            return None
        paid += a != 0
    return paid


def check_edges(checker: Checker) -> None:
    """Check the two walks of clause (a)."""
    good = True
    for n in range(1, 301):
        x = n
        for _ in range(200):
            y = ceiling_step(x)
            good = good and 2 * y - 3 * x == (x & 1) and 2 * (y + 1) - 3 * (x + 1) == (x & 1) - 1
            x = y
    checker.check(
        'for 1 <= n <= 300 and 200 steps: the edge from x to V(x) has a = 1 at odd x and a = 0 at even x, and'
        ' the edge from x + 1 to V(x) + 1 has a = 0 at odd x and a = -1 at even x',
        good,
    )


def check_walks(checker: Checker) -> None:
    """Check the walks from 1 and the construction of clauses (b) and (c)."""
    limit = 20000
    cost, before = cheapest_walks(limit)
    good = cost[1] == 0 and cost[2] == 1 and max(cost[1:]) <= limit
    for m in range(2, limit + 1):
        x = (4 * m + 3) // 6
        good = good and abs(2 * m - 3 * x) <= 1 and 1 <= x < m
    checker.check(
        'for 2 <= m <= 20000: the integer x nearest to 2m/3 has |2m - 3x| <= 1 and 1 <= x < m; d(m) is finite;'
        ' d(1) = 0 and d(2) = 1',
        good,
    )

    def walk_to(m: int) -> list[int]:
        walk = [m]
        while walk[-1] != 1:
            walk.append(before[walk[-1]])
        return walk[::-1]

    good = True
    steps = 200
    for n in range(1, 301):
        orbit = [n]
        for _ in range(steps):
            orbit.append(ceiling_step(orbit[-1]))
        odd = sum(x & 1 for x in orbit[:steps])
        first = walk_to(n) + orbit[1:]
        second = walk_to(n + 1) + [x + 1 for x in orbit[1:]]
        good = good and first[0] == second[0] == 1
        good = good and paid_edges(first) == cost[n] + odd and paid_edges(second) == cost[n + 1] + steps - odd
    checker.check(
        'for 1 <= n <= 300 and J = 200: a cheapest walk from 1 to n and then the orbit is a walk from 1 with'
        ' d(n) + O paid edges; a cheapest walk from 1 to n + 1 and then the orbit plus one is a walk from 1'
        ' with d(n + 1) + E paid edges',
        good,
    )


def check_data(checker: Checker, quick: bool) -> None:
    """Check the data of the card on the orbit of 1."""
    marks = dict(ODD_COUNTS)
    last = ODD_COUNTS[-1][0]
    if not quick:
        marks[LONG_COUNT[0]] = LONG_COUNT[1]
        last = LONG_COUNT[0]
    x = 1
    odd = 0
    first = []
    good = True
    least_odd = Fraction(1)
    least_even = Fraction(1)
    for done in range(1, last + 1):
        if done <= len(FIRST_TERMS):
            first.append(x)
        odd += x & 1
        x = ceiling_step(x)
        if done in marks:
            good = good and odd == marks[done]
        if done >= 1000 and not quick:
            if odd * least_odd.denominator < least_odd.numerator * done:
                least_odd = Fraction(odd, done)
            if (done - odd) * least_even.denominator < least_even.numerator * done:
                least_even = Fraction(done - odd, done)
    good = good and tuple(first) == FIRST_TERMS
    if not quick:
        good = good and least_odd == LEAST_ODD and least_even == LEAST_EVEN
        print(f'  least share of odd terms {float(least_odd):.5f}, of even terms {float(least_even):.5f}')
    checker.check(
        'the orbit of 1 begins 1, 2, 3, 5, 8, 12, 18, 27, 41, 62 and has 492, 5059, 49998 odd terms among its'
        ' first 10^3, 10^4, 10^5 terms'
        + ('' if quick else '; 99873 among its first 200000; least shares 511/1043 odd and 830/1718 even'),
        good,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_edges(checker)
    check_walks(checker)
    check_data(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
