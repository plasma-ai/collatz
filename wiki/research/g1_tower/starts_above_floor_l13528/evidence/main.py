#!/usr/bin/env python3
"""Checks for the research page on starts above a floor (L13528, L13529, L13530).

T is the shortcut map: n/2 for even n and (3n + 1)/2 for odd n; S sends an
odd integer to the next odd term of its orbit. A list of j successive odd
terms with g gaps between them has score j - (9/4) g, and it passes when
every suffix has a positive score.

Checks:

1. The table of the page. Its row at 18 bits is recomputed: the largest
   number of starts for one target within 3H odd steps above the floor
   2^(H // 2), the largest number for one orbit, and the longest core above
   that floor with 16 G <= 7 j. From the recorded rows: the growth of the
   first two figures from 18 to 32 bits has exponents 0.5968... and
   0.5962... per bit, and the longest core has fewer than 11.2 terms per bit
   in every row.
2. The lemma on excursions. With Y = 256 and R = 12: the integers
   Y < w <= 2^16 that reach [1, Y] within R steps and lie on the orbit of
   some z <= Y number at most R Y.
3. The family x = 2^d k - 1. For B = 240, d = B // 12 and 60 pseudo-random
   k with 2^(B-d-1) < k <= 2^(B-d): x has B bits; T^i(x) = 3^i 2^(d-i) k - 1
   for i <= d, odd for i < d; and whenever the first t = B - d - 1 parities
   of v = 3^d k - 1 have at most t/2 odd letters, the orbit of v is at most
   2^(7B // 8) within t steps. In integers, 3^13 < 2^21.
4. A prescribed word after the target. In ball arithmetic,
   (19/20) H_2(6/19) - (3/10) log2 3 - 3/100 = 0.34926782... > 1/3 > 21/64,
   and in integers 19^285 > 6^90 13^195 3^90 2^109. The rotation of a word
   after the least value of its running sum has every prefix at or above the
   mean, on 200 pseudo-random words. A literal instance at H = 400: with
   q = 380, o = 120, the word 1011 and a tail of 12 zeros, each of the
   8 starts of 400 bits with the chosen parity word has exactly o odd steps
   among its first q, the odd target w = T^q(x), every value through the
   word at least 2^200 and at least 3^o x / 2^q, and a value after the tail
   below every earlier one.
5. The facts at 263. Among the odd heads below 32, exactly 27 and 31 have 263
   on their orbit. The suffix from 161 to 263 has nine odd terms and four
   gaps, score zero, so no list from a head below 32 to 263 passes. The path
   from 27 to 263 has fourteen exponents with sum 19, and 9 * 2^19 < 3^14.
   The lists from 675 and from 1807 to 263 pass, with 14 terms and 4 gaps
   (score fraction 5/14) and with 15 terms and 4 gaps (2/5).
6. The constants of the inverse moment at theta = 3/2:
   a = sqrt(3)/(2^(3/2) - 1) = 0.94729... < 19/20, and
   ((3/25) * 263)^(3/2) < 32^(3/2) < 182.
7. The starts that pass every test on about h letters, at h = 46: the 3,125
   words of 45 letters made of ten ones, five blocks of five letters with one
   zero each, and ten ones. Each is the word of one start of 46 bits; the
   starts are distinct; the first 51 terms of each are distinct and at least
   the start; 3^(O_t) > 2^t at every 1 <= t <= 51; the 40 odd terms among the
   first 45 letters have, on every suffix, at least four terms per gap; and
   the last of them are 3,125 distinct integers. In fractions,
   (log2 5)/5 > 21/64 and (log2 5)/(4 log2 3) > 21/64, as 5^64 > 2^105 and
   5^16 > 3^21.

What the run cannot show: every statement of the page beyond these finite
facts is asymptotic. Rows 20 to 26 of the table are recomputed by the
evidence of L13528 and L13529 or by one call of their functions; rows 28 to
32 are not recomputed. Exit status 0 means every check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/research/g1_tower/starts_above_floor_l13528/evidence/main.py

Runtime: a few seconds.
"""

from __future__ import annotations

import random
import sys
from collections import defaultdict
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

TABLE = {
    18: (1419, 7381, 2008, 2693, 119),
    20: (4106, 3797, 6156, 1193, 141),
    21: (8106, 3797, 12464, 1193, 170),
    22: (7899, 3349, 16064, 4997, 191),
    24: (21937, 6365, 33176, 8605, 214),
    26: (38940, 15157, 63866, 19565, 291),
    28: (89411, 21001, 168594, 83173, 293),
    30: (201756, 63893, 299659, 642325, 304),
    31: (403521, 63893, 598884, 642325, 312),
    32: (464759, 1490987, 654003, 84925, 328),
}


def shortcut(x: int) -> int:
    """Return the shortcut map at x."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def exponent(x: int) -> int:
    """Return the exponent of 2 in 3x + 1."""
    z = 3 * x + 1
    return (z & -z).bit_length() - 1


def syracuse(x: int) -> int:
    """Return the next odd term after the odd x."""
    return (3 * x + 1) >> exponent(x)


def shell_row(bits: int) -> tuple[int, int, int, int, int]:
    """Return the row of the table for one whole shell."""
    floor = 1 << (bits // 2)
    arrivals: dict[int, int] = defaultdict(int)
    marks: dict[int, int] = defaultdict(int)
    longest = 0
    for x in range((1 << (bits - 1)) + 1, 1 << bits, 2):
        y, i, gaps, top, last = x, 0, 0, -1, x
        while y >= floor:
            if i <= 3 * bits:
                arrivals[y] += 1
            top = max(top, 4 * i - 9 * gaps)
            j = i + 1
            if 4 * j - 9 * gaps > top and 16 * gaps <= 7 * j:
                longest = max(longest, j)
            last = y
            e = exponent(y)
            y = (3 * y + 1) >> e
            gaps += e > 1
            i += 1
        marks[last] += 1
    a_count, a_target = max((count, -w) for w, count in arrivals.items())
    total: dict[int, int] = {}
    for start in marks:
        path = []
        y = start
        while y != 1 and y not in total:
            if y in marks:
                path.append(y)
            y = syracuse(y)
        below = total.get(y, 0)
        for mark in reversed(path):
            below += marks[mark]
            total[mark] = below
    c_count, c_head = max((count, -mark) for mark, count in total.items())
    return a_count, -a_target, c_count, -c_head, longest


def check_table(checker: Checker) -> None:
    """Check the row at 18 bits and the figures derived from the recorded rows."""
    checker.check(
        'the row at 18 bits: (A, w, C, first high term, J) = (1419, 7381, 2008, 2693, 119)',
        shell_row(18) == TABLE[18],
    )
    ctx.prec = 100
    two = arb(2).log()
    first = (arb(TABLE[32][0]) / TABLE[18][0]).log() / two / 14
    second = (arb(TABLE[32][2]) / TABLE[18][2]).log() / two / 14
    checker.check(
        'from 18 to 32 bits the two counts grow with exponents 0.5968... and 0.5962... per bit',
        bool(abs(first - arb('0.5968')) < arb('1e-4'))
        and bool(abs(second - arb('0.5962')) < arb('1e-4')),
    )
    checker.check(
        'the longest core has fewer than 11.2 terms per bit in every row, and fewer than 16',
        all(5 * row[4] < 56 * bits for bits, row in TABLE.items()),
    )


def check_excursions(checker: Checker) -> None:
    """Check the lemma on the last steps of an excursion above a bound."""
    bound, steps, top = 256, 12, 1 << 16
    reached = set()
    for z in range(1, bound + 1):
        x = shortcut(z)
        while x > bound:
            reached.add(x)
            x = shortcut(x)
    count = 0
    for w in range(bound + 1, top + 1):
        x = w
        for _ in range(steps):
            x = shortcut(x)
            if x <= bound:
                break
        count += x <= bound and w in reached
    checker.check(
        f'Y = 256, R = 12: {count} integers up to 2^16 return within R steps and are reached'
        ' from [1, Y]; at most R Y = 3072',
        0 < count <= steps * bound,
    )


def check_family(checker: Checker) -> None:
    """Check the family x = 2^d k - 1 on pseudo-random members."""
    bits = 240
    depth = bits // 12
    length = bits - depth - 1
    bound = 1 << (7 * bits // 8)
    source = random.Random(13528)
    good = True
    light = 0
    for _ in range(60):
        k = (1 << (bits - depth - 1)) + 1 + source.getrandbits(bits - depth - 1)
        x = (1 << depth) * k - 1
        good = good and x.bit_length() == bits
        y = x
        for i in range(depth + 1):
            good = good and y == 3**i * (1 << (depth - i)) * k - 1
            good = good and (y % 2 == 1 or i == depth)
            y = shortcut(y)
        v = 3**depth * k - 1
        ones = 0
        lowest = v
        y = v
        for _ in range(length):
            ones += y % 2
            y = shortcut(y)
            lowest = min(lowest, y)
        if 2 * ones <= length:
            light += 1
            good = good and lowest <= bound
    checker.check(
        f'B = 240: the identities of the family on 60 members; {light} have a word with at most'
        ' half odd letters, and each of these falls to 2^(7B/8) within B - d - 1 steps;'
        ' 3^13 < 2^21',
        good and light > 0 and 3**13 < 2**21,
    )


def lift(word: list[int]) -> int:
    """Return the residue modulo 2^len(word) whose first parities are the word."""
    x = 0
    for i, letter in enumerate(word):
        y = x
        for _ in range(i):
            y = shortcut(y)
        if y % 2 != letter:
            x += 1 << i
    return x


def check_word(checker: Checker) -> None:
    """Check the lower bound for a prescribed word after the target."""
    ctx.prec = 200
    two = arb(2).log()
    ratio = arb(6) / 19
    entropy = -(ratio * ratio.log() + (1 - ratio) * (1 - ratio).log()) / two
    value = arb(19) / 20 * entropy - arb(3) / 10 * arb(3).log() / two - arb(3) / 100
    checker.check(
        '(19/20) H_2(6/19) - (3/10) log2 3 - 3/100 = 0.34926782... > 1/3 > 21/64;'
        ' 19^285 > 6^90 13^195 3^90 2^109',
        bool(abs(value - arb('0.34926782')) < arb('1e-8'))
        and bool(value > arb(1) / 3)
        and Fraction(1, 3) > Fraction(21, 64)
        and 19**285 > 6**90 * 13**195 * 3**90 * 2**109,
    )
    source = random.Random(13529)
    length, weight = 380, 120
    rotations = True
    chosen: list[int] = []
    for _ in range(200):
        word = [1] * weight + [0] * (length - weight)
        source.shuffle(word)
        sums = []
        running = 0
        for letter in word:
            running += length * letter - weight
            sums.append(running)
        cut = sums.index(min(sums)) + 1
        rotated = word[cut:] + word[:cut]
        ones = 0
        for i, letter in enumerate(rotated, start=1):
            ones += letter
            rotations = rotations and length * ones >= weight * i
        chosen = rotated
    checker.check(
        'the rotation after the least running sum has every prefix at or above the mean, 200 words',
        rotations and chosen[0] == 1,
    )
    bits = 400
    prescribed = [1, 0, 1, 1]
    tail = 2 * len(prescribed) + 4
    word = chosen + prescribed + [0] * tail
    residue = lift(word)
    modulus = 1 << len(word)
    good = len(word) <= bits - 1
    starts = 0
    for x in range(residue, 1 << bits, modulus):
        if x < 1 << (bits - 1):
            continue
        starts += 1
        values = [x]
        for letter in word:
            good = good and values[-1] % 2 == letter
            values.append(shortcut(values[-1]))
        target = values[length]
        through = values[: length + len(prescribed) + 1]
        good = (
            good
            and target % 2 == 1
            and sum(value % 2 for value in values[:length]) == weight
            and all(value >= 1 << (bits // 2) for value in through)
            and all(value * 2**length >= 3**weight * x for value in values[: length + 1])
            and values[-1] < min(values[:-1])
        )
    checker.check(
        f'H = 400: {starts} starts carry the chosen word; each reaches the odd target with 120 odd'
        ' steps, stays above 2^200 through the word, and ends below every earlier value',
        good and starts == 1 << (bits - 1 - len(word)),
    )


def odd_list(head: int, end: int) -> list[int]:
    """Return the odd terms from head to end, or an empty list if the orbit misses end."""
    terms = [head]
    while terms[-1] != end and terms[-1] != 1:
        terms.append(syracuse(terms[-1]))
    return terms if terms[-1] == end else []


def passes(terms: list[int]) -> tuple[bool, int]:
    """Return whether the list passes every suffix test at 9/4, and its number of gaps."""
    flags = [exponent(term) > 1 for term in terms[:-1]]
    count = len(terms)
    good = all(4 * (count - i) > 9 * sum(flags[i:]) for i in range(count))
    return good, sum(flags)


def check_shadow(checker: Checker) -> None:
    """Check the finite facts at the target 263."""
    heads = [head for head in range(1, 32, 2) if odd_list(head, 263)]
    suffix = odd_list(161, 263)
    checker.check(
        'below 32 only 27 and 31 reach 263; the suffix from 161 has nine terms and four gaps;'
        ' no list from a head below 32 to 263 passes',
        heads == [27, 31]
        and suffix == [161, 121, 91, 137, 103, 155, 233, 175, 263]
        and passes(suffix) == (False, 4)
        and 4 * 9 - 9 * 4 == 0
        and not any(passes(odd_list(head, 263))[0] for head in heads),
    )
    native = odd_list(27, 263)
    checker.check(
        'from 27 to 263: fourteen exponents with sum 19, and 9 * 2^19 < 3^14',
        len(native) == 15
        and sum(exponent(term) for term in native[:-1]) == 19
        and 9 * 2**19 < 3**14,
    )
    first, second = odd_list(675, 263), odd_list(1807, 263)
    checker.check(
        'the lists from 675 and 1807 to 263 pass: 14 terms and 4 gaps, 15 terms and 4 gaps',
        passes(first) == (True, 4)
        and len(first) == 14
        and Fraction(4 * 14 - 9 * 4, 4 * 14) == Fraction(5, 14)
        and passes(second) == (True, 4)
        and len(second) == 15
        and Fraction(4 * 15 - 9 * 4, 4 * 15) == Fraction(2, 5),
    )


def check_moment(checker: Checker) -> None:
    """Check the constants of the inverse moment at theta = 3/2."""
    ctx.prec = 200
    rate = arb(3).sqrt() / (arb(2) ** (arb(3) / 2) - 1)
    checker.check(
        'a = sqrt(3)/(2^(3/2) - 1) = 0.94729... < 19/20; ((3/25) 263)^(3/2) < 32^(3/2) < 182',
        bool(abs(rate - arb('0.94729')) < arb('1e-5'))
        and bool(rate < arb(19) / 20)
        and Fraction(3, 25) * 263 < 32
        and 32**3 < 182**2,
    )


def check_blocks_of_five(checker: Checker) -> None:
    """Check the family of starts built from blocks of five letters, at 46 bits."""
    bits, blocks = 46, 5
    horizon = 9 * bits // 8
    good = True
    starts = set()
    ends = set()
    for code in range(5**blocks):
        word = [1] * 10
        for _ in range(blocks):
            block = [1] * 5
            block[code % 5] = 0
            code //= 5
            word += block
        word += [1] * (bits - 1 - len(word))
        start = lift(word) + (1 << (bits - 1))
        values = [start]
        for _ in range(horizon):
            values.append(shortcut(values[-1]))
        good = (
            good
            and [value % 2 for value in values[: bits - 1]] == word
            and len(set(values)) == len(values)
            and min(values) == start
        )
        odd_count = 0
        for t in range(1, horizon + 1):
            odd_count += values[t - 1] % 2
            good = good and 3**odd_count > 2**t
        flags = []
        previous = None
        for index in range(bits - 1):
            if word[index]:
                if previous is not None:
                    flags.append(index - previous > 1)
                previous = index
        terms = len(flags) + 1
        good = good and terms == 40 and 16 * sum(flags) <= 7 * terms
        for i in range(terms):
            good = good and terms - i >= 4 * sum(flags[i:])
        starts.add(start)
        ends.add(values[bits - 2])
    checker.check(
        'h = 46: 3,125 words of blocks of five; distinct starts and last odd terms; 51 distinct'
        ' terms at least the start; odd density above 1/log2 3; four terms per gap on every suffix',
        good and len(starts) == 5**blocks and len(ends) == 5**blocks,
    )
    checker.check(
        '(log2 5)/5 > 21/64 and (log2 5)/(4 log2 3) > 21/64: 5^64 > 2^105 and 5^16 > 3^21',
        5**64 > 2**105 and 5**16 > 3**21,
    )


def main() -> int:
    """Run every check and return the exit status."""
    evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_table(checker)
    check_excursions(checker)
    check_family(checker)
    check_word(checker)
    check_shadow(checker)
    check_moment(checker)
    check_blocks_of_five(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
