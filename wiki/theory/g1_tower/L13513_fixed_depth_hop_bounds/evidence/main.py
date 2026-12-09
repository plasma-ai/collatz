#!/usr/bin/env python3
"""Exact checks for L13513 (lower bounds for followers at one depth).

T is the shortcut map: T(x) = x/2 for even x and (3x + 1)/2 for odd x. At
depth d put a = floor(d log2 3) - 2, D = 3^d, A = 2^a, c = D - 2^d,
s = A/D and v = c/D. A follower of a word b_0 ... b_(k-1) is a positive
integer whose parity word begins with the blocks 1^d 0^(a-d+b_i); its heads
X_i are its values at the starts of the blocks.

Checks (section numbers are those of the proof page):

1. Section 1, on actual followers. For depths 7 to 11 and sampled words of
   up to 12 letters, the least follower and two larger ones: the parity
   word, step by step; the rows (1.1); the growth (1.2); the residues of
   the heads; and the unrolled row (2.1).
2. Section 2, the polynomial pair. On the same followers, for orders 1 to
   4 at every cut that leaves enough blocks: a kernel vector gives a pair
   (Q, P) with Q(0) not 0, joint degree p at most m and contact at least
   m + p + 1, not both vanishing at s; its norm is within the bound of
   (2.2); |P(s)| < 2 |Q|_1; and D^(p+1) (X_i Q(s) + v P(s)) is an integer
   divisible by 2^(a (m + p + 1)).
3. Section 4, the grouped variable. For paired words at the same depths:
   Z_i = sigma Z_(i+1) - eps_i; B Z_i is the integer of the proof;
   B < D^4 and v_2(B) = a; 4X < Z_0 < 30X; and the two growth bounds.
4. Section 7. Equal factors: for words with a repeated factor of 2r
   letters, 2^(d+1) (AD)^r divides the difference of the two central
   heads, which is positive. Widths: over all 1024 words of ten letters,
   the widths below 1 are at most 9/10, the word 0^9 1 has width 9/10,
   and every word of width below 1 has at most j + 1 factors of each
   length j.
5. The constants at the ends of their ranges. 3^65 > 2^103 and 3^41 < 2^65.
   Section 2: for every depth from 256 to 300 and every k from d + 1 to
   a^2/256, the five inequalities on m = ceil(16k/a). Sections 3 to 6:
   the inequalities that are used at a threshold, at that threshold.
6. Controls, section 8. At depth 7 the rational -2059/1675 is fixed by
   the hop with letter 0 and follows 0^6. A positive rational below 1
   follows the prefix of a follower. On 1^r 0^r the least value of the
   largest prefix error is r/3.

What the run cannot show: the bounds themselves. Their ranges begin at
depth 256, where no follower can be enumerated; the run exercises the
constructions at small depths and the constants at the thresholds. All
arithmetic is exact, in integers and rationals. The program reads no input
and writes no file. Exit status 0 means every check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13513_fixed_depth_hop_bounds/evidence/main.py

Runtime: a few seconds.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from itertools import product
from math import lcm

from tools import Checker, evidence_parser

ALPHA_LOW = Fraction(103, 65)
ALPHA_HIGH = Fraction(65, 41)


class Stream:
    """A fixed pseudo-random sequence."""

    def __init__(self, seed: int) -> None:
        """Start the sequence at a seed."""
        self.state = seed

    def below(self, bound: int) -> int:
        """Return the next value, reduced modulo a bound."""
        self.state = (self.state * 6364136223846793005 + 1442695040888963407) % 2**64
        return (self.state >> 33) % bound

    def word(self, length: int) -> list[int]:
        """Return the next word of a given length."""
        return [self.below(2) for _ in range(length)]


class Depth:
    """The constants of one depth and the followers of its words."""

    def __init__(self, d: int) -> None:
        """Set a, D, A and c for the depth d."""
        self.d = d
        self.big = 3**d
        self.a = self.big.bit_length() - 3
        self.small = 1 << self.a
        self.toll = self.big - (1 << d)

    def least(self, word: list[int]) -> tuple[int, int]:
        """Return the least follower of a word and the modulus of its cylinder."""
        power, exponent, total = 1, 0, 0
        for letter in word:
            total = self.big * total + (self.toll << exponent)
            power *= self.big
            exponent += self.a + letter
        modulus = 1 << exponent
        follower = -total * pow(power, -1, modulus) % modulus
        return follower or modulus, modulus

    def heads(self, word: list[int], x: int) -> list[int] | None:
        """Return the heads of x along the word by (1.1), or None if one is not integral."""
        found = [x]
        for letter in word:
            numerator = self.big * found[-1] + self.toll
            if numerator % (self.small << letter):
                return None
            found.append(numerator >> (self.a + letter))
        return found

    def follows(self, word: list[int], x: Fraction) -> bool:
        """Return whether the parity word of x begins with the blocks of the word."""
        numerator, denominator = x.numerator, x.denominator
        for letter in word:
            for _ in range(self.d):
                if numerator % 2 == 0:
                    return False
                numerator = (3 * numerator + denominator) // 2
            for _ in range(self.a - self.d + letter):
                if numerator % 2:
                    return False
                numerator //= 2
        return True


def evaluate(polynomial: list[int], point: Fraction) -> Fraction:
    """Return the value of an integer polynomial at a rational point."""
    value = Fraction(0)
    for coefficient in reversed(polynomial):
        value = value * point + coefficient
    return value


def trim(polynomial: list[int]) -> list[int]:
    """Return the polynomial without trailing zero coefficients."""
    while len(polynomial) > 1 and polynomial[-1] == 0:
        polynomial = polynomial[:-1]
    return polynomial


def strip_factor(polynomial: list[int], depth: Depth) -> list[int]:
    """Return the quotient of an integer polynomial by D z - A."""
    rest = list(polynomial)
    quotient = [0] * (len(rest) - 1)
    for j in range(len(rest) - 1, 0, -1):
        quotient[j - 1] = rest[j] // depth.big
        rest[j - 1] += depth.small * quotient[j - 1]
    return trim(quotient) if quotient else [0]


def pair(series: list[int], m: int, depth: Depth) -> tuple[list[int], list[int], int]:
    """Return (Q, P, p) of section 2 for the first 2m + 1 coefficients of a series."""
    rows = [
        [Fraction(series[i - j]) for j in range(m + 1)] for i in range(m + 1, 2 * m + 1)
    ]
    pivots: list[int] = []
    for column in range(m + 1):
        rank = len(pivots)
        chosen = next((i for i in range(rank, m) if rows[i][column]), None)
        if chosen is None:
            continue
        rows[rank], rows[chosen] = rows[chosen], rows[rank]
        lead = rows[rank][column]
        rows[rank] = [value / lead for value in rows[rank]]
        for i in range(m):
            if i != rank and rows[i][column]:
                factor = rows[i][column]
                rows[i] = [
                    value - factor * other
                    for value, other in zip(rows[i], rows[rank], strict=True)
                ]
        pivots.append(column)
    free = next(column for column in range(m + 1) if column not in pivots)
    kernel = [Fraction(0)] * (m + 1)
    kernel[free] = Fraction(1)
    for i, column in enumerate(pivots):
        kernel[column] = -rows[i][free]
    common = lcm(*(value.denominator for value in kernel))
    q = trim([int(value * common) for value in kernel])
    p = trim(
        [
            sum(q[j] * series[i - j] for j in range(min(len(q), i + 1)))
            for i in range(m + 1)
        ]
    )
    while q[0] == 0:
        q, p = q[1:], (p[1:] if len(p) > 1 else [0])
    point = Fraction(depth.small, depth.big)
    while evaluate(q, point) == 0 and evaluate(p, point) == 0:
        q, p = strip_factor(q, depth), strip_factor(p, depth)
    return q, p, max(len(q), len(p)) - 1


def samples(quick: bool) -> list[tuple[Depth, list[int], int]]:
    """Return (depth, word, follower) for the sampled words and three followers each."""
    stream = Stream(20261130)
    cases = []
    for d in range(7, 10 if quick else 12):
        depth = Depth(d)
        for length in (1, 2, 3, 5, 8, 12):
            for _ in range(2 if quick else 4):
                word = stream.word(length)
                least, modulus = depth.least(word)
                cases.extend(
                    (depth, word, least + lift * modulus) for lift in (0, 1, 5)
                )
    return cases


def check_setting(checker: Checker, quick: bool) -> None:
    """Check 1: section 1 on actual followers."""
    flags = [True] * 5
    for depth, word, x in samples(quick):
        heads = depth.heads(word, x)
        flags[0] &= heads is not None and depth.follows(word, Fraction(x))
        if heads is None:
            continue
        point = Fraction(depth.small, depth.big)
        ratio = Fraction(depth.toll, depth.big)
        weight = 0
        for i, letter in enumerate(word):
            flags[1] &= heads[i] == -ratio + (1 << letter) * point * heads[i + 1]
            flags[2] &= (
                (heads[i + 1] << (depth.a + letter)) > depth.big * heads[i]
                and ((heads[i + 1] + 2) << (depth.a + letter))
                < depth.big * (heads[i] + 2)
                and 2 << (depth.a + letter) < depth.big < 8 << (depth.a + letter)
            )
            flags[3] &= (heads[i] + 1) % (1 << depth.d) == 0 and (
                depth.big * heads[i] + depth.toll
            ) % depth.small == 0
            weight += letter
        series = [1]
        for letter in word:
            series.append(series[-1] << letter)
        length = len(word)
        unrolled = -ratio * sum(series[j] * point**j for j in range(length))
        flags[4] &= x == unrolled + series[length] * point**length * heads[length]
    labels = (
        'the parity word, step by step, and integral heads',
        'the rows (1.1)',
        'the growth (1.2), with each multiplier between 2 and 8',
        'every head is -1 modulo 2^d and -v modulo A',
        'the unrolled row (2.1)',
    )
    for label, flag in zip(labels, flags, strict=True):
        checker.check(f'followers at depths 7 and above: {label}', flag)


def check_pairs(checker: Checker, quick: bool) -> None:
    """Check 2: the polynomial pair of section 2."""
    flags = [True] * 4
    built = 0
    for depth, word, x in samples(quick):
        heads = depth.heads(word, x)
        point = Fraction(depth.small, depth.big)
        ratio = Fraction(depth.toll, depth.big)
        for m in range(1, 5):
            for cut in range(len(word) - 2 * m):
                series = [1]
                for letter in word[cut:]:
                    series.append(series[-1] << letter)
                q, p, degree = pair(series, m, depth)
                contact = m + degree + 1
                built += 1
                flags[0] &= (
                    q[0] != 0
                    and degree <= m
                    and all(
                        sum(q[j] * series[i - j] for j in range(min(len(q), i + 1)))
                        == (p[i] if i < len(p) else 0)
                        for i in range(contact)
                    )
                    and (evaluate(q, point) != 0 or evaluate(p, point) != 0)
                )
                norm = sum(abs(value) for value in q)
                flags[1] &= norm <= 1 << (4 * m * m)
                flags[2] &= abs(evaluate(p, point)) < 2 * norm
                cleared = depth.big ** (degree + 1) * (
                    heads[cut] * evaluate(q, point) + ratio * evaluate(p, point)
                )
                flags[3] &= (
                    cleared.denominator == 1
                    and cleared.numerator % (1 << (depth.a * contact)) == 0
                )
    labels = (
        'Q(0) is not 0, the joint degree p is at most m, the contact is at least '
        'm + p + 1, and Q and P do not both vanish at s',
        'the norm of Q is at most 2^(4 m^2)',
        '|P(s)| < 2 |Q|_1',
        'D^(p+1) (X_i Q(s) + v P(s)) is an integer divisible by 2^(a (m + p + 1))',
    )
    for label, flag in zip(labels, flags, strict=True):
        checker.check(f'{built} pairs of orders 1 to 4: {label}', flag)


def check_grouped(checker: Checker, quick: bool) -> None:
    """Check 3: the grouped variable of section 4 on paired words."""
    stream = Stream(41)
    flags = [True] * 4
    tested = 0
    for d in range(7, 10 if quick else 12):
        depth = Depth(d)
        big, small = depth.big**2, 2 * depth.small**2
        sigma = Fraction(small, big)
        shift = Fraction(depth.toll * (depth.big + depth.small), big)
        scale = Fraction(depth.toll * depth.small, big)
        common = depth.toll * depth.small * (big - small)
        for groups in (1, 2, 4, 7):
            digits = stream.word(groups)
            word = [letter for digit in digits for letter in (digit, 1 - digit)]
            least, modulus = depth.least(word)
            for x in (least, least + 3 * modulus):
                heads = depth.heads(word, x)
                grouped = [
                    (heads[2 * i] + shift / (1 - sigma)) / scale
                    for i in range(groups + 1)
                ]
                tested += 1
                flags[0] &= all(
                    grouped[i] == sigma * grouped[i + 1] - digits[i]
                    for i in range(groups)
                )
                flags[1] &= all(
                    common * grouped[i]
                    == big
                    * (
                        (big - small) * heads[2 * i]
                        + depth.toll * (depth.big + depth.small)
                    )
                    for i in range(groups + 1)
                )
                flags[2] &= (
                    common < depth.big**4
                    and common % depth.small == 0
                    and (common // depth.small) % 2 == 1
                    and 4 * x < grouped[0] < 30 * x
                )
                flags[3] &= all(
                    grouped[i] * small**i >= grouped[0] * big**i
                    and (grouped[i] + 2) * small**i <= (grouped[0] + 2) * big**i
                    for i in range(groups + 1)
                )
    labels = (
        'Z_i = sigma Z_(i+1) - eps_i',
        'B Z_i = D^2 ((D^2 - 2A^2) X_(2i) + c (D + A))',
        'B < D^4, v_2(B) = a, and 4X < Z_0 < 30X',
        '2^(gamma i) Z_0 <= Z_i and Z_i + 2 <= 2^(gamma i) (Z_0 + 2)',
    )
    for label, flag in zip(labels, flags, strict=True):
        checker.check(f'{tested} followers of paired words: {label}', flag)


def width(word: tuple[int, ...]) -> Fraction:
    """Return the width of a word, by the breakpoints of its range function."""
    length = len(word)
    sums = [0]
    for letter in word:
        sums.append(sums[-1] + letter)
    slopes = {Fraction(0), Fraction(1)}
    for i in range(length + 1):
        for j in range(i):
            slope = Fraction(sums[i] - sums[j], i - j)
            if 0 <= slope <= 1:
                slopes.add(slope)
    best = None
    for slope in slopes:
        errors = [sums[i] - slope * i for i in range(length + 1)]
        spread = max(errors) - min(errors)
        if best is None or spread < best:
            best = spread
    return best


def check_width(checker: Checker, quick: bool) -> None:
    """Check 4: section 7."""
    stream = Stream(7)
    divides = True
    tested = 0
    for d in range(7, 9 if quick else 11):
        depth = Depth(d)
        for r in (1, 2, 3):
            for gap in (1, 2, 5):
                factor = stream.word(2 * r)
                word = (
                    stream.word(2)
                    + factor
                    + stream.word(gap - 1)
                    + factor
                    + stream.word(2)
                )
                first = 2 + r
                second = first + 2 * r + gap - 1
                if word[first - r : first + r] != word[second - r : second + r]:
                    divides = False
                least, modulus = depth.least([*word, 0])
                for x in (least, least + modulus):
                    heads = depth.heads(word, x)
                    difference = heads[second] - heads[first]
                    tested += 1
                    divides &= (
                        difference > 0
                        and difference % ((2 << d) * (depth.small * depth.big) ** r)
                        == 0
                    )
    checker.check(
        f'{tested} followers of words with a repeated factor of 2r letters: '
        f'2^(d+1) (AD)^r divides the positive difference of the central heads',
        divides,
    )
    below = []
    few = True
    for word in product((0, 1), repeat=10):
        value = width(word)
        if value < 1:
            below.append(value)
            for size in range(1, 11):
                factors = {word[start : start + size] for start in range(11 - size)}
                few &= len(factors) <= size + 1
    checker.check(
        'over the 1024 words of ten letters, the largest width below 1 is 9/10, '
        'and 0^9 1 has it',
        max(below) == Fraction(9, 10) and width((0,) * 9 + (1,)) == Fraction(9, 10),
    )
    checker.check(
        'the words of ten letters and width below 1 number 136, and each has at most '
        'j + 1 factors of each length j',
        few and len(below) == 136,
    )


def log_floor(value: int) -> int:
    """Return floor(log2 value)."""
    return value.bit_length() - 1


def check_constants(checker: Checker, quick: bool) -> None:
    """Check 5: the constants at the ends of their ranges."""
    checker.check(
        '3^65 > 2^103 and 3^41 < 2^65, so 103/65 < log2 3 < 65/41 and 3 log2 3 - 3/4 > 4 + 1/260',
        3**65 > 2**103
        and 3**41 < 2**65
        and 3 * ALPHA_LOW - Fraction(3, 4) == 4 + Fraction(1, 260),
    )
    grid = True
    counted = 0
    for d in range(256, 266 if quick else 301):
        a = (3**d).bit_length() - 3
        for k in range(d + 1, a * a // 256 + 1):
            m = -(-16 * k // a)
            counted += 1
            grid &= (
                16 * k <= m * a <= 18 * k
                and 4 * m * m * 256 <= 1296 * k
                and 2 * m + 1 <= k
                and m + m * (m + 1) // 2 + 2 <= k
                and 16 * k - 3 * (m + 1) > 7 * k + 1 + 4 * m * m
                and a < 2 * d < 2 * k
            )
    checker.check(
        f'section 2: the inequalities on m = ceil(16k/a) at each of {counted} pairs '
        f'(d, k) with d from 256 and d < k <= a^2/256',
        grid and counted > 0,
    )
    third = all(
        32 * (6 * log_floor(a) + 6 + 1850) < 7 * a
        for a in (2**14, 2**15, 2**17, 2**20, 2**30)
    )
    checker.check('section 3: (6 log a + 1850)/a < 7/32 at a = 2^14 and beyond', third)
    d = 10**7
    fourth = (
        Fraction(250, d) + Fraction(128 * (150 * d + 305), d * d) < Fraction(1, 400)
        and Fraction(1, 400) < Fraction(1, 260)
        and Fraction(3, 2) * (2 * ALPHA_LOW - Fraction(1, 2)) == 4 + Fraction(1, 260)
        and Fraction(9, 4) > Fraction(256, 128)
    )
    checker.check(
        'section 4: at d = 10^7 and k >= d^2/128 the two error terms of (4.1) are below '
        '1/400 < 1/260, and (3/2)^2 d^2/256 >= d^2/128',
        fourth,
    )
    fifth = 2 * (Fraction(9, 2) + Fraction(log_floor(d + 1) + 1, 2)) < Fraction(
        d, 300
    ) and (
        2 * ALPHA_LOW * d - 3 - Fraction(835, 1000) * d - 12 > Fraction(232, 100) * d
    )
    checker.check(
        'section 5: at d = 10^7, 4.5 + log(d + 1)/2 < d/600 and G > 2.32 d',
        fifth,
    )
    d = 10**6
    step = -(-d // 100) + 1
    delta = Fraction(d, 2) + 2 * step + 1
    sixth = (
        ALPHA_LOW * d - delta - 6 > d
        and (ALPHA_LOW * d - delta - 6) / (2 * delta + 6) > Fraction(1022, 1000)
        and ALPHA_HIGH * d + delta < Fraction(211, 100) * d
    )
    checker.check(
        'section 6: at d = 10^6, G > d, G/(2 delta + 2 (h - a)) > 1.022 and '
        'h + delta < 2.11 d',
        sixth,
    )


def check_controls(checker: Checker) -> None:
    """Check 6: the controls of section 8."""
    depth = Depth(7)
    fixed = Fraction(-depth.toll, depth.big - depth.small)
    checker.check(
        'at depth 7 the rational -2059/1675 satisfies A x = D x + c and follows 0^6',
        fixed == Fraction(-2059, 1675)
        and depth.small * fixed == depth.big * fixed + depth.toll
        and depth.follows([0] * 6, fixed),
    )
    word = [1, 0, 0, 1, 1]
    least, modulus = depth.least(word)
    small = Fraction(least, 1 + modulus)
    checker.check(
        'a positive rational below 1 follows the five blocks of a follower at depth 7',
        0 < small < 1
        and depth.follows(word, small)
        and depth.follows(word, Fraction(least)),
    )
    errors = True
    for r in (3, 6, 9):
        word = [1] * r + [0] * r
        slopes = {Fraction(p, q) for q in range(1, 2 * r + 1) for p in range(q + 1)}
        least_error = min(
            max(abs(sum(word[:j]) - slope * j) for j in range(2 * r + 1))
            for slope in slopes
        )
        errors &= least_error == Fraction(r, 3)
    checker.check(
        'on 1^r 0^r the least value of the largest prefix error is r/3, for r = 3, 6, 9',
        errors,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_setting(checker, args.quick)
    check_pairs(checker, args.quick)
    check_grouped(checker, args.quick)
    check_width(checker, args.quick)
    check_constants(checker, args.quick)
    check_controls(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
