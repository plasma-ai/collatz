#!/usr/bin/env python3
"""Exact checks for L13509 (no positive cycle with exactly 92 circuits).

T is the shortcut map: T(x) = x/2 for even x and (3x + 1)/2 for odd x. A
maximal odd run is a maximal block of consecutive odd terms of an orbit,
and a circuit is such a run with the even terms after it.

Checks (section numbers are those of the proof page):

1. Section 2, the two-run lemma, exhaustively. For each (h, b) of
   (100, 124), (173, 197), (289, 313), (473, 497), (764, 788) and every
   depth d and gap g, the least positive odd u with
   2^(g + b + 1 - d) | 3^d u + 2^g - 1 exceeds 2^(h - d). So no odd z with
   z + 1 <= 2^h has more than b odd terms in its first two runs. The
   number of pairs (d, g) tested is pinned for each (h, b).
2. The same test against direct iteration over every odd z with
   z + 1 <= 2^14: it passes at the largest two-run count found there and
   finds a true violation one below it.
3. Section 3, the chain. 3^200 < 2^317; each cutoff is the one before plus
   ceil(117 b / 200); the first ten circuits have at most 1919 odd
   elements; and 1919 + 1225 sum_(j <= 81) (317/200)^j is below
   52890793184393570555, the least integer above it.
4. Section 4, the two published statements at m = 92. The printed bound
   on the least element, 5.1825 * 10^7 * 92^2 * (log2 3)^92, plus 1, is
   below 2^100; and the ceiling of check 3 is below 5.29 * 10^19 and
   below the printed lower bound 7.76 * 10^19.

Check 1 is the proof of the two-run lemma: the exhaustive test is the
argument, and the proof page says so. What the run does not check: the two
published statements themselves, which the claim takes as printed.

All arithmetic is exact, in integers and rationals. The program reads no
input and writes no file. Exit status 0 means every check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13509_no_cycle_with_92_circuits/evidence/main.py

Runtime: about a second. --quick runs the same checks.
"""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

# (bit cutoff h, two-run bound b, pairs (d, g) tested)
TWO_RUN_PAIRS = (
    (100, 124, 15050),
    (173, 197, 44980),
    (289, 313, 125426),
    (473, 497, 335830),
    (764, 788, 875926),
)
LAST_CUTOFF = 1225
SMALL_CUTOFF = 14
K_CEILING_92 = 52890793184393570555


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
        for gap in range(1, bits + depth + 1):
            mask = (1 << (gap + budget + 1 - depth)) - 1
            bank = (inverse - (inverse << gap)) & mask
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


def check_lemma(checker: Checker) -> None:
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
        f"the residue test agrees with direct iteration over odd z with"
        f" z + 1 <= 2^{SMALL_CUTOFF}: it passes at the largest two-run count"
        f" {largest} and finds a true violation at {largest - 1}",
        (largest >= SMALL_CUTOFF) and (at_largest is None) and confirmed,
        f"at {largest}: {at_largest}; at {largest - 1}: {below}",
    )
    for bits, budget, pairs in TWO_RUN_PAIRS:
        tested, violation = two_run_test(bits, budget)
        checker.check(
            f"two runs from any odd z with z + 1 <= 2^{bits} have at most"
            f" {budget} odd terms: {pairs} pairs (d, g), no violation",
            (violation is None) and (tested == pairs),
            f"{tested} pairs tested; violation {violation}",
        )


def check_chain(checker: Checker) -> None:
    """Checks 3 and 4: the chain of cutoffs and the two printed bounds."""
    theta = Fraction(317, 200)
    checker.check("3^200 < 2^317, so log2 3 < 317/200", 3**200 < 2**317)
    steps = 0
    for index, (bits, budget, _) in enumerate(TWO_RUN_PAIRS):
        following = bits + -(-117 * budget // 200)
        expected = (
            TWO_RUN_PAIRS[index + 1][0]
            if index + 1 < len(TWO_RUN_PAIRS)
            else LAST_CUTOFF
        )
        checker.check(
            f"the cutoff after ({bits}, {budget}) is {bits} +"
            f" ceil(117 * {budget} / 200) = {expected}",
            following == expected,
            f"got {following}",
        )
        steps += budget
    checker.check(
        "the first ten circuits have at most 1919 odd elements", steps == 1919
    )
    total = steps + LAST_CUTOFF * sum(theta**j for j in range(82))
    checker.check(
        f"1919 + 1225 sum_(j <= 81) (317/200)^j < {K_CEILING_92}, the least"
        " integer above it",
        K_CEILING_92 - 1 <= total < K_CEILING_92,
    )
    cap = 51825000 * 92**2 * theta**92 + 1
    first = TWO_RUN_PAIRS[0][0]
    checker.check(
        f"the printed bound on the least element at m = 92, plus 1, is below"
        f" 2^{first}",
        cap < 2**first,
    )
    checker.check(
        "the ceiling is below 5.29 * 10^19 and below the printed lower bound"
        " 7.76 * 10^19",
        K_CEILING_92 < 529 * 10**17 < 776 * 10**17,
    )


def main() -> int:
    """Run every check and return the exit status."""
    evidence_parser(__doc__.split("\n")[0]).parse_args()
    checker = Checker()
    check_lemma(checker)
    check_chain(checker)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
