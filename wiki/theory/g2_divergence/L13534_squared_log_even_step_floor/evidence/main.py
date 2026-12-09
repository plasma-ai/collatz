#!/usr/bin/env python3
"""Checks for L13534: a squared-logarithm floor for the even steps of every orbit.

T is the shortcut map: x/2 for even x and (3x + 1)/2 for odd x. E_t(n) is the
number of even terms among n, T(n), ..., T^(t-1)(n), b(n) is the bit length,
q = 2/3, alpha = log2 3, p = 1 - 1/alpha, Q = 2^20 and w = 10^-4. The claim
is asymptotic from 2^1000 steps on, so the run checks the statements that its
proof uses, in exact or ball arithmetic, and not the claim itself.

Checks:

1. Lemma 1.1, in exact rationals, on every start below 2^10 and every
   N <= 60: n + 1 + sum_j 3^j q^(s_j) = 2^N 3^(-(N - e)) (T^N(n) + 1), with
   s_j the positions of the even terms.
2. The grid of section 3, on pseudo-random positions with the mesh Q = 4:
   some 1 <= k <= Q^e puts every 100 k s_j / N within 1/Q of an integer
   l_j in [0, 100 k], and s_j - d l_j is at most (N/m)/Q + m in absolute
   value, with m = 100 k and d = floor(N/m). The coefficients
   6^R 3^j q^(r_j) are integers at most 9^R 3^e.
3. Lemmas 2.2 and 2.3, by exact linear algebra on pseudo-random
   polynomials S of degree at most 12 with coefficients in [0, 8], at the
   orders 9 and 12: the least degree k_1 of a pair is at most M/2; a least
   pair has a nonzero second entry and a greatest common divisor that is a
   power of X; when that power is positive the contact of the reduced pair
   has the exact order M - u; the pairs of degree at most M - k_1 form a
   space of dimension at least M - 2 k_1 + 2; one of them is independent of
   the least pair, and the determinant is then a nonzero multiple of X^M.
   The basis given by Cramer's rule is integral with entries at most
   r! 2^(r beta).
4. Lemma 2.4 on the same pairs, with pseudo-random Z and d = 2, 3: the
   value (V_1 - S V_2)(x) has 2-adic valuation at least d M, the value
   (V_1 + Z V_2)(x) has a denominator that divides 3^(d D), and its size is
   at most 4 Z times the height.
5. The numbers of section 2: (1 - alpha/2) 0.99 > 0.2054;
   1.99 p < 0.73446; 0.4002/alpha < 0.25251;
   0.73446 + 0.25251 + 0.0002 < 0.9872 < 0.99 - 2w; p/100 - 3w > 0;
   2 p + 1/alpha <= 2.
6. The numbers of section 3 at L >= 1000: 20000 * 2^(-600) < 2^(-40);
   L + 10 <= 2^(L/10) at L = 1000, with 2^(1/10) (L + 10) >= L + 11 from
   there on; 200 * 2^(-700) < 2^(-40); 8.08/Q + 4 * 2^(-40) < w;
   0.2 * 2^(-40) + 2 (1 + alpha)/Q <= 0.01; and 2 e + log2(e + 1) + 2 <= L + 10
   for e <= L/100 at sample L.
7. The numbers of section 4: 5 (1/100 + alpha - 1) < 3; log2 100 < 1000;
   the identity sum_(j<J) (a + 2j + c) = ((a + 2J)^2 - a^2)/4 + (c - 1) J
   in rationals; (L - 2)^2 - L^2/2 + 4 = (L - 4)^2/2; and Lemma 4.1 on
   every start below 2^10 for 200 steps.
8. Controls. The start -3 has exactly two even terms among its first N,
   for 3 <= N <= 500, and the sum of Lemma 1.1 is 0 there. The start
   2^N - 1 has no even term among its first N, for N <= 300.
9. Sizes that can be computed, as data: on every start below 2^16, the
   least number of even terms among the first 5 (1 + b(n)) is at least 9
   and at least 0.257 of that number of steps; the claim's (log2 N)/100
   is below 1 there. The elementary bound at this length is 2 even terms:
   1 + alpha < 5 < 1 + alpha + alpha^2.
10. Where the floor starts to say something, for U = 2^1000:
   ((L - 2)^2 - 10^6)/400 is below 1.505 L at L = 1340 and above it at
   L = 1350.
11. The steps of Proposition 7.1, in exact rationals, on windows of length
   32 to 3000 and pseudo-random grids: at least N/10 integers of a window
   are at distance at least d'/3 from a grid of the mesh, the first
   floor(N/d') d' of the window being at least N/2 long; each of them is
   at distance at least d/4 from the grid that was rounded to the mesh;
   and the numbers of the proof (1/6 - 1/31 - 1/N >= 1/10 from N = 31;
   (4N + 5)(4N + 1) 100 N^2 <= 2500 N^4 from N = 3; N/8 - 1 >= N/9 from
   N = 72; 32/12 > 1/4 + 1/300; 1/8 + (N/32 + 2)/(100 N) < 1/4;
   1200 ln(5N + 2)/(5N + 2) >= 200 ln N/N; the exponents 4 - 10 and
   1 - 200/9).
12. Lemma 7.2 for a spacing above the window, in exact rationals: on
   pseudo-random windows with one member in each eighth, every grid of
   spacing d > N, the grid centred on the members included, has a member
   at distance at least N/4 from it. And the height bound of Corollary
   7.3 on every start below 2^10 for 200 steps:
   3^(s - E) (n + 1) <= 2^s (T^s(n) + 1).
13. A pseudo-random set, as data, with the constant 100 in place of 1200:
   for N = 4000 and the starts 0, N, 2N and 4N, every one of 500
   pseudo-random grids with 32 <= d <= N leaves at least 16 members of the
   window at distance at least d/4, each eighth of each window holds a
   member, and the set has fewer than 60 ln^2(t + 2) members below t.

What the run cannot show. Clause (a) says that certain data do not exist,
and the run finds none; it checks the steps of the proof on data that do
not satisfy the hypotheses. Clause (b) starts at 2^1000 steps, and no
computation reaches a size at which it says more than one even step.
Proposition 7.1 is proved by a count of probabilities and its set is not
computed; checks 11 and 12 test the deterministic steps, and check 13
shows the mechanism at one size with a smaller constant.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13534_squared_log_even_step_floor/evidence/main.py

Runtime: a few seconds.
"""

from __future__ import annotations

import math
import random
import sys
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

Q_STEP = Fraction(2, 3)
W = Fraction(1, 10**4)
MESH = Fraction(1, 2**20)


def shortcut(x: int) -> int:
    """Return T(x)."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def check_identity(checker: Checker) -> None:
    """Check 1: Lemma 1.1 on real orbits."""
    bad = 0
    for n in range(1, 1 << 10):
        x, evens = n, []
        for steps in range(1, 61):
            if x % 2 == 0:
                evens.append(steps - 1)
            x = shortcut(x)
            left = (
                n
                + 1
                + sum((3**j * Q_STEP**s for j, s in enumerate(evens)), Fraction(0))
            )
            right = Fraction(2**steps * (x + 1), 3 ** (steps - len(evens)))
            bad += left != right
    checker.check(
        'Lemma 1.1 on every start below 2^10 and every N <= 60, in exact rationals',
        bad == 0,
        f'{bad} failures',
    )


def check_grid(checker: Checker) -> None:
    """Check 2: the simultaneous approximation and the residuals."""
    rng = random.Random(13534)
    mesh = 4
    bad = 0
    for _ in range(300):
        count = rng.randrange(0, 4)
        length = rng.randrange(10**6, 10**7)
        positions = sorted(rng.sample(range(length), count))
        found = None
        for k in range(1, mesh**count + 1):
            labels = [round(Fraction(100 * k * s, length)) for s in positions]
            if all(
                abs(Fraction(100 * k * s, length) - label) <= Fraction(1, mesh)
                for s, label in zip(positions, labels, strict=True)
            ):
                found = (k, labels)
                break
        if found is None:
            bad += 1
            continue
        k, labels = found
        m = 100 * k
        d = length // m
        residuals = [s - d * label for s, label in zip(positions, labels, strict=True)]
        bad += any(not 0 <= label <= m for label in labels)
        bad += any(abs(r) > Fraction(length, m * mesh) + m for r in residuals)
        top = max((abs(r) for r in residuals), default=0)
        for j, r in enumerate(residuals):
            coefficient = Fraction(6**top * 3**j) * Q_STEP**r
            bad += (
                coefficient.denominator != 1
                or not 1 <= coefficient <= 9**top * 3**count
            )
    checker.check(
        'the grid on 300 pseudo-random lists of at most 3 positions, with the mesh 4: a multiplier'
        ' k <= 4^e exists, the labels lie in [0, m], the residuals are at most (N/m)/4 + m, and the'
        ' coefficients are integers at most 9^R 3^e',
        bad == 0,
        f'{bad} failures',
    )


def trim(poly: list[Fraction]) -> list[Fraction]:
    """Drop the zero coefficients at the top of a polynomial."""
    while poly and poly[-1] == 0:
        poly = poly[:-1]
    return poly


def multiply(first: list[Fraction], second: list[Fraction]) -> list[Fraction]:
    """Return the product of two polynomials."""
    if not first or not second:
        return []
    result = [Fraction(0)] * (len(first) + len(second) - 1)
    for i, x in enumerate(first):
        for j, y in enumerate(second):
            result[i + j] += x * y
    return trim(result)


def subtract(first: list[Fraction], second: list[Fraction]) -> list[Fraction]:
    """Return the difference of two polynomials."""
    size = max(len(first), len(second))
    padded_first = first + [Fraction(0)] * (size - len(first))
    padded_second = second + [Fraction(0)] * (size - len(second))
    return trim([x - y for x, y in zip(padded_first, padded_second, strict=True)])


def remainder(first: list[Fraction], second: list[Fraction]) -> list[Fraction]:
    """Return the remainder of the division of the first polynomial by the second."""
    first = trim(list(first))
    while len(first) >= len(second):
        factor = first[-1] / second[-1]
        shift = len(first) - len(second)
        for i, y in enumerate(second):
            first[i + shift] -= factor * y
        first = trim(first)
    return first


def gcd(first: list[Fraction], second: list[Fraction]) -> list[Fraction]:
    """Return a greatest common divisor of two polynomials, the zero polynomial being the empty list."""
    first, second = trim(list(first)), trim(list(second))
    while second:
        first, second = second, remainder(first, second)
    return first


def evaluate(poly: list[Fraction], x: Fraction) -> Fraction:
    """Return the value of a polynomial at a rational point."""
    return sum((c * x**i for i, c in enumerate(poly)), Fraction(0))


def order(poly: list[Fraction]) -> int:
    """Return the exponent of the lowest term of a nonzero polynomial."""
    return next(i for i, c in enumerate(poly) if c != 0)


def contact_matrix(
    series: list[int], order_m: int, degree: int
) -> list[list[Fraction]]:
    """Return the matrix of P - S A = 0 mod X^M in the coefficients of P, then of A, up to a degree."""
    rows = []
    for i in range(order_m):
        row = [Fraction(int(j == i)) for j in range(degree + 1)]
        row += [
            Fraction(-series[i - a]) if 0 <= i - a < len(series) else Fraction(0)
            for a in range(degree + 1)
        ]
        rows.append(row)
    return rows


def kernel(
    rows: list[list[Fraction]],
) -> tuple[list[list[Fraction]], list[int], list[int]]:
    """Return a basis of the kernel by Cramer's rule, the pivot columns and the pivot rows.

    Each basis vector gives one free unknown the value of the pivot minor and the other free unknowns 0.
    """
    matrix = [list(row) for row in rows]
    columns = len(matrix[0])
    pivots: list[int] = []
    used_rows: list[int] = []
    order_of_rows = list(range(len(matrix)))
    rank = 0
    for column in range(columns):
        pivot = next(
            (i for i in range(rank, len(matrix)) if matrix[i][column] != 0), None
        )
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        order_of_rows[rank], order_of_rows[pivot] = (
            order_of_rows[pivot],
            order_of_rows[rank],
        )
        scale = matrix[rank][column]
        matrix[rank] = [x / scale for x in matrix[rank]]
        for i in range(len(matrix)):
            if i != rank and matrix[i][column] != 0:
                factor = matrix[i][column]
                matrix[i] = [
                    x - factor * y for x, y in zip(matrix[i], matrix[rank], strict=True)
                ]
        pivots.append(column)
        used_rows.append(order_of_rows[rank])
        rank += 1
    minor = (
        determinant([[rows[i][j] for j in pivots] for i in used_rows])
        if pivots
        else Fraction(1)
    )
    basis = []
    for free in (c for c in range(columns) if c not in pivots):
        vector = [Fraction(0)] * columns
        vector[free] = minor
        for index, column in enumerate(pivots):
            vector[column] = -minor * matrix[index][free]
        basis.append(vector)
    return basis, pivots, used_rows


def determinant(matrix: list[list[Fraction]]) -> Fraction:
    """Return the determinant of a square matrix."""
    matrix = [list(row) for row in matrix]
    size = len(matrix)
    result = Fraction(1)
    for column in range(size):
        pivot = next((i for i in range(column, size) if matrix[i][column] != 0), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
            result = -result
        result *= matrix[column][column]
        for i in range(column + 1, size):
            factor = matrix[i][column] / matrix[column][column]
            matrix[i] = [
                x - factor * y for x, y in zip(matrix[i], matrix[column], strict=True)
            ]
    return result


def split(vector: list[Fraction], degree: int) -> tuple[list[Fraction], list[Fraction]]:
    """Return the pair (P, A) of a vector of coefficients."""
    return trim(vector[: degree + 1]), trim(vector[degree + 1 :])


def check_pairs(checker: Checker) -> None:
    """Checks 3 and 4: the pairs of Lemmas 2.2 and 2.3 and the sizes of Lemma 2.4."""
    rng = random.Random(135341)
    beta, top = 3, 12
    bad_structure = bad_basis = bad_sizes = shifted = cases = 0
    for trial in range(120):
        support = rng.sample(range(top + 1), rng.randrange(1, 6))
        if trial % 3 == 0:
            support = [s for s in support if s >= 4] or [5]
        series = [
            rng.randrange(1, 2**beta + 1) if i in support else 0 for i in range(top + 1)
        ]
        for order_m in (9, 12):
            cases += 1
            least = next(
                k
                for k in range(order_m + 1)
                if kernel(contact_matrix(series, order_m, k))[0]
            )
            bad_structure += 2 * least > order_m
            basis, pivots, _ = kernel(contact_matrix(series, order_m, least))
            limit = math.factorial(len(pivots)) * 2 ** (beta * len(pivots))
            bad_basis += any(
                x.denominator != 1 or abs(x) > limit for vector in basis for x in vector
            )
            first_p, first_a = split(basis[0], least)
            bad_structure += not first_a
            common = gcd(first_p, first_a)
            shift = order(common)
            bad_structure += len(common) != shift + 1
            shifted += shift > 0
            reduced_p, reduced_a = first_p[shift:], first_a[shift:]
            bad_structure += len(gcd(reduced_p, reduced_a)) != 1
            contact = subtract(
                reduced_p, multiply([Fraction(c) for c in series], reduced_a)
            )
            bad_structure += bool(contact) and order(contact) < order_m - shift
            if shift > 0:
                bad_structure += not contact or order(contact) != order_m - shift
            second_basis, second_pivots, _ = kernel(
                contact_matrix(series, order_m, order_m - least)
            )
            bad_structure += len(second_basis) < order_m - 2 * least + 2
            limit = math.factorial(len(second_pivots)) * 2 ** (
                beta * len(second_pivots)
            )
            bad_basis += any(
                x.denominator != 1 or abs(x) > limit
                for vector in second_basis
                for x in vector
            )
            independent = None
            for vector in second_basis:
                other_p, other_a = split(vector, order_m - least)
                cross = subtract(multiply(first_p, other_a), multiply(other_p, first_a))
                if cross:
                    independent = (other_p, other_a, cross)
                    break
            if independent is None:
                bad_structure += 1
                continue
            other_p, other_a, cross = independent
            bad_structure += not (len(cross) == order_m + 1 and order(cross) == order_m)
            for d in (2, 3):
                x = Q_STEP**d
                z = rng.randrange(1, 10**6)
                for pair_p, pair_a, degree in (
                    (first_p, first_a, least),
                    (other_p, other_a, order_m - least),
                ):
                    contact = subtract(
                        pair_p, multiply([Fraction(c) for c in series], pair_a)
                    )
                    value = evaluate(contact, x)
                    if value != 0:
                        bad_sizes += value.numerator % 2 ** (d * order_m) != 0
                    total = evaluate(pair_p, x) + z * evaluate(pair_a, x)
                    bad_sizes += 3 ** (d * degree) % total.denominator != 0
                    height = max(abs(c) for c in pair_p + pair_a)
                    bad_sizes += abs(total) > 4 * z * height
    checker.check(
        f'Lemmas 2.2 and 2.3 on {cases} pseudo-random cases (orders 9 and 12; {shifted} with a positive shift):'
        ' the least degree, the greatest common divisor, the reduced pair, the dimension and the determinant',
        bad_structure == 0 and shifted > 0,
        f'{bad_structure} failures',
    )
    checker.check(
        "the bases given by Cramer's rule are integral, with entries at most r! 2^(r beta)",
        bad_basis == 0,
        f'{bad_basis} failures',
    )
    checker.check(
        'Lemma 2.4 on the same pairs, with d = 2, 3 and pseudo-random Z: the 2-adic valuation of the contact,'
        ' the denominator of the value, and its size',
        bad_sizes == 0,
        f'{bad_sizes} failures',
    )


def check_numbers(checker: Checker) -> None:
    """Checks 5, 6, 7 and 10: the numerical inequalities of sections 2 to 4."""
    alpha = arb(3).log() / arb(2).log()
    p = 1 - 1 / alpha
    w = arb(1) / 10**4
    checker.check(
        'section 2: (1 - alpha/2) 0.99 > 0.2054; 1.99 p < 0.73446; 0.4002/alpha < 0.25251;'
        ' 0.73446 + 0.25251 + 0.0002 < 0.9872 < 0.99 - 2w; p/100 - 3w > 0; 2 p + 1/alpha <= 2',
        bool((1 - alpha / 2) * arb('0.99') > arb('0.2054'))
        and bool(arb('1.99') * p < arb('0.73446'))
        and bool(arb('0.4002') / alpha < arb('0.25251'))
        and Fraction(73446 + 25251 + 20, 10**5)
        < Fraction(9872, 10**4)
        < Fraction(99, 100) - 2 * W
        and bool(p / 100 - 3 * w > 0)
        and bool(2 * p + 1 / alpha <= 2),
    )
    tiny = Fraction(1, 2**40)
    good = (
        Fraction(20000, 2**600) < tiny
        and 1010 <= 2**100
        and Fraction(200, 2**700) < tiny
    )
    # 2^(1/10) (L + 10) >= L + 11 for L >= 1000, since 2^(1/10) > 1.07 and 0.07 (L + 10) >= 1
    good = good and Fraction(107, 100) ** 10 < 2 and Fraction(7, 100) * 1010 >= 1
    good = good and Fraction(808, 100) * MESH + 4 * tiny < W
    good = good and bool(arb('0.2') / 2**40 + 2 * (1 + alpha) / 2**20 <= arb('0.01'))
    for size in (1000, 1001, 5000, 10**6):
        e = size // 100
        good = good and bool(2 * e + arb(e + 1).log() / arb(2).log() + 2 <= size + 10)
    checker.check(
        'section 3 at L >= 1000: m/d and (L + 10)/d are below 2^(-40); 8.08/Q + 4 * 2^(-40) < w;'
        ' 0.2 * 2^(-40) + 2 (1 + alpha)/Q <= 0.01; 2 e + log2(e + 1) + 2 <= L + 10',
        good,
    )
    rng = random.Random(135342)
    good = bool(5 * (arb(1) / 100 + alpha - 1) < 3) and 100 < 2**1000
    for _ in range(200):
        a = Fraction(rng.randrange(1, 5000), rng.randrange(1, 7))
        c = Fraction(rng.randrange(1, 400), 251)
        terms = rng.randrange(0, 40)
        total = sum((a + 2 * j + c for j in range(terms)), Fraction(0))
        good = good and total == ((a + 2 * terms) ** 2 - a**2) / 4 + (c - 1) * terms
        size = Fraction(rng.randrange(-50, 5000), rng.randrange(1, 9))
        good = good and (size - 2) ** 2 - size**2 / 2 + 4 == (size - 4) ** 2 / 2
    bad = 0
    for n in range(1, 1 << 10):
        x = n
        for s in range(1, 201):
            x = shortcut(x)
            # b(T^s(n)) <= 1 + b(n) + (alpha - 1) s, from T^s(n) + 1 <= (3/2)^s 2^b(n)
            bad += (x + 1) * 2**s > 3**s * 2 ** n.bit_length()
    checker.check(
        'section 4: 5 (1/100 + alpha - 1) < 3; log2 100 < 1000; the identity of the sum; the identity for'
        ' (L - 2)^2; and T^s(n) + 1 <= (3/2)^s 2^b(n) on every start below 2^10 for 200 steps',
        good and bad == 0,
    )

    def floor(size: int) -> Fraction:
        return Fraction((size - 2) ** 2 - 10**6, 400)

    checker.check(
        'for U = 2^1000 the floor ((L - 2)^2 - 10^6)/400 is below 1.505 L at L = 1340 and above it at L = 1350',
        floor(1340) < Fraction(1505, 1000) * 1340
        and floor(1350) > Fraction(1505, 1000) * 1350
        and bool(1 / (alpha.log() / arb(2).log()) < arb('1.506')),
    )


def check_controls(checker: Checker) -> None:
    """Check 8: a negative start with two even terms, and the starts 2^N - 1."""
    good = True
    x, evens = -3, []
    for steps in range(1, 501):
        if x % 2 == 0:
            evens.append(steps - 1)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        if steps >= 3:
            good = good and len(evens) == 2
    total = -3 + 1 + sum((3**j * Q_STEP**s for j, s in enumerate(evens)), Fraction(0))
    checker.check(
        'control: the start -3 has exactly two even terms among its first N for 3 <= N <= 500, and the sum'
        ' of Lemma 1.1 is 0',
        good and evens == [1, 2] and total == 0,
    )
    good = True
    for length in range(1, 301):
        x = (1 << length) - 1
        for _ in range(length):
            good = good and x % 2 == 1
            x = shortcut(x)
        good = good and x % 2 == 0
    checker.check(
        'control: the start 2^N - 1 has no even term among its first N, and an even one next, for N <= 300',
        good,
    )


def check_small_sizes(checker: Checker, bits: int) -> None:
    """Check 9: even terms at the sizes that can be computed."""
    alpha = arb(3).log() / arb(2).log()
    least_count, least_ratio, where = None, None, None
    for n in range(1, 1 << bits):
        steps = 5 * (1 + n.bit_length())
        x, evens = n, 0
        for _ in range(steps):
            evens += x % 2 == 0
            x = shortcut(x)
        if n.bit_length() >= 5 and (least_count is None or evens < least_count):
            least_count = evens
        if least_ratio is None or Fraction(evens, steps) < least_ratio:
            least_ratio, where = Fraction(evens, steps), n
    checker.check(
        f'data: on every start below 2^{bits}, the first 5 (1 + b(n)) terms hold at least 9 even ones for'
        ' b(n) >= 5, and at least 0.257 of them are even (least at 47)',
        least_count == 9
        and where == 47
        and Fraction(257, 1000) < least_ratio < Fraction(258, 1000),
        f'least count {least_count}, least ratio {float(least_ratio):.4f} at {where}',
    )
    checker.check(
        'the elementary bound at the length 5 (1 + b(n)) is 2 even terms: 1 + alpha < 5 < 1 + alpha + alpha^2',
        bool(1 + alpha < 5) and bool(1 + alpha + alpha**2 > 5),
    )


def grid_distance(x: Fraction, origin: Fraction, spacing: Fraction) -> Fraction:
    """Return the distance from x to the grid origin + spacing Z."""
    rest = (x - origin) % spacing
    return min(rest, spacing - rest)


def check_reach_steps(checker: Checker) -> None:
    """Checks 11 and 12: the deterministic steps of section 7."""
    rng = random.Random(7)
    bad_count = bad_round = grids = 0
    for length in (32, 33, 100, 997, 3000):
        pairs = [
            (Fraction(32), Fraction(0)),
            (Fraction(length), Fraction(0)),
            (Fraction(length), Fraction(1, 8)),
        ]
        for _ in range(22):
            spacing = Fraction(rng.randrange(32 * 977, 977 * length + 1), 977)
            pairs.append((spacing, Fraction(rng.randrange(10**6), 10**6) * spacing))
        for spacing, phase in pairs:
            grids += 1
            start = rng.randrange(4 * length + 1)
            mesh_spacing = Fraction(math.floor(spacing * 100 * length), 100 * length)
            mesh_phase = Fraction(round(4 * phase), 4)
            bad_count += not (
                31 <= mesh_spacing <= spacing
                and abs(mesh_phase - phase) <= Fraction(1, 8)
            )
            bad_count += 2 * math.floor(length / mesh_spacing) * mesh_spacing < length
            far = [
                x
                for x in range(start, start + length)
                if 3 * grid_distance(Fraction(x), start + mesh_phase, mesh_spacing)
                >= mesh_spacing
            ]
            bad_count += 10 * len(far) < length
            bad_round += sum(
                4 * grid_distance(Fraction(x), start + phase, spacing) < spacing
                for x in far
            )
        for mesh_spacing in (Fraction(31), Fraction(length)):
            for mesh_phase in (
                Fraction(0),
                Fraction(1, 4),
                Fraction(round(2 * mesh_spacing), 4),
            ):
                grids += 1
                count = sum(
                    3 * grid_distance(Fraction(x), mesh_phase, mesh_spacing)
                    >= mesh_spacing
                    for x in range(length)
                )
                bad_count += 10 * count < length
    good = bad_count == 0 and bad_round == 0
    good = good and (Fraction(1, 6) - Fraction(1, 31) - Fraction(1, 10)) * 31 >= 1
    good = good and all(
        (4 * n + 5) * (4 * n + 1) * 100 * n * n <= 2500 * n**4 for n in range(3, 2000)
    )
    good = (
        good
        and Fraction(72, 8) - 1 == Fraction(72, 9)
        and Fraction(1, 8) > Fraction(1, 9)
    )
    good = good and Fraction(32, 12) > Fraction(1, 4) + Fraction(1, 300)
    good = good and all(
        Fraction(1, 8) + (Fraction(n, 32) + 2) / (100 * n) < Fraction(1, 4)
        for n in (1, 2, 32, 10**6)
    )
    good = (
        good
        and 4 - 10 < -1
        and 1 - Fraction(200, 9) < -1
        and Fraction(1200, 6 * 10 * 2) == 10
    )
    for n in (10**3, 10**6, 10**12):
        good = good and bool(
            1200 * arb(5 * n + 2).log() / (5 * n + 2) >= 200 * arb(n).log() / n
        )
    checker.check(
        f'Proposition 7.1, its steps on {grids} grids in exact rationals: at least N/10 integers of a window are at'
        " distance >= d'/3 from a grid of the mesh, and each of them at distance >= d/4 from the grid that was"
        ' rounded to it; and the numbers of the proof',
        good,
        f'{bad_count} failures in the count, {bad_round} in the rounding',
    )
    bad = 0
    for _ in range(300):
        length = rng.randrange(64, 4097)
        members = [
            rng.randrange(-(-i * length // 8), -(-(i + 1) * length // 8))
            for i in range(8)
        ]
        spacing = length + Fraction(rng.randrange(1, 35 * length), 7)
        origins = [
            Fraction(rng.randrange(10**6), 10**6) * spacing,
            Fraction(members[0] + members[-1], 2),
        ]
        for origin in origins:
            largest = max(grid_distance(Fraction(x), origin, spacing) for x in members)
            bad += 4 * largest < length
    for n in range(1, 1 << 10):
        x, evens = n, 0
        for s in range(1, 201):
            evens += x % 2 == 0
            x = shortcut(x)
            bad += 3 ** (s - evens) * (n + 1) > 2**s * (x + 1)
    checker.check(
        'Lemma 7.2 above the window: with one member in each eighth, every grid of spacing d > N tried has a member'
        ' at distance >= N/4; and the height bound of Corollary 7.3 on every start below 2^10 for 200 steps',
        bad == 0,
        f'{bad} failures',
    )


def check_reach_data(checker: Checker) -> None:
    """Check 13: a pseudo-random set with a smaller constant, as data."""
    rng = random.Random(13534)
    length = 4000
    selected = [
        i for i in range(5 * length) if rng.random() < 100 * math.log(i + 2) / (i + 2)
    ]
    least = len(selected)
    eighths = True
    eighth_len = length // 8
    for start in (0, length, 2 * length, 4 * length):
        window = [x for x in selected if start <= x < start + length]
        for i in range(8):
            eighths = eighths and any(
                start + i * eighth_len <= x < start + (i + 1) * eighth_len
                for x in window
            )
        for _ in range(500):
            s_num, s_den = rng.uniform(32, length).as_integer_ratio()
            p_num, p_den = rng.uniform(0, s_num / s_den).as_integer_ratio()
            den = max(s_den, p_den)
            s_scaled = s_num * (den // s_den)
            p_scaled = p_num * (den // p_den)
            far = 0
            for x in window:
                rest = ((x - start) * den - p_scaled) % s_scaled
                far += 4 * min(rest, s_scaled - rest) >= s_scaled
            least = min(least, far)
    ratios = [
        arb(sum(1 for x in selected if x < t)) / (arb(t + 2).log() ** 2)
        for t in (10, 100, 1000, 10000, 5 * length)
    ]
    ratio_ok = all(bool(r < 60) for r in ratios)
    ratio_display = max(float(r.mid()) for r in ratios)
    checker.check(
        f'data, with the constant 100: for N = {length}, every one of 2000 pseudo-random grids leaves at least 16'
        f' members of its window at distance >= d/4 (least found: {least}); each eighth holds a member; and the set'
        f' has at most {ratio_display:.1f} ln^2(t + 2) members below t at the sizes tried',
        least >= 16 and eighths and ratio_ok,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    ctx.prec = 300
    checker = Checker()
    check_identity(checker)
    check_grid(checker)
    check_pairs(checker)
    check_numbers(checker)
    check_controls(checker)
    check_small_sizes(checker, 12 if args.quick else 16)
    check_reach_steps(checker)
    check_reach_data(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
