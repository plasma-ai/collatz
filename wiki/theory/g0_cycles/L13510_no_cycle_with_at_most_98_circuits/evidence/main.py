#!/usr/bin/env python3
"""Exact checks for L13510 (no positive cycle with 92 to 98 circuits).

T is the shortcut map: T(x) = x/2 for even x and (3x + 1)/2 for odd x. A
maximal odd run is a maximal block of consecutive odd terms of an orbit,
and a circuit is such a run with the even terms after it.

One chain of cutoffs serves every circuit count m from 92 to 98. It starts
at h = 104; at each cutoff h the lemma on two runs is used with b = h + 24,
and the next cutoff is h + ceil(117 b / 200). The eleven cutoffs are 104,
179, 298, 487, 786, 1260, 2012, 3204, 5093, 8087 and 12832. A cycle with m
circuits uses the first m - 87 of them.

Checks (section numbers are those of the proof page):

1. Section 2, the two-run lemma, exhaustively. For each cutoff h, with
   b = h + 24, and every depth d and gap g, the least positive odd u with
   2^(g + b + 1 - d) | 3^d u + 2^g - 1 exceeds 2^(h - d). So no odd z with
   z + 1 <= 2^h has more than b odd terms in its first two runs. The
   number of pairs (d, g) tested is pinned for each cutoff.
2. The same test against direct iteration over every odd z with
   z + 1 <= 2^14: it passes at the largest two-run count found there and
   finds a true violation one below it.
3. Section 3, the chain. 3^200 < 2^317; each cutoff is the one before plus
   ceil(117 b / 200); and for each m from 92 to 98, with n = m - 87, the
   sum of the first n values of b plus the cutoff after them times
   sum_(j < m - 2n) (317/200)^j has the pinned least integer above it,
   which is below 5.55 * 10^19.
4. Section 4, the two published statements. For each m from 92 to 98 the
   printed bound on the least element, 5.1825 * 10^7 m^2 (log2 3)^m, plus
   1, is below 2^104; and 5.55 * 10^19 is below the printed lower bound
   7.76 * 10^19.
5. A control: with one use of the lemma fewer, the same sum is above the
   printed lower bound for every m, so each cutoff in the chain is needed.

Check 1 is the proof of the two-run lemma: the exhaustive test is the
argument. With --quick it runs the first seven cutoffs only, which is the
part of the lemma that 92, 93 and 94 circuits need; the full run covers
all eleven and is the proof for 95 to 98. What the run does not check: the
published statements themselves, which the claim takes as printed.

All arithmetic is exact, in integers and rationals. The program reads no
input and writes no file. Exit status 0 means every check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/evidence/main.py

Runtime: a few seconds with --quick; about a quarter of an hour in full,
nearly all of it at the two largest cutoffs.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from itertools import pairwise

from tools import Checker, evidence_parser

START = 104
SLACK = 24
# cutoff h -> pairs (d, g) tested, h^2 + h (h + 1) / 2
PAIRS = {
    104: 16276,
    179: 48151,
    298: 133355,
    487: 355997,
    786: 927087,
    1260: 2382030,
    2012: 6073222,
    3204: 15400026,
    5093: 38910520,
    8087: 98103397,
    12832: 246996752,
}
QUICK_CUTOFFS = 7
AFTER_LAST = 20353
FIRST_M = 92
LAST_M = 98
USES_OFFSET = 87
# m -> least integer above the ceiling on the number of odd elements
CEILINGS = {
    92: 54401958703947672571,
    93: 54807841826820247966,
    94: 55065294420584403510,
    95: 55224255265310390220,
    96: 55324101346570833067,
    97: 55384980800607036485,
    98: 55423867098556596166,
}
UNIFORM = 555 * 10**17
FLOOR = 776 * 10**17
SMALL_CUTOFF = 14
THETA = Fraction(317, 200)


def two_run_test(bits: int, budget: int) -> tuple[int, tuple[int, int, int] | None]:
    """Test that two runs from any odd z with z + 1 <= 2^bits fit in budget.

    Returns the number of pairs (d, g) tested and the first violation
    found, as (d, g, u) with z = 2^d u - 1, or None. For depth d and gap
    g, more than ``budget`` odd terms in the two runs force u into the
    class of (1 - 2^g) 3^(-d) modulo 2^(g + budget + 1 - d); the class
    holds odd numbers only, so its least positive member is its least
    nonnegative residue, and a violation needs that residue to be at most
    2^(bits - d).
    """
    modulus = 1 << (bits + budget + 1)
    inverse_three = pow(3, -1, modulus)
    inverse = 1
    tested = 0
    for depth in range(1, bits + 1):
        inverse = inverse * inverse_three % modulus
        limit = 1 << (bits - depth)
        low = inverse & ((1 << (bits + budget + 1 - depth)) - 1)
        for gap in range(1, bits + depth + 1):
            mask = (1 << (gap + budget + 1 - depth)) - 1
            bank = ((inverse & mask) - (low << gap)) & mask
            tested += 1
            if bank <= limit:
                return tested, (depth, gap, bank)
    return tested, None


def two_run_depth(z: int) -> int:
    """Return the number of odd terms in the first two runs from odd z."""
    total = 0
    for _ in range(2):
        while z & 1:
            z = (3 * z + 1) // 2
            total += 1
        while not z & 1:
            z //= 2
    return total


def check_lemma(checker: Checker, quick: bool) -> None:
    """Checks 1 and 2: the two-run lemma and the test against iteration."""
    largest = max(two_run_depth(z) for z in range(1, 1 << SMALL_CUTOFF, 2))
    _, at_largest = two_run_test(SMALL_CUTOFF, largest)
    _, below = two_run_test(SMALL_CUTOFF, largest - 1)
    confirmed = False
    if below is not None:
        depth, _, bank = below
        z = (bank << depth) - 1
        confirmed = (z + 1 <= 1 << SMALL_CUTOFF) and two_run_depth(z) >= largest
    checker.check(
        f'the residue test agrees with direct iteration over odd z with'
        f' z + 1 <= 2^{SMALL_CUTOFF}: it passes at the largest two-run count'
        f' {largest} and finds a true violation at {largest - 1}',
        (largest >= SMALL_CUTOFF) and (at_largest is None) and confirmed,
        f'at {largest}: {at_largest}; at {largest - 1}: {below}',
    )
    cutoffs = list(PAIRS)
    for bits in cutoffs[:QUICK_CUTOFFS] if quick else cutoffs:
        budget = bits + SLACK
        tested, violation = two_run_test(bits, budget)
        checker.check(
            f'two runs from any odd z with z + 1 <= 2^{bits} have at most'
            f' {budget} odd terms: {PAIRS[bits]} pairs (d, g), no violation',
            (violation is None) and (tested == PAIRS[bits]),
            f'{tested} pairs tested; violation {violation}',
        )


def chain_total(circuits: int, uses: int, cutoffs: list[int]) -> Fraction:
    """Return the bound on K from the given number of uses of the lemma."""
    odd = sum(bits + SLACK for bits in cutoffs[:uses])
    rest = circuits - 2 * uses
    return odd + cutoffs[uses] * sum(THETA**j for j in range(rest))


def check_chain(checker: Checker) -> None:
    """Checks 3 to 5: the chain, the ceilings and the two printed bounds."""
    checker.check('3^200 < 2^317, so log2 3 < 317/200', 3**200 < 2**317)
    cutoffs = [*PAIRS, AFTER_LAST]
    steps = all(
        after == bits + -(-117 * (bits + SLACK) // 200)
        for bits, after in pairwise(cutoffs)
    )
    checker.check(
        f'the chain starts at {START} and each cutoff is the one before plus'
        ' ceil(117 b / 200)',
        cutoffs[0] == START and steps,
    )
    for circuits in range(FIRST_M, LAST_M + 1):
        uses = circuits - USES_OFFSET
        total = chain_total(circuits, uses, cutoffs)
        checker.check(
            f'm = {circuits}: with {uses} uses the bound on K is below'
            f' {CEILINGS[circuits]}, the least integer above it, and below'
            ' 5.55 * 10^19',
            CEILINGS[circuits] - 1 <= total < CEILINGS[circuits] <= UNIFORM,
        )
        cap = 51825000 * circuits**2 * THETA**circuits + 1
        checker.check(
            f'm = {circuits}: the printed bound on the least element, plus 1,'
            f' is below 2^{START}',
            cap < 2**START,
        )
        fewer = chain_total(circuits, uses - 1, cutoffs)
        checker.check(
            f'm = {circuits}: with {uses - 1} uses the bound is above the'
            ' printed lower bound 7.76 * 10^19',
            fewer > FLOOR,
        )
    checker.check(
        '5.55 * 10^19 is below the printed lower bound 7.76 * 10^19',
        UNIFORM < FLOOR,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_lemma(checker, args.quick)
    check_chain(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
