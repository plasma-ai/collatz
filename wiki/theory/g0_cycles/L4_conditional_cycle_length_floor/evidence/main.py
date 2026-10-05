#!/usr/bin/env python3
"""Evidence for L4 (conditional cycle length floor).

What this checks
----------------
1. Floor arithmetic of the derivation, exact integers:
   1536 * 2^60 = 3 * 2^69, and 2^71 - 1 - 3*2^69 = 512*2^60 - 1 > 0,
   so the Barina hypothesis reaches Corollary 29's premise.
2. The 2020 floor does not: 2^68 < 3 * 2^69 (the premise genuinely
   needs the raised floor).
3. Both published Definition-4 floors (695*2^60 and 704*2^60) are
   below 2^71 - 1, so m >= 92 stands a fortiori under the hypothesis.
4. Threshold comparison: 1.375*10^11 improves 7.20*10^10 by a factor
   in (1.9, 2).
5. Certified Simons--de Weger ceiling at m = 92: a rational enclosure
   of delta^92 (delta = log_2 3, from the shared certified enclosure)
   brackets 1.4784 * 92 * delta^92 inside (3.42*10^20, 3.44*10^20).
6. The m-vs-K correction's numbers: Hercher's final m <= 91 iterate
   K > 7.94*10^21 exceeds the m = 92 ceiling (the push was
   plausible), while the recorded stall fixpoint at the raised floor,
   K = 205632218873398596256, sits below the certified ceiling
   (consistent with m >= 93 not being free; the stall itself is
   L119's claim, checked here only against the certified ceiling).
7. The falls-below-start exclusion shape, exhaustively at a toy
   floor: every 2 <= n <= 10^5 falls below its start under T, hence
   no nontrivial cycle has its minimum in [2, 10^5] (the same
   one-step argument the derivation applies at 2^71).
8. Mutation falsifiability: a hypothetical floor of 2^69 must fail
   Corollary 29's premise.

Exact integer and Fraction arithmetic only; the delta^92 bracket is a
certified rational enclosure (no floats). Deterministic. Exit 0 iff
all checks pass.

Runtime: ~2 s (--quick trims the toy-floor sweep to 10^4).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, log2_enclosure, t_step


def sdw_ceiling_enclosure(m, precision=200):
    """Certified (lo, hi) for the SdW ceiling 1.4784 * m * delta^m."""
    lo, hi = log2_enclosure(3, precision)
    coeff = Fraction(14784, 10000) * m
    return coeff * lo ** m, coeff * hi ** m


def check_floor_arithmetic(checker):
    checker.check(
        'Corollary 29 premise constant: 1536 * 2^60 = 3 * 2^69',
        1536 * 2 ** 60 == 3 * 2 ** 69)
    checker.check(
        'hypothesis reaches the premise: 2^71 - 1 - 3*2^69 = '
        '512*2^60 - 1 > 0',
        2 ** 71 - 1 - 3 * 2 ** 69 == 512 * 2 ** 60 - 1
        and 512 * 2 ** 60 - 1 > 0)
    checker.check(
        'the 2020 floor does not reach the premise: 2^68 < 3 * 2^69',
        2 ** 68 < 3 * 2 ** 69)
    checker.check(
        'both Definition-4 floors are below 2^71 - 1 (m >= 92 stands '
        'a fortiori): 695*2^60 and 704*2^60',
        695 * 2 ** 60 < 2 ** 71 - 1 and 704 * 2 ** 60 < 2 ** 71 - 1)


def check_thresholds(checker):
    conditional, unconditional = 1375 * 10 ** 8, 720 * 10 ** 8
    ratio = Fraction(conditional, unconditional)
    checker.check(
        'threshold improvement factor 1.375e11 / 7.20e10 lies in '
        '(1.9, 2)',
        Fraction(19, 10) < ratio < 2)


def check_sdw_ceiling(checker):
    lo, hi = sdw_ceiling_enclosure(92)
    checker.check(
        'certified SdW ceiling at m = 92: 3.42e20 < 1.4784 * 92 * '
        'delta^92 < 3.44e20',
        342 * 10 ** 18 < lo and hi < 344 * 10 ** 18)
    checker.check(
        'the m = 93 push was plausible: the final m <= 91 iterate '
        'K > 7.94e21 exceeds the m = 92 ceiling',
        794 * 10 ** 19 > hi)
    stall_fixpoint = 205632218873398596256
    checker.check(
        'the recorded stall fixpoint at floor 2^71 - 1 sits below the '
        'certified m = 92 ceiling (m >= 93 not free)',
        stall_fixpoint < lo)


def check_falls_below_start(checker, limit):
    failures = [n for n in range(2, limit + 1)
                if not _falls_below(n)]
    checker.check(
        f'falls-below-start exclusion shape: every 2 <= n <= {limit} '
        f'falls below its start under T, so no nontrivial cycle has '
        f'its minimum in [2, {limit}]',
        not failures,
        detail=f'failures: {failures[:5]}' if failures else None)


def _falls_below(n):
    x = t_step(n)
    while x >= n:
        x = t_step(x)
    return True


def check_mutation(checker):
    checker.check(
        'mutation: a hypothetical floor of 2^69 fails Corollary 29\'s '
        'premise',
        2 ** 69 < 3 * 2 ** 69)


def main():
    args = evidence_parser(
        'Verify L4 (conditional cycle length floor): exact floor '
        'arithmetic, certified SdW ceiling at m = 92, threshold '
        'comparisons, falls-below-start exclusion shape.').parse_args()
    checker = Checker()
    check_floor_arithmetic(checker)
    check_thresholds(checker)
    check_sdw_ceiling(checker)
    check_falls_below_start(checker, 10 ** 4 if args.quick else 10 ** 5)
    check_mutation(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
