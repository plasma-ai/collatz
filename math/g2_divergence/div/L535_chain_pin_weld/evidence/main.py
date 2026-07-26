#!/usr/bin/env python3
"""Finite shadows of the source-registry L357 chain-pin weld.

The source door quotes the return-gap pin and points to L341's exact word
rigidity and occupancy formulas.  Those are the only expanded formulas checked
here.  For every odd x in B_j, 3 <= j <= 17, this program follows an exit below
B_j until its first return (or a repeated/terminal point), using exact Syracuse
integer arithmetic.  On every returned window it checks:

* 2^(E+1) > 3^g;
* exits with the same valuation word are congruent modulo 2^E;
* the number of exits per word is <= 2^max(j-E,0) + 1;
* at least one returned window needs the displayed exponent +1, in the sense
  that 2^E <= 3^g < 2^(E+1).

It also reports, as exact diagnostics rather than checks: the count of windows
with excess D >= 1 (2^(E-1) >= 3^g), the count meeting the long-gap condition
(3/2)^g > 2^(j-1) + 1 that excess >= 2 at a return provably requires, and the
maximum excess ratio 2^E/3^g attained with its witness window.

The general D1--D5 package, the interior-dip threshold, the 3n-1 sign
exclusion, S_j, and channel exhaustiveness are not specified by formulas in the
quoted in-tree source and are not verified here.  Exit 0 means only that these
finite shadows passed.  Runtime: under a few seconds.
"""

from __future__ import annotations

import sys
from collections import defaultdict
from fractions import Fraction
from math import log2

from tools import Checker, evidence_parser, syr_step


arguments = evidence_parser(
    "Check L535's finite return-gap and same-word shadows exactly on every "
    "odd exit in B_j for 3 <= j <= 17."
).parse_args()
checker = Checker()

J_MIN = 3
J_MAX = 17
STEP_LIMIT = 100_000


def returned_windows(j: int) -> tuple[list[tuple[int, tuple[int, ...]]], int]:
    """Return (exit, valuation word) for every returned down-window in B_j.

    The second component is the number of exits whose below-block trajectory
    reaches 1 or repeats before returning.  An upward crossing from below
    cannot skip B_j (L330(c)), so the first point >= 2^j is the first return.
    """

    lo, hi = 1 << j, 1 << (j + 1)
    returned: list[tuple[int, tuple[int, ...]]] = []
    nonreturns = 0
    for exit_point in range(lo | 1, hi, 2):
        y, valuation = syr_step(exit_point)
        if y >= lo:
            continue
        word = [valuation]
        seen = {exit_point}
        for _ in range(STEP_LIMIT):
            if lo <= y < hi:
                returned.append((exit_point, tuple(word)))
                break
            if y == 1 or y in seen:
                nonreturns += 1
                break
            seen.add(y)
            y, valuation = syr_step(y)
            word.append(valuation)
        else:
            raise AssertionError(("step limit", j, exit_point))
    return returned, nonreturns


total_returned = 0
total_nonreturns = 0
tight_plus_one = 0
expensive = 0
d_ge_1 = 0
long_gap = 0
max_ratio = Fraction(0)
max_witness = (0, 0, 0, 0)
all_pin = True
all_congruence = True
all_occupancy = True

for j in range(J_MIN, J_MAX + 1):
    windows, nonreturns = returned_windows(j)
    groups: dict[tuple[int, ...], list[int]] = defaultdict(list)
    for exit_point, word in windows:
        groups[word].append(exit_point)
        g = len(word)
        E = sum(word)
        all_pin &= (1 << (E + 1)) > 3**g
        if (1 << E) <= 3**g < (1 << (E + 1)):
            tight_plus_one += 1
        # D = E - g log2(3) >= 2 iff 2^(E-2) >= 3^g.
        if E >= 2 and (1 << (E - 2)) >= 3**g:
            expensive += 1
        if (1 << (E - 1)) >= 3**g:
            d_ge_1 += 1
        if 3**g > (1 << g) * ((1 << (j - 1)) + 1):
            long_gap += 1
        ratio = Fraction(1 << E, 3**g)
        if ratio > max_ratio:
            max_ratio = ratio
            max_witness = (j, exit_point, g, E)

    for word, exits in groups.items():
        E = sum(word)
        residues = {x % (1 << E) for x in exits}
        all_congruence &= len(residues) == 1
        all_occupancy &= len(exits) <= (1 << max(j - E, 0)) + 1

    total_returned += len(windows)
    total_nonreturns += nonreturns
    print(
        f"j={j:2d}: returned={len(windows):5d}, "
        f"words={len(groups):4d}, nonreturning={nonreturns:5d}"
    )

checker.check(
    f"return-gap pin 2^(E+1) > 3^g on all {total_returned} returned windows",
    all_pin and total_returned > 0,
)
checker.check(
    "same valuation word -> one exit residue modulo 2^E",
    all_congruence,
)
checker.check(
    "per-word occupancy <= 2^max(j-E,0)+1",
    all_occupancy,
)
checker.check(
    "the exponent +1 is live: deleting it fails on a scanned returned window",
    tight_plus_one > 0,
)

print(
    f"totals: returned={total_returned}, nonreturning={total_nonreturns}, "
    f"+1-tight={tight_plus_one}, excess>=2={expensive}"
)
print(
    f"diagnostics: D>=1 windows={d_ge_1}, "
    f"long-gap windows (3/2)^g > 2^(j-1)+1: {long_gap}"
)
w_j, w_x, w_g, w_e = max_witness
print(
    f"max excess: D = {w_e - w_g * log2(3):.5f} at "
    f"(j,x,g,E)=({w_j},{w_x},{w_g},{w_e}), exact 2^E/3^g = "
    f"{max_ratio.numerator}/{max_ratio.denominator}"
)
print(
    "scope note: no general weld inference is drawn; the exact D1--D5 and "
    "interior-dip formulas are absent from the quoted source page."
)

sys.exit(checker.finish())
