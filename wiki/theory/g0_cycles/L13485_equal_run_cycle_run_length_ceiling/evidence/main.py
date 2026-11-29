#!/usr/bin/env python3
"""Certified arithmetic for the proof and the table of L13485.

The claim composes L13483, L13484, L3, L328 and a published theorem. This
run does not rerun their evidence. It checks the arithmetic the
composition adds, in ball arithmetic (python-flint arb, 256 bits): a
comparison counts only when it is certain for every real number in the
balls, and integer parts are taken only when they are unique.

Notation: lam = floor(k log2 3), eps = k log2 3 - lam, and for r >= 1

    B(k, r) = (lam - 2 - 2 eps) r - eps - 2 log2(2r+1).

A level r is admissible when (2r+1)^2 16^r <= 2^lam. For k >= 13, B(k, r)
increases with r, so the claim is strongest at the largest admissible
level r_max(k).

Checks:

1. The ceiling's constant: log2(120 / ln 2) < 15/2, so L3 with L328 give
   log2 x_min < (143/10) log2 K + 15/2.
2. B(k, r + 1) > B(k, r) for every k = 13..2000 and every admissible r.
3. The remaining case of the proof, for every k = 13..5000: the level-6
   floor of L13483 passes the ceiling whose denominator is below
   lam k / 2,
       k - 1 + 6 lam - 65/4 > 1 + log2(120 / ln 2) + (143/10) log2(lam k / 2).
4. The comparison inequality (Q) of the proof page at k = 13:
       (262/25) k - 93/4 > (143/5) log2 k + 4.
5. The card's table. For each listed X and k_0: every k from k_0 to the
   cap floor((143/10) X + 17/2) has
       B(k, r_max(k)) - 1 > (143/10) X + 15/2,
   and k_0 - 1 does not, so k_0 is the least such start.
6. The card's three lower bounds: for k = 43, 100, 200 the integer part
   of (B(k, r_max(k)) - 17/2) / (143/10) is the listed value.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13485_equal_run_cycle_run_length_ceiling/evidence/main.py

Runtime: about 3 s with --quick (the table without its last row), about
5 s full.
"""

import sys

from flint import arb, ctx, fmpq

from tools import Checker, evidence_parser

# the card's table: log2 K <= X excludes every run length k >= k_0
TABLE = {36: 35, 50: 40, 100: 53, 300: 89, 1000: 158, 10000: 486}
QUICK_TABLE = {36: 35, 50: 40, 100: 53, 300: 89, 1000: 158}
# the card's lower bounds: run length k forces log2 K above the value
FORCED = {43: 63, 100: 388, 200: 1634}
# ranges of the finite checks
MONOTONE_K = range(13, 2001)
REMAINING_K = range(13, 5001)
MEASURE = fmpq(143, 10)


def log2(value: arb | int) -> arb:
    """Return the base-2 logarithm as a ball."""
    return arb(value).log() / arb(2).log()


def lam_eps(k: int) -> tuple[int, arb]:
    """Return (lam, eps) for run length k, lam certified as the integer part."""
    product = k * log2(3)
    lam = product.floor().unique_fmpz()
    if lam is None:
        raise ArithmeticError(f"integer part of {k} log2 3 is not certified")
    return int(lam), product - lam


def admissible(lam: int, r: int) -> bool:
    """Return whether (2r+1)^2 16^r <= 2^lam."""
    return (4 * r <= lam) and ((2 * r + 1) ** 2 <= (1 << (lam - 4 * r)))


def r_max(lam: int) -> int:
    """Return the largest admissible level for lam, or 0 when none is."""
    r = lam // 4
    while r >= 1 and not admissible(lam, r):
        r -= 1
    return r


def bound(k: int, r: int) -> arb:
    """Return B(k, r) as a ball."""
    lam, eps = lam_eps(k)
    return (lam - 2 - 2 * eps) * r - eps - 2 * log2(2 * r + 1)


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split("\n")[0]).parse_args()
    ctx.prec = 256
    checker = Checker()
    constant = log2(120 / arb(2).log())
    checker.check("log2(120 / ln 2) < 15/2", bool(constant < fmpq(15, 2)))

    bad = cases = 0
    for k in MONOTONE_K:
        lam, _ = lam_eps(k)
        for r in range(1, r_max(lam)):
            cases += 1
            bad += not bool(bound(k, r + 1) > bound(k, r))
    checker.check(
        f"B(k, r) increases over the admissible levels, k = 13..2000 ({cases} steps)",
        (cases > 0) and (bad == 0),
        f"{bad} of {cases} failed",
    )

    bad = 0
    for k in REMAINING_K:
        lam, _ = lam_eps(k)
        floor = k - 1 + 6 * lam - fmpq(65, 4)
        ceiling = 1 + constant + MEASURE * log2(fmpq(lam * k, 2))
        bad += not bool(floor > ceiling)
    checker.check(
        "remaining case: the level-6 floor passes the ceiling, k = 13..5000",
        bad == 0,
        f"{bad} values of k failed",
    )
    checker.check(
        "(Q) at k = 13: (262/25) k - 93/4 > (143/5) log2 k + 4",
        bool(fmpq(262, 25) * 13 - fmpq(93, 4) > fmpq(143, 5) * log2(13) + 4),
    )

    table = QUICK_TABLE if args.quick else TABLE
    for x, k0 in table.items():
        need = MEASURE * x + fmpq(15, 2)
        cap = int(MEASURE * x + fmpq(17, 2))
        bad = 0
        for k in range(k0, cap + 1):
            lam, _ = lam_eps(k)
            r = r_max(lam)
            bad += (r < 1) or not bool(bound(k, r) - 1 > need)
        lam, _ = lam_eps(k0 - 1)
        r = r_max(lam)
        below = (r < 1) or bool(bound(k0 - 1, r) - 1 < need)
        checker.check(
            f"table: log2 K <= {x} excludes every k from {k0} to the cap {cap},"
            f" and not k = {k0 - 1}",
            (bad == 0) and below,
            f"{bad} values of k in range not excluded; k_0 - 1 open: {below}",
        )

    for k, value in FORCED.items():
        lam, _ = lam_eps(k)
        forced = (bound(k, r_max(lam)) - fmpq(17, 2)) / MEASURE
        integer_part = forced.floor().unique_fmpz()
        checker.check(
            f"k = {k} forces log2 K > {value}",
            (integer_part is not None) and (int(integer_part) == value),
            f"computed integer part {integer_part}",
        )
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
