#!/usr/bin/env python3
"""Exact checks for L13508 (no first stage of a certificate for two block pairs).

Notation: a numeral is a string L s_1 ... s_n R over the letters f, t, 0, 1,
2, read from the left from the value 1: f sends v to 2v, t to 2v + 1 and the
digit i to 3v + i. The nine transports keep the value. A system is a pair of
block rules; in the notation of the proof page it has Q = 2^q, a multiplier
a and offsets b_0, b_1, and block j sends z to (a z + b_j)/Q on one residue
class modulo Q. The first system (q, a, b) = (3, 9, (0, 1)) has the rules
fffR -> 00R and tttR -> 22R; the second (7, 243, (287, 251)) has
tfttfttR -> 20111R and ftfftttR -> 02211R.

What is checked (section names are those of the proof page):

 1. Section 0, the rules. Both sides of every transport are the same
    affine map of the value. Each block rule is the stated map on the
    stated residue class. On every start below a bound the rewritten
    numeral normalizes under the transports alone to the numeral of the
    image. The first system is the pair of parity blocks 110, 101 of the
    shortcut map in the coordinate g = (x + 5)/2, and the second is the
    pair 1101110, 1110110 in the native coordinate.
 2. Sections A5 and C1, segments. For every word of length at most 6 and
    for longer random words, the residue r and the constant c are
    computed, the bounds on C, r and c hold, every lift r + Q^N t follows
    the word step by step and ends at c + a^N t, and for words of length
    at most 2 no other residue follows the word.
 3. Section A4, pullbacks in the first system. For every prefix of length
    at most 7 that ends in the opposite letter, the pullback of the fixed
    point is -A/9^J with the stated A, lies strictly between -1 and 0, has
    A prime to 3, and its residue follows the prefix and then the constant
    tail. The order of 2 modulo 9^J is 2 * 3^(2J-1) for J <= 8. For J = 3
    and J = 4 the numbers h_j run through every unit once in a period, the
    top H bits of the padded residue are floor(2^H h_j / 9^J), and each
    cell of H bits is met within 2 of the mean, for H <= 6.
 4. Section C2, pullbacks in the second system. The fixed points are
    -b_i/115. For every prefix of length at most 4 ending in the opposite
    letter the pullback in lowest terms has denominator 115 * 3^(5J-2) and
    lies strictly between -3 and -2. The orders of 2 modulo 5, 23 and 115
    are 4, 11 and 44, and 3 divides 2^44 - 1 exactly once. For J = 1 and
    J = 2 the numbers h_l are units in (0, D), floor(2^l h_l / D) is
    r_l + 2, the top H bits agree for l >= H + 7, and on each index class
    modulo 44 they fill one residue class modulo 345 and meet each cell
    of H bits within 1 of the mean.
 5. Sections B4 and C4, packets. Changing one letter of a word translates
    its residue by the stated amount, of 2-adic valuation 3l in the first
    system and 7l + 2 in the second. The valuations of 9^(2^t) - 1 and
    of 243^(2^(t+1)) - 1 are t + 3. For three coins the mean interval
    energy over the multipliers 1 modulo 8 is 2^(-I) (l_0 - l_0^2/n_0)
    exactly, with a translation that depends on the multiplier, and the
    passage from intervals to cells holds for every multiplier.
 6. The statement in dimension one. Every assignment with entries from 0
    to K over the naturals, and with entries bottom or from 0 to K over
    the arctic semiring, is enumerated for both systems. The number of
    assignments weak on all eleven rules is pinned, and none of them is
    strict on either block rule.
 7. Control. For the contracting pair fffR -> 0R, tttR -> 2R the same
    enumeration finds assignments weak on all rules and strict on both
    block rules.
 8. The statement in dimension two with the smallest entries, by a
    solver: over the naturals with entries 0 and 1 for both systems, and
    over the arctic semiring with entries bottom, 0 and 1 for the first
    system, no weak interpretation is strict on a block rule. The solver
    finds an interpretation for the contracting control, and one for the
    first system with one of its two block rules removed, with entries
    up to 2.
 9. The arithmetic form that the research page states. For the first
    system in the native coordinate, with the maps (9x + 5)/8 and
    (9x + 7)/8, and for the second system: no end of a word of j blocks
    is congruent modulo Q^j to the least start of a word of j blocks,
    for j up to 14, and the least positive start of 2j blocks exceeds
    Q^j for j up to 7. For the first system that least start is pinned
    at j = 5, 6, 7; divided by Q^j it is 113, 42 and 5.

K is 4 in the full run and 2 with --quick. With --quick, check 4 runs
J = 1 only, check 8 runs one search, and check 9 stops at j = 10 and at
j = 5 for the least starts.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction/evidence/main.py

Dependencies: the repository environment (numpy, z3-solver). The program
reads no input and writes no file. Exit status 0 means every check passed.

The checks confirm the arithmetic that the proof uses and test the
statement in dimension one and, for the smallest entries, in dimension
two. They do not check the comparison of growth rates that carries the
proof in every dimension.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from itertools import product
from math import gcd

import numpy as np
import z3

from tools import Checker, evidence_parser

SYMBOLS = ('f', 't', '0', '1', '2', 'L', 'R')
VALUE = {'f': (2, 0), 't': (2, 1), '0': (3, 0), '1': (3, 1), '2': (3, 2)}
INNER = (
    ('f0', '0f'),
    ('f1', '0t'),
    ('f2', '1f'),
    ('t0', '1t'),
    ('t1', '2f'),
    ('t2', '2t'),
)
LEFT = (('L0', 'Lt'), ('L1', 'Lff'), ('L2', 'Lft'))
BOTTOM = -1000
# (semiring, bound, system) -> number of assignments weak on all eleven rules
WEAK = {
    ('natural', 2, 'first'): 75633,
    ('natural', 2, 'second'): 90939,
    ('arctic', 2, 'first'): 695035,
    ('arctic', 2, 'second'): 879343,
    ('natural', 4, 'first'): 23598200,
    ('natural', 4, 'second'): 26594280,
    ('arctic', 4, 'first'): 91417051,
    ('arctic', 4, 'second'): 106790038,
}
# (semiring, bound) -> assignments strict on both rules of the control
CONTROL = {
    ('natural', 2): 54,
    ('arctic', 2): 52137,
    ('natural', 4): 2820,
    ('arctic', 4): 4105558,
}
# solver searches in dimension two: (semiring, largest entry, system)
SEARCHES = (
    ('natural', 1, 'first'),
    ('natural', 1, 'second'),
    ('arctic', 1, 'first'),
)
QUICK_SEARCHES = (('natural', 1, 'first'),)
# solver controls in dimension two, which must have an interpretation
FOUND = (('natural', 1), ('arctic', 2))
# one block rule of the first system alone: (semiring, largest entry, rule)
SINGLES = (('natural', 2, 0), ('natural', 2, 1), ('arctic', 2, 0))
QUICK_SINGLES = (('natural', 2, 0),)
WIDTH = 24
CUTS = 14
QUICK_CUTS = 10
# j -> least positive start of 2j blocks, first pair in the native coordinate
LEAST = {5: 3711083, 6: 11090041, 7: 11090041}


class Sequence:
    """A fixed pseudo-random sequence of integers."""

    def __init__(self, seed: int) -> None:
        """Start the sequence at the given state."""
        self.state = seed

    def bit(self) -> int:
        """Return the next bit."""
        self.state = (self.state * 6364136223846793005 + 1442695040888963407) % 2**64
        return (self.state >> 40) & 1

    def word(self, length: int) -> list[int]:
        """Return a word of the given length."""
        return [self.bit() for _ in range(length)]


class System:
    """One pair of block rules."""

    def __init__(
        self, name: str, q: int, a: int, offsets: tuple[int, int], rules: tuple
    ) -> None:
        """Store the constants and compute the two guarded residues."""
        self.name = name
        self.q = q
        self.big = 2**q
        self.a = a
        self.offsets = offsets
        self.rules = rules
        inverse = pow(a, -1, self.big)
        self.guards = tuple(-b * inverse % self.big for b in offsets)

    def step(self, z: int, letter: int) -> int | None:
        """Return the image of z under one block, or None off its class."""
        if z % self.big != self.guards[letter]:
            return None
        return (self.a * z + self.offsets[letter]) // self.big

    def follow(self, z: int, word: list[int]) -> int | None:
        """Return the end of the segment from z along the word, or None."""
        for letter in word:
            z = self.step(z, letter)
            if z is None:
                return None
        return z

    def constants(self, word: list[int]) -> tuple[int, int, int]:
        """Return C, r and c for the word."""
        length = len(word)
        power = self.a**length
        modulus = self.big**length
        total = sum(
            self.offsets[letter] * self.big**place * self.a ** (length - 1 - place)
            for place, letter in enumerate(word)
        )
        residue = -total * pow(power, -1, modulus) % modulus
        return total, residue, (power * residue + total) // modulus

    def pullback(self, prefix: list[int], target: Fraction) -> Fraction:
        """Return the rational that follows the prefix and reaches the target."""
        point = target
        for letter in reversed(prefix):
            point = (self.big * point - self.offsets[letter]) / self.a
        return point


FIRST = System('first', 3, 9, (0, 1), (('fffR', '00R'), ('tttR', '22R')))
SECOND = System(
    'second', 7, 243, (287, 251), (('tfttfttR', '20111R'), ('ftfftttR', '02211R'))
)
SYSTEMS = (FIRST, SECOND)
CONTROL_RULES = (('fffR', '0R'), ('tttR', '2R'))


def affine(word: str) -> tuple[int, int]:
    """Return the map v -> alpha v + beta of a word without markers."""
    alpha, beta = 1, 0
    for letter in word:
        slope, shift = VALUE[letter]
        alpha, beta = slope * alpha, slope * beta + shift
    return alpha, beta


def numeral(value: int) -> str:
    """Return the canonical numeral of a positive integer."""
    digits = bin(value)[3:]
    return 'L' + digits.replace('0', 'f').replace('1', 't') + 'R'


def normalize(string: str) -> tuple[str, int]:
    """Apply transports until none applies; return the result and the count."""
    count = 0
    changed = True
    while changed:
        changed = False
        for left, right in INNER + LEFT:
            place = string.find(left)
            if place >= 0:
                string = string[:place] + right + string[place + len(left) :]
                count += 1
                changed = True
                break
    return string, count


def shortcut(x: int) -> int:
    """Return the image of x under the shortcut map."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def parities(x: int, length: int) -> tuple[str, int]:
    """Return the first parities of x and the value after them."""
    word = ''
    for _ in range(length):
        word += str(x % 2)
        x = shortcut(x)
    return word, x


def order(base: int, modulus: int, claimed: int, primes: tuple[int, ...]) -> bool:
    """Decide whether the claimed number is the order of the base."""
    if pow(base, claimed, modulus) != 1:
        return False
    return all(
        claimed % prime or pow(base, claimed // prime, modulus) != 1 for prime in primes
    )


def valuation(value: int, prime: int) -> int:
    """Return the exponent of the prime in a non-zero integer."""
    count = 0
    while value % prime == 0:
        value //= prime
        count += 1
    return count


def residues(top: int, bottom: int, first: int, count: int) -> list[tuple]:
    """Return (l, r_l, k_l) for the 2-adic number -top/bottom with odd bottom.

    r_l is its residue modulo 2^l and k_l = (bottom r_l + top)/2^l, both built
    one binary digit at a time, for count values of l from the first.
    """
    residue, quotient = 0, top
    rows = []
    for place in range(first + count):
        if place >= first:
            rows.append((place, residue, quotient))
        bit = quotient % 2
        residue += bit << place
        quotient = (quotient + bit * bottom) // 2
    return rows


def check_rules(checker: Checker) -> None:
    """Check 1: the rules as maps of the value, and the two readings."""
    same = all(affine(left) == affine(right) for left, right in INNER)
    checker.check('the six inner transports keep the value', same)
    start = all(
        affine(left[1:])[0] + affine(left[1:])[1]
        == affine(right[1:])[0] + affine(right[1:])[1]
        for left, right in LEFT
    )
    checker.check('the three transports at the left marker keep the value', start)
    for system in SYSTEMS:
        maps = True
        for letter, (left, right) in enumerate(system.rules):
            guard = system.guards[letter]
            image = (system.a * guard + system.offsets[letter]) // system.big
            maps &= affine(left[:-1]) == (system.big, guard)
            maps &= affine(right[:-1]) == (system.a, image)
        checker.check(f'{system.name} system: each rule is its block map', maps)
        bound = 40 * system.big
        literal = True
        for value in range(system.big + 1, bound):
            for letter, (left, right) in enumerate(system.rules):
                image = system.step(value, letter)
                if image is None:
                    continue
                string = numeral(value)
                literal &= string.endswith(left)
                rewritten = string[: -len(left)] + right
                literal &= normalize(rewritten)[0] == numeral(image)
        checker.check(
            f'{system.name} system: rewriting and transports give the image '
            f'below {bound}',
            literal,
        )
    blocks = True
    for x in range(1, 4001, 2):
        g = (x + 5) // 2
        word, after = parities(x, 3)
        for letter, block in enumerate(('110', '101')):
            entered = word == block and after % 2 == 1
            blocks &= entered == (g % 8 == FIRST.guards[letter])
            if entered:
                blocks &= after == 2 * FIRST.step(g, letter) - 5
    checker.check('first system: the blocks 110 and 101 in g = (x + 5)/2', blocks)
    native = True
    for z in range(1, 4001):
        word, after = parities(z, 7)
        for letter, block in enumerate(('1101110', '1110110')):
            native &= (word == block) == (z % 128 == SECOND.guards[letter])
            if word == block:
                native &= after == SECOND.step(z, letter)
    checker.check('second system: the blocks 1101110 and 1110110', native)


def check_segments(checker: Checker) -> None:
    """Check 2: residues, constants and actual segments."""
    sequence = Sequence(20261130)
    for system in SYSTEMS:
        words = [
            list(word) for size in range(1, 7) for word in product((0, 1), repeat=size)
        ]
        words += [sequence.word(size) for size in (10, 25, 60, 60)]
        bounds = True
        segments = True
        for word in words:
            length = len(word)
            power = system.a**length
            modulus = system.big**length
            total, residue, constant = system.constants(word)
            bounds &= 0 <= constant < power
            if system is FIRST:
                bounds &= 0 <= total <= power - modulus
            else:
                bounds &= 0 < 115 * total <= 287 * (power - modulus)
                bounds &= 2 * total < 5 * power
                bounds &= residue <= modulus - 37
                bounds &= constant > 0
            for lift in (1, 2, 3 + sequence.state % 1000, 2**200 + 1):
                start = residue + modulus * lift
                segments &= system.follow(start, word) == constant + power * lift
        checker.check(f'{system.name} system: the bounds on C, r and c', bounds)
        checker.check(
            f'{system.name} system: every lift follows its word to c + P t', segments
        )
        unique = True
        for size in (1, 2):
            modulus = system.big**size
            for word in product((0, 1), repeat=size):
                residue = system.constants(list(word))[1]
                followers = [
                    z
                    for z in range(modulus, 2 * modulus)
                    if system.follow(z, list(word)) is not None
                ]
                unique &= followers == [modulus + residue]
        checker.check(
            f'{system.name} system: one residue follows each word of length 1, 2',
            unique,
        )


def check_first_pullbacks(checker: Checker) -> None:
    """Check 3: pullbacks of a fixed point in the first system."""
    formula = True
    for target in (0, 1):
        for size in range(1, 8):
            for head in product((0, 1), repeat=size - 1):
                prefix = [*head, 1 - target]
                point = FIRST.pullback(prefix, Fraction(-target))
                top = target * 8**size + sum(
                    letter * 8**place * 9 ** (size - 1 - place)
                    for place, letter in enumerate(prefix)
                )
                formula &= point == Fraction(-top, 9**size)
                formula &= 0 < top < 9**size and top % 3 != 0
                word = prefix + [target] * 5
                modulus = 8 ** len(word)
                residue = -top * pow(9**size, -1, modulus) % modulus
                formula &= FIRST.follow(modulus + residue, word) is not None
    checker.check(
        'first system: the pullback is -A/9^J in (-1, 0) with A prime to 3', formula
    )
    orders = all(
        order(2, 9**size, 2 * 3 ** (2 * size - 1), (2, 3)) for size in range(1, 9)
    )
    checker.check('the order of 2 modulo 9^J is 2 * 3^(2J-1) for J <= 8', orders)
    for size, prefix, target in ((3, [1, 0, 1], 0), (4, [0, 1, 1, 0], 1)):
        modulus = 9**size
        point = FIRST.pullback(prefix, Fraction(-target))
        top = -point.numerator
        period = 2 * 3 ** (2 * size - 1)
        units = set()
        windows = True
        counts = {bits: [0] * 2**bits for bits in range(1, 7)}
        for place, residue, unit in residues(top, modulus, 6, period):
            windows &= residue == -top * pow(modulus, -1, 2**place) % 2**place
            windows &= 0 < unit < modulus
            windows &= unit == top * pow(2, -place, modulus) % modulus
            windows &= residue == 2**place * unit // modulus
            units.add(unit)
            for bits in range(1, 7):
                cell = residue >> (place - bits)
                windows &= cell == 2**bits * unit // modulus
                counts[bits][cell] += 1
        windows &= len(units) == period and all(gcd(unit, 3) == 1 for unit in units)
        checker.check(
            f'first system, J = {size}: h_j runs through the units and gives '
            f'the top bits',
            windows,
        )
        even = all(
            abs(Fraction(period, 2**bits) - count) <= 2
            for bits in range(1, 7)
            for count in counts[bits]
        )
        checker.check(
            f'first system, J = {size}: each cell of up to 6 bits is met within '
            f'2 of the mean',
            even,
        )


def check_second_pullbacks(checker: Checker, quick: bool) -> None:
    """Check 4: pullbacks of a fixed point in the second system."""
    fixed = all(
        (243 * Fraction(-offset, 115) + offset) / 128 == Fraction(-offset, 115)
        for offset in SECOND.offsets
    )
    checker.check('second system: the fixed points are -b_i/115', fixed)
    reduced = True
    for target in (0, 1):
        for size in range(1, 5):
            for head in product((0, 1), repeat=size - 1):
                prefix = [*head, 1 - target]
                point = SECOND.pullback(prefix, Fraction(-SECOND.offsets[target], 115))
                reduced &= point.denominator == 115 * 3 ** (5 * size - 2)
                reduced &= -3 < point < -2
    checker.check(
        'second system: the pullback has denominator 115 * 3^(5J-2) and lies '
        'in (-3, -2)',
        reduced,
    )
    orders = (
        order(2, 5, 4, (2,))
        and order(2, 23, 11, (11,))
        and order(2, 115, 44, (2, 11))
        and valuation(2**44 - 1, 3) == 1
        and pow(2, 44, 345) == 1
    )
    checker.check(
        'the orders of 2 modulo 5, 23, 115 are 4, 11, 44 and v_3(2^44 - 1) = 1',
        orders,
    )
    cases = [(1, [1], 0), (1, [0], 1)]
    if not quick:
        cases += [(2, [0, 1], 0), (2, [1, 0], 1)]
    for size, prefix, target in cases:
        point = SECOND.pullback(prefix, Fraction(-SECOND.offsets[target], 115))
        top, bottom = -point.numerator, point.denominator
        alpha = 5 * size - 2
        points = 3 ** (alpha - 1)
        period = 44 * points
        windows = True
        classes: dict[int, list[int]] = {index: [] for index in range(44)}
        rows = residues(top, bottom, 13, period)
        place, residue, unit = rows[40]
        windows &= residue == -top * pow(bottom, -1, 2**place) % 2**place
        for place, residue, unit in rows:
            windows &= 0 < unit < bottom
            windows &= gcd(unit, bottom) == 1
            windows &= unit == top * pow(2, -place, bottom) % bottom
            windows &= 2**place * unit // bottom == residue + 2
            for bits in range(1, 7):
                windows &= residue >> (place - bits) == 2**bits * unit // bottom
            classes[place % 44].append(unit)
        checker.check(
            f'second system, J = {size}, branch {target}: h_l is a unit in '
            f'(0, D) and gives the top bits',
            windows,
        )
        filled = True
        even = True
        for members in classes.values():
            filled &= len(set(members)) == points
            filled &= len({unit % 345 for unit in members}) == 1
            for bits in range(1, 7):
                counts = [0] * 2**bits
                for unit in members:
                    counts[2**bits * unit // bottom] += 1
                even &= all(
                    abs(Fraction(points, 2**bits) - count) <= 1 for count in counts
                )
        checker.check(
            f'second system, J = {size}, branch {target}: each index class '
            f'modulo 44 fills a class modulo 345',
            filled,
        )
        checker.check(
            f'second system, J = {size}, branch {target}: each cell of up to 6 '
            f'bits is met within 1 of the mean',
            even,
        )


def check_packets(checker: Checker) -> None:
    """Check 5: translations of the residue and the interval energy."""
    sequence = Sequence(8128)
    for system, extra in ((FIRST, 0), (SECOND, 2)):
        exact = True
        for size in (5, 12, 30):
            modulus = system.big**size
            word = sequence.word(size)
            series = (
                -sum(
                    system.offsets[letter]
                    * system.big**place
                    * pow(system.a, -place - 1, modulus)
                    for place, letter in enumerate(word)
                )
                % modulus
            )
            exact &= series == system.constants(word)[1]
            for place in range(size):
                other = list(word)
                other[place] = 1 - word[place]
                difference = (
                    system.constants(other)[1] - system.constants(word)[1]
                ) % modulus
                gap = system.offsets[word[place]] - system.offsets[other[place]]
                shift = gap * system.big**place * pow(system.a, -place - 1, modulus)
                exact &= difference == shift % modulus
                exact &= valuation(difference, 2) == system.q * place + extra
        checker.check(
            f'{system.name} system: one changed letter translates the residue '
            f'at valuation {system.q} l + {extra}',
            exact,
        )
    squares = all(
        valuation(9 ** (2**step) - 1, 2) == step + 3
        and valuation(243 ** (2 ** (step + 1)) - 1, 2) == step + 3
        for step in range(12)
    )
    checker.check('v_2(9^(2^t) - 1) = v_2(243^(2^(t+1)) - 1) = t + 3', squares)

    top, cells, slack = 12, 2, 2
    size = 2**top
    cell = size >> cells
    margin = cell >> slack
    window = cell + margin
    coins = (3 * 2, 5 * 2**3, 7 * 2**5)
    sums = [
        sum(coin for coin, bit in zip(coins, choice, strict=True) if bit)
        for choice in product((0, 1), repeat=len(coins))
    ]
    energy_total = Fraction(0)
    passage = True
    multipliers = range(1, size, 8)
    for multiplier in multipliers:
        translation = (multiplier * multiplier * 977 + 5) % size
        mass = np.zeros(size, dtype=np.int64)
        for value in sums:
            mass[(multiplier * value + translation) % size] += 1
        doubled = np.concatenate((mass, mass))
        running = np.concatenate(([0], np.cumsum(doubled)))
        inside = running[window : window + size] - running[:size]
        energy = Fraction(int((inside * inside).sum()), len(sums) ** 2) - Fraction(
            window**2, size
        )
        energy_total += energy
        deviation = sum(
            abs(
                Fraction(int(mass[start : start + cell].sum()), len(sums))
                - Fraction(1, 2**cells)
            )
            for start in range(0, size, cell)
        )
        for nu in (Fraction(1, 8), Fraction(1, 32)):
            passage &= (
                deviation
                <= Fraction(2, 2**slack) + energy / (nu * (margin + 1)) + 2**cells * nu
            )
    mean = energy_total / len(multipliers)
    checker.check(
        'the mean interval energy is 2^(-I) (l_0 - l_0^2/n_0) = 110',
        mean == Fraction(window * size - window**2, size * len(sums)) == 110,
    )
    checker.check(
        'the passage from intervals to cells holds for each multiplier', passage
    )


def entries(semiring: str, bound: int) -> np.ndarray:
    """Return every scalar map of one symbol as rows (matrix entry, offset)."""
    values = list(range(bound + 1))
    if semiring == 'arctic':
        values = [BOTTOM, *values]
    rows = [
        (matrix, offset)
        for matrix in values
        for offset in values
        if semiring == 'natural' or matrix != BOTTOM or offset != BOTTOM
    ]
    return np.array(rows, dtype=np.int32)


def plus(first: np.ndarray, second: np.ndarray) -> np.ndarray:
    """Return the arctic product, which is bottom when a factor is."""
    total = first + second
    return np.where(total < BOTTOM // 2, BOTTOM, total)


def append(semiring: str, state: tuple, entry: tuple) -> tuple:
    """Return the map of a word followed by one more letter."""
    matrix, offset = state
    if semiring == 'natural':
        return entry[0] * matrix, entry[0] * offset + entry[1]
    return plus(entry[0], matrix), np.maximum(plus(entry[0], offset), entry[1])


def compose(semiring: str, word: str, maps: dict) -> tuple:
    """Return the map of a word, its first letter applied first."""
    state = maps[word[0]]
    for letter in word[1:]:
        state = append(semiring, state, maps[letter])
    return state


def weak(left: tuple, right: tuple) -> np.ndarray:
    """Return where the left map is at least the right map in both entries."""
    return (left[0] >= right[0]) & (left[1] >= right[1])


def strict(semiring: str, left: tuple, right: tuple) -> np.ndarray:
    """Return where a weak comparison is also strict."""
    if semiring == 'natural':
        return left[1] > right[1]
    first = (left[0] > right[0]) | ((left[0] == BOTTOM) & (right[0] == BOTTOM))
    second = (left[1] > right[1]) | ((left[1] == BOTTOM) & (right[1] == BOTTOM))
    return first & second


def transported(semiring: str, bound: int) -> np.ndarray:
    """Return the assignments of f, t, 0, 1, 2, L weak on the nine transports."""
    table = entries(semiring, bound)
    count = len(table)
    grid = np.indices((count,) * 4).reshape(4, -1)
    kept = []
    for first in range(count):
        maps = {'f': (table[first, 0], table[first, 1])}
        for place, letter in enumerate(('t', '0', '1', '2')):
            maps[letter] = (table[grid[place], 0], table[grid[place], 1])
        mask = np.ones(grid.shape[1], dtype=bool)
        for left, right in INNER:
            mask &= weak(compose(semiring, left, maps), compose(semiring, right, maps))
        rows = np.nonzero(mask)[0]
        block = np.empty((len(rows), 5), dtype=np.int16)
        block[:, 0] = first
        block[:, 1:] = grid[:, rows].T
        kept.append(block)
    inner = np.concatenate(kept)
    kept = []
    for last in range(count):
        maps = {
            letter: (table[inner[:, place], 0], table[inner[:, place], 1])
            for place, letter in enumerate(('f', 't', '0', '1', '2'))
        }
        maps['L'] = (table[last, 0], table[last, 1])
        mask = np.ones(len(inner), dtype=bool)
        for left, right in LEFT:
            mask &= weak(compose(semiring, left, maps), compose(semiring, right, maps))
        block = np.empty((int(mask.sum()), 6), dtype=np.int16)
        block[:, :5] = inner[mask]
        block[:, 5] = last
        kept.append(block)
    return np.concatenate(kept)


def census(semiring: str, bound: int, rules: tuple, rows: np.ndarray) -> tuple:
    """Count the weak assignments and those strict on each rule and on both."""
    table = entries(semiring, bound)
    maps = {
        letter: (table[rows[:, place], 0], table[rows[:, place], 1])
        for place, letter in enumerate(('f', 't', '0', '1', '2', 'L'))
    }
    sides = [
        (compose(semiring, left[:-1], maps), compose(semiring, right[:-1], maps))
        for left, right in rules
    ]
    total = 0
    single = [0, 0]
    both = 0
    for last in range(len(table)):
        marker = (table[last, 0], table[last, 1])
        pairs = [
            (append(semiring, left, marker), append(semiring, right, marker))
            for left, right in sides
        ]
        mask = weak(*pairs[0]) & weak(*pairs[1])
        total += int(mask.sum())
        flags = [mask & strict(semiring, left, right) for left, right in pairs]
        single[0] += int(flags[0].sum())
        single[1] += int(flags[1].sum())
        both += int((flags[0] & flags[1]).sum())
    return total, single, both


def check_dimension_one(checker: Checker, quick: bool) -> None:
    """Checks 6 and 7: every scalar assignment with small entries."""
    bound = 2 if quick else 4
    for semiring in ('natural', 'arctic'):
        rows = transported(semiring, bound)
        for system in SYSTEMS:
            total, single, _ = census(semiring, bound, system.rules, rows)
            print(
                f'  {semiring}, entries to {bound}, {system.name} system: {total} weak'
            )
            checker.check(
                f'{semiring}, entries to {bound}, {system.name} system: the '
                f'weak assignments are counted',
                total == WEAK[semiring, bound, system.name],
            )
            checker.check(
                f'{semiring}, entries to {bound}, {system.name} system: no '
                f'weak assignment is strict on a block rule',
                single == [0, 0],
            )
        _, _, both = census(semiring, bound, CONTROL_RULES, rows)
        print(f'  {semiring}, entries to {bound}, control: {both} strict on both')
        checker.check(
            f'{semiring}, entries to {bound}: the contracting control has '
            f'assignments strict on both rules',
            both == CONTROL[semiring, bound] and both > 0,
        )


def natural_problem(size: int, bound: int) -> tuple:
    """Return a solver, the map of a word and the two comparisons, over N."""
    solver = z3.Solver()
    maps = {}
    for letter in SYMBOLS:
        matrix = [
            [z3.BitVec(f'{letter}m{row}{column}', WIDTH) for column in range(size)]
            for row in range(size)
        ]
        offset = [z3.BitVec(f'{letter}o{row}', WIDTH) for row in range(size)]
        for value in [entry for line in matrix for entry in line] + offset:
            solver.add(z3.ULE(value, bound))
        maps[letter] = (matrix, offset)

    def word_map(word: str) -> tuple:
        matrix, offset = maps[word[0]]
        for letter in word[1:]:
            entry, shift = maps[letter]
            matrix, offset = (
                [
                    [
                        sum(
                            entry[row][mid] * matrix[mid][column] for mid in range(size)
                        )
                        for column in range(size)
                    ]
                    for row in range(size)
                ],
                [
                    sum(entry[row][mid] * offset[mid] for mid in range(size))
                    + shift[row]
                    for row in range(size)
                ],
            )
        return matrix, offset

    def weakly(left: tuple, right: tuple) -> z3.BoolRef:
        clauses = [
            z3.UGE(left[0][row][column], right[0][row][column])
            for row in range(size)
            for column in range(size)
        ]
        clauses += [z3.UGE(left[1][row], right[1][row]) for row in range(size)]
        return z3.And(clauses)

    def strictly(left: tuple, right: tuple) -> z3.BoolRef:
        return z3.UGT(left[1][0], right[1][0])

    return solver, word_map, weakly, strictly


def arctic_problem(size: int, bound: int) -> tuple:
    """Return a solver, the map of a word and the two comparisons, max-plus.

    An entry is a pair (finite, value); the bottom entry has finite false.
    """
    solver = z3.Solver()
    maps = {}
    for letter in SYMBOLS:
        matrix = [
            [
                (z3.Bool(f'{letter}f{row}{column}'), z3.Int(f'{letter}m{row}{column}'))
                for column in range(size)
            ]
            for row in range(size)
        ]
        offset = [
            (z3.Bool(f'{letter}g{row}'), z3.Int(f'{letter}o{row}'))
            for row in range(size)
        ]
        for _, value in [entry for line in matrix for entry in line] + offset:
            solver.add(value >= 0, value <= bound)
        solver.add(z3.Or(matrix[0][0][0], offset[0][0]))
        maps[letter] = (matrix, offset)

    def times(first: tuple, second: tuple) -> tuple:
        return z3.And(first[0], second[0]), first[1] + second[1]

    def join(first: tuple, second: tuple) -> tuple:
        larger = z3.If(first[1] >= second[1], first[1], second[1])
        value = z3.If(
            z3.And(first[0], second[0]), larger, z3.If(first[0], first[1], second[1])
        )
        return z3.Or(first[0], second[0]), value

    def total(items: list) -> tuple:
        result = items[0]
        for item in items[1:]:
            result = join(result, item)
        return result

    def word_map(word: str) -> tuple:
        matrix, offset = maps[word[0]]
        for letter in word[1:]:
            entry, shift = maps[letter]
            matrix, offset = (
                [
                    [
                        total(
                            [
                                times(entry[row][mid], matrix[mid][column])
                                for mid in range(size)
                            ]
                        )
                        for column in range(size)
                    ]
                    for row in range(size)
                ],
                [
                    join(
                        total(
                            [times(entry[row][mid], offset[mid]) for mid in range(size)]
                        ),
                        shift[row],
                    )
                    for row in range(size)
                ],
            )
        return matrix, offset

    def at_least(first: tuple, second: tuple) -> z3.BoolRef:
        return z3.Or(z3.Not(second[0]), z3.And(first[0], first[1] >= second[1]))

    def above(first: tuple, second: tuple) -> z3.BoolRef:
        return z3.Or(
            z3.And(z3.Not(first[0]), z3.Not(second[0])),
            z3.And(first[0], z3.Or(z3.Not(second[0]), first[1] > second[1])),
        )

    def weakly(left: tuple, right: tuple) -> z3.BoolRef:
        clauses = [
            at_least(left[0][row][column], right[0][row][column])
            for row in range(size)
            for column in range(size)
        ]
        clauses += [at_least(left[1][row], right[1][row]) for row in range(size)]
        return z3.And(clauses)

    def strictly(left: tuple, right: tuple) -> z3.BoolRef:
        clauses = [
            above(left[0][0][column], right[0][0][column]) for column in range(size)
        ]
        clauses.append(above(left[1][0], right[1][0]))
        return z3.And(clauses)

    return solver, word_map, weakly, strictly


def search(semiring: str, bound: int, rules: tuple, every: bool) -> str:
    """Search dimension two for a weak interpretation with a strict block rule.

    With every set, both block rules must be strict; otherwise one of them.
    """
    build = natural_problem if semiring == 'natural' else arctic_problem
    solver, word_map, weakly, strictly = build(2, bound)
    for left, right in INNER + LEFT + rules:
        solver.add(weakly(word_map(left), word_map(right)))
    strict_rules = [strictly(word_map(left), word_map(right)) for left, right in rules]
    solver.add(z3.And(strict_rules) if every else z3.Or(strict_rules))
    return str(solver.check())


def check_dimension_two(checker: Checker, quick: bool) -> None:
    """Check 8: a solver search in dimension two with the smallest entries."""
    systems = {system.name: system for system in SYSTEMS}
    for semiring, bound, name in QUICK_SEARCHES if quick else SEARCHES:
        checker.check(
            f'{semiring}, dimension 2, entries to {bound}, {name} system: no '
            f'weak interpretation is strict on a block rule',
            search(semiring, bound, systems[name].rules, False) == 'unsat',
        )
    for semiring, bound in FOUND:
        checker.check(
            f'{semiring}, dimension 2, entries to {bound}: the contracting '
            f'control has an interpretation strict on both rules',
            search(semiring, bound, CONTROL_RULES, True) == 'sat',
        )
    for semiring, bound, letter in QUICK_SINGLES if quick else SINGLES:
        left = FIRST.rules[letter][0]
        checker.check(
            f'{semiring}, dimension 2, entries to {bound}: the rule {left} of '
            f'the first system alone has a strict interpretation',
            search(semiring, bound, (FIRST.rules[letter],), True) == 'sat',
        )


def check_cuts(checker: Checker, quick: bool) -> None:
    """Check 9: the two residue sets of the arithmetic form are disjoint."""
    native = System('native first', 3, 9, (5, 7), ())
    last = QUICK_CUTS if quick else CUTS
    doubled = 5 if quick else 7
    for system in (native, SECOND):
        disjoint = True
        least = True
        for size in range(1, last + 1):
            modulus = system.big**size
            starts = set()
            ends = set()
            for word in product((0, 1), repeat=size):
                _, residue, constant = system.constants(list(word))
                starts.add(residue)
                ends.add(constant % modulus)
            disjoint &= not starts & ends
            if size <= doubled:
                smallest = min(
                    system.constants(list(word))[1]
                    for word in product((0, 1), repeat=2 * size)
                )
                least &= smallest > modulus
                if system is native and size in LEAST:
                    least &= smallest == LEAST[size]
        checker.check(
            f'{system.name} system: no end of a word of j blocks is the start of '
            f'another modulo Q^j, for j <= {last}',
            disjoint,
        )
        checker.check(
            f'{system.name} system: the least positive start of 2j blocks '
            f'exceeds Q^j, for j <= {doubled}',
            least,
        )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_rules(checker)
    check_segments(checker)
    check_first_pullbacks(checker)
    check_second_pullbacks(checker, args.quick)
    check_packets(checker)
    check_dimension_one(checker, args.quick)
    check_dimension_two(checker, args.quick)
    check_cuts(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
