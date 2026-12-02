#!/usr/bin/env python3
"""Checks for the page on pairs of starts at a shift.

T is the shortcut map of 3x + 1: x/2 at even x and (3x + 1)/2 at odd x. The
mirror map sends x to x/2 at even x and to (3x - 1)/2 at odd x, on the
positive integers; it is T on the negative integers with the sign removed.
For h >= 1 put N = 2^h and Q = 21h + 5. U_h(d) is the share, among N, of the
starts 1 <= n < N - d for which the first Q + 1 terms of the orbits of n and
n + d under T have no common value.

Checks:

1. For h <= 20 (16 with --quick), every start below 2^h reaches 1 within
   21h + 5 steps of T. So U_h(d) = 0 for every d at these h.
2. The arithmetic of the two implications of the page: 19^3 < 32 * 6^3; the
   starts 2, 3, 4, 5 reach 1 within five steps; and
   (3/5)(21 - 1) = 12 < kappa + (3/5)(21 - 2 kappa) = 12.118... with
   kappa = 1/(2 - log2 3), in ball arithmetic at 200 bits.
3. The mirror map, exactly. The three cycles through 1, 5 and 17, of
   lengths 1, 3 and 11. Every start below 2^20 (2^16 with --quick) enters
   one of them. Among the starts n of exactly h bits with n + d < 2^h, for
   d = 2^floor(h/8), the number of pairs (n, n + d) that end in different
   cycles is 17107 of 32764 at h = 16 and 255482 of 524284 at h = 20.
4. The sampled census, rerun with its seed 20261202 at h = 64, 128, 256
   with 20000 pairs each (h = 64 alone with --quick): 8826, 7961 and 7174
   pairs end in different cycles.
5. The retained rows of the page's table: each share and its standard
   error, with the two streams at h = 32768 added; the ratio of consecutive
   shares up to h = 8192; what a fall at that rate would give at
   h = 131072, and how many errors the sampled share lies above it; the
   shares at h = 16384, 32768, 65536, 131072 taken together; and the share
   that independent starts would give.
6. Where the pairs of T first share a value, exactly. For h = 8, 12, 16
   (8 and 12 with --quick), d = 2^floor(h/8) and every pair (n, n + d) with
   1 <= n < 2^h - d: the number with a formal merger by the clock h, with
   one later, and with none; and among the last, the number whose first
   common value is at most 32, at most 256, at most sqrt(n), and the
   largest first common value. A formal merger at the clock t means equal
   values and equal numbers of odd steps at t. The first meeting is the
   pair of clocks (i, j) with T^i(n) = T^j(n + d) that is least for
   (max(i, j), i + j).

The rows above h = 256 are data. They were computed once by the function
census below, with the seeds and the orders listed in ROWS, and the default
run does not recompute them. To recompute rows, pass --census with the seed
and the sizes in the order of their stream, for example

    uv run --no-sync python \
        wiki/research/g1_tower/shifted_pairs_meeting/evidence/main.py \
        --census 20261204 32768:7500 65536:2500

which takes about seventy minutes on one core. The program reads no input
and writes no file. Exit status 0 means every check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/research/g1_tower/shifted_pairs_meeting/evidence/main.py

Runtime: under a minute; a few seconds with --quick.
"""

from __future__ import annotations

import math
import random
import sys

from flint import arb, ctx

from tools import Checker, evidence_parser

ENDS = (1, 5, 17)

# (seed, position in the stream of that seed, h, pairs, pairs that end in different cycles)
ROWS = (
    (20261202, 0, 64, 20000, 8826),
    (20261202, 1, 128, 20000, 7961),
    (20261202, 2, 256, 20000, 7174),
    (20261202, 3, 512, 20000, 6251),
    (20261202, 4, 1024, 12000, 3252),
    (20261202, 5, 2048, 8000, 1955),
    (20261202, 6, 4096, 6000, 1276),
    (20261202, 7, 8192, 5000, 953),
    (20261203, 0, 16384, 4000, 659),
    (20261203, 1, 32768, 2500, 410),
    (20261204, 0, 32768, 7500, 1173),
    (20261204, 1, 65536, 2500, 408),
    (20261205, 0, 131072, 2500, 400),
)

# h: (pairs, formal by the clock h, formal later, never formal; among the last: first common value at most 32,
# at most 256, at most sqrt(n), and the largest first common value)
MEETINGS = {
    8: (253, 43, 13, 197, 157, 195, 33, 911),
    12: (4093, 900, 212, 2981, 2280, 2780, 2163, 3644),
    16: (65531, 11076, 6507, 47948, 36040, 44374, 42297, 4616),
}


def end_cycle(x: int) -> int:
    """Return the least member of the cycle of the mirror map that the orbit of x enters."""
    budget = 200 * x.bit_length() + 10_000
    while x > 17:
        if x & 1:
            x = (3 * x - 1) >> 1
        else:
            x >>= (x & -x).bit_length() - 1
        budget -= 1
        if budget == 0:
            raise RuntimeError('no known cycle reached within the step budget')
    while x not in ENDS:
        x = (3 * x - 1) >> 1 if x & 1 else x >> 1
    return x


def census(h: int, pairs: int, rng: random.Random) -> tuple[int, list[int]]:
    """Return the number of sampled pairs that end in different cycles, and the basin counts."""
    shift = 1 << (h // 8)
    low, high = 1 << (h - 1), (1 << h) - shift
    split = 0
    basins = dict.fromkeys(ENDS, 0)
    for _ in range(pairs):
        n = rng.randrange(low, high)
        first, second = end_cycle(n), end_cycle(n + shift)
        split += first != second
        basins[first] += 1
        basins[second] += 1
    return split, [basins[end] for end in ENDS]


def check_clock(checker: Checker, top: int) -> None:
    """Check that every start below 2^h reaches 1 within 21h + 5 steps, for h up to top."""
    limit = 1 << top
    steps = [0] * limit
    for n in range(2, limit):
        x, count = n, 0
        while x >= n:
            x = (3 * x + 1) >> 1 if x & 1 else x >> 1
            count += 1
        steps[n] = count + steps[x]
    worst, good, largest = 0, True, []
    for h in range(1, top + 1):
        worst = max(worst, max(steps[1 << (h - 1):1 << h]))
        largest.append(worst)
        good = good and worst <= 21 * h + 5
    checker.check(f'h <= {top}: every start below 2^h reaches 1 within 21h + 5 steps; the largest numbers of'
                  f' steps are {largest}', good)


def check_arithmetic(checker: Checker) -> None:
    """Check the constants of the two implications."""
    checker.check('19^3 = 6859 < 6912 = 32 * 6^3', 19**3 == 6859 and 32 * 6**3 == 6912)
    reach = {}
    for start in (2, 3, 4, 5):
        x, count = start, 0
        while x != 1:
            x = (3 * x + 1) >> 1 if x & 1 else x >> 1
            count += 1
        reach[start] = count
    checker.check(f'the starts 2, 3, 4, 5 reach 1 in {reach} steps, at most five', max(reach.values()) == 5)
    ctx.prec = 200
    kappa = 1 / (2 - arb(3).log() / arb(2).log())
    second = kappa + arb(3) / 5 * (21 - 2 * kappa)
    checker.check('(3/5)(21 - 1) = 12 and kappa + (3/5)(21 - 2 kappa) = 12.118... > 12',
                  3 * (21 - 1) == 5 * 12 and bool(second > 12) and bool(abs(second - arb('12.1181')) < arb('1e-4')))


def check_mirror(checker: Checker, top: int) -> None:
    """Check the three cycles of the mirror map and the exact counts at 16 and 20 bits."""
    lengths = {}
    for start in ENDS:
        x, count = start, 0
        while True:
            x = (3 * x - 1) >> 1 if x & 1 else x >> 1
            count += 1
            if x == start:
                break
        lengths[start] = count
    checker.check(f'the mirror map has cycles through 1, 5, 17 of lengths {lengths}',
                  lengths == {1: 1, 5: 3, 17: 11})
    limit = 1 << top
    ends = [0] * limit
    for n in range(1, limit):
        x = n
        while x >= n and x not in ENDS:
            x = (3 * x - 1) >> 1 if x & 1 else x >> 1
        ends[n] = x if x in ENDS and x >= n else ends[x]
    checker.check(f'every start below 2^{top} enters one of the three cycles', all(ends[1:]))
    expected = {16: (17107, 32764), 20: (255482, 524284)}
    for h in (16, 20):
        if h > top:
            continue
        shift = 1 << (h // 8)
        low, high = 1 << (h - 1), (1 << h) - shift
        split = sum(ends[n] != ends[n + shift] for n in range(low, high))
        checker.check(f'h = {h}, shift {shift}: {split} of {high - low} pairs end in different cycles',
                      (split, high - low) == expected[h])


def check_census(checker: Checker, count: int) -> None:
    """Rerun the first rows of the census with their seed."""
    rng = random.Random(20261202)
    found = [census(h, pairs, rng)[0] for _, _, h, pairs, _ in ROWS[:count]]
    checker.check(f'the census rerun at h = {[row[2] for row in ROWS[:count]]} gives {found}',
                  found == [row[4] for row in ROWS[:count]])


def check_rows(checker: Checker) -> None:
    """Check the figures that the page derives from the retained rows."""
    totals: dict[int, list[int]] = {}
    for _, _, h, pairs, split in ROWS:
        entry = totals.setdefault(h, [0, 0])
        entry[0] += pairs
        entry[1] += split
    checker.check('the two streams at h = 32768 give 410 of 2500 and 1173 of 7500, together 1583 of 10000',
                  totals[32768] == [10000, 1583])
    shares = {h: split / pairs for h, (pairs, split) in totals.items()}
    errors = {h: math.sqrt(shares[h] * (1 - shares[h]) / totals[h][0]) for h in totals}
    rounded = {h: round(share, 4) for h, share in shares.items()}
    checker.check(f'the shares are {rounded}',
                  rounded == {64: 0.4413, 128: 0.3981, 256: 0.3587, 512: 0.3125, 1024: 0.2710, 2048: 0.2444,
                              4096: 0.2127, 8192: 0.1906, 16384: 0.1648, 32768: 0.1583, 65536: 0.1632,
                              131072: 0.16})
    checker.check(f'the standard errors are {[round(error, 4) for error in errors.values()]}',
                  [round(error, 4) for error in errors.values()]
                  == [0.0035, 0.0035, 0.0034, 0.0033, 0.0041, 0.0048, 0.0053, 0.0056, 0.0059, 0.0037, 0.0074,
                      0.0073])
    sizes = [64, 128, 256, 512, 1024, 2048, 4096, 8192]
    ratios = [shares[2 * h] / shares[h] for h in sizes[:-1]]
    checker.check(f'up to h = 8192 each doubling multiplies the share by {[round(r, 3) for r in ratios]}',
                  all(0.86 < ratio < 0.91 for ratio in ratios))
    mean = (shares[8192] / shares[64]) ** (1 / 7)
    fall_mean, fall_slow = shares[8192] * mean**4, shares[8192] * max(ratios) ** 4
    above = [(shares[131072] - fall) / errors[131072] for fall in (fall_mean, fall_slow)]
    checker.check(f'a fall at the mean factor {mean:.3f} or at the slowest factor {max(ratios):.3f} would give'
                  f' {fall_mean:.3f} or {fall_slow:.3f} at h = 131072; the share is {above[0]:.1f} or {above[1]:.1f}'
                  ' errors above',
                  abs(mean - 0.887) < 0.001 and abs(fall_mean - 0.118) < 0.001 and abs(fall_slow - 0.126) < 0.001
                  and above[0] > 5.5 and above[1] > 4.5)
    large = [16384, 32768, 65536, 131072]
    pairs, split = (sum(totals[h][i] for h in large) for i in (0, 1))
    level = split / pairs
    level_error = math.sqrt(level * (1 - level) / pairs)
    checker.check(f'the sizes {large} together: {split} of {pairs}, a share {level:.4f} with error {level_error:.4f};'
                  ' each size is within one error of it',
                  (pairs, split) == (19000, 3050) and round(level, 4) == 0.1605 and round(level_error, 4) == 0.0027
                  and all(abs(shares[h] - level) < errors[h] for h in large))
    independent = 1 - (0.33**2 + 0.32**2 + 0.35**2)
    checker.check('basins of shares 0.33, 0.32, 0.35 split independent pairs with probability 0.666',
                  abs(independent - 0.666) < 0.001)


def path_to_one(start: int) -> tuple[list[int], list[int]]:
    """Return the values of the orbit of start under T up to its first term in {1, 2}, and the odd counts."""
    values, odds, x, odd = [start], [0], start, 0
    while x > 2:
        odd += x & 1
        x = (3 * x + 1) >> 1 if x & 1 else x >> 1
        values.append(x)
        odds.append(odd)
    return values, odds


def state(path: tuple[list[int], list[int]], t: int) -> tuple[int, int]:
    """Return the value and the number of odd steps at the clock t, on a path that ends in the cycle 1, 2."""
    values, odds = path
    last = len(values) - 1
    if t <= last:
        return values[t], odds[t]
    extra = t - last
    # from 1 the odd steps fall on the even extra clocks, from 2 on the odd ones
    value = values[last] if extra % 2 == 0 else 3 - values[last]
    return value, odds[last] + ((extra + 1) // 2 if values[last] == 1 else extra // 2)


def check_meetings(checker: Checker, sizes: tuple[int, ...]) -> None:
    """Count, for every pair at the shift, the formal mergers and where the other pairs first meet."""
    for h in sizes:
        shift = 1 << (h // 8)
        paths: dict[int, tuple[list[int], list[int]]] = {}
        early = later = never = small = medium = root = largest = 0
        for n in range(1, (1 << h) - shift):
            for start in (n, n + shift):
                if start not in paths:
                    paths[start] = path_to_one(start)
            left, right = paths.pop(n), paths[n + shift]
            horizon = max(len(left[0]), len(right[0])) + 2
            if state(left, h) == state(right, h):
                early += 1
                continue
            if any(state(left, t) == state(right, t) for t in range(horizon)):
                later += 1
                continue
            never += 1
            first = {}
            for t in range(len(left[0]) + 2):
                first.setdefault(state(left, t)[0], t)
            best = None
            for j in range(len(right[0]) + 2):
                value = state(right, j)[0]
                if value in first:
                    candidate = (max(first[value], j), first[value] + j, first[value], j, value)
                    if best is None or candidate < best:
                        best = candidate
            value = best[4]
            small += value <= 32
            medium += value <= 256
            root += value * value <= n
            largest = max(largest, value)
        found = ((1 << h) - shift - 1, early, later, never, small, medium, root, largest)
        checker.check(f'h = {h}: pairs, formal by the clock h, formal later, never formal, and among the last the'
                      f' first common value at most 32, at most 256, at most sqrt(n), and its largest: {found}',
                      found == MEETINGS[h])


def main() -> int:
    """Run every check, or print census rows, and return the exit status."""
    parser = evidence_parser(__doc__.split('\n')[0])
    parser.add_argument('--census', nargs='+', metavar='SEED H:PAIRS', help='print census rows and exit')
    args = parser.parse_args()
    if args.census:
        rng = random.Random(int(args.census[0]))
        for spec in args.census[1:]:
            h, pairs = (int(part) for part in spec.split(':'))
            split, basins = census(h, pairs, rng)
            print(f'h = {h}  pairs = {pairs}  in different cycles = {split}  basin counts of 1, 5, 17 = {basins}',
                  flush=True)
        return 0
    checker = Checker()
    check_clock(checker, 16 if args.quick else 20)
    check_arithmetic(checker)
    check_mirror(checker, 16 if args.quick else 20)
    check_census(checker, 1 if args.quick else 3)
    check_rows(checker)
    check_meetings(checker, (8, 12) if args.quick else (8, 12, 16))
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
