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
6. The floor for runs and even steps on the card. On every start below
   2^12 and every time t <= 400: a maximal odd run that starts at z has
   exactly v2(z + 1) terms and 2^(v2(z + 1)) <= z + 1; E_t >= N_t - 1;
   and O_t <= N_t h(n) exp(530 (N_t - 1) / ln(1 + N_t)), certified in
   exact integer arithmetic (N_t = 1) and 256-bit arb ball arithmetic
   (N_t >= 2). The constants:
   530 / ln(log2 3) lies in (1150.7, 1150.8) and 1 / ln(log2 3) in
   (2.171, 2.172); at ln L = 12, 1 - (ln 1060 - ln 12)/12 > 0.6265,
   1/(2 * 0.6265) < 0.7981 and 24/e^12 < 0.00015; and
   ln N + 530 N / ln(1 + N) < L at N = L ln L / 1060 for sample L.
What the run does not check: Theorem 3.1 of Evertse and Ferretti, L13500
and L328, consumed as recorded; and the claim for every orbit and cycle,
which the proof establishes. Finite checks accompany the proof and do not
replace it.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13501_subexponential_odd_step_ceiling/evidence/main.py

Runtime: a few seconds; under 1 s with --quick (the ratio check to 10^4
and the floor check on the starts below 2^8).
"""

from __future__ import annotations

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
FLOOR_BITS = 12
QUICK_FLOOR_BITS = 8
FLOOR_STEPS = 400
FLOOR_LOG_L = (12, 13, 20, 50, 200)


def check_segment(checker: Checker) -> None:
    """Check 1: the constants of the segment bound."""
    ln2 = arb(2).log()
    ln16 = 4 * ln2
    ln_log2_3 = (arb(3).log() / ln2).log()
    checker.check('4A = 190 for A = 95/2', 4 * A_LEMMA == 190)
    checker.check('ln 16 * 191 < 529.57', bool(ln16 * 191 < fmpq(52957, 100)))
    big = arb(190).exp()
    factor = 1 + 2 / (big * 190)
    checker.check(
        '529.57 (1 + 2/(M ln M)) < 530 at M = e^190',
        bool(fmpq(52957, 100) * factor < SEGMENT),
    )
    checker.check(
        'sqrt(M) + 1 <= M / ln M at M = e^190', bool(big.sqrt() + 1 <= big / 190)
    )
    checker.check(
        'ln x <= x/4 at x = 9, where the proof starts using it',
        bool(arb(9).log() < fmpq(9, 4)),
    )
    checker.check('4 * 47.43 > 189.7', 4 * Fraction(4743, 100) > Fraction(1897, 10))
    checker.check('ln(log2 3) < 0.4606', bool(ln_log2_3 < fmpq(4606, 10000)))
    checker.check(
        '0.4606 ln(2 + e^190) < 530',
        bool(fmpq(4606, 10000) * (2 + big).log() < SEGMENT),
    )
    bad = []
    for log_m in SAMPLE_LOG_M:
        m = arb(log_m).exp()
        r = int((arb(log_m) / 95).floor().unique_fmpz())
        crossings = m / r + arb(A_LEMMA * r).exp()
        bound = ln16 * (crossings + 1)
        if not (r >= 2 and bool(bound < SEGMENT * m / (2 + m).log())):
            bad.append(log_m)
    checker.check(
        'the large-M case: ln 16 (M/r + e^(A r) + 1) < 530 M / ln(2 + M)'
        f' at ln M = {SAMPLE_LOG_M}',
        not bad,
        f'fails at ln M = {bad}',
    )


def check_ceiling(checker: Checker, top: int) -> None:
    """Check 2: the absorption of the lower-order terms."""
    ln3 = arb(3).log()
    checker.check('2 + 7 ln 3 + 1060 < 1070', bool(2 + 7 * ln3 + 1060 < CEILING))
    four_e2 = 4 / arb(2).exp()
    checker.check('(4/e^2) / (1 - 4/e^2) < 2', bool(four_e2 / (1 - four_e2) < 2))
    bad = 0
    worst, worst_m = arb(0), 0
    for m in range(1, top + 1):
        value = arb(m).log() * arb(m + 2).log()
        bad += not bool(value <= m)
        ratio = value / m
        if bool(ratio > worst):
            worst, worst_m = ratio, m
    checker.check(
        f'ln m ln(m + 2) <= m for m = 1..{top}', bad == 0, f'{bad} values failed'
    )
    checker.check(
        'the largest ratio ln m ln(m + 2) / m is at m = 5, below 0.627',
        worst_m == 5 and bool(worst < fmpq(627, 1000)),
        f'm = {worst_m}',
    )


def check_thresholds(checker: Checker) -> None:
    """Check 3: the thresholds the card prints."""
    ln2 = arb(2).log()
    ln_log2_3 = (arb(3).log() / ln2).log()
    at_92 = CEILING * 92 / arb(94).log()
    checker.check(
        '1070 * 92 / ln 94 lies in (21666, 21668)',
        bool(at_92 > 21666) and bool(at_92 < 21668),
    )
    sdw_92 = (arb(fmpq(14784, 10000)) * 92).log() + 92 * ln_log2_3
    checker.check(
        'ln(1.4784 * 92) + 92 ln(log2 3) lies in (47.28, 47.30)',
        bool(sdw_92 > fmpq(4728, 100)) and bool(sdw_92 < fmpq(4730, 100)),
    )
    checker.check(
        '10.7 - 0.46057 > 10.2',
        Fraction(107, 10) - Fraction(46057, 100000) > Fraction(102, 10),
    )
    checker.check(
        '1070 / 2323 > 0.46061', Fraction(CEILING, 2323) > Fraction(46061, 100000)
    )
    checker.check('0.46057 >= ln(log2 3)', bool(fmpq(46057, 100000) >= ln_log2_3))
    checker.check('1070 / 2324 < ln(log2 3)', bool(fmpq(CEILING, 2324) < ln_log2_3))
    printed = (
        Fraction(33593, 100000),
        Fraction(39095, 100000),
        Fraction(27153, 10000),
        Fraction(27152, 10000),
    )
    checker.check(
        'the printed constants of Theorem 3(d) are below 2.72',
        max(printed) < Fraction(272, 100),
    )
    bad = []
    for log_m in SAMPLE_CROSS_LOG_M:
        m = arb(log_m).exp()
        ours = CEILING * m / (2 + m).log()
        theirs = fmpq(46057, 100000) * m + log_m + fmpq(272, 100)
        if not bool(ours > theirs):
            bad.append(log_m)
    checker.check(
        f'1070 m / ln(2 + m) > 0.46057 m + ln m + 2.72 at ln m = {SAMPLE_CROSS_LOG_M}',
        not bad,
        f'fails at ln m = {bad}',
    )
    m = arb(2324).exp()
    checker.check(
        '1070 m / ln(2 + m) < m ln(log2 3) at ln m = 2324',
        bool(CEILING * m / (2 + m).log() < m * ln_log2_3),
    )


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
        f'control: {hits} rational two-circuit cycles: one circuit more than'
        ' doubles the bit height for k >= 5, and multiplies it by more than'
        ' 16 at k = 80',
        (hits > 0) and (bad == 0) and sixteen,
        f'{bad} failures; factor 16 at k = 80: {sixteen}',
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
        'control: the map without the odd-run identity has cycles with one'
        ' circuit and k + 1 odd elements, k = 1..29',
        bad == 0,
        f'{bad} failures',
    )


def check_floor(checker: Checker, bits: int) -> None:
    """Check 6: the floor for runs and even steps on the card."""
    bad = runs_seen = 0
    ln2 = arb(2).log()
    run_terms: dict[int, arb] = {}
    ln_odd_cache: dict[int, arb] = {}
    for n in range(1, 1 << bits):
        x, odd, runs, previous_odd = n, 0, 0, False
        ln_height: arb | None = None
        for t in range(1, FLOOR_STEPS + 1):
            if x & 1:
                if not previous_odd:
                    runs += 1
                    # (F1): the run that starts at x has exactly v2(x + 1) terms
                    depth = ((x + 1) & -(x + 1)).bit_length() - 1
                    y = x
                    for _ in range(depth):
                        bad += not y & 1
                        y = (3 * y + 1) // 2
                    bad += bool(y & 1) or (1 << depth) > x + 1
                odd += 1
                previous_odd = True
                x = (3 * x + 1) // 2
            else:
                previous_odd = False
                x //= 2
            # after t steps: E_t >= N_t - 1, and the bound for O_t
            bad += (t - odd) < runs - 1
            if runs == 1:
                # O_t <= log2(n + 1) iff 2^(O_t) <= n + 1 (exact integer check)
                bad += (1 << odd) > n + 1
            elif runs >= 2:
                if runs not in run_terms:
                    run_terms[runs] = (
                        arb(runs).log() + SEGMENT * (runs - 1) / arb(1 + runs).log()
                    )
                if odd not in ln_odd_cache:
                    ln_odd_cache[odd] = arb(odd).log()
                if ln_height is None:
                    ln_height = (arb(n + 1).log() / ln2).log()
                if not bool(ln_odd_cache[odd] <= run_terms[runs] + ln_height):
                    bad += 1
        runs_seen = max(runs_seen, runs)
    checker.check(
        f'on every start below 2^{bits} and every t <= {FLOOR_STEPS}: a run from z has'
        ' v2(z + 1) <= h(z) terms, E_t >= N_t - 1, and'
        ' O_t <= N_t h(n) exp(530 (N_t - 1) / ln(1 + N_t))',
        bad == 0 and runs_seen >= 2,
        f'{bad} failures; up to {runs_seen} runs',
    )
    ln_log2_3 = (arb(3).log() / arb(2).log()).log()
    checker.check(
        '530 / ln(log2 3) lies in (1150.7, 1150.8) and 1 / ln(log2 3) in (2.171, 2.172)',
        bool(SEGMENT / ln_log2_3 > fmpq(11507, 10))
        and bool(SEGMENT / ln_log2_3 < fmpq(11508, 10))
        and bool(1 / ln_log2_3 > fmpq(2171, 1000))
        and bool(1 / ln_log2_3 < fmpq(2172, 1000)),
    )
    shift = arb(1060).log() - arb(12).log()
    slope = 1 - shift / 12
    checker.check(
        'at ln L = 12: 1 - (ln 1060 - ln 12)/12 > 0.6265, 1/(2 * 0.6265) < 0.7981,'
        ' 24/e^12 < 0.00015, and 0.7981 + 0.00015 < 1',
        bool(slope > fmpq(6265, 10000))
        and Fraction(10000, 2 * 6265) < Fraction(7981, 10000)
        and bool(24 / arb(12).exp() < fmpq(15, 100000))
        and Fraction(7981, 10000) + Fraction(15, 100000) < 1,
    )
    good = True
    for log_l in FLOOR_LOG_L:
        size = arb(log_l).exp()
        runs = size * log_l / 1060
        good = good and bool(runs.log() + SEGMENT * runs / (1 + runs).log() < size)
    checker.check(
        'ln N + 530 N / ln(1 + N) < L at N = L ln L / 1060, for ln L in '
        + ', '.join(map(str, FLOOR_LOG_L)),
        good,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    ctx.prec = 256
    checker = Checker()
    check_segment(checker)
    check_ceiling(checker, QUICK_RATIO_M if args.quick else RATIO_M)
    check_thresholds(checker)
    check_controls(checker)
    check_floor(checker, QUICK_FLOOR_BITS if args.quick else FLOOR_BITS)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
