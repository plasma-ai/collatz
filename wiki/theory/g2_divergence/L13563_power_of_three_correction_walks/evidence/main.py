#!/usr/bin/env python3
"""Exact checks of L13563 on walks whose j-th correction is like 3^j in size or in form.

Integer arithmetic throughout; the two lower bounds for the lengths are
compared in floating point.

Checks:

1. Clause (a): for 1 <= n <= 2000 and 300 steps, W_s = 3^(E_s) (T^s(n) + 1)
   has 2 W_(s+1) = 3 W_s at an odd step of n and 2 W_(s+1) = 3 W_s + 3^j
   at the j-th even step.
2. Clause (b): the walk of the proof, built for k = 10, 100 and 300 (10
   and 100 with --quick) with the correction of least absolute value at
   each round, has k paid edges, its j-th correction odd with absolute
   value at most 3^j, every state at least 3^k, and lengths 103, 8141 and
   71987, each above log2(3) k (k + 1)/2.
3. Clause (c): the walk of the proof, built for k = 10, 100 and 1000, has
   k paid edges, its j-th correction a signed power of 3 with exponent
   below max(1, 2^floor(log2 j)), every state at least 3^k, and lengths
   47, 776 and 10949, each at least k log2 k - 0.45 k.
4. Clause (d): 15 + 3^12 = 2^10 * 519; and for 1 <= g <= 14 the least
   c >= 1 with 2^(g+2) dividing 15 + 3^c exists below 2^g + 1, and the walk
   from 5 with that one correction has at least g + 2 edges.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13563_power_of_three_correction_walks/evidence/main.py

Runtime: about a second.
"""

from __future__ import annotations

import math
import sys

from tools import Checker, evidence_parser

SIZE_LENGTHS = ((10, 103), (100, 8141), (300, 71987))
POWER_LENGTHS = ((10, 47), (100, 776), (1000, 10949))


def free_run(w: int) -> tuple[int, int]:
    """Take every free edge from w; return the end and the number of edges."""
    edges = 0
    while w % 2 == 0:
        w = 3 * w // 2
        edges += 1
    return (w, edges)


def size_walk(k: int) -> tuple[int, bool]:
    """Build the walk of clause (b); return its length and whether every property held."""
    w = 3**k
    length = 0
    good = True
    for j in range(1, k + 1):
        g = (3**j).bit_length() - 1
        modulus = 2 ** (g + 1)
        a = (-3 * w) % modulus
        if a > 3**j:
            a -= modulus
        good = good and abs(a) <= 3**j and a % 2 == 1 and (3 * w + a) % modulus == 0
        following = (3 * w + a) // 2
        good = good and following >= w
        w, edges = free_run(following)
        good = good and edges >= g and w % 2 == 1 and w >= 3**k
        length += 1 + edges
    return (length, good)


def power_walk(k: int) -> tuple[int, bool]:
    """Build the walk of clause (c); return its length and whether every property held."""
    w = 3**k
    length = 0
    good = True
    for j in range(1, k + 1):
        g = j.bit_length() + 1
        modulus = 2**g
        target = (-3 * w) % modulus
        choices = [
            sign * 3**c
            for c in range(max(1, 2 ** (g - 2)))
            for sign in (1, -1)
            if (sign * 3**c) % modulus == target
        ]
        good = good and len(choices) == 1 and max(1, 2 ** (g - 2)) <= j
        following = (3 * w + choices[0]) // 2
        good = good and following >= w
        w, edges = free_run(following)
        good = good and edges >= g - 1 and w % 2 == 1 and w >= 3**k
        length += 1 + edges
    return (length, good)


def check_orbit(checker: Checker) -> None:
    """Check clause (a) on orbits."""
    good = True
    for n in range(1, 2001):
        x = n
        evens = 0
        for _ in range(300):
            w = 3**evens * (x + 1)
            if x % 2:
                x = (3 * x + 1) // 2
                good = good and 2 * 3**evens * (x + 1) == 3 * w
            else:
                x //= 2
                evens += 1
                good = good and 2 * 3**evens * (x + 1) == 3 * w + 3**evens
    checker.check(
        'clause (a) for 1 <= n <= 2000 and 300 steps: 2 W_(s+1) = 3 W_s at an odd step and'
        ' 2 W_(s+1) = 3 W_s + 3^j at the j-th even step',
        good,
    )


def check_walks(checker: Checker, quick: bool) -> None:
    """Check clauses (b) and (c) on the walks of the proof."""
    good = True
    rows = SIZE_LENGTHS[:2] if quick else SIZE_LENGTHS
    for k, expected in rows:
        length, fine = size_walk(k)
        good = good and fine and length == expected and length > math.log2(3) * k * (k + 1) / 2
    checker.check(
        'clause (b) for k = ' + ', '.join(str(k) for k, _ in rows) + ': the walk has k paid edges, the j-th'
        ' correction odd and at most 3^j in absolute value, every state at least 3^k, and length '
        + ', '.join(str(length) for _, length in rows),
        good,
    )
    good = True
    for k, expected in POWER_LENGTHS:
        length, fine = power_walk(k)
        good = good and fine and length == expected and length >= k * math.log2(k) - 0.45 * k
    checker.check(
        'clause (c) for k = 10, 100, 1000: the walk has k paid edges, the j-th correction a signed power of 3'
        ' with exponent below max(1, 2^floor(log2 j)), every state at least 3^k, and length 47, 776, 10949',
        good,
    )


def check_one_edge(checker: Checker) -> None:
    """Check clause (d)."""
    good = 15 + 3**12 == 2**10 * 519
    for g in range(1, 15):
        modulus = 2 ** (g + 2)
        c = next(c for c in range(1, 2**g + 2) if (15 + 3**c) % modulus == 0)
        end, edges = free_run((15 + 3**c) // 2)
        good = good and edges >= g + 1 and end >= 5
    checker.check(
        'clause (d): 15 + 3^12 = 2^10 * 519; for 1 <= g <= 14 some c <= 2^g + 1 has 2^(g+2) dividing 15 + 3^c,'
        ' and the walk from 5 with that correction has at least g + 2 edges',
        good,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_orbit(checker)
    check_walks(checker, args.quick)
    check_one_edge(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
