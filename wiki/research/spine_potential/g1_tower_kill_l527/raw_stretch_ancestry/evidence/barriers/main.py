#!/usr/bin/env python3
"""Checks for the page on barriers for certificates.

T is the shortcut map: x/2 at even x and (3x + 1)/2 at odd x, on rationals
with odd denominator; the parity of a rational is that of its numerator.

Ramps. Run lengths 4j + 5 + b_j, p_j = d_1 + ... + d_j, q = 3/2, t = 2/3,
W_s(q, X) = q^(p_s) X - sum_(a <= s) 2^a q^(p_s - p_a) and
Y_s = 2^(-s) W_s(q, f) = sum_(r >= 1) 2^r t^(p_(s+r) - p_s).

1. Theorem 1 (Thue-Morse bits, grid L (i + j + 1) - 1, L = 2 and 8, sizes
   n = 3, 5, 9): v_2(det[Y]) = 4T + 10n with T = n (L n - 1);
   v_3(det[W(q, 0)]) = 4L (n - 1)^2 + n - 1; v_3(det[q^(p_s)]) = n p_(Ln-1).
2. Theorem 2 (bits of period dividing 5, grid n + i + 5j, n = 3, 4, on the
   zero bits and on one tape of period 5): v_3(det[W(q, 0)]) and
   v_2(det[Y]) equal the two sums of the page.
3. Proposition 3: for gaps 1 <= u, v <= 8 the longest run of x below 5000
   with tau(x) - tau(x+u) - tau(x+v) + tau(x+u+v) = 0 is shorter than
   3 lcm(u, v) - u - v.

Words with a rational follower. Parameters a, b, d, exponents u_i with sum
u, a multiplier m; A = 2^((a+b)d), B = 3^(ad), G = 2^(ad); the cells
W_0 = 1^(ad-1) 0^(bd-1) 1 0 and W_1 = 1^(ad-1) 0^(bd-1) 0 1; c_j the
coefficients of 1/prod (1 - x^(u_i)); the word W_(c_0) ... of m (1 + u)
cells.

4. Proposition 6 on six sets of parameters: c_j is 0 or 1 for
   j <= m (1 + u) + 1; the sum over the even letters of a cell; the reduced
   denominator of zeta is exactly Delta = prod (A^(u_i) - B^(u_i)), above 1
   and prime to 6; z = zeta - 1 is positive with numerator below
   2 A^(u+1) and follows the word, and two cells more, letter by letter;
   the least positive integer that follows the word does follow it, and
   Delta n - nu is a positive multiple of 2^N; for even d,
   F = 2^(a+b) + 3^a divides Delta and is prime to the numerator of zeta.

A guard that forbids every integer root. The word of k + s letters: the
first k letters of -3, then s even letters.

5. Proposition 7 on six words: the followers are -3 + 2^k t with t odd; the
   form n + 3 has fixed power of two exactly 2^k; every affine form
   a n + c with 1 <= |a| <= 40 and |c| <= 40 that is nonzero at -3 has
   margin below s + 3, and every quadratic with coefficients of absolute
   value at most 5 that is nonzero at -3 has margin below 2 (s + 3).

The program reads no input and writes no file. Exit status 0 means every
check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/barriers/main.py

Runtime: about half a minute; with --quick the largest sizes are left out.
"""

from __future__ import annotations

import itertools
import math
from fractions import Fraction

from tools import Checker, evidence_parser


def tau(j: int) -> int:
    """Return the parity of the number of binary ones of j."""
    return bin(j).count('1') % 2


def phases(bits, count: int) -> list[int]:
    """Return p_0, ..., p_count for the bits given as a function of the index."""
    p = [0]
    for j in range(1, count + 1):
        p.append(p[-1] + 4 * j + 5 + bits(j))
    return p


def det_fraction(matrix: list[list[Fraction]]) -> Fraction:
    """Return the determinant of a square matrix of fractions."""
    a = [row[:] for row in matrix]
    n, det = len(a), Fraction(1)
    for col in range(n):
        pivot = next((r for r in range(col, n) if a[r][col] != 0), None)
        if pivot is None:
            return Fraction(0)
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            det = -det
        det *= a[col][col]
        for r in range(col + 1, n):
            factor = a[r][col] / a[col][col]
            if factor:
                a[r] = [x - factor * y for x, y in zip(a[r], a[col])]
    return det


def det_integer(matrix: list[list[int]]) -> int:
    """Return the determinant of a square integer matrix, by fraction-free elimination."""
    a = [row[:] for row in matrix]
    n, sign, previous = len(a), 1, 1
    for col in range(n - 1):
        pivot = next((r for r in range(col, n) if a[r][col] != 0), None)
        if pivot is None:
            return 0
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            sign = -sign
        for r in range(col + 1, n):
            for c in range(col + 1, n):
                a[r][c] = (a[r][c] * a[col][col] - a[r][col] * a[col][c]) // previous
        previous = a[col][col]
    return sign * a[n - 1][n - 1]


def valuation(value, prime: int) -> int:
    """Return the valuation of a nonzero rational or integer at the prime."""
    value = Fraction(value)
    top, bottom, count = value.numerator, value.denominator, 0
    while top % prime == 0:
        top //= prime
        count += 1
    while bottom % prime == 0:
        bottom //= prime
        count -= 1
    return count


def tail(p: list[int], s: int, bits: int) -> int:
    """Return Y_s modulo 2^bits as an integer."""
    modulus = 1 << bits
    inverse3 = pow(3, -1, modulus)
    total, r = 0, 1
    while r + p[s + r] - p[s] < bits:
        exponent = p[s + r] - p[s]
        total += pow(2, r + exponent, modulus) * pow(inverse3, exponent, modulus)
        r += 1
    return total % modulus


def constant(p: list[int], s: int) -> Fraction:
    """Return W_s(q, 0)."""
    q = Fraction(3, 2)
    return -sum(2**a * q ** (p[s] - p[a]) for a in range(s + 1))


def grid_valuations(p: list[int], grid: list[list[int]], two: int) -> tuple[int, int, int]:
    """Return v_2(det[Y]), v_3(det[W(q, 0)]) and v_3(det[q^(p_s)]) on a grid."""
    bits = two + 200
    forward = det_integer([[tail(p, s, bits) for s in row] for row in grid]) % (1 << bits)
    q = Fraction(3, 2)
    return (valuation(forward or 1 << bits, 2),
            valuation(det_fraction([[constant(p, s) for s in row] for row in grid]), 3),
            valuation(det_fraction([[q ** p[s] for s in row] for row in grid]), 3))


def check_ramps(checker: Checker, quick: bool) -> None:
    """Check the valuations of Theorems 1 and 2 and the runs of Proposition 3."""
    p = phases(tau, 400)
    for m in (1, 2) if quick else (1, 2, 3):
        size = 2**m
        unit = det_integer([[3 - tau(i + j) for j in range(size)] for i in range(size)])
        checker.check(f'det[3 - tau(i+j)] at size {size} is {unit}, prime to 3', unit % 3 != 0)
        n = size + 1
        for stride in (2, 8):
            grid = [[stride * (i + j + 1) - 1 for j in range(n)] for i in range(n)]
            total = n * (stride * n - 1)
            expected = (4 * total + 10 * n, 4 * stride * (n - 1) ** 2 + n - 1, n * p[stride * n - 1])
            checker.check(f'Theorem 1, L = {stride}, n = {n}: the three valuations are {expected}',
                          grid_valuations(p, grid, expected[0]) == expected)
    for label, bits in (('zero bits', lambda j: 0), ('a tape of period 5', lambda j: (0, 1, 0, 0, 1)[(j - 1) % 5])):
        p = phases(bits, 400)
        h = 5
        for n in (3, 4):
            grid = [[n + i + h * j for j in range(n)] for i in range(n)]
            three = sum(4 * h * (j * (j - 1) // 2) + p[2 * n - 1 - j] - p[2 * n - 1 - 2 * j] for j in range(n))
            two = sum(r + p[n + (h + 1) * (n - r) + r] - p[n + (h + 1) * (n - r)] for r in range(1, n + 1))
            checker.check(f'Theorem 2, h = 5, {label}, n = {n}: the two valuations are {two} and {three}',
                          grid_valuations(p, grid, two)[:2] == (two, three))
    good = True
    for u in range(1, 9):
        for v in range(1, 9):
            longest = run = 0
            for x in range(1, 5000):
                run = run + 1 if tau(x) - tau(x + u) - tau(x + v) + tau(x + u + v) == 0 else 0
                longest = max(longest, run)
            good = good and longest < 3 * math.lcm(u, v) - u - v
    checker.check('Proposition 3, gaps up to 8, x below 5000: every run is shorter than 3 lcm(u, v) - u - v', good)


def coefficients(exponents: list[int], top: int) -> list[int]:
    """Return the coefficients of 1/prod (1 - x^u) through degree top."""
    out = [1] + [0] * top
    for u in exponents:
        for j in range(u, top + 1):
            out[j] += out[j - u]
    return out


def cell(a: int, b: int, d: int, kind: int) -> list[int]:
    """Return the letters of a cell, 1 for an odd letter and 0 for an even one."""
    return [1] * (a * d - 1) + [0] * (b * d - 1) + ([1, 0] if kind == 0 else [0, 1])


def even_sum(letters: list[int]) -> Fraction:
    """Return the sum over the even letters of (2/3)^(odd letters before) 2^(even letters before)."""
    total, odd, even = Fraction(0), 0, 0
    for letter in letters:
        if letter:
            odd += 1
        else:
            total += Fraction(2, 3) ** odd * 2**even
            even += 1
    return total


def follow(numerator: int, denominator: int, count: int) -> list[int]:
    """Return the first count letters of the rational numerator/denominator, denominator odd."""
    out = []
    for _ in range(count):
        if numerator % 2:
            out.append(1)
            numerator = (3 * numerator + denominator) // 2
        else:
            out.append(0)
            numerator //= 2
    return out


def check_family(checker: Checker, a: int, b: int, d: int, exponents: list[int], multiplier: int) -> None:
    """Check Proposition 6 on one set of parameters."""
    total = sum(exponents)
    cells = multiplier * (1 + total)
    big, odd_power, even_power = 2 ** ((a + b) * d), 3 ** (a * d), 2 ** (a * d)
    name = f'Proposition 6, (a, b, d) = ({a}, {b}, {d}), exponents {exponents}, {cells} cells'
    c = coefficients(exponents, cells + 1)
    xi, ratio = Fraction(even_power, odd_power), Fraction(big, odd_power)
    sums = all(even_sum(cell(a, b, d, kind)) == Fraction(5, 4) * ratio - Fraction(3, 2) * xi + Fraction(kind, 4) * ratio
               for kind in (0, 1))
    checker.check(f'{name}: the coefficients are 0 or 1 and the two cell sums are as stated',
                  all(value in (0, 1) for value in c) and sums)
    product = math.prod(big**u - odd_power**u for u in exponents)
    zeta = Fraction(5 * big - 6 * even_power, 4 * (big - odd_power)) + Fraction(big * odd_power ** (total - 1), 4 * product)
    start = zeta - 1
    nu = start.numerator
    checker.check(f'{name}: the reduced denominator is Delta, of {product.bit_length()} bits, above 1 and prime to 6',
                  zeta.denominator == product and start.denominator == product and product > 1
                  and math.gcd(product, 6) == 1 and product < big**total)
    word = [letter for j in range(cells + 2) for letter in cell(a, b, d, c[j])]
    length = cells * (a + b) * d
    checker.check(f'{name}: z is positive, its numerator is below 2 A^(u+1), and it follows {len(word)} letters',
                  0 < nu < 2 * big ** (total + 1) and follow(nu, product, len(word)) == word)
    least = (nu * pow(product, -1, 1 << length)) % (1 << length)
    multiple = product * least - nu
    checker.check(f'{name}: the least integer follower of the {length} letters has {least.bit_length()} bits'
                  f' and Delta n - nu is a positive multiple of 2^N',
                  least >= 1 and follow(least, 1, length) == word[:length] and multiple > 0
                  and multiple % (1 << length) == 0 and least.bit_length() > length - total * (a + b) * d)
    if d % 2 == 0:
        modulus = 2 ** (a + b) + 3**a
        checker.check(f'{name}: F = {modulus} divides Delta and is prime to the numerator of zeta',
                      product % modulus == 0 and math.gcd(zeta.numerator, modulus) == 1)


def fixed_power(values: list[int]) -> int:
    """Return the fixed power of two of a polynomial from its values at consecutive members of the class."""
    differences, best = values[:], None
    while differences:
        if differences[0]:
            found = valuation(differences[0], 2)
            best = found if best is None else min(best, found)
        differences = [y - x for x, y in zip(differences, differences[1:])]
    return best


def check_guard(checker: Checker, k: int, s: int) -> None:
    """Check Proposition 7 on the word of the first k letters of -3 and then s even letters."""
    length = k + s
    word = follow(-3, 1, k) + [0] * s
    least = next(n for n in (-3 + (t << k) for t in range(1, 1 << (s + 1), 2)) if follow(n, 1, length) == word)
    members = [least + (x << length) for x in range(3)]
    name = f'Proposition 7, k = {k}, s = {s}'
    checker.check(f'{name}: the word has {s + 2} even letters, its followers are -3 + 2^k t with t odd,'
                  f' and n + 3 has fixed power exactly 2^{k}',
                  word.count(0) == s + 2 and all(follow(n, 1, length) == word for n in members)
                  and fixed_power([n + 3 for n in members]) == k)
    worst = max(fixed_power([a * n + c for n in members[:2]]) - math.log2(abs(a) + abs(c))
                for a in range(-40, 41) for c in range(-40, 41) if a and c - 3 * a)
    checker.check(f'{name}: the affine forms of small height that are nonzero at -3 have margin at most'
                  f' {worst:.3f}, below s + 3', worst < s + 3)
    worst = max(fixed_power([a * n * n + b * n + c for n in members]) - math.log2(abs(a) + abs(b) + abs(c))
                for a, b, c in itertools.product(range(-5, 6), repeat=3) if a and 9 * a - 3 * b + c)
    checker.check(f'{name}: the quadratics of small height that are nonzero at -3 have margin at most'
                  f' {worst:.3f}, below 2 (s + 3)', worst < 2 * (s + 3))


def main() -> int:
    """Run the checks and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_ramps(checker, args.quick)
    families = [(1, 1, 2, [513, 520, 576], 2), (1, 1, 4, [513, 520, 576], 2), (1, 1, 3, [513, 520, 576], 2),
                (5, 3, 2, [513, 520, 576], 2), (17, 10, 2, [513, 520, 576], 2), (1, 1, 2, [1332, 1342, 1452], 3)]
    for a, b, d, exponents, multiplier in families[:3] if args.quick else families:
        check_family(checker, a, b, d, exponents, multiplier)
    for k, s in ((8, 2), (12, 3), (20, 4), (30, 5), (40, 6), (60, 7)):
        check_guard(checker, k, s)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
