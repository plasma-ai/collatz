#!/usr/bin/env python3
"""Certified checks of the inequality chain of L13497 (odd-step count sparsity).

The claim composes L13496 (the margins of all nontrivial cycles sum to
less than 1/4, given the published verification below 2^68) with L328
(|log2 3 - p/q| > 1/(360 q^(143/10)) for all integers p and q >= 1). This
run does not rerun their evidence or the published computation. It checks
the arithmetic the composition adds, in ball arithmetic (python-flint arb,
256 bits): a comparison counts only when it holds for every real number in
the balls. Write c = 180^(10/143).

Checks:

1. The exponents: 143/10 - 1 = 133/10, (133/10) / (143/10) = 133/143,
   1 / (143/10) = 10/143, and 360 * (1/2) = 180.
2. The per-gap step in the form used, as a spot check of the input: for
   every gap d = 1..10^5 (10^4 with --quick) and both integers p next to
   d theta, 360 d^(133/10) |d theta - p| > 1.
3. The convexity step on every gap vector: for every vector of positive
   integers (d_1, ..., d_(s-1)) with sum at most 16 (12 with --quick),
   sum d_i^(-133/10) >= (s-1)^(143/10) / (sum d_i)^(133/10).
4. The bound on the extremal configurations: for every H = 1..2000 and
   for H = 10^4, 10^6, 10^9, 10^12, 10^15, the largest s for which s - 1
   gaps splitting H as evenly as possible have sum d_i^(-133/10) < 180
   satisfies s < 1 + c H^(133/143).
5. The constant c = 180^(10/143) lies in (1437/1000, 1438/1000).
6. The comparison with the restriction of L13496 alone: the function
   g(H) = H/4 - 1 - c H^(133/143) is negative at H = 7 * 10^10 and
   positive at H = 7.5 * 10^10, and its single positive root H_* is
   bracketed to three digits.
7. Control: the integers K = 1..200 with n = ceil(K theta) satisfy the
   per-gap step of L328 for every pair, but their margins
   ceil(K theta) - K theta sum to more than 1/4, and 200 values in an
   interval of length 199 exceed 1 + c 199^(133/143). Without the
   collective margin of L13496 the conclusion fails.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13497_odd_step_count_sparsity/evidence/main.py

Runtime: under 1 s full and with --quick, which checks the gaps d up to
10^4 and the gap vectors with sum up to 12.

What the run does not check: L13496, L328 and the published verification
below 2^68 are inputs, not rerun here. The claim is the inequality for
every interval, which the proof page derives; the finite checks accompany
that proof and do not replace it.
"""

import sys
from fractions import Fraction
from itertools import product

from flint import arb, ctx

from tools import Checker, evidence_parser

MEASURE = Fraction(143, 10)
GAP_EXPONENT = Fraction(133, 10)
SUM_BOUND = 180
# ranges of the finite checks
GAPS = 10**5
QUICK_GAPS = 10**4
COMPOSITION_TOTAL = 16
QUICK_COMPOSITION_TOTAL = 12
EXTREMAL_H = list(range(1, 2001)) + [10**4, 10**6, 10**9, 10**12, 10**15]
# the bracket of the crossing with H/4
CROSSING = (Fraction(7 * 10**10), Fraction(75 * 10**9))
# the control configuration
CONTROL_TOP = 200


def ball(value: Fraction | int) -> arb:
    """Return an exact rational as a ball."""
    value = Fraction(value)
    return arb(value.numerator) / value.denominator


def power(base: int | arb, exponent: Fraction) -> arb:
    """Return base^exponent as a ball for a positive base."""
    return arb(base) ** ball(exponent)


def truncated(value: arb, digits: int) -> str | None:
    """Return the decimal truncation of a positive ball, if it is certain."""
    scaled = (value * 10**digits).floor().unique_fmpz()
    if scaled is None:
        return None
    scaled = int(scaled)
    return f"{scaled // 10**digits}.{scaled % 10**digits:0{digits}d}"


def even_split_sum(total: int, parts: int) -> arb:
    """Return sum d_i^(-133/10) for total split into parts as evenly as possible."""
    base, extra = divmod(total, parts)
    value = (parts - extra) * power(base, -GAP_EXPONENT)
    if extra:
        value += extra * power(base + 1, -GAP_EXPONENT)
    return value


def largest_count(total: int) -> int:
    """Return the largest s with s - 1 <= total and an even split below 180."""
    low, high = 1, total + 1
    while low < high:
        middle = (low + high + 1) // 2
        if bool(even_split_sum(total, middle - 1) < SUM_BOUND):
            low = middle
        else:
            high = middle - 1
    return low


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split("\n")[0]).parse_args()
    ctx.prec = 256
    checker = Checker()
    theta = arb(3).log() / arb(2).log()
    c = power(SUM_BOUND, 1 / MEASURE)

    checker.check(
        "exponents: 143/10 - 1 = 133/10, ratio 133/143, inverse 10/143, 360/2 = 180",
        MEASURE - 1 == GAP_EXPONENT
        and GAP_EXPONENT / MEASURE == Fraction(133, 143)
        and 1 / MEASURE == Fraction(10, 143)
        and 360 * Fraction(1, 2) == SUM_BOUND,
    )

    gaps = QUICK_GAPS if args.quick else GAPS
    bad = 0
    for d in range(1, gaps + 1):
        p = (d * theta).floor().unique_fmpz()
        if p is None:
            bad += 1
            continue
        # both neighbouring integers p and p + 1 of d theta
        scale = 360 * power(d, GAP_EXPONENT)
        below = bool(scale * (d * theta - int(p)) > 1)
        above = bool(scale * (int(p) + 1 - d * theta) > 1)
        bad += not (below and above)
    checker.check(
        f"per-gap step: 360 d^(133/10) |d theta - p| > 1 for d = 1..{gaps}",
        bad == 0,
        f"{bad} gaps failed",
    )

    top = QUICK_COMPOSITION_TOTAL if args.quick else COMPOSITION_TOTAL
    inverse = [arb(0)] + [power(d, -GAP_EXPONENT) for d in range(1, top + 1)]
    counts = [arb(0)] + [power(s, MEASURE) for s in range(1, top + 1)]
    totals = [arb(0)] + [power(h, GAP_EXPONENT) for h in range(1, top + 1)]
    bad = vectors = 0
    for total in range(1, top + 1):
        # compositions of total: choose cut points among total - 1 places
        for cuts in product((0, 1), repeat=total - 1):
            parts, run = [], 1
            for cut in cuts:
                if cut:
                    parts.append(run)
                    run = 1
                else:
                    run += 1
            parts.append(run)
            vectors += 1
            if len(set(parts)) == 1:
                # equal gaps: both sides equal (s-1) d^(-133/10) exactly
                continue
            left = sum((inverse[d] for d in parts), arb(0))
            right = counts[len(parts)] / totals[total]
            bad += not bool(left > right)
    checker.check(
        f"convexity: sum d^(-133/10) >= (s-1)^(143/10) / H^(133/10) on all"
        f" {vectors} gap vectors with sum <= {top}",
        bad == 0,
        f"{bad} vectors failed",
    )

    bad = 0
    for total in EXTREMAL_H:
        count = largest_count(total)
        bound = 1 + c * power(total, GAP_EXPONENT / MEASURE)
        bad += not bool(count < bound)
        if total in (10**12, 10**15):
            print(f"  H = {total}: largest even-split count {count},"
                  f" bound 1 + c H^(133/143) = {truncated(bound, 1)}...")
    checker.check(
        "extremal configurations stay below 1 + c H^(133/143)"
        f" for {len(EXTREMAL_H)} values of H",
        bad == 0,
        f"{bad} values failed",
    )

    checker.check(
        f"c = 180^(10/143) = {truncated(c, 5)}... lies in (1437/1000, 1438/1000)",
        bool(c > ball(Fraction(1437, 1000))) and bool(c < ball(Fraction(1438, 1000))),
    )

    def g(h: Fraction) -> arb:
        return ball(h) / 4 - 1 - c * ball(h) ** ball(GAP_EXPONENT / MEASURE)

    checker.check(
        "g(H) = H/4 - 1 - c H^(133/143): g(7 * 10^10) < 0 < g(7.5 * 10^10)",
        bool(g(CROSSING[0]) < 0) and bool(g(CROSSING[1]) > 0),
    )
    low, high = CROSSING
    for _ in range(40):
        middle = (low + high) / 2
        value = g(middle)
        if bool(value < 0):
            low = middle
        elif bool(value > 0):
            high = middle
        else:
            break
    print(f"  H_* lies in ({int(low)}, {int(high) + 1})")
    checker.check(
        "the root H_* lies in (7.3 * 10^10, 7.4 * 10^10)",
        low > Fraction(73 * 10**9) and high < Fraction(74 * 10**9),
    )

    # control: all K = 1..200 at first-positive cells
    ceilings = []
    margins = arb(0)
    per_gap = True
    for k in range(1, CONTROL_TOP + 1):
        n = (k * theta).floor().unique_fmpz()
        if n is None:
            per_gap = False
            continue
        n = int(n) + 1
        ceilings.append((k, n))
        margins += n - k * theta
    for (k1, n1), (k2, n2) in zip(ceilings, ceilings[1:]):
        d, p = k2 - k1, n2 - n1
        per_gap = per_gap and bool(
            360 * power(d, GAP_EXPONENT) * abs(d * theta - p) > 1
        )
    exceeds = bool(
        CONTROL_TOP > 1 + c * power(CONTROL_TOP - 1, GAP_EXPONENT / MEASURE)
    )
    checker.check(
        f"control: K = 1..{CONTROL_TOP} at n = ceil(K theta) pass the per-gap step,"
        f" have margin sum {truncated(margins, 1)}... > 1/4 and break the bound",
        per_gap and bool(margins > ball(Fraction(1, 4))) and exceeds,
    )
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
