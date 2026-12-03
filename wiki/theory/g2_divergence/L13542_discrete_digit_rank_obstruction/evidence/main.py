#!/usr/bin/env python3
"""Checks for L13542 (no digit reader with discrete values is a rank for the even-step floor).

T is the shortcut map. A digit reader is G(y) = r M_(b_1) ... M_(b_k) c on
the binary digits of y, in one of the two reading orders. The claim: no
digit reader with values in gamma Z has 0 <= G(y) <= B log2 y,
G(2u) >= 1 + G(3u) and G(u) <= G(2u - 1) + K. Everything here is exact:
integers and rational numbers.

Checks:

1. The steps. For 1 <= n <= 4000: at odd n, n + 1 = 2u and T(n) + 1 = 3u;
   at even n, n + 1 = 2u - 1 and T(n) + 1 = u.
2. Three readers that have all but one hypothesis. v_2(y), read from the
   lowest digit by three states: values of the reader for y < 4096;
   0 <= v_2(y) <= log2 y and v_2(2u) = 1 + v_2(3u) for u < 2^15; and
   v_2(2^r) - v_2(2^(r+1) - 1) = r for r <= 60. G(y) = -(2 b(y) + s(y)),
   with b the bit length and s the second highest digit, read from the
   highest digit by four states: values for y < 4096; G(2u) >= 1 + G(3u)
   for 1 <= u < 2^15 and G(u) <= G(2u - 1) + 3 for 2 <= u < 2^15; G < 0.
   The zero function has no drop.
3. The carry. For 24 readers with integer entries in [-2, 2], of sizes 1,
   2 and 3 and both reading orders: the representation of section 2 of the
   proof, of twice the size, gives G([1w]_2 + 1) on every word w of length
   at most 9, read from its first letter.
4. The structural fact on a toy function. Four states, signed charges and
   a turn of order three; f(w) >= 0 and f(w) <= 2 |w|. With p = 6:
   P^(kp) = P^p + (k - 1) D_P for the products of the words of length at
   most 6 and k <= 5; D_P Y D_Q = 0 on the words of length at most 3; the
   ideal I spanned by the U D_P V, its dimension, I^2 = 0, and D_P in I for
   the words of length at most 7; the finite quotient F, its size, and
   s^(2p) = s^p on it; the identity (3) of the proof on every word of
   length at most 9; exactly one accepting run on each of these words, of
   total charge f(w); charges of both signs, with the last word of length
   at most 6 as the representative of each class; no cycle of negative
   charge; and nonnegative charges after the shift by the least path
   charge, with the same output.
5. The family. For every marker of s <= 5 digits, d in {1, 2, 4} and
   m in {3, 10, 29}: the residue R follows the marker's word, then d odd
   steps, one even step and m odd steps; T^N(2^N t + R) = 3^q t + C with
   0 <= C < 3^q for four values of t; the word has s - a + 1 even letters;
   both ends are the marker modulo 2^s when t = (r_0 - C) 3^(-q) modulo 2^s;
   and the numerators h_j: 2^j h_j = 3^(a+d) (z mod 2^j) + eta, and for
   j >= d + 1, 1 <= h_j < 3^(a+d), 3 does not divide h_j, the digit j of z
   is the parity of h_j, and the window of J digits at j is
   floor(2^J h_(j+J) / 3^(a+d)) for J <= 4.
6. The windows. The order of 2 modulo 3^k is 2 * 3^(k-1) for k <= 8. For
   k <= 7 and J <= 6 each window of J digits is taken by the units h of
   [1, 3^k) a number of times within 2 of 2 * 3^(k-1) / 2^J. On one member
   of the family with period P = 54 and m = 1080: the frequency of every
   window of 3 digits on intervals of 200, 400 and 1000 positions is
   within 2/P + P/length of 1/8.
7. The lengths. Marker 5 modulo 64 (five even letters), d = 4, and
   m = 200, 1000, 5000, with t of 2N + s + 8 digits: the word read at the
   end is longer than the word read at the start by more than N/2; both
   have at most 4N letters; and -q + kappa (s - a + 1) < -2N/3 for
   kappa <= 5.
"""

from __future__ import annotations

import itertools
import random
import sys
from fractions import Fraction

from tools import Checker, evidence_parser

Matrix = list[list[int]]
Key = tuple[Fraction, ...]

TOY_ROW = [1, 0, 0, 0]
TOY_COLUMN = [0, 0, 0, 1]
TOY_CHARGES = (2, -1, 0)
TOY: tuple[Matrix, Matrix] = (
    [[1, 0, 0, 0], [1, 0, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1]],
    [[0, 1, 0, 2], [0, 0, 1, -1], [1, 0, 0, 0], [0, 0, 0, 1]],
)
TOY_PERIOD = 6


def step(n: int) -> int:
    """Return T(n) for the shortcut map."""
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def run(n: int, count: int) -> tuple[list[int], int]:
    """Return the first count parities of n and T^count(n)."""
    word = []
    for _ in range(count):
        word.append(n % 2)
        n = step(n)
    return word, n


def multiply(a: Matrix, b: Matrix) -> Matrix:
    """Return the product of two matrices."""
    return [[sum(x * y for x, y in zip(row, column)) for column in zip(*b)] for row in a]


def identity(size: int) -> Matrix:
    """Return the identity matrix."""
    return [[int(i == j) for j in range(size)] for i in range(size)]


def power(a: Matrix, exponent: int) -> Matrix:
    """Return a power of a matrix."""
    result = identity(len(a))
    for _ in range(exponent):
        result = multiply(result, a)
    return result


def transpose(a: Matrix) -> Matrix:
    """Return the transpose of a matrix."""
    return [list(column) for column in zip(*a)]


def subtract(a: Matrix, b: Matrix) -> Matrix:
    """Return the difference of two matrices."""
    return [[x - y for x, y in zip(row_a, row_b)] for row_a, row_b in zip(a, b)]


def add(a: Matrix, b: Matrix) -> Matrix:
    """Return the sum of two matrices."""
    return [[x + y for x, y in zip(row_a, row_b)] for row_a, row_b in zip(a, b)]


def scale(a: Matrix, factor: int) -> Matrix:
    """Return a multiple of a matrix."""
    return [[factor * x for x in row] for row in a]


def is_zero(a: Matrix) -> bool:
    """Say whether a matrix is zero."""
    return all(x == 0 for row in a for x in row)


def apply(a: Matrix, column: list[int]) -> list[int]:
    """Return the product of a matrix and a column."""
    return [sum(x * y for x, y in zip(row, column)) for row in a]


def read(row: list[int], matrices: tuple[Matrix, Matrix] | list[Matrix], column: list[int],
         letters: tuple[int, ...] | list[int]) -> int:
    """Return row * M_(letters[0]) * ... * M_(letters[-1]) * column."""
    vector = row
    for letter in letters:
        vector = [sum(vector[i] * matrices[letter][i][j] for i in range(len(vector))) for j in range(len(vector))]
    return sum(x * y for x, y in zip(vector, column))


def digits_high(y: int) -> list[int]:
    """Return the binary digits of y from the highest."""
    return [int(character) for character in bin(y)[2:]]


def all_words(top: int, least: int = 0) -> list[tuple[int, ...]]:
    """Return every binary word with least <= length <= top."""
    return [word for length in range(least, top + 1) for word in itertools.product((0, 1), repeat=length)]


def check_steps(checker: Checker) -> None:
    """Check the two steps in the coordinate y = n + 1."""
    good = True
    for n in range(1, 4001):
        if n % 2:
            u = (n + 1) // 2
            good = good and n + 1 == 2 * u and step(n) + 1 == 3 * u
        else:
            u = (n + 2) // 2
            good = good and n + 1 == 2 * u - 1 and step(n) + 1 == u and u >= 2
    checker.check('1 <= n <= 4000: an odd step is 2u -> 3u and an even step is 2u - 1 -> u in y = n + 1', good)


def valuation(y: int) -> int:
    """Return the 2-adic valuation of a positive integer."""
    return (y & -y).bit_length() - 1


def second_reader(y: int) -> int:
    """Return -(2 b(y) + s(y)) for y >= 2."""
    return -(2 * y.bit_length() + (y >> (y.bit_length() - 2)) % 2)


def check_controls(checker: Checker) -> None:
    """Check three readers that have all the hypotheses but one."""
    low = ([[1, 0, 1], [0, 1, 0], [0, 0, 1]], [[0, 1, 0], [0, 1, 0], [0, 0, 1]])
    high = tuple([[0, 1, 0, -2], [0, 0, 1, -(2 + digit)], [0, 0, 1, -2], [0, 0, 0, 1]] for digit in (0, 1))
    as_reader = all(read([1, 0, 0], low, [0, 0, 1], digits_high(y)[::-1]) == valuation(y) for y in range(2, 4096))
    checker.check('v_2(y) is a digit reader with three states, from the lowest digit (y < 4096)', as_reader)
    bounds = all(valuation(y) >= 0 and 2 ** valuation(y) <= y for y in range(2, 2**15))
    drop = all(valuation(2 * u) == 1 + valuation(3 * u) for u in range(1, 2**15))
    checker.check('v_2: 0 <= v_2(y) <= log2 y and v_2(2u) = 1 + v_2(3u) for u < 2^15', bounds and drop)
    rise = all(valuation(2**r) - valuation(2 ** (r + 1) - 1) == r for r in range(1, 61))
    checker.check('v_2: the rise at the even step from 2^(r+1) - 1 to 2^r is r, for r <= 60', rise)
    as_reader = all(read([1, 0, 0, 0], high, [0, 0, 0, 1], digits_high(y)) == second_reader(y)
                    for y in range(2, 4096))
    checker.check('G(y) = -(2 b(y) + s(y)) is a digit reader with four states, from the highest digit (y < 4096)',
                  as_reader)
    drop = all(second_reader(2 * u) >= 1 + second_reader(3 * u) for u in range(1, 2**15))
    rise = all(second_reader(u) <= second_reader(2 * u - 1) + 3 for u in range(2, 2**15))
    exact = any(second_reader(2 * u) == 1 + second_reader(3 * u) for u in range(1, 2**15))
    negative = all(-(2 * y.bit_length() + 1) <= second_reader(y) < 0 for y in range(2, 2**15))
    checker.check('G = -(2 b + s): G(2u) >= 1 + G(3u), with equality somewhere, and G(u) <= G(2u - 1) + 3,'
                  ' for u < 2^15', drop and rise and exact)
    checker.check('G = -(2 b + s): -(2 b(y) + 1) <= G(y) < 0, so the lower bound of (i) fails', negative)


def carry_representation(order: str, row: list[int], matrices: list[Matrix],
                         column: list[int]) -> tuple[list[int], list[Matrix], list[int]]:
    """Return lam, mu, nu with G([1w]_2 + 1) = lam mu(w_1) ... mu(w_m) nu."""
    if order == 'high':
        row, matrices, column = column, [transpose(matrix) for matrix in matrices], row
    size = len(row)
    zero = [[0] * size for _ in range(size)]

    def block(a: Matrix, b: Matrix, c: Matrix, d: Matrix) -> Matrix:
        return [x + y for x, y in zip(a, b)] + [x + y for x, y in zip(c, d)]

    step_zero = block(zero, matrices[1], zero, matrices[0])
    step_one = block(matrices[0], zero, zero, matrices[1])
    start = row + [0] * size
    end = apply(matrices[1], column) + column
    return apply(step_one, end), [transpose(step_zero), transpose(step_one)], start


def check_carry(checker: Checker) -> None:
    """Check the representation of w -> G([1w]_2 + 1) on random integer readers."""
    generator = random.Random(13542)
    words = all_words(9)
    good, count = True, 0
    for size in (1, 2, 3):
        for order in ('high', 'low'):
            for _ in range(4):
                matrices = [[[generator.randint(-2, 2) for _ in range(size)] for _ in range(size)] for _ in range(2)]
                row = [generator.randint(-2, 2) for _ in range(size)]
                column = [generator.randint(-2, 2) for _ in range(size)]
                lam, mu, nu = carry_representation(order, row, matrices, column)
                count += 1
                for word in words:
                    digits = digits_high(int('1' + ''.join(map(str, word)), 2) + 1)
                    value = read(row, matrices, column, digits if order == 'high' else digits[::-1])
                    good = good and read(lam, mu, nu, word) == value
    checker.check(f'{count} readers of sizes 1, 2, 3, both orders: the carry representation gives'
                  f' G([1w]_2 + 1) on the {len(words)} words of length at most 9', good)


def toy_value(word: tuple[int, ...]) -> int:
    """Return the toy function from its definition by states and charges."""
    state, total = 0, 0
    for letter in word:
        if letter:
            total += TOY_CHARGES[state]
            state = (state + 1) % 3
        else:
            state = 0
    return total


def toy_product(word: tuple[int, ...]) -> Matrix:
    """Return the product of the toy matrices along a word."""
    result = identity(4)
    for letter in word:
        result = multiply(result, TOY[letter])
    return result


def flatten(a: Matrix) -> list[Fraction]:
    """Return the entries of a matrix as one vector of fractions."""
    return [Fraction(x) for row in a for x in row]


def echelon(vectors: list[list[Fraction]]) -> list[tuple[int, list[Fraction]]]:
    """Return a reduced echelon basis of the span, as pairs of a pivot and a vector."""
    basis: list[tuple[int, list[Fraction]]] = []
    for vector in vectors:
        vector = reduce(vector, basis)
        pivot = next((i for i, x in enumerate(vector) if x), None)
        if pivot is None:
            continue
        vector = [x / vector[pivot] for x in vector]
        basis = [(p, [x - other[pivot] * y for x, y in zip(other, vector)]) for p, other in basis]
        basis.append((pivot, vector))
    return basis


def reduce(vector: list[Fraction], basis: list[tuple[int, list[Fraction]]]) -> list[Fraction]:
    """Return the vector reduced modulo the span of a reduced echelon basis."""
    for pivot, other in basis:
        if vector[pivot]:
            vector = [x - vector[pivot] * y for x, y in zip(vector, other)]
    return vector


def toy_defect(product: Matrix) -> Matrix:
    """Return D_P = P^(2p) - P^p."""
    first = power(product, TOY_PERIOD)
    return subtract(multiply(first, first), first)


def check_structure_algebra(checker: Checker) -> tuple[list[tuple[int, list[Fraction]]], dict[Key, Matrix]]:
    """Check the power formula, the ideal and the finite quotient; return the ideal and the quotient.

    The representative returned for a class is the product of the last word
    of length at most 6 in it, and the identity for the class of the empty
    word: a choice that gives the automaton charges of both signs.
    """
    growth = all(0 <= toy_value(word) <= 2 * len(word) for word in all_words(12))
    negative = any(charge < 0 for charge in TOY_CHARGES)
    represented = all(read(TOY_ROW, TOY, TOY_COLUMN, word) == toy_value(word) for word in all_words(9))
    checker.check('toy: 0 <= f(w) <= 2 |w| on the words of length at most 12, with a negative charge;'
                  ' f(w) = l M(w) v on those of length at most 9', growth and negative and represented)
    formula, defects = True, 0
    for word in all_words(6, 1):
        product = toy_product(word)
        first, defect = power(product, TOY_PERIOD), toy_defect(product)
        defects += not is_zero(defect)
        formula = formula and all(power(product, k * TOY_PERIOD) == add(first, scale(defect, k - 1))
                                  for k in range(2, 6))
    checker.check(f'toy, p = {TOY_PERIOD}: P^(kp) = P^p + (k - 1) D_P for k <= 5 on the 126 words of length'
                  f' 1 to 6; D_P is not zero on {defects} of them', formula and defects > 0)
    short = [toy_product(word) for word in all_words(3)]
    sandwich = all(is_zero(multiply(multiply(toy_defect(p), x), toy_defect(q)))
                   for p in short for x in short for q in short)
    checker.check('toy: D_P Y D_Q = 0 for P, Y, Q among the products of the 15 words of length at most 3', sandwich)
    small = [toy_product(word) for word in all_words(2)]
    ideal = echelon([flatten(multiply(multiply(u, toy_defect(p)), v)) for u in small for p in small for v in small])
    members = [[[int(vector[4 * i + j]) for j in range(4)] for i in range(4)] for _, vector in ideal]
    closed = all(not any(reduce(flatten(multiply(a, b)), ideal)) and not any(reduce(flatten(multiply(b, a)), ideal))
                 for a in TOY for b in members)
    contains = all(not any(reduce(flatten(toy_defect(toy_product(word))), ideal)) for word in all_words(7))
    square = all(is_zero(multiply(a, b)) for a in members for b in members)
    checker.check(f'toy: the span I of the U D_P V has dimension {len(ideal)}, is closed under both'
                  ' multiplications by the two letters, holds D_P for the words of length at most 7,'
                  ' and I^2 = 0', closed and contains and square and len(ideal) >= 1)
    quotient: dict[Key, Matrix] = {tuple(reduce(flatten(identity(4)), ideal)): identity(4)}
    frontier = list(quotient.values())
    while frontier and len(quotient) < 1000:
        fresh = []
        for representative in frontier:
            for letter in TOY:
                product = multiply(representative, letter)
                key = tuple(reduce(flatten(product), ideal))
                if key not in quotient:
                    quotient[key] = product
                    fresh.append(product)
        frontier = fresh
    stable = all(tuple(reduce(flatten(toy_product(word)), ideal)) in quotient for word in all_words(11))
    torsion = all(reduce(flatten(power(s, 2 * TOY_PERIOD)), ideal) == reduce(flatten(power(s, TOY_PERIOD)), ideal)
                  for s in quotient.values())
    checker.check(f'toy: the image F of the products in the quotient by I has {len(quotient)} elements, holds'
                  ' the class of every word of length at most 11, and s^(2p) = s^p on it',
                  not frontier and stable and torsion)
    unit = tuple(reduce(flatten(identity(4)), ideal))
    for word in all_words(6, 1):
        key = tuple(reduce(flatten(toy_product(word)), ideal))
        if key != unit:
            quotient[key] = toy_product(word)
    return ideal, quotient


def check_structure_reader(checker: Checker, ideal: list[tuple[int, list[Fraction]]],
                           quotient: dict[Key, Matrix]) -> None:
    """Check the telescoped identity and the automaton with one accepting run on the toy function."""

    def key(matrix: Matrix) -> Key:
        return tuple(reduce(flatten(matrix), ideal))

    unit = key(identity(4))
    right = {(s, a): key(multiply(quotient[s], TOY[a])) for s in quotient for a in (0, 1)}
    left = {(a, t): key(multiply(TOY[a], quotient[t])) for t in quotient for a in (0, 1)}

    def scalar(matrix: Matrix) -> int:
        return sum(x * y for x, y in zip(TOY_ROW, apply(matrix, TOY_COLUMN)))

    charge = {(s, a, t): scalar(multiply(subtract(multiply(quotient[s], TOY[a]), quotient[right[s, a]]),
                                         quotient[t]))
              for s in quotient for a in (0, 1) for t in quotient}
    terminal = {s: scalar(quotient[s]) for s in quotient}
    edges = [((s, left[a, t]), (right[s, a], t), a, charge[s, a, t]) for s in quotient for a in (0, 1)
             for t in quotient]
    words = all_words(9)
    telescoped, single, total = True, True, True
    runs: dict[tuple[int, ...], list[tuple[Key, Key]]] = {}
    for word in words:
        prefixes = [unit]
        for letter in word:
            prefixes.append(right[prefixes[-1], letter])
        suffixes = [unit]
        for letter in reversed(word):
            suffixes.append(left[letter, suffixes[-1]])
        suffixes.reverse()
        classes = all(prefixes[i] == key(toy_product(word[:i])) and suffixes[i] == key(toy_product(word[i:]))
                      for i in range(len(word) + 1))
        matrix = quotient[prefixes[-1]]
        for i, letter in enumerate(word):
            difference = subtract(multiply(quotient[prefixes[i]], TOY[letter]), quotient[prefixes[i + 1]])
            matrix = add(matrix, multiply(difference, quotient[suffixes[i + 1]]))
        telescoped = telescoped and classes and matrix == toy_product(word)
        counts = {(unit, t): 1 for t in quotient}
        for letter in word:
            following: dict[tuple[Key, Key], int] = {}
            for (s, t), number in counts.items():
                for target in quotient:
                    if left[letter, target] == t:
                        state = (right[s, letter], target)
                        following[state] = following.get(state, 0) + number
            counts = following
        single = single and sum(number for (s, t), number in counts.items() if t == unit) == 1
        runs[word] = list(zip(prefixes, suffixes))
        value = terminal[prefixes[-1]] + sum(charge[prefixes[i], letter, suffixes[i + 1]]
                                             for i, letter in enumerate(word))
        total = total and value == toy_value(word)
    checker.check(f'toy: the identity (3) holds exactly on the {len(words)} words of length at most 9',
                  telescoped)
    checker.check('toy: each of these words has exactly one accepting run, and its charges sum to f(w)',
                  single and total)
    reachable = {(unit, t) for t in quotient}
    frontier = list(reachable)
    while frontier:
        frontier = [target for source, target, _, _ in edges if source in frontier and target not in reachable]
        frontier = list(dict.fromkeys(frontier))
        reachable.update(frontier)
    productive = {(s, unit) for s in quotient}
    frontier = list(productive)
    while frontier:
        frontier = [source for source, target, _, _ in edges if target in frontier and source not in productive]
        frontier = list(dict.fromkeys(frontier))
        productive.update(frontier)
    kept = reachable & productive
    graph: list[tuple[object, object, int]] = [(source, target, weight) for source, target, _, weight in edges
                                              if source in kept and target in kept]
    graph += [('in', state, 0) for state in kept if state[0] == unit]
    graph += [(state, 'out', terminal[state[0]]) for state in kept if state[1] == unit]
    distance: dict[object, int] = {'in': 0}
    for _ in range(len(kept) + 2):
        for source, target, weight in graph:
            if source in distance and distance[source] + weight < distance.get(target, distance[source] + weight + 1):
                distance[target] = distance[source] + weight
    settled = all(source in distance and distance[source] + weight >= distance[target]
                  for source, target, weight in graph)
    signed = sum(weight < 0 for _, _, weight in graph)
    shifted = {(source, target): weight + distance[source] - distance[target] for source, target, weight in graph}
    checker.check(f'toy: the trimmed automaton has {len(kept)} states, {signed} negative charges and no cycle'
                  ' of negative charge; the least path charge to the exit is 0',
                  settled and signed > 0 and distance['out'] == 0 == min(toy_value(word) for word in words))
    same = True
    for word in words:
        path = ['in', *runs[word], 'out']
        same = same and all(state in kept for state in runs[word])
        same = same and sum(shifted[pair] for pair in itertools.pairwise(path)) + distance['out'] == toy_value(word)
    checker.check('toy: after the shift by the least path charge every charge is a nonnegative integer and'
                  ' every word keeps its value', same and all(weight >= 0 for weight in shifted.values()))


def family(s: int, low: int, d: int, m: int) -> dict[str, int]:
    """Return the data of the member of the family with marker low modulo 2^s and the tail O^d E O^m."""
    marker, c = run(low, s)
    a = sum(marker)
    length = d + m + 1
    denominator = 3 ** (a + d)
    numerator = 3**d * (c + 1) + 2**d
    z = -numerator * pow(denominator, -1, 2**length) % 2**length
    return {'a': a, 'c': c, 'length': length, 'denominator': denominator, 'numerator': numerator, 'z': z,
            'residue': 2**s * z + low, 'steps': s + length, 'odd': a + d + m}


def check_family(checker: Checker) -> None:
    """Check the arithmetic of the family for every marker of at most five digits."""
    follows, ends, counts, markers, numerators, windows, members = True, True, True, True, True, True, 0
    for s in range(1, 6):
        for low in range(2**s):
            for d in (1, 2, 4):
                for m in (3, 10, 29):
                    data = family(s, low, d, m)
                    members += 1
                    steps, odd, residue = data['steps'], data['odd'], data['residue']
                    word, c_end = run(residue, steps)
                    expected = run(low, s)[0] + [1] * d + [0] + [1] * m
                    follows = follows and word == expected and 0 <= c_end < 3**odd and data['c'] + 1 <= 3 ** data['a']
                    counts = counts and steps - odd == s - data['a'] + 1 and sum(word) == odd
                    for t in (1, 2, 7, 2**40 + 12345):
                        word, end = run(2**steps * t + residue, steps)
                        ends = ends and word == expected and end == 3**odd * t + c_end
                    rho = (low - c_end) * pow(3**odd, -1, 2**s) % 2**s
                    for multiple in (1, 5):
                        t = rho + 2**s * multiple
                        markers = markers and (2**steps * t + residue) % 2**s == low == (3**odd * t + c_end) % 2**s
                    z, denominator = data['z'], data['denominator']
                    h = [data['numerator']]
                    for j in range(data['length']):
                        h.append((h[j] + (z >> j) % 2 * denominator) // 2)
                    for j in range(data['length'] + 1):
                        numerators = numerators and 2**j * h[j] == denominator * (z % 2**j) + data['numerator']
                        if j >= d + 1:
                            numerators = numerators and 1 <= h[j] < denominator and h[j] % 3 != 0
                            numerators = numerators and (j == data['length'] or (z >> j) % 2 == h[j] % 2)
                            for size in range(1, 5):
                                if j + size <= data['length']:
                                    windows = windows and (z >> j) % 2**size == 2**size * h[j + size] // denominator
    checker.check(f'{members} members: R follows the marker, O^d, E, O^m; 0 <= C < 3^q; c + 1 <= 3^a', follows)
    checker.check('each member, four values of t: T^N(2^N t + R) = 3^q t + C along the same word', ends)
    checker.check('each member: the word has q = a + d + m odd letters and s - a + 1 even letters', counts)
    checker.check('each member: with t = (r_0 - C) 3^(-q) modulo 2^s both ends are r_0 modulo 2^s', markers)
    checker.check('each member: 2^j h_j = 3^(a+d) (z mod 2^j) + eta; for j >= d + 1, 1 <= h_j < 3^(a+d),'
                  ' 3 does not divide h_j and the digit j of z is the parity of h_j', numerators)
    checker.check('each member: the window of J <= 4 digits of z at j >= d + 1 is floor(2^J h_(j+J) / 3^(a+d))',
                  windows)


def check_windows(checker: Checker) -> None:
    """Check the period, the count of windows over one period, and the frequencies on one member."""
    orders = True
    for k in range(1, 9):
        modulus, period = 3**k, 2 * 3 ** (k - 1)
        orders = orders and pow(2, period, modulus) == 1
        orders = orders and all(pow(2, period // prime, modulus) != 1 for prime in (2, 3) if period % prime == 0)
    checker.check('the order of 2 modulo 3^k is 2 * 3^(k-1) for k <= 8', orders)
    even = True
    for k in range(2, 8):
        modulus, period = 3**k, 2 * 3 ** (k - 1)
        for size in range(1, 7):
            taken = [0] * 2**size
            for h in range(1, modulus):
                if h % 3:
                    taken[2**size * h // modulus] += 1
            even = even and all(abs(2**size * number - period) <= 2 * 2**size for number in taken)
    checker.check('k <= 7, J <= 6: each window of J digits is taken by the units of [1, 3^k) a number of times'
                  ' within 2 of 2 * 3^(k-1) / 2^J', even)
    data = family(3, 5, 3, 1080)
    period = 2 * data['denominator'] // 3
    digits = [(data['z'] >> j) % 2 for j in range(data['length'])]
    size, close = 3, True
    for span in (200, 400, 1000):
        for first in range(3, data['length'] - span - size, 37):
            taken = [0] * 2**size
            for j in range(first, first + span):
                taken[sum(digits[j + i] << i for i in range(size))] += 1
            close = close and all(abs(2**size * number - span) * period <= 2**size * (2 * span + period * period)
                                  for number in taken)
    checker.check(f'marker 5 modulo 8, d = 3, m = 1080, period {period}: on intervals of 200, 400 and 1000'
                  ' positions every window of 3 digits has frequency within 2/P + P/length of 1/8',
                  close and period == 54)


def check_lengths(checker: Checker) -> None:
    """Check the lengths of the two ends and the two sides of the contradiction on three members."""
    s, low, d, spare = 6, 5, 4, 8
    longer, short, required = True, True, True
    for m in (200, 1000, 5000):
        data = family(s, low, d, m)
        steps, odd = data['steps'], data['odd']
        c_end = run(data['residue'], steps)[1]
        rho = (low - c_end) * pow(3**odd, -1, 2**s) % 2**s
        size = 2 * steps + s + spare
        t = 2 ** (size - 1) + 2**s * (3 ** (size // 2) % 2 ** (size - 1 - s)) + rho
        start, end = 2**steps * t + data['residue'], 3**odd * t + c_end
        first, second = start.bit_length() - 1, end.bit_length() - 1
        longer = longer and run(start, steps)[1] == end and first == steps + size - 1
        longer = longer and second - first >= (3**odd).bit_length() - 2 - steps and 2 * (second - first) > steps
        short = short and first <= 4 * steps and second <= 4 * steps
        even = s - data['a'] + 1
        required = required and even == 5 and all(3 * (-odd + kappa * even) < -2 * steps for kappa in range(6))
    checker.check('marker 5 modulo 64, d = 4, m = 200, 1000, 5000: the word read at the end is longer than the'
                  ' word read at the start by more than N/2', longer)
    checker.check('the same members: both words have at most 4N letters', short)
    checker.check('the same members: five even letters, and -q + kappa (s - a + 1) < -2N/3 for kappa <= 5',
                  required)


def main() -> int:
    """Run every check and return the exit status."""
    evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_steps(checker)
    check_controls(checker)
    check_carry(checker)
    ideal, quotient = check_structure_algebra(checker)
    check_structure_reader(checker, ideal, quotient)
    check_family(checker)
    check_windows(checker)
    check_lengths(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
