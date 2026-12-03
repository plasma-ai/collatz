#!/usr/bin/env python3
"""Checks for L13544 (a floor for the start of a suffix of any binary ramp).

The runs have lengths d_j = 4j + 5 + w_j with bits w_j, each followed by one
even step. A segment is the 2n runs s <= j < s + 2n. With q = 2/3,
X_0 = q^(4s), B_j the number of ones among the first j bits of the segment,
u_j = 2j^2 + 3j + B_j, U_j = 4sj + u_j and c_j = 2^(j-1) q^(u_j), the proof
uses z_0 + sum_(j<=2n) c_j X_0^j = 2^(U_(2n) + 2n) 3^(-U_(2n)) z_(2n) for
z = 1 + x at the two ends. Everything here is exact. The theorem starts at
s = 1600 and no run reaches it; the checks are of the identities and the
inequalities that its proof uses.

Checks:

1. The telescoped identity on real followers. For six pairs (s, n) and four
   tapes each: the least positive integer that writes the segment, and the
   rationals with numerator 1 and -1 that write it, replayed letter by
   letter; the identity at the two ends; and b F(X_0) + B (p + b) has
   valuation at least 8 s n at 2.
2. The Hankel determinant of c_(1+i+j), 0 <= i, j < n, for n <= 6 and 20
   tapes: its valuation at 2 is n (2n^2 + 4n - 1 + B_n), so it is not zero.
3. The rows. For the segments of check 1 with n <= 2: no nonzero row of
   order 2n and degree below n; the rows of degree at most n form a space of
   dimension 2 whose values at X_0 are independent; and for a basis row with
   nonzero form, I = 3^(4sn) [b P(X_0) + B (p + b) Q(X_0)] is a nonzero
   integer divisible by 2^(8sn).
4. The final inequality: for 2 <= n <= 400 and s >= 400 n^2, with
   alpha < 8/5: (8/5) s n - (34 n^3 + 36 n^2) - (8/5)(8 n^2 + 8 n) - n
   exceeds s n; with 2n <= 2^(n^2) and n + 1 <= 2^n.
5. The size n = floor(sqrt(s)/20) for a sample of s from 1600 to 10^8:
   n >= 2, 400 n^2 <= s <= 1600 n^2 and 2n <= s.
6. The numerator alone does not pay: on the segments of check 1 the
   followers with numerator 1 and -1 have denominators of about as many
   bits as the segment has letters.
7. The lattice step on a small word: a reduced basis of
   {(a, c): a + c z = 0 mod 2^E} has determinant 2^E and one of its two
   vectors has a + c z of valuation exactly E.
"""

from __future__ import annotations

import itertools
import math
import sys
from fractions import Fraction

from tools import Checker, evidence_parser

Q = Fraction(2, 3)
SEGMENTS = ((2, 1), (3, 1), (5, 1), (4, 2), (7, 2), (6, 3))
TAPES = ((0, 0, 0, 0, 0, 0), (1, 1, 1, 1, 1, 1), (0, 1, 0, 1, 0, 1), (1, 0, 0, 1, 1, 0))


def valuation(value: Fraction | int) -> int:
    """Return the valuation at 2 of a nonzero rational with odd denominator."""
    numerator = Fraction(value).numerator
    return (numerator & -numerator).bit_length() - 1


def step(x: Fraction) -> Fraction:
    """Return the shortcut step of a rational with odd denominator."""
    return x / 2 if x.numerator % 2 == 0 else (3 * x + 1) / 2


def segment(s: int, n: int, tape: tuple[int, ...]) -> dict[str, object]:
    """Return the lengths, the exponents and the least positive integer of a segment."""
    bits = tape[:2 * n]
    lengths = [4 * (s + i) + 5 + bits[i] for i in range(2 * n)]
    odd = [sum(lengths[:j]) for j in range(2 * n + 1)]
    letters = odd[-1] + 2 * n
    total = sum(Fraction(2 ** (j - 1)) * Q ** odd[j] for j in range(1, 2 * n + 1))
    residue = (-total.numerator * pow(total.denominator, -1, 2**letters) - 1) % 2**letters
    partial = [sum(bits[:j]) for j in range(2 * n + 1)]
    return {'bits': bits, 'lengths': lengths, 'odd': odd, 'letters': letters, 'residue': residue,
            'u': [2 * j * j + 3 * j + partial[j] for j in range(2 * n + 1)]}


def replay(x: Fraction, lengths: list[int]) -> tuple[bool, Fraction]:
    """Say whether x writes the runs, each followed by an even step, and return the end."""
    good = True
    for length in lengths:
        for _ in range(length):
            good = good and x.numerator % 2 == 1
            x = step(x)
        good = good and x.numerator % 2 == 0
        x = step(x)
    return good, x


def polynomial(s: int, n: int, data: dict[str, object]) -> tuple[list[int], int, Fraction]:
    """Return the integer coefficients of F, the factor B and the point X_0."""
    u = data['u']
    scale = 3 ** u[2 * n]
    coefficients = [0] + [int(scale * 2 ** (j - 1) * Q ** u[j]) for j in range(1, 2 * n)]
    return coefficients, scale, Q ** (4 * s)


def check_identity(checker: Checker) -> None:
    """Check the telescoped identity and the valuation on integer and rational followers."""
    follows, identity, order, heavy = True, True, True, True
    for (s, n), tape in itertools.product(SEGMENTS, TAPES):
        data = segment(s, n, tape)
        letters, residue, u = data['letters'], data['residue'], data['u']
        coefficients, scale, point = polynomial(s, n, data)
        value = sum(c * point**j for j, c in enumerate(coefficients))
        starts = [Fraction(residue or 2**letters)]
        for p in (1, -1):
            b = p * pow(residue, -1, 2**letters) % 2**letters
            starts.append(Fraction(p, b))
            heavy = heavy and b.bit_length() >= letters - 8
        for x in starts:
            good, end = replay(x, data['lengths'])
            follows = follows and good
            top = 4 * s * 2 * n + u[2 * n]
            left = 1 + x + sum(Fraction(2 ** (j - 1)) * Q ** u[j] * point**j for j in range(1, 2 * n + 1))
            identity = identity and left == Fraction(2 ** (top + 2 * n), 3**top) * (1 + end)
            p, b = x.numerator, x.denominator
            order = order and valuation(b * value + scale * (p + b)) >= 8 * s * n
    checker.check('24 segments, three followers each (the least positive integer and the rationals with'
                  ' numerator 1 and -1): each writes its segment letter by letter', follows)
    checker.check('the same followers: z_0 + sum c_j X_0^j = 2^(U + 2n) 3^(-U) z_(2n)', identity)
    checker.check('the same followers: b F(X_0) + B (p + b) has valuation at least 8 s n', order)
    checker.check('the followers with numerator 1 and -1 have denominators within 8 bits of the number of'
                  ' letters of the segment', heavy)


def determinant(matrix: list[list[Fraction]]) -> Fraction:
    """Return the determinant by elimination."""
    matrix = [row[:] for row in matrix]
    result = Fraction(1)
    for column in range(len(matrix)):
        pivot = next((i for i in range(column, len(matrix)) if matrix[i][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
            result = -result
        result *= matrix[column][column]
        for i in range(column + 1, len(matrix)):
            factor = matrix[i][column] / matrix[column][column]
            matrix[i] = [a - factor * b for a, b in zip(matrix[i], matrix[column])]
    return result


def check_hankel(checker: Checker) -> None:
    """Check the valuation of the Hankel determinant for small sizes and several tapes."""
    seed, good, count = 3, True, 0
    for n in range(1, 7):
        for _ in range(20):
            bits = []
            for _ in range(2 * n):
                seed = (1103515245 * seed + 12345) % 2**31
                bits.append(seed >> 16 & 1)
            partial = [sum(bits[:j]) for j in range(2 * n + 1)]
            c = [Fraction(0)] + [Fraction(2 ** (j - 1)) * Q ** (2 * j * j + 3 * j + partial[j])
                                  for j in range(1, 2 * n)]
            value = determinant([[c[1 + i + j] for j in range(n)] for i in range(n)])
            count += 1
            good = good and value != 0 and valuation(value * value.denominator) == n * (
                2 * n * n + 4 * n - 1 + partial[n])
    checker.check(f'{count} Hankel determinants of sizes 1 to 6: the valuation is n (2n^2 + 4n - 1 + B_n)', good)


def nullspace(rows: list[list[Fraction]], width: int) -> list[list[Fraction]]:
    """Return a basis of the solutions of a homogeneous system."""
    rows = [row[:] for row in rows]
    pivots: list[int] = []
    for column in range(width):
        rank = len(pivots)
        found = next((i for i in range(rank, len(rows)) if rows[i][column]), None)
        if found is None:
            continue
        rows[rank], rows[found] = rows[found], rows[rank]
        rows[rank] = [value / rows[rank][column] for value in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][column]:
                rows[i] = [a - rows[i][column] * b for a, b in zip(rows[i], rows[rank])]
        pivots.append(column)
    basis = []
    for free in (column for column in range(width) if column not in pivots):
        vector = [Fraction(0)] * width
        vector[free] = Fraction(1)
        for i, column in enumerate(pivots):
            vector[column] = -rows[i][free]
        basis.append(vector)
    return basis


def rows_of(coefficients: list[int], n: int, degree: int) -> list[list[Fraction]]:
    """Return a basis of the pairs (P, Q) of the given degree with Q F - P divisible by X^(2n)."""
    equations = []
    for t in range(2 * n):
        row = [Fraction(-1) if i == t else Fraction(0) for i in range(degree + 1)]
        row += [Fraction(coefficients[t - low]) if 0 <= t - low < len(coefficients) else Fraction(0)
                for low in range(degree + 1)]
        equations.append(row)
    return nullspace(equations, 2 * degree + 2)


def check_rows(checker: Checker) -> None:
    """Check the rank statements and the integer I on small segments."""
    empty, plane, integer = True, True, True
    for (s, n), tape in itertools.product(SEGMENTS, TAPES):
        if n > 2:
            continue
        data = segment(s, n, tape)
        coefficients, scale, point = polynomial(s, n, data)
        empty = empty and not rows_of(coefficients, n, n - 1)
        basis = rows_of(coefficients, n, n)
        values = [(sum(v[i] * point**i for i in range(n + 1)), sum(v[n + 1 + i] * point**i for i in range(n + 1)))
                  for v in basis]
        plane = plane and len(basis) == 2 and values[0][0] * values[1][1] != values[0][1] * values[1][0]
        p, b = data['residue'] or 2 ** data['letters'], 1
        nonzero = False
        for vector, (first, second) in zip(basis, values):
            common = math.lcm(*(entry.denominator for entry in vector))
            form = common * (b * first + scale * (p + b) * second)
            if form:
                nonzero = True
                whole = 3 ** (4 * s * n) * form
                integer = integer and whole.denominator == 1 and valuation(whole) >= 8 * s * n
        integer = integer and nonzero
    checker.check('segments with n <= 2: no nonzero row of order 2n and degree below n', empty)
    checker.check('the same segments: the rows of degree at most n form a plane whose values at X_0 are'
                  ' independent', plane)
    checker.check('the same segments, at the least positive integer: a basis row has a nonzero form, and'
                  ' 3^(4sn) times it is an integer divisible by 2^(8sn)', integer)


def check_inequality(checker: Checker) -> None:
    """Check the bookkeeping of the final inequality and the size of n."""
    good = 3**5 < 2**8
    for n in range(2, 401):
        good = good and 2 * n <= 2 ** (n * n) and n + 1 <= 2**n
        for s in (400 * n * n, 400 * n * n + 1, 1600 * n * n + 1600 * n):
            left = Fraction(8, 5) * s * n - (34 * n**3 + 36 * n * n) - Fraction(8, 5) * (8 * n * n + 8 * n) - n
            good = good and left > s * n
    checker.check('2 <= n <= 400, s >= 400 n^2: (8/5) s n - (34 n^3 + 36 n^2) - (8/5)(8 n^2 + 8 n) - n > s n,'
                  ' with 3^5 < 2^8, 2n <= 2^(n^2) and n + 1 <= 2^n', good)
    sizes = True
    for s in itertools.chain(range(1600, 5000), range(10**6, 10**6 + 3000), (10**8, 10**8 + 12345)):
        n = math.isqrt(s) // 20
        while 400 * (n + 1) ** 2 <= s:
            n += 1
        while 400 * n * n > s:
            n -= 1
        sizes = sizes and n >= 2 and 400 * n * n <= s < 400 * (n + 1) ** 2 and 2 * n <= s and 1600 * n * n >= s
    checker.check('n = floor(sqrt(s)/20) on a sample of s from 1600 to 10^8: n >= 2, 400 n^2 <= s, 2n <= s and'
                  ' n >= sqrt(s)/40', sizes)


def check_lattice(checker: Checker) -> None:
    """Check the mechanics of the step to later orders on one small word."""
    data = segment(3, 1, TAPES[2])
    order = data['letters'] - 1
    z = (data['residue'] + 1) % 2 ** (order + 1)
    first, second = (2**order, 0), (-z % 2**order, 1)
    while True:
        if first[0] ** 2 + first[1] ** 2 > second[0] ** 2 + second[1] ** 2:
            first, second = second, first
        dot = first[0] * second[0] + first[1] * second[1]
        norm = first[0] ** 2 + first[1] ** 2
        multiple = (2 * dot + norm) // (2 * norm)
        if multiple == 0:
            break
        second = (second[0] - multiple * first[0], second[1] - multiple * first[1])
    area = abs(first[0] * second[1] - first[1] * second[0])
    exact = [valuation(a + c * z) == order for a, c in (first, second) if (a + c * z)]
    inside = all((a + c * z) % 2**order == 0 for a, c in (first, second))
    checker.check('one word of 2 runs at s = 3: a reduced basis of the lattice has determinant 2^E, and one of'
                  ' its vectors has a + c z of valuation exactly E', area == 2**order and inside and any(exact))


def main() -> int:
    """Run every check and return the exit status."""
    evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_identity(checker)
    check_hankel(checker)
    check_rows(checker)
    check_inequality(checker)
    check_lattice(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
