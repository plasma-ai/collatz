#!/usr/bin/env python3
"""Checks for L13529 (long cores above a floor and the slope 16/7).

T is the shortcut map: n/2 for even n and (3n + 1)/2 for odd n. For odd y,
y_0 = y, y_1, ... are the odd terms of its orbit, e_i = v_2(3 y_i + 1) and
G_i is the number of k < i with e_k > 1. A core of length j at y is the first
j odd terms, consumed before any repeat, with j - i > (9/4)(G_(j-1) - G_i)
for every i < j. It is above the half floor when every term is at least
2^(b(y) // 2). D(h) counts the odd y of h bits with such a core of length
j >= 16 h and 16 G_(j-1) <= 7 j.

Checks:

1. The constants. In fractions: 4 - 9/a = 1/16 at a = 16/7;
   16/7 < 23/10 < 7/3; (21/32)/2 = 21/64 > 41/128; 1 - 25/22 < 0. In ball
   arithmetic, the four figures of the ladder at the half floor:
   1 - I/2 = 0.9854752972... with I = 1 - H_2(3/5);
   eta = 1 - H_2(1/log2 3) = 0.0500444..., so 1 - eta = 0.9499555...;
   and the cost in the independent model of 16 odd terms per bit above the
   half floor: N = 16 log2 3 + 1/2 = 25.8594... steps per bit, a proportion
   16/N = 0.61873... of odd steps, N (1 - H_2(16/N)) = 1.062... > 1.
2. The earliest maximum. For every word of 14 gap indicators and the slopes
   16/7 and 23/10: with f(j) = j - a g(0, j) and j* the least maximizer of f,
   if j* >= 1 then every suffix of the first j* terms has a positive score at
   the slope a, hence at 9/4, and 4 j* - 9 g > (4 - 9/a) j*.
3. The parents. For every odd y < 30000 prime to 3: exactly three exponents
   e in [2, 7] make (2^e y - 1)/3 an integer, exactly two of these parents are
   prime to 3, each parent p has S(p) = y, p >= y and b(p) <= b(y) + 6.
4. The bound of clause (a) on real orbits. For every n < 2^14 and every
   t <= rho(n): 7 O_t <= 16 N_t + 224 b(n). The largest value of
   (O_t - (16/7) N_t) / b(n) is 73/42, at n = 63 and t = 43. On the whole
   prefix t = rho(n): the blocks cut at half the bits of their head satisfy
   O_t - (16/7) N_t <= sum of (r_k - (16/7) g_k) - 16/7, the least
   maximizer of each block is below 16 b(head), and the largest value of
   (O_t - (16/7) N_t) / b(n) is 6/7, at n = 12135.
5. No long core on small starts. On the whole shells of 18, 20, 21 and 22
   bits the longest core above the half floor with 16 G <= 7 j has
   J = 119, 141, 170 and 191 terms, first attained at 205417, 886953,
   1676703 and 2725659; each J is below 16 H, so D(H) = 0 there.
6. The retained census of the research page of L13523's count covers every
   odd start below 2^40 and records, for each bit length, the largest number
   of odd terms before the first 1. It is below 16 b at every bit length (the
   largest ratio is 358/26, at 63,728,127), so D(h) = 0 for every h <= 40 and
   every floor.

What the run cannot show: clause (b) is asymptotic, and its lower bound
concerns sizes far beyond any computation. Check 4 confirms the conclusion of
clause (a) where its hypothesis is known. Check 6 reads the census by path and
does not recompute it. Exit status 0 means every check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/spine_potential/L13529_core_above_floor_slope/evidence/main.py

Runtime: about ten seconds. With --quick the words have 10 indicators, the
orbits start below 2^11, and the cores are computed at 18 bits only.
"""

from __future__ import annotations

import sys
from fractions import Fraction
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
    / 'census_40.txt'
)
SURPLUS = {
    11: (Fraction(73, 42), 63, 43, Fraction(4, 7), 63),
    14: (Fraction(73, 42), 63, 43, Fraction(6, 7), 12135),
}
RECORDED = {
    18: (119, 205417),
    20: (141, 886953),
    21: (170, 1676703),
    22: (191, 2725659),
}


def exponent(x: int) -> int:
    """Return the exponent of 2 in 3x + 1."""
    z = 3 * x + 1
    return (z & -z).bit_length() - 1


def entropy(x: arb) -> arb:
    """Return the binary entropy of x."""
    return -(x * x.log() + (1 - x) * (1 - x).log()) / arb(2).log()


def check_constants(checker: Checker) -> None:
    """Check the constants of the claim and the four figures of the ladder."""
    checker.check(
        '4 - 9/a = 1/16 at a = 16/7; 16/7 < 23/10 < 7/3; 21/64 > 41/128; 1 - 25/22 < 0',
        4 - 9 / Fraction(16, 7) == Fraction(1, 16)
        and Fraction(16, 7) < Fraction(23, 10) < Fraction(7, 3)
        and Fraction(21, 32) / 2 == Fraction(21, 64) > Fraction(41, 128)
        and 1 - Fraction(25, 22) < 0,
    )
    ctx.prec = 200
    log3 = arb(3).log() / arb(2).log()
    proved = 1 - (1 - entropy(arb(3) / 5)) / 2
    eta = 1 - entropy(1 / log3)
    steps = 16 * log3 + arb(1) / 2
    cost = steps * (1 - entropy(16 / steps))
    checker.check(
        'proved at the half floor: 1 - I/2 = 0.9854752972...',
        bool(abs(proved - arb('0.9854752972')) < arb('1e-9')),
    )
    checker.check(
        'the ceiling of one block of parities: eta = 0.0500444..., 1 - eta = 0.9499555...',
        bool(abs(eta - arb('0.0500444')) < arb('1e-7'))
        and bool(abs(1 - eta - arb('0.9499555')) < arb('1e-7')),
    )
    checker.check(
        'the model: 25.8594... steps per bit, odd proportion 0.61873..., cost 1.062... > 1',
        bool(abs(steps - arb('25.8594')) < arb('1e-3'))
        and bool(abs(16 / steps - arb('0.61873')) < arb('1e-4'))
        and bool(abs(cost - arb('1.062')) < arb('1e-3'))
        and bool(cost > 1),
    )


def check_maximum(checker: Checker, length: int) -> None:
    """Check the lemma of the earliest maximum on every word of gap indicators."""
    good = True
    for top, bottom in ((16, 7), (23, 10)):
        for word in range(1 << length):
            gaps = [(word >> k) & 1 for k in range(length)]
            before = [0]
            for k in range(length):
                before.append(before[-1] + gaps[k])
            scores = [0] + [
                bottom * j - top * before[j - 1] for j in range(1, length + 2)
            ]
            best = scores.index(max(scores))
            if best == 0:
                continue
            inside = before[best - 1]
            good = good and 4 * best * top - 9 * inside * top > (4 * top - 9 * bottom) * best
            for i in range(best):
                between = inside - before[i]
                good = (
                    good
                    and bottom * (best - i) > top * between
                    and 4 * (best - i) > 9 * between
                )
    checker.check(
        f'the earliest maximum passes every suffix test, all words of {length} gap indicators,'
        ' slopes 16/7 and 23/10',
        good,
    )


def check_parents(checker: Checker) -> None:
    """Check the parents of an odd integer prime to 3 with exponents 2 to 7."""
    good = True
    for y in range(1, 30000, 2):
        if y % 3 == 0:
            continue
        parents = [((1 << e) * y - 1) // 3 for e in range(2, 8) if ((1 << e) * y - 1) % 3 == 0]
        good = (
            good
            and len(parents) == 3
            and sum(p % 3 != 0 for p in parents) == 2
            and all(
                (3 * p + 1) >> exponent(p) == y
                and p >= y
                and p.bit_length() <= y.bit_length() + 6
                for p in parents
            )
        )
    checker.check(
        'every odd y < 30000 prime to 3 has three parents with 2 <= e <= 7, two of them prime to 3,'
        ' each at least y and at most 6 bits longer',
        good,
    )


def prefix_data(n: int) -> tuple[bool, int, int, list[int], list[int]]:
    """Return the data of the prefix of n up to its first repeat.

    These are the check of clause (a) at every time, the largest 7 O_t - 16 N_t
    with its first time, the odd terms, and the gap flags.
    """
    seen = set()
    x = n
    odd_count = runs = time = top = top_time = 0
    previous_odd = False
    bits = n.bit_length()
    good = True
    odd: list[int] = []
    gaps: list[int] = []
    while x not in seen:
        seen.add(x)
        if x % 2:
            odd_count += 1
            if not previous_odd:
                runs += 1
            if odd:
                gaps.append(0 if previous_odd else 1)
            odd.append(x)
            previous_odd = True
            x = (3 * x + 1) // 2
        else:
            previous_odd = False
            x //= 2
        time += 1
        good = good and 7 * odd_count <= 16 * runs + 224 * bits
        if 7 * odd_count - 16 * runs > top:
            top, top_time = 7 * odd_count - 16 * runs, time
    return good, top, top_time, odd, gaps


def blocks_hold(odd: list[int], gaps: list[int]) -> tuple[bool, int]:
    """Check the block inequality and the maximizers; return also 7 (O - (16/7) N)."""
    count = len(odd)
    runs = 1 + sum(gaps)
    total = 0
    good = True
    start = 0
    while start < count:
        head_bits = odd[start].bit_length()
        end = start + 1
        while end < count and 2 * odd[end].bit_length() > head_bits:
            end += 1
        score = best = best_at = 0
        for j in range(1, end - start + 1):
            score += 7 - (16 * gaps[start + j - 2] if j >= 2 else 0)
            if score > best:
                best, best_at = score, j
        total += score
        good = good and best_at < 16 * head_bits
        start = end
    surplus = 7 * count - 16 * runs
    return good and surplus <= total - 16, surplus


def surplus(bits: int) -> tuple[bool, bool, tuple[Fraction, int, int, Fraction, int]]:
    """Return the two checks of clause (a) below 2^bits and the largest surpluses per bit.

    The figures are the largest (O_t - (16/7) N_t) / b(n) over every time, with
    its start and its first time, and the largest at the first repeat, with its
    start.
    """
    every_time = True
    blocks = True
    largest = whole = Fraction(0)
    where = when = whole_where = 0
    for n in range(1, 2**bits):
        good, top, top_time, odd, gaps = prefix_data(n)
        every_time = every_time and good
        holds, last = blocks_hold(odd, gaps)
        blocks = blocks and holds
        if Fraction(top, 7 * n.bit_length()) > largest:
            largest, where, when = Fraction(top, 7 * n.bit_length()), n, top_time
        if Fraction(last, 7 * n.bit_length()) > whole:
            whole, whole_where = Fraction(last, 7 * n.bit_length()), n
    return every_time, blocks, (largest, where, when, whole, whole_where)


def check_orbits(checker: Checker, bits: int) -> None:
    """Check the bound of clause (a) and the blocks of its proof on real orbits."""
    every_time, blocks, figures = surplus(bits)
    largest, where, when, whole, whole_where = figures
    checker.check(
        f'7 O_t <= 16 N_t + 224 b(n) for every n < 2^{bits} and every t <= rho(n);'
        f' the largest (O_t - (16/7) N_t)/b(n) is {largest}, at n = {where} and t = {when}',
        every_time and figures[:3] == SURPLUS[bits][:3],
    )
    checker.check(
        f'the blocks at half bits on the whole prefix of every n < 2^{bits};'
        f' at t = rho(n) the largest (O_t - (16/7) N_t)/b(n) is {whole}, at n = {whole_where}',
        blocks and figures[3:] == SURPLUS[bits][3:],
    )


def longest_core(bits: int) -> tuple[int, int]:
    """Return the longest core above the half floor with 16 G <= 7 j, and its first start."""
    floor = 1 << (bits // 2)
    best, first = 0, 0
    for x in range((1 << (bits - 1)) + 1, 1 << bits, 2):
        y, i, gaps, top = x, 0, 0, -1
        while y >= floor:
            top = max(top, 4 * i - 9 * gaps)
            j = i + 1
            if 4 * j - 9 * gaps > top and 16 * gaps <= 7 * j and j > best:
                best, first = j, x
            e = exponent(y)
            y = (3 * y + 1) >> e
            gaps += e > 1
            i += 1
    return best, first


def check_cores(checker: Checker, shells: tuple[int, ...]) -> None:
    """Check the longest core above the half floor on whole shells."""
    for bits in shells:
        best, first = longest_core(bits)
        checker.check(
            f'H = {bits}: the longest core above the half floor with 16 G <= 7 j has {best} terms,'
            f' first at {first}; {best} < 16 H',
            (best, first) == RECORDED[bits] and best < 16 * bits,
        )


def check_census(checker: Checker) -> None:
    """Check in the retained census that no start below 2^40 has 16 odd terms per bit."""
    bound = 0
    rows = []
    with CENSUS.open() as handle:
        for line in handle:
            words = line.split()
            if words[0] == 'bound':
                bound = int(words[1])
            elif words[0] == 'terms':
                rows.append(tuple(int(word) for word in words[1:]))
    widest = max(rows, key=lambda row: Fraction(row[1], row[0]))
    checker.check(
        'the retained census covers every odd start below 2^40; the largest number of odd terms'
        ' is below 16 b at each bit length, and the largest ratio is 358/26 at 63,728,127',
        bound == 40
        and sorted(row[0] for row in rows) == list(range(1, 41))
        and all(row[1] < 16 * row[0] for row in rows)
        and widest == (26, 358, 63728127),
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_constants(checker)
    check_maximum(checker, 10 if args.quick else 14)
    check_parents(checker)
    check_orbits(checker, 11 if args.quick else 14)
    check_cores(checker, (18,) if args.quick else (18, 20, 21, 22))
    check_census(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
