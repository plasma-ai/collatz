#!/usr/bin/env python3
"""Checks for L13517 (no signed loop certificate in any dimension).

T is the shortcut map: T(n) = n/2 for even n and (3n + 1)/2 for odd n. The
numeral of n is L w R, with w the binary digits of n below its leading one
(f for 0, t for 1). An assignment gives each of the symbols L, R, f, t, 0,
1, 2 a map (x, y) -> (x + l y + c, M y + v); a string acts by composing the
maps of its symbols, the first symbol first.

Checks (section numbers are those of the proof page):

1. The Setting. The six carries satisfy 3b + i = 2i' + b'. For 2 <= n < 6000
   the canonical derivation from the numeral of n ends at the numeral of
   T(n), uses one dynamic rule, and keeps the value at every later step.
2. Assignments. Two weak assignments of dimension two, with equal constants
   on every rule and a non-increasing value H along orbits; the example
   after inequality (1), whose shifted value rises at 5 -> 8; and a
   non-weak assignment, to show that the comparison can fail.
3. Section 7. The orbit of 27 for 50 steps, 433 = 16 * 27 + 1, the rules of
   its first six steps, the paths from 2, 3 and 177, the common suffix of
   the numerals of 11 and 27, and the increment formula on random
   assignments.
4. Section 8. The Cayley-Hamilton identity on random matrices, the three
   paths behind the signs of g_0 to g_3, the rules on 33 -> 17, the numbers
   23, 71, 263, the path 71 -> 263 -> 23 with its rule counts, and the
   increment formula for inserted pairs of zeros.
5. Section 9. The identity for the second difference on random data; for
   natural matrices of every one of the 512 supports, one of the tests
   (1, 2) and (3, 3); the numbers 35, 259, 2051 and the path
   259 -> 2051 -> 35.
6. Section 4. The packet B^11, the residues 33 and 57 and their six
   carries, the formula for the leading digit, the numerical inequalities,
   the six inverse blocks, and formulas (3) and (4) on random parity words.
7. Section 10. The model of the bounded control; the loops of 3x - 1
   through 5 and 17 use all eleven rules of that system; one step of
   5x + 1 and of the divergent control.
8. Two boxes, by a solver (not under --quick). In dimension two with
   entries at most 2 and constants of absolute value at most 8, no weak
   assignment has a larger constant on the left side of a rule; with the
   odd rule tR -> fR there is one, and it is checked in integers.

What the run cannot show: the claim, which is about every assignment in
every dimension. Sections 2 to 6 of the proof are limiting arguments that
no finite run tests. The run checks the finite facts that the proof states,
and checks 3 to 5 cover every finite fact of the three direct proofs.
Check 8 searches two boxes and nothing more. All arithmetic is exact. The
program reads no input and writes no file. Exit status 0 means every check
passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/models_computation/non_well_founded_loop_exclusion/L13517_signed_loop_certificate_obstruction/evidence/main.py

Runtime: under a minute; a few seconds with --quick.
"""

from __future__ import annotations

import itertools
import sys
from fractions import Fraction

import z3

from tools import Checker, evidence_parser

CARRIES = {'f0': '0f', 'f1': '0t', 'f2': '1f', 't0': '1t', 't1': '2f', 't2': '2t'}
LEADING = {'L0': 'Lt', 'L1': 'Lff', 'L2': 'Lft'}
ORDER = ('f0', 'f1', 'f2', 't0', 't1', 't2', 'L0', 'L1', 'L2', 'fR', 'tR')
SYMBOLS = 'LRft012'
ORBIT_27 = (
    27, 41, 62, 31, 47, 71, 107, 161, 242, 121, 182, 91, 137, 206, 103, 155, 233,
    350, 175, 263, 395, 593, 890, 445, 668, 334, 167, 251, 377, 566, 283, 425, 638,
    319, 479, 719, 1079, 1619, 2429, 3644, 1822, 911, 1367, 2051, 3077, 4616,
    2308, 1154, 577, 866, 433,
)  # fmt: skip
ORBIT_71 = (
    71, 107, 161, 242, 121, 182, 91, 137, 206, 103, 155, 233, 350, 175, 263,
    395, 593, 890, 445, 668, 334, 167, 251, 377, 566, 283, 425, 638, 319, 479,
    719, 1079, 1619, 2429, 3644, 1822, 911, 1367, 2051, 3077, 4616, 2308,
    1154, 577, 866, 433, 650, 325, 488, 244, 122, 61, 92, 46, 23,
)  # fmt: skip

Map = tuple[tuple[int, ...], tuple[tuple[int, ...], ...], int, tuple[int, ...]]


class Stream:
    """A fixed pseudo-random sequence."""

    def __init__(self, seed: int) -> None:
        """Start the sequence at a seed."""
        self.state = seed

    def below(self, bound: int) -> int:
        """Return the next value, reduced modulo a bound."""
        self.state = (self.state * 6364136223846793005 + 1442695040888963407) % 2**64
        return (self.state >> 33) % bound


def step(n: int) -> int:
    """Return T(n)."""
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def orbit(n: int, steps: int) -> list[int]:
    """Return n, T(n), ..., T^steps(n)."""
    values = [n]
    for _ in range(steps):
        values.append(step(values[-1]))
    return values


def digits(n: int) -> str:
    """Return the binary digits of n below its leading one, as letters f and t."""
    return ''.join('t' if bit == '1' else 'f' for bit in bin(n)[3:])


def numeral(n: int) -> str:
    """Return the numeral of n."""
    return 'L' + digits(n) + 'R'


def value(string: str) -> int:
    """Return the value of a string L ... R."""
    total = 1
    for letter in string[1:-1]:
        total = (
            2 * total + (letter == 't') if letter in 'ft' else 3 * total + int(letter)
        )
    return total


def rules(odd: str = '2R') -> list[tuple[str, str]]:
    """Return the eleven rules, with a given right side for the odd rule."""
    return [*CARRIES.items(), *LEADING.items(), ('fR', 'R'), ('tR', odd)]


def derivation(n: int, odd: str = '2R') -> list[tuple[str, str]]:
    """Return the left sides and the strings of the canonical derivation from n >= 2."""
    string = numeral(n)
    if string.endswith('fR'):
        return [('fR', string[:-2] + 'R')]
    string = string[:-2] + odd
    found = [('tR', string)]
    moves = {**CARRIES, **LEADING}
    while True:
        place = next(
            (i for i in range(len(string) - 1) if string[i : i + 2] in moves), None
        )
        if place is None:
            return found
        left = string[place : place + 2]
        string = string[:place] + moves[left] + string[place + 2 :]
        found.append((left, string))


def then(first: Map, second: Map) -> Map:
    """Return the map 'first, then second'."""
    row_a, matrix_a, constant_a, vector_a = first
    row_b, matrix_b, constant_b, vector_b = second
    size = range(len(row_a))
    row = tuple(row_a[j] + sum(row_b[k] * matrix_a[k][j] for k in size) for j in size)
    matrix = tuple(
        tuple(sum(matrix_b[i][k] * matrix_a[k][j] for k in size) for j in size)
        for i in size
    )
    constant = constant_a + constant_b + sum(row_b[k] * vector_a[k] for k in size)
    vector = tuple(
        sum(matrix_b[i][k] * vector_a[k] for k in size) + vector_b[i] for i in size
    )
    return row, matrix, constant, vector


def word_map(word: str, maps: dict[str, Map]) -> Map:
    """Return the map of a string."""
    result = maps[word[0]]
    for symbol in word[1:]:
        result = then(result, maps[symbol])
    return result


def entries(a_map: Map) -> list[int]:
    """Return every entry of a map, the constant last."""
    row, matrix, constant, vector = a_map
    return [*row, *[e for line in matrix for e in line], *vector, constant]


def is_weak(maps: dict[str, Map], odd: str = '2R') -> bool:
    """Return True when every rule is weak."""
    return all(
        all(
            p >= q
            for p, q in zip(
                entries(word_map(left, maps)),
                entries(word_map(right, maps)),
                strict=True,
            )
        )
        for left, right in rules(odd)
    )


def constant_differences(maps: dict[str, Map], odd: str = '2R') -> list[int]:
    """Return the constant difference of each rule."""
    return [
        word_map(left, maps)[2] - word_map(right, maps)[2] for left, right in rules(odd)
    ]


def height(n: int, maps: dict[str, Map]) -> int:
    """Return H(n), the first coordinate of the numeral of n at the origin."""
    return word_map(numeral(n), maps)[2]


def scalar_maps(table: dict[str, tuple[int, int, int, int]]) -> dict[str, Map]:
    """Return a dimension-two assignment from tuples (l, m, c, v)."""
    return {
        s: ((row,), ((slope,),), constant, (offset,))
        for s, (row, slope, constant, offset) in table.items()
    }


def random_maps(stream: Stream, size: int) -> dict[str, Map]:
    """Return a random assignment with small natural entries and signed constants."""
    maps = {}
    for symbol in SYMBOLS:
        row = tuple(stream.below(3) for _ in range(size))
        matrix = tuple(tuple(stream.below(3) for _ in range(size)) for _ in range(size))
        vector = tuple(stream.below(4) for _ in range(size))
        maps[symbol] = (row, matrix, stream.below(9) - 4, vector)
    return maps


def state(word: str, maps: dict[str, Map], size: int) -> tuple[int, tuple[int, ...]]:
    """Return the state after a string, from the origin."""
    _, _, constant, vector = word_map(word, maps)
    return constant, vector if size else ()


def check_setting(checker: Checker, quick: bool) -> None:
    """Check 1: the carries and the canonical derivations."""
    identity = all(
        3 * (left[0] == 't') + int(left[1]) == 2 * int(right[0]) + (right[1] == 't')
        for left, right in CARRIES.items()
    )
    checker.check("the six carries satisfy 3b + i = 2i' + b'", identity)
    leading = all(
        value(left + 'R') == value(right + 'R') for left, right in LEADING.items()
    )
    checker.check('the three leading rules keep the value', leading)
    good = True
    for n in range(2, 2000 if quick else 6000):
        steps = derivation(n)
        good &= steps[-1][1] == numeral(step(n))
        good &= all(value(string) == step(n) for _, string in steps)
        good &= steps[0][0] in ('fR', 'tR') and all(
            left not in ('fR', 'tR') for left, _ in steps[1:]
        )
    checker.check(
        'each canonical derivation ends at the numeral of T(n) with one dynamic rule',
        good,
    )


def check_assignments(checker: Checker) -> None:
    """Check 2: weak assignments, the example after (1), and a non-weak one."""
    doubling = scalar_maps(
        dict.fromkeys('ft012', (0, 2, 0, 0)) | {'L': (0, 0, 0, 0), 'R': (0, 1, 0, 0)}
    )
    checker.check(
        'doubling the second coordinate is weak with equal constants on every rule',
        is_weak(doubling) and not any(constant_differences(doubling)),
    )
    slack = [
        p - q
        for p, q in zip(
            entries(word_map('fR', doubling)),
            entries(word_map('R', doubling)),
            strict=True,
        )
    ]
    checker.check('its slope at fR -> R has slack one', slack == [0, 1, 0, 0])
    shift = 3
    example = scalar_maps(
        dict.fromkeys('Lft012', (1, 0, -shift, shift)) | {'R': (1, 0, 0, 0)}
    )
    equal = all(
        word_map(left, example) == word_map(right, example) for left, right in rules()
    )
    checker.check('the example after (1): all eleven rules are equalities', equal)
    heights = all(height(n, example) == 0 for n in range(1, 400))
    checker.check('the example after (1): H(n) = 0', heights)
    bonus = max(0, -example['f'][2], -example['t'][2])
    shifted = {
        n: height(n, example)
        - example['L'][2]
        - example['R'][2]
        + bonus * (n.bit_length() - 1)
        for n in (5, 8)
    }
    checker.check(
        'the example after (1): the shifted value is C (1 + L(n)) and rises at 5 -> 8',
        shifted == {5: shift * 3, 8: shift * 4} and step(5) == 8,
    )
    for name, maps in (('doubling', doubling), ('the example after (1)', example)):
        falls = all(height(n, maps) >= height(step(n), maps) for n in range(2, 2000))
        checker.check(f'{name}: H(n) >= H(T(n)) for 2 <= n < 2000', falls)
    numeric = scalar_maps(
        {'L': (0, 0, 0, 1), 'R': (1, 0, 0, 0), 'f': (0, 2, 0, 0), 't': (0, 2, 0, 1),
         '0': (0, 3, 0, 0), '1': (0, 3, 0, 1), '2': (0, 3, 0, 2)}
    )  # fmt: skip
    checker.check(
        'the numeral value with R(x, y) = (x + y, 0) is not weak on tR -> 2R',
        not is_weak(numeric),
    )


def check_dimension_two(checker: Checker) -> None:
    """Check 3: the finite facts of section 7."""
    checker.check(
        'the orbit of 27 for 50 steps is the displayed list',
        tuple(orbit(27, 50)) == ORBIT_27,
    )
    checker.check('T^50(27) = 433 = 16 * 27 + 1', ORBIT_27[-1] == 433 == 16 * 27 + 1)
    table = {
        27: 'tR t2 f2 t1 L2', 41: 'tR f2 f1 t0 f1 L0', 62: 'fR',
        31: 'tR t2 t2 t2 L2', 47: 'tR t2 t2 t2 f2 L1', 71: 'tR t2 t2 f2 f1 f0 L0',
    }  # fmt: skip
    listed = all(
        [left for left, _ in derivation(n)] == text.split() for n, text in table.items()
    )
    checker.check(
        'the rules of the first six steps from 27 are those of the table', listed
    )
    used = {left for n in ORBIT_27[:6] for left, _ in derivation(n)}
    checker.check(
        'the first six steps from 27 use all eleven rules', used == set(ORDER)
    )
    checker.check(
        '2 -> 1 and 3 -> 5 -> 8 -> 4 -> 2 -> 1',
        step(2) == 1 and orbit(3, 5) == [3, 5, 8, 4, 2, 1],
    )
    checker.check(
        'the numerals of 11 and 27 end with ftt below the leading one',
        digits(11) == 'ftt' and digits(27).endswith('ftt'),
    )
    path = [177, 266, 133, 200, 100, 50, 25, 38, 19, 29, 44, 22, 11]
    checker.check(
        '177 = 16 * 11 + 1 and 177 reaches 11 in twelve steps',
        orbit(177, 12) == path and 177 == 16 * 11 + 1,
    )
    checker.check(
        'appending 0001 to 27 and to 11 gives 433 and 177',
        16 * 27 + 1 == 433 and 16 * 11 + 1 == 177,
    )
    stream, good = Stream(7), True
    for _ in range(200):
        maps = random_maps(stream, 1)
        for n in range(1, 40):
            aux = state('L' + digits(n), maps, 1)[1][0]
            for letter, bit in (('f', 0), ('t', 1)):
                row, matrix, constant, vector = maps[letter]
                formula = (
                    (row[0] + maps['R'][0][0] * (matrix[0][0] - 1)) * aux
                    + constant
                    + maps['R'][0][0] * vector[0]
                )
                good &= height(2 * n + bit, maps) - height(n, maps) == formula
    checker.check('the increment formula of section 7 on 200 random assignments', good)


def check_dimension_three(checker: Checker) -> None:
    """Check 4: the finite facts of section 8."""
    stream, good = Stream(11), True
    for _ in range(300):
        a, b, c, e = (stream.below(5) for _ in range(4))
        shift = (stream.below(5), stream.below(5))
        points = [(stream.below(6), stream.below(6))]
        for _ in range(3):
            y = points[-1]
            points.append(
                (a * y[0] + b * y[1] + shift[0], c * y[0] + e * y[1] + shift[1])
            )
        trace, det = a + e, a * e - b * c
        for k in range(2):
            good &= (
                points[3][k]
                - (1 + trace) * points[2][k]
                + (trace + det) * points[1][k]
                - det * points[0][k]
                == 0
            )
    checker.check('the Cayley-Hamilton identity on four consecutive points', good)
    rows = (
        [3, 5],
        [9, 14, 7, 11, 17, 26, 13, 20, 10, 5],
        [33, 50, 25, 38, 19, 29, 44, 22, 11, 17],
    )
    checker.check(
        'the three displayed rows are orbit segments',
        all(orbit(r[0], len(r) - 1) == r for r in rows),
    )
    checker.check(
        'the four differences g_i compare 3, 5, 9, 17 with 5, 9, 17, 33',
        [2 ** (i + 1) + 1 for i in range(4)] == [3, 5, 9, 17]
        and [2 ** (i + 2) + 1 for i in range(4)] == [5, 9, 17, 33],
    )
    table = {
        33: 'tR f2 f1 f0 f0 L0',
        25: 'tR f2 f1 t0 L1',
        19: 'tR t2 f2 f1 L0',
        29: 'tR f2 t1 t2 L2',
        11: 'tR t2 f2 L1',
    }
    listed = all(
        [left for left, _ in derivation(n)] == text.split() for n, text in table.items()
    )
    checker.check(
        'the rules of the odd steps on 33 -> 17 are those of the table', listed
    )
    used = {left for n in rows[2][:-1] for left, _ in derivation(n)}
    checker.check('the path 33 -> 17 uses all eleven rules', used == set(ORDER))
    numbers = [value('Lf' + 'ff' * j + 'tttR') for j in range(3)]
    checker.check(
        'inserting pairs of zeros gives 23, 71, 263',
        numbers == [23, 71, 263] == [16 * 4**j + 7 for j in range(3)],
    )
    checker.check(
        'the displayed path from 71 is an orbit segment',
        tuple(orbit(71, 54)) == ORBIT_71,
    )
    checker.check(
        '71 reaches 263 in 14 steps and 263 reaches 23 in 40',
        ORBIT_71[14] == 263 and ORBIT_71[54] == 23,
    )
    counts = dict.fromkeys(ORDER, 0)
    for n in ORBIT_71[:14]:
        for left, _ in derivation(n):
            counts[left] += 1
    checker.check(
        'the rule counts before 263 are (5, 10, 14, 6, 7, 13, 4, 3, 3, 4, 10)',
        tuple(counts[r] for r in ORDER) == (5, 10, 14, 6, 7, 13, 4, 3, 3, 4, 10),
    )
    stream, good = Stream(13), True
    for _ in range(100):
        maps = random_maps(stream, 2)
        prefix, suffix = (
            'L' + digits(2 + stream.below(30)),
            digits(1 + stream.below(30)) + 'R',
        )
        row, block, constant, vector = word_map('ff', maps)
        suffix_row = word_map(suffix, maps)[0]
        for j in range(3):
            aux = state(prefix + 'ff' * j, maps, 2)[1]
            first = (
                word_map(prefix + 'ff' * (j + 1) + suffix, maps)[2]
                - word_map(prefix + 'ff' * j + suffix, maps)[2]
            )
            lifted = [
                row[i] + sum(suffix_row[k] * (block[k][i] - (k == i)) for k in range(2))
                for i in range(2)
            ]
            formula = (
                sum(lifted[i] * aux[i] for i in range(2))
                + constant
                + sum(suffix_row[k] * vector[k] for k in range(2))
            )
            good &= first == formula
    checker.check(
        'the increment formula for an inserted pair of zeros on 100 random assignments',
        good,
    )


def product(left: list[list[int]], right: list[list[int]]) -> list[list[int]]:
    """Return the product of two square matrices."""
    size = range(len(left))
    return [[sum(left[i][k] * right[k][j] for k in size) for j in size] for i in size]


def powers(matrix: list[list[int]], top: int) -> list[list[list[int]]]:
    """Return the powers of a matrix from 0 to top."""
    size = len(matrix)
    found = [[[int(i == j) for j in range(size)] for i in range(size)]]
    for _ in range(top):
        found.append(product(found[-1], matrix))
    return found


def passes(table: list[list[list[int]]], a: int, p: int) -> bool:
    """Return True when F^(a+p) - F^a and F^(a+2p) - 2 F^(a+p) + F^a are entrywise non-negative."""
    size = range(len(table[0]))
    first = all(table[a + p][i][j] >= table[a][i][j] for i in size for j in size)
    second = all(
        table[a + 2 * p][i][j] - 2 * table[a + p][i][j] + table[a][i][j] >= 0
        for i in size
        for j in size
    )
    return first and second


def check_dimension_four(checker: Checker, quick: bool) -> None:
    """Check 5: the finite facts of section 9."""
    stream, good = Stream(17), True
    for _ in range(40):
        maps = random_maps(stream, 3)
        a, p = stream.below(3), 1 + stream.below(3)
        prefix, suffix = (
            'L' + digits(1 + stream.below(30)),
            digits(1 + stream.below(30)) + 'R',
        )
        values = [
            word_map(prefix + 'f' * (a + i * p) + suffix, maps)[2] for i in range(3)
        ]
        row, matrix, _, vector = maps['f']
        table = powers([list(line) for line in matrix], a + 2 * p)
        size = range(3)
        geometric = [
            [sum(table[i][x][y] for i in range(p)) for y in size] for x in size
        ]
        first = [[table[a + p][x][y] - table[a][x][y] for y in size] for x in size]
        second = [
            [
                table[a + 2 * p][x][y] - 2 * table[a + p][x][y] + table[a][x][y]
                for y in size
            ]
            for x in size
        ]
        aux = state(prefix, maps, 3)[1]
        read = word_map(suffix, maps)[0]

        def along(
            left: tuple[int, ...] | list[int],
            middle: list[list[int]],
            right: tuple[int, ...] | list[int],
        ) -> int:
            """Return left * middle * right."""
            return sum(
                left[x] * middle[x][y] * right[y] for x in range(3) for y in range(3)
            )

        shifted = [sum(geometric[x][y] * vector[y] for y in size) for x in size]
        lifted = [sum(row[x] * geometric[x][y] for x in size) for y in size]
        formula = (
            along(lifted, first, aux)
            + along(lifted, table[a], shifted)
            + along(read, second, aux)
            + along(read, first, shifted)
        )
        good &= values[2] - 2 * values[1] + values[0] == formula
    checker.check(
        'the identity for the second difference on 40 random assignments', good
    )
    good, samples = True, 3 if quick else 12
    for support in itertools.product((0, 1), repeat=9):
        for _ in range(samples):
            matrix = [
                [support[3 * i + j] * (1 + stream.below(4)) for j in range(3)]
                for i in range(3)
            ]
            table = powers(matrix, 9)
            good &= passes(table, 1, 2) or passes(table, 3, 3)
    checker.check(
        f'{samples} natural matrices of each of the 512 supports pass the test (1, 2) or (3, 3)',
        good,
    )
    checker.check(
        'the numbers of the two rows are 23, 71, 263 and 35, 259, 2051',
        [value('L' + 'f' * a + 'tttR') for a in (1, 3, 5)] == [23, 71, 263]
        and [value('L' + 'f' * a + 'ttR') for a in (3, 6, 9)] == [35, 259, 2051],
    )
    start = [259, 389, 584, 292, 146, 73, 110, 55, 83, 125, 188, 94, 47, 71]
    path = orbit(259, 68)
    checker.check(
        'the path from 259 begins with the displayed segment', path[:14] == start
    )
    checker.check(
        '259 reaches 2051 in 51 steps and 2051 reaches 35 in 17',
        path[51] == 2051 and path[68] == 35,
    )
    checker.check(
        'the path from 259 passes 71 and then 263 before 2051',
        path.index(71) < path.index(263) < 51,
    )


def residue(word: str) -> int:
    """Return the residue modulo 2^len(word) whose first parities are the word."""
    found = [
        r
        for r in range(2 ** len(word))
        if ''.join(str(x % 2) for x in orbit_from_zero(r, len(word))) == word
    ]
    return found[0] if len(found) == 1 else -1


def orbit_from_zero(n: int, steps: int) -> list[int]:
    """Return n, T(n), ... for steps terms, with T(0) = 0."""
    values = []
    for _ in range(steps):
        values.append(n)
        n = step(n) if n else 0
    return values


def check_packet(checker: Checker) -> None:
    """Check 6: the finite facts of section 4 and of the inverse blocks of section 2."""
    block = '10110110110'
    packet = block * 11
    checker.check(
        'B has 11 letters and 7 ones; B^11 has 121 and 77',
        (len(block), block.count('1'), len(packet), packet.count('1'))
        == (11, 7, 121, 77),
    )
    checker.check(
        'B^11 contains the windows 1010110 and 1011010',
        '1010110' in packet and '1011010' in packet,
    )
    checker.check(
        'their residues modulo 128 are 33 and 57',
        (residue('1010110'), residue('1011010')) == (33, 57),
    )
    table = {33: 'f2 f1 f0 f0 t0 f1', 57: 'f2 f1 t0 t1 t2 f2'}
    good = all(
        [left for left, _ in derivation(low + 128 * k)][1:7] == text.split()
        for low, text in table.items()
        for k in range(1, 40)
    )
    checker.check(
        'the first six carries at inputs 33 and 57 modulo 128 are those of the table',
        good,
    )
    checker.check(
        'the two rows of the table hold all six carries',
        {c for text in table.values() for c in text.split()} == set(CARRIES),
    )
    good = all(
        derivation(n)[-1][0] == 'L' + str((3 * n + 1) // 2 ** (n.bit_length() - 1) - 3)
        for n in range(3, 6000, 2)
    )
    checker.check(
        'the leading rule at an odd n has digit floor((3n + 1) / 2^L(n)) - 3', good
    )
    ratio = Fraction(2187, 2048)
    checker.check('g^10 < 2 < g^11 for g = 2187/2048', ratio**10 < 2 < ratio**11)
    checker.check('3^70 < 2^111 and 3^77 > 2^122', 3**70 < 2**111 and 3**77 > 2**122)
    checker.check(
        '(33/32)^2 g < 6/5 and 1 + 4/(3 * 128) < 33/32',
        Fraction(33, 32) ** 2 * ratio < Fraction(6, 5)
        and 1 + Fraction(4, 384) < Fraction(33, 32),
    )
    checker.check(
        '27 < 32 and 9 > 8, so 3/5 < 1/log2(3) < 2/3', 3**3 < 2**5 and 3**2 > 2**3
    )
    exponents = {1: 4, 2: 3, 4: 6, 5: 3, 7: 4, 8: 5}
    good = True
    for y in range(1, 3000):
        if y % 3:
            source, rest = divmod(2 ** exponents[y % 9] * y - 1, 3)
            good &= (
                rest == 0
                and source % 3 != 0
                and source >= y
                and orbit(source, exponents[y % 9])[-1] == y
            )
    checker.check(
        'the six inverse blocks send a unit y to a unit (2^J y - 1)/3 >= y that returns to y in J steps',
        good,
    )
    stream, good = Stream(19), True
    for _ in range(200):
        length = 6 + stream.below(9)
        low = stream.below(2**length)
        parities = [x % 2 for x in orbit_from_zero(low, length)]
        odd = sum(parities)
        end = orbit_from_zero(low, length + 1)[-1]
        good &= 0 <= end < 3**odd
        for high in range(1, 5):
            path = orbit(2**length * high + low, length)
            good &= path[-1] == 3**odd * high + end
            for i, x in enumerate(path):
                scale = 3 ** sum(parities[:i]) * 2 ** (length - i)
                good &= scale * high <= x < scale * (high + 1)
    checker.check('formulas (3) and (4) on 200 random parity words', good)


def check_controls(checker: Checker) -> None:
    """Check 7: the controls of section 10."""
    bounded = scalar_maps(
        {'L': (0, 0, 0, 1), 'R': (1, 0, 0, 0), 'f': (0, 2, 0, 0), 't': (0, 2, 0, 1),
         '0': (0, 3, 0, 0), '1': (0, 3, 0, 1), '2': (0, 3, 0, 2)}
    )  # fmt: skip
    differences = constant_differences(bounded, 'fR')
    checker.check(
        'the bounded control has a weak assignment with constant difference one at tR -> fR',
        is_weak(bounded, 'fR') and differences == [0] * 10 + [1],
    )
    equal = all(
        word_map(left, bounded) == word_map(right, bounded)
        for left, right in [*CARRIES.items(), *LEADING.items()]
    )
    checker.check('in it the nine carries and leading rules are equalities', equal)
    odd = [
        p - q
        for p, q in zip(
            entries(word_map('tR', bounded)),
            entries(word_map('2R', bounded)),
            strict=True,
        )
    ]
    checker.check(
        'on tR -> 2R the same assignment has first coordinate difference -y - 1',
        odd == [-1, 0, 0, -1],
    )
    used = set()
    for start in (5, 17):
        n = start
        while True:
            if n % 2 == 0:
                used.add('fR')
                n //= 2
            else:
                used.update(left for left, _ in derivation(n, '1R'))
                n = (3 * n - 1) // 2
            if n == start:
                break
    checker.check(
        'the loops of 3x - 1 through 5 and 17 use all eleven rules of that system',
        used == set(ORDER),
    )
    checker.check(
        'one step of 5x + 1 from 27 gives 68; the divergent control sends 41 to 63',
        (5 * 27 + 1) // 2 == 68 and (3 * 41 + 3) // 2 == 63,
    )


def box(odd: str, bound: int, constants: int) -> dict[str, Map] | None:
    """Search dimension two for a weak assignment with a positive constant difference on some rule."""
    width = 16
    solver = z3.SolverFor('QF_BV')
    maps = {}
    for symbol in SYMBOLS:
        row, slope, constant, offset = (
            z3.BitVec(f'{symbol}{part}', width) for part in 'lmcv'
        )
        solver.add(
            row >= 0,
            row <= bound,
            slope >= 0,
            slope <= bound,
            offset >= 0,
            offset <= bound,
        )
        solver.add(constant >= -constants, constant <= constants)
        maps[symbol] = ((row,), ((slope,),), constant, (offset,))
    strict = []
    for left, right in rules(odd):
        high, low = entries(word_map(left, maps)), entries(word_map(right, maps))
        solver.add([p >= q for p, q in zip(high, low, strict=True)])
        strict.append(high[-1] > low[-1])
    solver.add(z3.Or(strict))
    if solver.check() != z3.sat:
        return None
    model = solver.model()
    return {
        symbol: tuple(  # type: ignore[misc]
            model.eval(part, model_completion=True).as_signed_long()
            for part in (m[0][0], m[1][0][0], m[2], m[3][0])
        )
        for symbol, m in maps.items()
    }


def check_boxes(checker: Checker) -> None:
    """Check 8: two boxes in dimension two."""
    checker.check(
        'no weak assignment with a strict constant in the box (entries <= 2, |c| <= 8)',
        box('2R', 2, 8) is None,
    )
    found = box('fR', 2, 8)
    good = False
    if found is not None:
        maps = scalar_maps(found)  # type: ignore[arg-type]
        good = is_weak(maps, 'fR') and any(
            d > 0 for d in constant_differences(maps, 'fR')
        )
    checker.check(
        'the bounded control has one in the same box, checked in integers', good
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_setting(checker, args.quick)
    check_assignments(checker)
    check_dimension_two(checker)
    check_dimension_three(checker)
    check_dimension_four(checker, args.quick)
    check_packet(checker)
    check_controls(checker)
    if not args.quick:
        check_boxes(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
