#!/usr/bin/env python3
"""Checks for L13527 (the exceptional starts of L13523 in logarithmic density).

T is the shortcut map: n/2 for even n and (3n + 1)/2 for odd n. For odd y,
y_0 = y, y_1, ... are the odd terms of its orbit, e_i = v_2(3 y_i + 1) and
G_i is the number of k < i with e_k > 1. Here A = 9/4 and L = 32. A core of
length j at y is the first j odd terms, consumed before any repeat, with
j - i > A (G_(j-1) - G_i) for every i < j. P_j = j - A G_j.

Checks:

1. The constants, in ball arithmetic: kappa = 1/(2 - log2 3) = 2.409420...;
   s_c = (kappa/8)/(32 - kappa) = 0.010178158505...; 1/46 > s_c;
   32 (2 - log2 3) - 1 = 12.2812...; 1.001^3 - 1 < (2 - log2 3)/16; the
   bound of clause (e) is 1 at u_0 = s_c; the slope of clause (e) at a
   saving delta tends to a_c(9/4, 32) = 2.273136... as delta -> 0 and is
   below it at delta = 1/2. In integers and fractions:
   2^12 (2 * 32 - 1) / 3 = 86016, and the sum of (e + 1) / 2^e over e > K
   is (K + 3) / 2^K.
2. The constants of the spacing of exits: with beta = log2(3/2) and
   w = 2/3, 1/(w - beta) < 15, beta/(w - beta) < 9,
   (1 + beta)(1 + beta/(w - beta)) < 16 and (1 + beta)/(w - beta) + 1 < 25.
3. Records. For every odd y below 2^14: every strict record of P_j passes
   every suffix test, by the definition; and for y below 2^10 the identity
   j - i - A (G_(j-1) - G_i) = 1 + P_(j-1) - P_i holds for every i < j.
4. Offsets. For every odd x below 2^12 and every i <= 12:
   2^(s_i) S^i(x) = 3^i x + F_i, with s_k = e_0 + ... + e_(k-1) and
   F_i = sum over k < i of 3^(i-1-k) 2^(s_k). On the odd x of 16 bits,
   every word of three exponents with total s <= 9 occurs for exactly
   2^(14 - s) starts.
5. The count. No odd y below 2^14 has 32 b(y) odd terms before a repeat,
   so none is exceptional. The retained census of the research page (every
   odd start below 2^40) has no counted start at a horizon of 16 or more.
   Below 2^30, at the slope 9/4, the counts at the horizons 8, 10, 11 and
   12 are 4259, 106, 23 and 1, and the start counted at 12 is 63,728,127.
6. Exits on real orbits. On the orbit of every odd n below 2^13 and of
   2^k - 1 for 20 <= k <= 200: for each pair of successive pd run starts
   with 3 d' > 2 G (d' the depth of the second, G the time from the exit
   of the first), the increment of 40 O - 92 N from exit to exit is at
   least d' - 66; (x + 1) 2^O <= (n + 1) 3^O at the second start, with O
   the odd steps before it; G <= 15 b(n) + 9 F and F' <= 16 F + 25 b(n),
   with F and F' the odd terms through the two exits.

What the run cannot show: every clause of the claim is asymptotic, and the
two propositions of Tao's paper are not tested. Check 5 reads the census of
wiki/research/g1_tower/power_saving_count_l13523/evidence/assets/ by path;
it does not recompute it. Exit status 0 means every check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/spine_potential/L13527_exceptional_starts_logarithmic_density/evidence/main.py

Runtime: a few seconds. With --quick the records and the count are checked
below 2^12, and the exits below 2^11 and for k <= 80.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from itertools import pairwise
from pathlib import Path

from flint import arb, ctx

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
CENSUS = (
    HERE.parents[3]
    / 'research'
    / 'g1_tower'
    / 'power_saving_count_l13523'
    / 'evidence'
    / 'assets'
)


def shortcut(x: int) -> int:
    """Return the shortcut map at x."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def odd_states(y: int) -> list[int]:
    """Return the odd states of the shortcut orbit of y before its first repeated state."""
    seen = set()
    odd = []
    x = y
    while x not in seen:
        seen.add(x)
        if x % 2:
            odd.append(x)
        x = shortcut(x)
    return odd


def exponent(x: int) -> int:
    """Return the exponent of 2 in 3x + 1."""
    z = 3 * x + 1
    return (z & -z).bit_length() - 1


def check_constants(checker: Checker) -> None:
    """Check the constants of the claim and of its proof."""
    ctx.prec = 200
    log3 = arb(3).log() / arb(2).log()
    nu = 2 - log3
    kappa = 1 / nu
    slope, horizon = arb(9) / 4, arb(32)
    d = slope / 2 - 1
    s_c = d * kappa / (horizon - kappa)
    checker.check(
        'kappa = 2.409420839... and s_c = 0.010178158505...',
        bool(abs(kappa - arb('2.409420839653')) < arb('1e-11'))
        and bool(abs(s_c - arb('0.010178158505')) < arb('1e-12')),
    )
    checker.check(
        '1/46 = 1 - (9/4)/(23/10) exceeds s_c', bool(1 - slope / (arb(23) / 10) > s_c)
    )
    checker.check(
        '32 (2 - log2 3) - 1 = 12.2812...',
        bool(abs(horizon * nu - 1 - arb('12.2811999769')) < arb('1e-9')),
    )
    checker.check(
        '1.001^3 - 1 = 0.003003001 < (2 - log2 3)/16',
        Fraction(1001, 1000) ** 3 - 1 == Fraction(3003001, 10**9)
        and bool(arb('0.003003001') < nu / 16),
    )
    bound = horizon * s_c / (kappa * (d + s_c))
    checker.check(
        'the bound of clause (e) at u_0 = s_c is 1', bool(abs(bound - 1) < arb('1e-50'))
    )
    a_c = slope * (horizon - kappa) / (horizon - kappa - kappa * d)

    def admissible_above(delta: arb) -> arb:
        return slope / (1 - d * kappa / (horizon / (1 - delta) - kappa))

    checker.check(
        'the slope of clause (e) at delta = 0 is a_c(9/4, 32) = 2.273136..., and at 1/2 it is smaller',
        bool(abs(admissible_above(arb(0)) - a_c) < arb('1e-50'))
        and bool(abs(a_c - arb('2.27313634199')) < arb('1e-10'))
        and bool(admissible_above(arb(1) / 2) < a_c)
        and bool(admissible_above(arb(1) / 2) > slope),
    )
    checker.check('2^12 (2 * 32 - 1) / 3 = 86016', Fraction(2**12 * 63, 3) == 86016)
    tail = all(
        Fraction(k + 3, 2**k) - Fraction(k + 4, 2 ** (k + 1))
        == Fraction(k + 2, 2 ** (k + 1))
        for k in range(60)
    )
    checker.check('the sum of (e + 1)/2^e over e > K telescopes to (K + 3)/2^K', tail)
    beta = (arb(3) / 2).log() / arb(2).log()
    w = arb(2) / 3
    checker.check(
        'the constants 15, 9, 16 and 25 of the spacing of exits',
        bool(1 / (w - beta) < 15)
        and bool(beta / (w - beta) < 9)
        and bool((1 + beta) * (1 + beta / (w - beta)) < 16)
        and bool((1 + beta) / (w - beta) + 1 < 25),
    )


def check_records(checker: Checker, bits: int) -> None:
    """Check that strict records of P pass every suffix test, and the suffix identity."""
    records = 0
    good = True
    identity = True
    for y in range(1, 2**bits, 2):
        odd = odd_states(y)
        gaps = [0]
        for x in odd:
            gaps.append(gaps[-1] + (1 if exponent(x) > 1 else 0))
        scores = [4 * j - 9 * gaps[j] for j in range(len(odd) + 1)]
        best = scores[0]
        for j in range(1, len(odd) + 1):
            if scores[j] > best:
                records += 1
                good = good and all(
                    4 * (j - i) > 9 * (gaps[j - 1] - gaps[i]) for i in range(j)
                )
            best = max(best, scores[j])
        if y < 2**10:
            for j in range(1, len(odd) + 1):
                identity = identity and all(
                    4 * (j - i) - 9 * (gaps[j - 1] - gaps[i])
                    == 4 + scores[j - 1] - scores[i]
                    for i in range(j)
                )
    checker.check(
        f'every strict record of P passes every suffix test, odd y < 2^{bits} ({records} records)',
        good and records > 0,
    )
    checker.check(
        'j - i - A (G_(j-1) - G_i) = 1 + P_(j-1) - P_i, odd y < 2^10', identity
    )


def check_offsets(checker: Checker) -> None:
    """Check the offset identity on real orbits and the size of the cylinders."""
    good = True
    for x in range(1, 2**12, 2):
        value, total, offset = x, 0, 0
        for i in range(1, 13):
            offset = 3 * offset + 2**total
            total += exponent(value)
            value = (3 * value + 1) >> exponent(value)
            good = good and 2**total * value == 3**i * x + offset
    checker.check('2^(s_i) S^i(x) = 3^i x + F_i for odd x < 2^12 and i <= 12', good)
    words: dict[tuple[int, ...], int] = {}
    for x in range(2**15 + 1, 2**16, 2):
        word = []
        value = x
        for _ in range(3):
            word.append(exponent(value))
            value = (3 * value + 1) >> word[-1]
        if sum(word) <= 9:
            words[tuple(word)] = words.get(tuple(word), 0) + 1
    expected = sum(
        1
        for a in range(1, 8)
        for b in range(1, 8)
        for c in range(1, 8)
        if a + b + c <= 9
    )
    checker.check(
        'on the odd x of 16 bits each word of three exponents of total s <= 9 has 2^(14 - s) starts',
        len(words) == expected
        and all(n == 2 ** (14 - sum(word)) for word, n in words.items()),
    )


def check_count(checker: Checker, bits: int) -> None:
    """Check that the count is zero on the small starts and in the retained census."""
    checker.check(
        f'no odd y < 2^{bits} has 32 b(y) odd terms before a repeat',
        all(len(odd_states(y)) < 32 * y.bit_length() for y in range(1, 2**bits, 2)),
    )
    rows = []
    bound = 0
    with (CENSUS / 'census_40.txt').open() as handle:
        for line in handle:
            words = line.split()
            if words[0] == 'bound':
                bound = int(words[1])
            elif words[0] == 'count':
                rows.append(tuple(int(word) for word in words[1:]))
    checker.check(
        'the retained census covers every odd start below 2^40 and counts none at a horizon >= 16',
        bound == 40 and len(rows) > 0 and all(row[2] < 16 for row in rows),
    )
    small = []
    with (CENSUS / 'census_small_35.txt').open() as handle:
        for line in handle:
            words = line.split()
            if words[0] == 'count':
                small.append(tuple(int(word) for word in words[1:]))
    totals = {
        horizon: sum(
            row[3]
            for row in small
            if row[0] <= 30 and row[1] == 45 and row[2] == horizon
        )
        for horizon in (8, 10, 11, 12)
    }
    twelve = [row for row in small if row[0] <= 30 and row[1] == 45 and row[2] == 12]
    checker.check(
        'below 2^30 at the slope 9/4: 4259, 106, 23 and 1 counted at the horizons 8, 10, 11, 12',
        totals == {8: 4259, 10: 106, 11: 23, 12: 1}
        and twelve == [(26, 45, 12, 1, 63728127)],
    )


def exits_hold(n: int) -> tuple[bool, int]:
    """Check the exit, height and spacing inequalities on the orbit of n.

    Returns whether they all hold, and the number of pairs of successive pd
    run starts with positive clearance that were examined.
    """
    orbit = [n]
    while orbit[-1] != 1:
        orbit.append(shortcut(orbit[-1]))
    steps = len(orbit)
    depth = [((x + 1) & -(x + 1)).bit_length() - 1 for x in orbit]
    score = [3 * depth[t] - 2 * t for t in range(steps)]
    # the scores after the first 1 are smaller than the score at it
    later = [0] * steps
    later[-1] = score[-1]
    for t in range(steps - 2, -1, -1):
        later[t] = max(score[t], later[t + 1])
    odd_before = [0] * (steps + 1)
    runs_before = [0] * (steps + 1)
    for t in range(steps):
        is_odd = orbit[t] % 2 == 1
        starts_run = is_odd and (t == 0 or orbit[t - 1] % 2 == 0)
        odd_before[t + 1] = odd_before[t] + (1 if is_odd else 0)
        runs_before[t + 1] = runs_before[t] + (1 if starts_run else 0)
    starts = [
        t
        for t in range(steps - 1)
        if orbit[t] % 2 == 1
        and (t == 0 or orbit[t - 1] % 2 == 0)
        and score[t] == later[t]
    ]
    bits = n.bit_length()
    good = True
    pairs = 0
    for first, second in pairwise(starts):
        exit_first = first + depth[first]
        exit_second = second + depth[second]
        if exit_second > steps - 1:
            continue
        gap = second - exit_first
        deep = depth[second]
        if 3 * deep <= 2 * gap:
            continue
        pairs += 1
        odd_gain = odd_before[exit_second] - odd_before[exit_first]
        run_gain = runs_before[exit_second] - runs_before[exit_first]
        good = good and 40 * odd_gain - 92 * run_gain >= deep - 66
        odd_second = odd_before[second]
        good = good and (orbit[second] + 1) * 2**odd_second <= (n + 1) * 3**odd_second
        through_first = odd_before[exit_first]
        through_second = odd_before[exit_second]
        good = good and gap <= 15 * bits + 9 * through_first
        good = good and through_second <= 16 * through_first + 25 * bits
    return good, pairs


def check_exits(checker: Checker, bits: int, last: int) -> None:
    """Check the inequalities of section 5 of the proof on real orbits."""
    good = True
    pairs = 0
    for n in list(range(3, 2**bits, 2)) + [2**k - 1 for k in range(20, last + 1)]:
        holds, count = exits_hold(n)
        good = good and holds
        pairs += count
    checker.check(
        f'the exit, height and spacing inequalities on {pairs} pairs of successive pd run starts',
        good and pairs > 0,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_constants(checker)
    check_records(checker, 12 if args.quick else 14)
    check_offsets(checker)
    check_count(checker, 12 if args.quick else 14)
    check_exits(checker, 11 if args.quick else 13, 80 if args.quick else 200)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
