#!/usr/bin/env python3
"""Certified arithmetic for the proof and the card of L13501 (the ceiling).

The claim composes L13500, L328 and elementary steps; this run does not
rerun their evidence or the published theorem behind L13500. It checks
the arithmetic the composition adds, the thresholds the card prints, and
two controls. Logarithms are taken in ball arithmetic (python-flint arb,
256 bits): a comparison counts only when it is certain for every real
number in the balls. Integer arithmetic is exact.

Checks:

1. The segment bound (i). With A = 95/2 from L13500: 4A = 190;
   ln 16 * 191 < 529.57; the factor 1 + 2/(M ln M) at M = e^190 keeps
   it below 530; sqrt(M) + 1 <= M / ln M at M = e^190; ln x <= x/4 at
   x = 9; 4 * 47.43 > 189.7; ln(log2 3) < 0.4606 and
   0.4606 ln(2 + e^190) < 530; and the bound of the proof's first case
   against 530 M / ln(2 + M) at sample points M = e^190 ... e^20000.
2. The ceiling (ii): 2 + 7 ln 3 + 1060 < 1070; (4/e^2)/(1 - 4/e^2) < 2;
   ln m ln(m + 2) <= m for m = 1..10^5, with its largest ratio, at
   m = 5, below 0.627.
3. The card's thresholds: 1070 * 92 / ln 94 lies in (21666, 21668); the
   Simons-de Weger ceiling at m = 92, ln(1.4784 * 92) + 92 ln(log2 3),
   lies in (47.28, 47.30); 10.7 - 0.46057 > 10.2; 1070 / 2323 > 0.46061;
   0.46057 >= ln(log2 3); 1070 / 2324 < ln(log2 3); the printed constants
   of their Theorem 3(d) below 2.72; and the comparison at sample m.
4. Control, integrality dropped: on the rational two-circuit cycles of the
   words 1^k 0 1 0^(n-k-2) (k = 3..80 with n - (k+1) log2 3 >= 1/2) the
   bit height more than doubles in one circuit, the step the proof's
   small-M case uses, for every k >= 5, and grows by a factor above 16 at
   k = 80; m = 2 while K = k + 1 grows.
5. Control, the odd-run identity dropped: the map that multiplies an odd
   x by 5/3 when 3 | x and by 2 otherwise, and an even x by 3/5 when 5 | x
   and by 1/2 otherwise, has for k = 1..29 a cycle through 3^k with one
   circuit and k + 1 odd elements, so no bound on K by m holds for it.
6. The remark of the proof's Section 5, a finite certificate at m = 92.
   The two-run lemma, exhaustively: for each (h, b) of (100, 124),
   (173, 197), (289, 313), (473, 497), (764, 788) and every depth d and
   gap g, the least positive odd u with
   2^(g + b + 1 - d) | 3^d u + 2^g - 1 exceeds 2^(h - d), so no odd z with
   z + 1 <= 2^h has more than b odd terms in its first two runs. The same
   test is compared with direct iteration over every odd z with
   z + 1 <= 2^14: it passes at the largest two-run depth found there and
   finds a violation one below it. Then the chain: 3^200 < 2^317; the
   printed bound on the least element at m = 92 is below 2^100; each
   cutoff is the one before plus ceil(117 b / 200); the first ten circuits
   have at most 1919 odd elements; and
   1919 + 1225 sum_(j <= 81) (317/200)^j < 52890793184393570555, which is
   below 5.29 * 10^19 and below the printed 7.76 * 10^19.

What the run does not check: Theorem 3.1 of Evertse and Ferretti, L13500
and L328, consumed as recorded; the two published statements the remark
of Section 5 uses; and the claim for every orbit and cycle, which the
proof establishes. Finite checks accompany the proof and do not replace
it, except in check 6, where the exhaustive test is the proof of the
two-run lemma.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13501_subexponential_odd_step_ceiling/evidence/main.py

Runtime: under 1 s, with --quick (the ratio check to 10^4) or full.
"""

import sys
from fractions import Fraction

from flint import arb, ctx, fmpq

from tools import Checker, evidence_parser

A_LEMMA = fmpq(95, 2)
SEGMENT = 530
CEILING = 1070
RATIO_M = 10**5
QUICK_RATIO_M = 10**4
SAMPLE_LOG_M = (190, 191, 200, 500, 1000, 5000, 20000)
SAMPLE_CROSS_LOG_M = (5, 50, 100, 101, 1000, 2000, 2322)
# the remark at m = 92: (bit cutoff h, two-run bound b, pairs (d, g) tested)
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


def check_segment(checker: Checker) -> None:
    """Check 1: the constants of the segment bound."""
    ln2 = arb(2).log()
    ln16 = 4 * ln2
    ln_log2_3 = (arb(3).log() / ln2).log()
    checker.check("4A = 190 for A = 95/2", 4 * A_LEMMA == 190)
    checker.check("ln 16 * 191 < 529.57", bool(ln16 * 191 < fmpq(52957, 100)))
    big = arb(190).exp()
    factor = 1 + 2 / (big * 190)
    checker.check("529.57 (1 + 2/(M ln M)) < 530 at M = e^190",
                  bool(fmpq(52957, 100) * factor < SEGMENT))
    checker.check("sqrt(M) + 1 <= M / ln M at M = e^190",
                  bool(big.sqrt() + 1 <= big / 190))
    checker.check("ln x <= x/4 at x = 9, where the proof starts using it",
                  bool(arb(9).log() < fmpq(9, 4)))
    checker.check("4 * 47.43 > 189.7", 4 * Fraction(4743, 100) > Fraction(1897, 10))
    checker.check("ln(log2 3) < 0.4606", bool(ln_log2_3 < fmpq(4606, 10000)))
    checker.check("0.4606 ln(2 + e^190) < 530",
                  bool(fmpq(4606, 10000) * (2 + big).log() < SEGMENT))
    bad = []
    for log_m in SAMPLE_LOG_M:
        m = arb(log_m).exp()
        r = int((arb(log_m) / 95).floor().unique_fmpz())
        crossings = m / r + arb(A_LEMMA * r).exp()
        bound = ln16 * (crossings + 1)
        if not (r >= 2 and bool(bound < SEGMENT * m / (2 + m).log())):
            bad.append(log_m)
    checker.check(
        "the large-M case: ln 16 (M/r + e^(A r) + 1) < 530 M / ln(2 + M)"
        f" at ln M = {SAMPLE_LOG_M}",
        not bad,
        f"fails at ln M = {bad}",
    )


def check_ceiling(checker: Checker, top: int) -> None:
    """Check 2: the absorption of the lower-order terms."""
    ln3 = arb(3).log()
    checker.check("2 + 7 ln 3 + 1060 < 1070", bool(2 + 7 * ln3 + 1060 < CEILING))
    four_e2 = 4 / arb(2).exp()
    checker.check("(4/e^2) / (1 - 4/e^2) < 2", bool(four_e2 / (1 - four_e2) < 2))
    bad = 0
    worst, worst_m = arb(0), 0
    for m in range(1, top + 1):
        value = arb(m).log() * arb(m + 2).log()
        bad += not bool(value <= m)
        ratio = value / m
        if bool(ratio > worst):
            worst, worst_m = ratio, m
    checker.check(f"ln m ln(m + 2) <= m for m = 1..{top}", bad == 0,
                  f"{bad} values failed")
    checker.check("the largest ratio ln m ln(m + 2) / m is at m = 5, below 0.627",
                  worst_m == 5 and bool(worst < fmpq(627, 1000)),
                  f"m = {worst_m}")


def check_thresholds(checker: Checker) -> None:
    """Check 3: the thresholds the card prints."""
    ln2 = arb(2).log()
    ln_log2_3 = (arb(3).log() / ln2).log()
    at_92 = CEILING * 92 / arb(94).log()
    checker.check("1070 * 92 / ln 94 lies in (21666, 21668)",
                  bool(at_92 > 21666) and bool(at_92 < 21668))
    sdw_92 = (arb(fmpq(14784, 10000)) * 92).log() + 92 * ln_log2_3
    checker.check("ln(1.4784 * 92) + 92 ln(log2 3) lies in (47.28, 47.30)",
                  bool(sdw_92 > fmpq(4728, 100)) and bool(sdw_92 < fmpq(4730, 100)))
    checker.check("10.7 - 0.46057 > 10.2",
                  Fraction(107, 10) - Fraction(46057, 100000) > Fraction(102, 10))
    checker.check("1070 / 2323 > 0.46061",
                  Fraction(CEILING, 2323) > Fraction(46061, 100000))
    checker.check("0.46057 >= ln(log2 3)", bool(fmpq(46057, 100000) >= ln_log2_3))
    checker.check("1070 / 2324 < ln(log2 3)", bool(fmpq(CEILING, 2324) < ln_log2_3))
    printed = (Fraction(33593, 100000), Fraction(39095, 100000),
               Fraction(27153, 10000), Fraction(27152, 10000))
    checker.check("the printed constants of Theorem 3(d) are below 2.72",
                  max(printed) < Fraction(272, 100))
    bad = []
    for log_m in SAMPLE_CROSS_LOG_M:
        m = arb(log_m).exp()
        ours = CEILING * m / (2 + m).log()
        theirs = fmpq(46057, 100000) * m + log_m + fmpq(272, 100)
        if not bool(ours > theirs):
            bad.append(log_m)
    checker.check(
        "1070 m / ln(2 + m) > 0.46057 m + ln m + 2.72 at ln m ="
        f" {SAMPLE_CROSS_LOG_M}",
        not bad,
        f"fails at ln m = {bad}",
    )
    m = arb(2324).exp()
    checker.check("1070 m / ln(2 + m) < m ln(log2 3) at ln m = 2324",
                  bool(CEILING * m / (2 + m).log() < m * ln_log2_3))


def check_controls(checker: Checker) -> None:
    """Checks 4 and 5: the two controls."""
    log2_3 = arb(3).log() / arb(2).log()
    hits = bad = 0
    sixteen = False
    for k in range(3, 81):
        K = k + 1
        n = (3**K).bit_length()
        word = [1] * k + [0, 1] + [0] * (n - k - 2)
        z = Fraction(3 ** (k + 1) - (1 << k), (1 << n) - 3**K)
        x = z
        for bit in word:
            bad += not (x.denominator & 1 and (x.numerator & 1) == bit)
            x = (3 * x + 1) / 2 if bit else x / 2
        bad += x != z
        if not bool(n - K * log2_3 >= fmpq(1, 2)):
            continue
        hits += 1
        z1 = z
        for bit in word[: k + 1]:
            z1 = (3 * z1 + 1) / 2 if bit else z1 / 2
        # bit height at the second circuit start more than twice the first
        if k >= 5:
            bad += not (z1 + 1 > (z + 1) ** 2)
        if k == 80:
            sixteen = z1 + 1 >= (z + 1) ** 16
    checker.check(
        f"control: {hits} rational two-circuit cycles: one circuit more than"
        " doubles the bit height for k >= 5, and multiplies it by more than"
        " 16 at k = 80",
        (hits > 0) and (bad == 0) and sixteen,
        f"{bad} failures; factor 16 at k = 80: {sixteen}",
    )

    def conway(v: int) -> int:
        if v & 1:
            return 5 * v // 3 if v % 3 == 0 else 2 * v
        return 3 * v // 5 if v % 5 == 0 else v // 2

    bad = 0
    for k in range(1, 30):
        v = 3**k
        seq = [v]
        while True:
            v = conway(v)
            if v == 3**k:
                break
            seq.append(v)
        odd = [t for t in seq if t & 1]
        runs = sum(1 for i in range(len(seq)) if seq[i] & 1 and not seq[i - 1] & 1)
        bad += not (len(odd) == k + 1 and runs == 1 and len(set(seq)) == len(seq))
    checker.check(
        "control: the map without the odd-run identity has cycles with one"
        " circuit and k + 1 odd elements, k = 1..29",
        bad == 0,
        f"{bad} failures",
    )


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


def check_m92(checker: Checker) -> None:
    """Check 6: the finite certificate at m = 92 of the proof's Section 5."""
    # the residue test against direct iteration at a small cutoff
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
        f" z + 1 <= 2^{SMALL_CUTOFF}: it passes at the largest two-run depth"
        f" {largest} and finds a true violation at {largest - 1}",
        (largest >= SMALL_CUTOFF) and (at_largest is None) and confirmed,
        f"at {largest}: {at_largest}; at {largest - 1}: {below}",
    )
    # the two-run lemma at the five cutoffs, and the chain of cutoffs
    theta = Fraction(317, 200)
    checker.check("3^200 < 2^317, so log2 3 < 317/200", 3**200 < 2**317)
    cap = 51825000 * 92**2 * theta**92 + 1
    first = TWO_RUN_PAIRS[0][0]
    checker.check(
        f"the printed bound on the least element at m = 92, plus 1, is below"
        f" 2^{first}",
        cap < 2**first,
    )
    steps = 0
    for index, (bits, budget, pairs) in enumerate(TWO_RUN_PAIRS):
        tested, violation = two_run_test(bits, budget)
        checker.check(
            f"two runs from any odd z with z + 1 <= 2^{bits} have at most"
            f" {budget} odd terms: {pairs} pairs (d, g), no violation",
            (violation is None) and (tested == pairs),
            f"{tested} pairs tested; violation {violation}",
        )
        following = bits + -(-117 * budget // 200)
        expected = (
            TWO_RUN_PAIRS[index + 1][0]
            if index + 1 < len(TWO_RUN_PAIRS)
            else LAST_CUTOFF
        )
        checker.check(
            f"the cutoff after this pair is {bits} + ceil(117 * {budget} / 200)"
            f" = {expected}",
            following == expected,
            f"got {following}",
        )
        steps += budget
    checker.check("the first ten circuits have at most 1919 odd elements",
                  steps == 1919)
    total = steps + LAST_CUTOFF * sum(theta**j for j in range(82))
    checker.check(
        f"1919 + 1225 sum_(j <= 81) (317/200)^j < {K_CEILING_92}, the least"
        " integer above it",
        K_CEILING_92 - 1 <= total < K_CEILING_92,
    )
    checker.check(
        "that ceiling is below 5.29 * 10^19 and below the printed lower bound"
        " 7.76 * 10^19",
        K_CEILING_92 < 529 * 10**17 < 776 * 10**17,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split("\n")[0]).parse_args()
    ctx.prec = 256
    checker = Checker()
    check_segment(checker)
    check_ceiling(checker, QUICK_RATIO_M if args.quick else RATIO_M)
    check_thresholds(checker)
    check_controls(checker)
    check_m92(checker)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
