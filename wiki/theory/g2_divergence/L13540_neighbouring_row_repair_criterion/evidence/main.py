#!/usr/bin/env python3
"""Checks for L13540 (the criterion of neighbouring rows for a linear floor).

T is the shortcut map: x/2 for even x and (3x + 1)/2 for odd x. A word of
length T has its even letters at the positions p_0 < ... < p_(s-1), counted
from 0. For a cell length d put A = 3^d, B = 2^d, x = B/A, write
p_j - j = d l_j + r_j with 0 <= r_j < d, and
F(X) = sum_j 2^(j + r_j) 3^(d - r_j) X^(l_j), with coefficients C_i. For a
follower n put Z = A (n + 1).

Checks, all in exact integers and fractions:

1. The polynomial of a word, on real orbits (44 starts, clocks and cell
   lengths): F(x) = 3^d sum_j 3^j (2/3)^(p_j); the 2-adic valuation of
   Z + F(x) is the position of the first even term at or after T; the
   coefficients are nonnegative integers of sum at most 3^d (2^s - 1).
2. Pinning (Lemma 2 of the proof): for integer pairs (P, Q) of degree at
   most k and contact M with d M <= T, found as an integer basis of the
   contact conditions, 3^(d k) (P + Z Q)(x) is an integer divisible by
   2^(d M).
3. 3^10000 lies between 2^15849 and 2^15850, so 1.5849 < log2 3 < 1.585.
4. The constants of the three rectangles, at every order, with integer
   floors: rows exist at every order and the last order has the stated
   dimension; the pinning margins with their reserves, for every pair of
   equal or consecutive orders; the comparison that forces two independent
   rows; the bounds 170 and 3 for the number of roots; and the same for the
   guarded rows of rectangle I.
5. The index of the pinned lattice (clause (f)): for every word of length
   12, with d = 2, M = 6 and h = 3, 4, 5 (h = 4 only with --quick), the
   carries Z_i are integers, and the gcd of the values A^h Q(x) over an
   integer basis of the pinned pairs equals the least common multiple of the
   orders of the two columns of carries modulo the columns of the Hankel
   matrix, with 0 for an infinite order.
6. The control with one even letter: two rows of contact M whose determinant
   has one root at x and whose quotient is kappa = B^j + A^j.

What the run cannot show: the claim is for every large T; the run checks its
identities at small sizes and its constants exactly. The program reads no
input and writes no file. Exit status 0 means every check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13540_neighbouring_row_repair_criterion/evidence/main.py

Runtime: under a minute; a few seconds with --quick.
"""

from __future__ import annotations

import math
import random
import sys
from fractions import Fraction

from tools import Checker, evidence_parser

ALPHA_HIGH = Fraction(1585, 1000)
ALPHA_LOW = Fraction(15849, 10000)


def step(x: int) -> int:
    """Return the next term of the shortcut orbit."""
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


def valuation(value: Fraction) -> int:
    """Return the 2-adic valuation of a nonzero rational number."""
    top, bottom, count = value.numerator, value.denominator, 0
    while top % 2 == 0:
        top //= 2
        count += 1
    while bottom % 2 == 0:
        bottom //= 2
        count -= 1
    return count


def word_polynomial(n: int, clock: int, d: int) -> tuple[list[int], list[int]]:
    """Return the even positions among the first clock letters of n and the coefficients of F."""
    positions, x = [], n
    for t in range(clock):
        if x % 2 == 0:
            positions.append(t)
        x = step(x)
    cells: dict[int, int] = {}
    for j, p in enumerate(positions):
        cell, rest = divmod(p - j, d)
        cells[cell] = cells.get(cell, 0) + 2 ** (j + rest) * 3 ** (d - rest)
    top = max(cells) if cells else 0
    return positions, [cells.get(i, 0) for i in range(top + 1)]


def coefficient(coeffs: list[int], i: int) -> int:
    """Return C_i, zero outside the list."""
    return coeffs[i] if 0 <= i < len(coeffs) else 0


def integer_kernel(rows: list[list[int]], width: int) -> list[list[int]]:
    """Return a basis of the lattice of integer vectors killed by every row."""
    cols = [([row[j] for row in rows], [int(i == j) for i in range(width)]) for j in range(width)]
    done = 0
    for r in range(len(rows)):
        active = [c for c in range(done, width) if cols[c][0][r]]
        while len(active) > 1:
            active.sort(key=lambda c: abs(cols[c][0][r]))
            first = cols[active[0]]
            for c in active[1:]:
                factor = cols[c][0][r] // first[0][r]
                cols[c] = ([a - factor * b for a, b in zip(cols[c][0], first[0])],
                           [a - factor * b for a, b in zip(cols[c][1], first[1])])
            active = [c for c in range(done, width) if cols[c][0][r]]
        if active:
            cols[done], cols[active[0]] = cols[active[0]], cols[done]
            done += 1
    return [coords for _, coords in cols[done:]]


def class_order(columns: list[list[int]], vector: list[int]) -> int:
    """Return the order of the vector modulo the lattice spanned by the columns, 0 if infinite."""
    height = len(vector)
    basis = [col[:] for col in columns if any(col)]
    pivots, done = [], 0
    for r in range(height):
        active = [c for c in range(done, len(basis)) if basis[c][r]]
        while len(active) > 1:
            active.sort(key=lambda c: abs(basis[c][r]))
            first = basis[active[0]]
            for c in active[1:]:
                factor = basis[c][r] // first[r]
                basis[c] = [a - factor * b for a, b in zip(basis[c], first)]
            active = [c for c in range(done, len(basis)) if basis[c][r]]
        if active:
            basis[done], basis[active[0]] = basis[active[0]], basis[done]
            pivots.append(r)
            done += 1
    rest = [Fraction(v) for v in vector]
    order = 1
    for index, r in enumerate(pivots):
        factor = rest[r] / basis[index][r]
        order = order * factor.denominator // math.gcd(order, factor.denominator)
        rest = [a - factor * b for a, b in zip(rest, basis[index])]
    return 0 if any(rest) else order


def check_polynomial(checker: Checker) -> None:
    """Check the identity, the valuation and the mass of F on real orbits."""
    rng = random.Random(20261202)
    cases = [(27, 60, 5), (27, 111, 7), (2**40 - 1, 90, 6), (703, 100, 4)]
    cases += [(rng.randrange(1, 2**48), rng.randrange(40, 200), rng.randrange(2, 12)) for _ in range(40)]
    good_value, good_valuation, good_mass, good_pin, pinned = True, True, True, True, 0
    for n, clock, d in cases:
        positions, coeffs = word_polynomial(n, clock, d)
        x = Fraction(2, 3) ** d
        value = sum(c * x**i for i, c in enumerate(coeffs))
        good_value = good_value and value == 3**d * sum(3**j * Fraction(2, 3) ** p for j, p in enumerate(positions))
        z = 3**d * (n + 1)
        term, position = n, 0
        for _ in range(clock):
            term = step(term)
            position += 1
        while term % 2:
            term = step(term)
            position += 1
        good_valuation = good_valuation and valuation(z + value) == position
        good_mass = good_mass and all(c >= 0 for c in coeffs) and sum(coeffs) <= 3**d * (2 ** len(positions) - 1)
        order = min(clock // d, 6)
        degree = (4 * order) // 7
        if order - degree - 1 < 1:
            continue
        rows = [[coefficient(coeffs, i - j) for j in range(degree + 1)] for i in range(degree + 1, order)]
        for q in integer_kernel(rows, degree + 1):
            product = [sum(q[j] * coefficient(coeffs, i - j) for j in range(degree + 1)) for i in range(degree + 1)]
            total = 3 ** (d * degree) * sum((product[i] + z * q[i]) * x**i for i in range(degree + 1))
            good_pin = good_pin and total.denominator == 1 and total.numerator % 2 ** (d * order) == 0
            pinned += 1
    checker.check(f'{len(cases)} orbits: F(x) = 3^d sum_j 3^j (2/3)^(p_j)', good_value)
    checker.check('the same orbits: v_2(Z + F(x)) is the position of the first even term at or after T', good_valuation)
    checker.check('the same orbits: F has nonnegative integer coefficients of sum at most 3^d (2^s - 1)', good_mass)
    checker.check(f'{pinned} pairs of contact M and degree k: 3^(d k) (P + Z Q)(x) is an integer divisible by'
                  ' 2^(d M)', good_pin and pinned > 0)


def check_logarithm(checker: Checker) -> None:
    """Check the two rational bounds for log2 3."""
    checker.check('2^15849 < 3^10000 < 2^15850', 2**15849 < 3**10000 < 2**15850)


def rows_dimension(order: int, degree: int, unknowns: int, mass: Fraction, height: Fraction) -> Fraction:
    """Return the lower bound (6) of the proof for the dimension, with the given rates."""
    conditions = order - degree - 1
    return unknowns - conditions - conditions * mass / height


def check_rectangle_one(checker: Checker, guarded: bool) -> None:
    """Check the constants of rectangle I at every order, for its rows or its guarded rows."""
    m, mass, seed, reserve = 700000, Fraction(10004, 10**6), Fraction(103, 10**6), Fraction(5, 10**4)
    cut, last_cut = (Fraction(306, 10**4) if guarded else Fraction(302, 10**4)), Fraction(78, 10**3)
    lost = 700 if guarded else 0
    row_bound = Fraction(4061, 10**5) if guarded else cut + mass
    last_bound = Fraction(8801, 10**5) if guarded else last_cut + mass
    good_rows, good_pin, least = True, True, None
    for order in range(308000, m + 1):
        degree = (4 * order) // 7
        height = last_cut if order == m else cut
        dimension = rows_dimension(order, degree, degree + 1 - lost, mass, height)
        good_rows = good_rows and dimension > 0
        if order < m:
            least = dimension if least is None else min(least, dimension)
        for other in (order, order + 1):
            if other > m:
                continue
            larger = (4 * other) // 7
            bound = last_bound if other == m else row_bound
            good_pin = good_pin and Fraction(order) - ALPHA_HIGH * larger > (bound + seed + reserve) * m
    last = rows_dimension(m, (4 * m) // 7, (4 * m) // 7 + 1 - lost, mass, last_cut)
    name = 'guarded rows of rectangle I' if guarded else 'rectangle I'
    checker.check(f'{name}: rows at every order (least bound {float(least):.1f}); the last order has dimension'
                  f' above {float(last):.0f}', good_rows and last > (Fraction(86, 1000) if guarded else Fraction(87, 1000)) * m)
    checker.check(f'{name}: the pinning margin with its reserve T/2000 at every pair of orders', good_pin)
    first_degree = (4 * 308000) // 7
    residual = Fraction(408, 10**4) if guarded else Fraction(404, 10**4)
    gap = Fraction(m - (4 * m) // 7) + last - 1
    checker.check(f'{name}: the comparison that forces two independent rows',
                  (ALPHA_LOW - 1) * gap / m - residual > Fraction(first_degree, m))


def check_rectangle_two(checker: Checker) -> None:
    """Check the constants of rectangle II at every order."""
    m, q, q_last, f, reserve = 2500, Fraction(373, 10**4), Fraction(6, 100), Fraction(10635, 10**6), Fraction(1, 10**4)
    degrees = {order: (9 * order) // 16 for order in range(1120, m)}
    degrees[m] = 1465
    good_rows, good_pin = True, True
    for order in range(1120, m + 1):
        height = q_last if order == m else q
        good_rows = good_rows and rows_dimension(order, degrees[order], degrees[order] + 1, f, height) > 0
        for other in (order, order + 1):
            if other > m:
                continue
            bound = (q_last if other == m else q) + f
            good_pin = good_pin and Fraction(order) - ALPHA_HIGH * degrees[other] > (bound + reserve) * m
    last = rows_dimension(m, 1465, 1466, f, q_last)
    checker.check(f'rectangle II: rows at every order; the last order has dimension above {float(last):.1f}',
                  good_rows and last > 248 and Fraction(1, 100) + ALPHA_HIGH / m < f)
    checker.check('rectangle II: the pinning margin with its reserve T/10000 at every pair of orders', good_pin)
    gap = Fraction(m - 1465) + last - 1
    checker.check('rectangle II: the comparison that forces two independent rows',
                  (ALPHA_LOW - 1) * gap / m - q - f > Fraction(degrees[1120], m))
    checker.check('rectangle II: at most 170 roots, and 170 steps fit the reserve',
                  (q + q_last + f) * m / ALPHA_LOW < 171 and Fraction(170, 2000000) < reserve)


def check_rectangle_three(checker: Checker) -> None:
    """Check the constants of rectangle III at every order."""
    m = 108000
    mass, height = Fraction(1014, 1000), Fraction(29, 20)
    need = Fraction(37, 10**6) + Fraction(115, 10**6) + Fraction(25, 10**5)
    good_rows, good_pin = True, True
    for order in range(27000, m + 1):
        degree = (17 * order) // 27
        good_rows = good_rows and rows_dimension(order, degree, degree + 1, mass, height) > 0
        for other in (order, order + 1):
            if other > m:
                continue
            good_pin = good_pin and Fraction(order) - ALPHA_HIGH * ((17 * other) // 27) > need * m
    checker.check('rectangle III: rows at every order, with mass at most A^1.014',
                  good_rows and Fraction(108000, 5000000) < Fraction(14, 1000) * ALPHA_LOW)
    checker.check('rectangle III: the pinning margin with its reserve T/4000 at every pair of orders',
                  good_pin and Fraction(2464, 1000) * ALPHA_HIGH / m < Fraction(37, 10**6)
                  and ALPHA_HIGH / m + Fraction(1, 10000) < Fraction(115, 10**6))
    gap = Fraction(m - (17 * m) // 27)
    checker.check('rectangle III: the comparison that forces two independent rows',
                  (ALPHA_LOW - 1) * gap / m - Fraction(4, 10**5) > Fraction((17 * 27000) // 27, m))
    checker.check('rectangle III: at most 3 roots, and 3 steps fit the reserve',
                  Fraction(3914, 1000) < 4 and Fraction(3, 16000) < Fraction(1, 4000)
                  and ALPHA_HIGH / m < Fraction(1, 16000))


def check_index(checker: Checker, degrees: list[int]) -> None:
    """Check clause (f) on every word of length 12, with d = 2 and M = 6."""
    d, order, clock = 2, 6, 12
    a, b = 3**d, 2**d
    good_carries, good_index, zero, one, larger = True, True, 0, 0, 0
    for n in range(1, 2**clock + 1):
        _, coeffs = word_polynomial(n, clock, d)
        carries = [Fraction(a * (n + 1))]
        for i in range(order):
            carries.append(a * (carries[-1] + coefficient(coeffs, i)) / b)
        good_carries = good_carries and all(c.denominator == 1 for c in carries)
        z = [int(c) for c in carries]
        for h in degrees:
            rows = [[coefficient(coeffs, i - j) for j in range(h + 1)] for i in range(h + 1, order)]
            pin = [sum(coefficient(coeffs, i - j) * b**i * a ** (h - i) for i in range(j, h + 1))
                   + z[0] * b**j * a ** (h - j) for j in range(h + 1)]
            basis = integer_kernel([*rows, pin], h + 1)
            direct = 0
            for q in basis:
                direct = math.gcd(direct, sum(q[j] * b**j * a ** (h - j) for j in range(h + 1)))
            columns = [[coefficient(coeffs, u + j) for u in range(order - h)] for j in range(1, h + 1)]
            left = class_order(columns, [z[u] + coefficient(coeffs, u) for u in range(order - h)])
            right = class_order(columns, [z[u + h + 1] for u in range(order - h)])
            formula = 0 if left == 0 or right == 0 else left * right // math.gcd(left, right)
            good_index = good_index and direct == formula
            zero += direct == 0
            one += direct == 1
            larger += direct > 1
    checker.check('every word of length 12, d = 2: the carries Z_0, ..., Z_6 are integers', good_carries)
    checker.check(f'the same words, M = 6, h in {degrees}: the gcd of the values on the pinned pairs is the least'
                  f' common multiple of the two orders ({zero} zero, {one} equal to 1, {larger} larger)', good_index)


def check_control(checker: Checker) -> None:
    """Check the control with one even letter, at d = 3, M = 12, h = 8."""
    d, order, h = 3, 12, 8
    a, b = 3**d, 2**d
    ell = order - h + 1
    j = h - ell
    f = [0] * ell + [a]

    def multiply(p: list[int], q: list[int]) -> list[int]:
        out = [0] * (len(p) + len(q) - 1)
        for i, u in enumerate(p):
            for k, v in enumerate(q):
                out[i + k] += u * v
        return out

    def contact(numerator: list[int], denominator: list[int]) -> int:
        product = multiply(denominator, f)
        width = max(len(product), len(numerator))
        diff = [(product[i] if i < len(product) else 0) - (numerator[i] if i < len(numerator) else 0)
                for i in range(width)]
        return next((i for i, c in enumerate(diff) if c), 10**9)

    shift = [0] * j + [1]
    first = (multiply(shift, f), shift)
    second = (f, [1] + [0] * (order - ell - 1) + [-b, a])
    x = Fraction(b, a)
    first_value = a**h * sum(c * x**i for i, c in enumerate(first[1]))
    second_value = a**h * sum(c * x**i for i, c in enumerate(second[1]))
    kappa = (abs(first_value) + abs(second_value)) / math.gcd(int(first_value), int(second_value))
    left = multiply(first[0], second[1])
    right = multiply(second[0], first[1])
    width = max(len(left), len(right))
    det = [(left[i] if i < len(left) else 0) - (right[i] if i < len(right) else 0) for i in range(width)]
    expected = [0] * (order + j) + [-a * b, a * a]
    checker.check('one even letter, d = 3, M = 12, h = 8: both pairs have contact at least 12 and degree 8',
                  contact(*first) >= order and contact(*second) >= order
                  and max(len(first[0]), len(first[1]), len(second[0]), len(second[1])) - 1 == h)
    checker.check('the same pairs: the determinant is A X^(M+j) (A X - B) up to sign, and kappa = B^j + A^j',
                  [abs(c) for c in det[:len(expected)]] == [abs(c) for c in expected] and not any(det[len(expected):])
                  and kappa == b**j + a**j)


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_polynomial(checker)
    check_logarithm(checker)
    check_rectangle_one(checker, guarded=False)
    check_rectangle_one(checker, guarded=True)
    check_rectangle_two(checker)
    check_rectangle_three(checker)
    check_index(checker, [4] if args.quick else [3, 4, 5])
    check_control(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
