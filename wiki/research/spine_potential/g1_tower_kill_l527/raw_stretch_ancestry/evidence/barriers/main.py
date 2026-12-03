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

Degree, pairs of even letters, and heights estimated block by block.

6. Proposition 8 on every class modulo 2^6 (2^5 with --quick): C_* by a run
   through the eligible affine forms a + b X with coprime coefficients and
   |a| + b <= 2^6, and the margin per degree of every eligible quadratic
   with coefficients in [-3, 3] and cubic with coefficients in [-2, 2].
7. Proposition 9 on the word with L_0 = 4, p = 3 and four periods: D, H,
   the rational -1 - H/D replayed for five periods, the least positive
   follower, the exact fixed power of D n + D + H, and the margin of the
   affine forms of small height that do not vanish at the rational. Its
   clause (d) for L_0 = 4 and h = 1, 2, by arithmetic modulo M.
8. Proposition 10 on five words of 40 letters with four even letters: the
   columns, identity (4) and its congruences for three filters, and the
   propagation of theta.
9. Proposition 11 with R = 4 and 60 letters: the valuations of the block
   sums, the ratio u/v of adjacent blocks, the integrality that the proof
   uses, the signed lifts, and the form B (n + 1) + 2^R at the follower.
10. Proposition 12 on the staircase with m = 7, R = 3, d = 300: the
   coefficients of F as moments; on every order M <= 7 and degree k < M,
   a basis of the rows and sixty integer combinations of it have at
   least min(R, M - k - 1) changes of sign; the row built from the
   orthogonal polynomial has exactly M - k - 1; and the least positive
   start, replayed letter by letter, with its bound on the bit length.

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


def check_degree(checker: Checker, bits: int) -> None:
    """Check Proposition 8 on every class modulo 2^bits, for quadratics and cubics of small height."""
    modulus = 1 << bits
    quadratics = [c for c in itertools.product(range(-3, 4), repeat=3) if c[2]]
    cubics = [c for c in itertools.product(range(-2, 3), repeat=4) if c[3]]
    good, slack = True, []
    for m in range(1, modulus + 1):
        best = None
        for b in range(1, modulus + 1):
            for a in range(b - modulus, modulus - b + 1):
                if math.gcd(a, b) != 1 or (b == 1 and a < 0 and (-a - m) % modulus == 0):
                    continue
                value = a + b * m
                power = bits + valuation(b, 2) if value == 0 else min(valuation(value, 2), bits + valuation(b, 2))
                margin = power - math.log2(abs(a) + b)
                best = margin if best is None else max(best, margin)
        members = [m + modulus * x for x in range(4)]
        worst = None
        for coefficients_ in quadratics + cubics:
            degree = len(coefficients_) - 1
            if m <= 3 and sum(c * m**i for i, c in enumerate(coefficients_)) == 0:
                continue
            values = [sum(c * n**i for i, c in enumerate(coefficients_)) for n in members[:degree + 1]]
            margin = (fixed_power(values) - math.log2(sum(abs(c) for c in coefficients_))) / degree
            worst = margin if worst is None else max(worst, margin)
        good = good and worst < best + 2
        slack.append(best + 2 - worst)
    checker.check(f'Proposition 8, all {modulus} classes modulo 2^{bits}: every eligible quadratic and cubic of small'
                  f' height has margin per degree below C_* + 2; the least gap is {min(slack):.3f}', good)


def totient(n: int) -> int:
    """Return Euler's function of n, by trial division."""
    result, p = n, 2
    while p * p <= n:
        if n % p == 0:
            while n % p == 0:
                n //= p
            result -= result // p
        p += 1
    return result - result // n if n > 1 else result


def check_pairs(checker: Checker) -> None:
    """Check Proposition 9 on one word, and its clause (d) by arithmetic modulo the pair numbers."""
    gap, copies, periods = 4, 3, 4
    odd, period = copies * gap + 1, copies * (gap + 1) + 1
    denominator = 3**odd - 2**period
    series = sum(Fraction(2**i * 2 ** (i * gap), 3 ** (i * gap)) for i in range(copies))
    numerator = 3**odd * series
    word = (([0] + [1] * gap) * (copies - 1) + [0] + [1] * (gap + 1)) * periods
    length = periods * period
    point = Fraction(-(denominator + numerator), denominator)
    checker.check(f'Proposition 9 (a), L_0 = {gap}, p = {copies}, {periods} periods: D = {denominator} is positive and'
                  f' prime to 6, H = {numerator} is an integer prime to D and below 2 * 3^A, and -1 - H/D follows'
                  f' the {length} letters',
                  denominator > 0 and math.gcd(denominator, 6) == 1 and numerator.denominator == 1
                  and math.gcd(int(numerator), denominator) == 1 and numerator < 2 * 3**odd
                  and follow(point.numerator, point.denominator, length + period) == word + word[:period])
    least = (point.numerator * pow(point.denominator, -1, 1 << length)) % (1 << length)
    values = [denominator * n + denominator + int(numerator) for n in (least, least + (1 << length))]
    checker.check(f'Proposition 9 (b): the least positive follower has {least.bit_length()} bits, and D n + D + H is a'
                  f' positive multiple of 2^{length} with fixed power exactly {length}',
                  follow(least, 1, length) == word and values[0] >= 1 << length and fixed_power(values) == length)
    members = [least + (x << length) for x in range(2)]
    bound = math.log2(denominator + int(numerator))
    worst = max(fixed_power([a * n + c for n in members]) - math.log2(abs(a) + abs(c))
                for a in range(-30, 31) for c in range(-30, 31)
                if a and Fraction(a) * point + c != 0)
    checker.check(f'Proposition 9 (c): the affine forms of small height that are nonzero at -1 - H/D have margin at'
                  f' most {worst:.3f}, below log2(D + H) = {bound:.3f}', worst <= bound)
    good = True
    for reach in (1, 2):
        numbers = [abs(3 ** (gap * j + t) - 2 ** ((gap + 1) * j + t)) for j in range(1, reach + 1) for t in (0, 1)]
        product = math.prod(numbers)
        copies = (reach + 1) * totient(product)
        odd, period = copies * gap + 1, copies * (gap + 1) + 1
        residue = (pow(3, odd, product) - pow(2, period, product)) % product
        good = good and math.gcd(residue, product) == 1 and (2 * residue - pow(2, period, product)) % product == 0
    checker.check('Proposition 9 (d), L_0 = 4, h = 1 and 2: with p = (h + 1) phi(M), D is prime to M and'
                  ' 2 D = 2^b modulo M', good)


def check_blocks(checker: Checker) -> None:
    """Check identity (4), its congruences and the propagation identities of Proposition 10."""
    length = 40
    good = True
    for positions in ((0, 9, 17, 30), (3, 4, 20, 39), (1, 12, 13, 14), (5, 16, 27, 38), (0, 1, 2, 3)):
        count = len(positions)
        modulus = 1 << length
        odds = [p - j for j, p in enumerate(positions)]
        terms = [Fraction(2**p, 3**u) for p, u in zip(positions, odds)]
        total = sum(terms)
        ends = list(positions) + [length]
        weights = [Fraction(3 ** (odds[i - 1] if i else 0), 2 ** ends[i]) for i in range(count + 1)]
        columns = [(modulus * w * (1 + sum(terms[:i])), modulus * w) for i, w in enumerate(weights)]
        good = good and all(a.denominator == 1 and b.denominator == 1 for a, b in columns)
        follower = int((-1 - total.numerator * pow(total.denominator, -1, modulus)) % modulus)
        good = good and follow(follower, 1, length) == [0 if t in positions else 1 for t in range(length)]
        good = good and all((a + b * follower) % modulus == 0 for a, b in columns)
        for multipliers in ((1, 0, 0, 0, 1), (2, -3, 5, 1, -4), (0, 7, -2, 3, 6)):
            big_a = sum(c * a for c, (a, _) in zip(multipliers, columns))
            big_b = sum(c * b for c, (_, b) in zip(multipliers, columns))
            partial = [2 ** positions[j] * sum(c * w for c, w in zip(multipliers[:j + 1], weights)) for j in range(count)]
            good = good and all(k.denominator == 1 for k in partial)
            good = good and big_a / modulus == big_b / modulus * (1 + total) - sum(
                k / 3**u for k, u in zip(partial, odds))
            good = good and all((int(k) * 2 ** (length - p) - int(big_b)) % 3**u == 0
                                for k, p, u in zip(partial, positions, odds))
        thetas = [Fraction(pow(2, -(length - p), 3**u), 3**u) if u else Fraction(0) for p, u in zip(positions, odds)]
        good = good and all((3 ** (odds[later] - odds[j]) * thetas[later]
                             - 2 ** (positions[later] - positions[j]) * thetas[j]).denominator == 1
                            for j in range(count) for later in range(j, count))
    checker.check('Proposition 10, five words of 40 letters with four even letters: the columns are integers and'
                  ' vanish at the follower modulo 2^40; identity (4) and its congruences hold for three filters'
                  ' each; and 3^(U_l - U_j) theta_l = 2^(p_l - p_j) theta_j modulo 1', good)


def check_lifts(checker: Checker) -> None:
    """Check the identities of Proposition 11 on a short period."""
    run, length = 4, 60
    period = run + 1
    three, two = 3**run, 2**period
    modulus = 1 << length
    positions = list(range(run, length, period))
    atoms = [Fraction(2**p, 3 ** (p - j)) for j, p in enumerate(positions)]
    sizes = [2, 1, 3, 2, 1, 2]
    blocks, at = [], 0
    for size in sizes:
        blocks.append((at, size))
        at += size
    good = at <= len(atoms)
    sums = [sum(atoms[first:first + size]) for first, size in blocks]
    good = good and all(valuation(total, 2) == positions[first] for total, (first, _) in zip(sums, blocks))
    ratio_floor = Fraction(three - two, two)
    for multiplier in (1, 3, 49, 211):
        fractions = [(multiplier * total.numerator * pow(total.denominator, -1, modulus)) % modulus for total in sums]
        for (left, (_, size_l)), (right, (_, size_r)), z_left, z_right in zip(
                zip(sums, blocks), zip(sums[1:], blocks[1:]), fractions, fractions[1:]):
            ratio = Fraction((three**size_l - two**size_l) * three**size_r, two**size_l * (three**size_r - two**size_r))
            good = good and left / right == ratio and ratio >= ratio_floor
            good = good and (ratio.denominator * z_left - ratio.numerator * z_right) % modulus == 0
    slope = three - two
    residues = [(2**run * pow(two, j, modulus) * pow(three, -j, modulus)) % modulus for j in range(len(atoms) + 1)]
    good = good and all((residues[j] - residues[j + 1] - slope * atom.numerator * pow(atom.denominator, -1, modulus))
                        % modulus == 0 for j, atom in enumerate(atoms))
    good = good and residues[0] == 2**run and residues[-1] == 0
    total = sum(atoms)
    follower = int((-1 - total.numerator * pow(total.denominator, -1, modulus)) % modulus)
    good = good and follow(follower, 1, length) == [0 if t in positions else 1 for t in range(length)]
    good = good and (slope * (follower + 1) + 2**run) % modulus == 0
    checker.check('Proposition 11, R = 4 and 60 letters: each block sum has the valuation of its first term; the'
                  ' ratio of adjacent block sums is u/v, at least lambda, and v z - u z\' is an integer for four'
                  ' multipliers; the signed lifts telescope to 2^R with B = 3^R - 2^(R+1); and B (n + 1) + 2^R'
                  ' vanishes modulo 2^60 at the follower', good)


def changes(values: list[Fraction]) -> int:
    """Return the number of changes of sign among the nonzero values."""
    signs = [1 if value > 0 else -1 for value in values if value]
    return sum(1 for a, b in itertools.pairwise(signs) if a != b)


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


def check_variation(checker: Checker) -> None:
    """Check Proposition 12 on a staircase with seven cells of three even letters."""
    m, count, d = 7, 3, 300
    length = m * d
    positions = [d * i + j * i + count * i + j for i in range(m) for j in range(count)]
    placed = positions == sorted(set(positions)) and positions[-1] < length and 100 * len(positions) <= length
    coefficients = [0] * m
    for index, position in enumerate(positions):
        cell_index, rest = divmod(position - index, d)
        coefficients[cell_index] += 2 ** (index + rest) * 3 ** (d - rest)
    nodes = [Fraction(2 ** (count + j), 3**j) for j in range(count)]
    moments = [3**d * sum(2**j * nodes[j] ** i for j in range(count)) for i in range(m)]
    checker.check('Proposition 12, m = 7, R = 3, d = 300: the even letters are in order, there are at most T/100'
                  ' of them, and C_i = A sum 2^j v_j^i', placed and coefficients == moments)
    seed, floor, tested, attained, built = 12, True, 0, True, 0
    for order in range(3, m + 1):
        for degree in range(1, order):
            gap = order - degree - 1
            equations = [[Fraction(coefficients[t - low]) if 0 <= t - low < m else Fraction(0)
                          for low in range(degree + 1)] for t in range(degree + 1, order)]
            basis = nullspace(equations, degree + 1)
            trials = list(basis)
            for _ in range(60):
                weights = []
                for _ in basis:
                    seed = (1103515245 * seed + 12345) % 2**31
                    weights.append(seed % 11 - 5)
                trials.append([sum(w * vector[i] for w, vector in zip(weights, basis)) for i in range(degree + 1)])
            for vector in trials:
                if any(vector):
                    tested += 1
                    floor = floor and changes(vector) >= min(count, gap)
            if not 1 <= gap <= min(degree, count - 1):
                continue
            weights_h = [2**j * nodes[j] ** (degree + 1 - gap) for j in range(count)]
            moment = [sum(w * v**t for w, v in zip(weights_h, nodes)) for t in range(2 * gap)]
            solution = nullspace([[moment[i + u] for i in range(gap + 1)] for u in range(gap)], gap + 1)
            monic = solution[0] if len(solution) == 1 else [Fraction(0)] * (gap + 1)
            row = [monic[gap - low] for low in range(gap + 1)] + [Fraction(0)] * (degree - gap)
            contact = all(sum(row[low] * coefficients[t - low] for low in range(degree + 1) if 0 <= t - low < m) == 0
                          for t in range(degree + 1, order))
            built += 1
            attained = attained and monic[gap] == 1 and contact and changes(row) == gap
    checker.check(f'Proposition 12 (a): {tested} rows of the orders 3 to 7 have at least min(R, M - k - 1) changes'
                  ' of sign', floor and tested > 0)
    checker.check(f'Proposition 12 (a): {built} rows from orthogonal polynomials have contact and exactly'
                  ' M - k - 1 changes', attained and built > 0)
    denominator = 1
    for j in range(count):
        denominator *= 3 ** (d + j) - 2 ** (d + count + j)
    numerator = sum(2**j * 3 ** (d + j) * (denominator // (3 ** (d + j) - 2 ** (d + count + j)))
                    for j in range(count))
    start = (-1 - numerator * pow(denominator, -1, 2**length)) % 2**length or 2**length
    letters = [1] * length
    for position in positions:
        letters[position] = 0
    x, follows = start, True
    for letter in letters:
        follows = follows and x % 2 == letter
        x = x // 2 if x % 2 == 0 else (3 * x + 1) // 2
    small = denominator > 0 and denominator % 2 == 1 and 0 < numerator < 2 ** (count + 1) * denominator
    long = start.bit_length() > length - denominator.bit_length() - count - 2
    checker.check('Proposition 12 (b): D is odd and positive, 0 < J < 2^(R+1) D, the least positive start follows'
                  f' the 2100 letters, and it has {start.bit_length()} bits, above the bound',
                  small and follows and long)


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
    check_degree(checker, 5 if args.quick else 6)
    check_pairs(checker)
    check_blocks(checker)
    check_lifts(checker)
    check_variation(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
