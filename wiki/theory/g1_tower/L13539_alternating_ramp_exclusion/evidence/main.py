#!/usr/bin/env python3
"""Checks for L13539 (no positive integer follows the alternating ramp).

The tape has run lengths d_j = 4j + 5 + (j mod 2) with one even step after
each run; p_s = d_1 + ... + d_s; f = sum_(a>=0) 2^a (2/3)^(p_a) in Q_2 and
the 2-adic integer with the word is 32 rho - 1 with f = -243 rho. With
q = 3/2, W_s(X) = q^(p_s) X - sum_(a<=s) 2^a q^(p_s - p_a) and
Z_n(X) = det[W_(i+2j)(X)], 0 <= i, j < n. Everything is exact: rational
arithmetic, and residues modulo a power of 2 for the 2-adic values.

Checks:

1. The phase identity p_(s+r) - p_s - p_r = 4 s r - (s mod 2)(r mod 2) for
   s, r < 60, and the same without the last term for the ramp 4j + 5.
2. The series. Modulo 2^1000: the integer 32 rho - 1 follows the word for
   its first 20 runs; and F(h) = 9 f for h = 256/6561 and
   F(X) = sum 6^k (9 X^(k^2+2k) + 8 X^(k^2+3k+1)).
3. The determinant, for n = 1, ..., 6 (to 4 with --quick), on the tape and
   on the ramp 4j + 5: v_2(Z_n(f)) = R_n + H_n with
   R_n = sum_(r<=n) (r + p_r) + 2(n^3 - n) - u_n and H_n = 3n(n-1)/2;
   P_n = 2^(E_n) 3^(-Q_n) Z_n has integer coefficients; and
   V_n - log2 ||P_n||_1 >= delta n^3 - 10 n^2 with V_n = E_n + H_n + R_n.
   On the tape the values of v_2(Z_n(f)) are 11, 50, 137, 282, 509, 824.
4. The explicit bounds for 1 <= n <= 300: R_n >= (8/3) n^3,
   E_n <= 6 n^3 + 3 n^2, Q_n >= (5/6) n^3 - 3 n^2,
   3(n-1) + p_(3(n-1)) <= 18 n^2 and R_n - R_(n-1) <= 12 n^2.
5. The constants: 3^5 < 2^8; delta = (52 - 31 log2 3)/6 = 0.4777... > 2/5;
   delta/16 = 0.0298...; delta n^2 - 10 n > n^2/5 at n = 64.
6. A finite prefix. For k = 8 and k = 16 runs, with n = k/4: the least
   positive integer x = 32 M - 1 with the first k runs is found from the
   series and confirmed by iteration; v_2(P_n(-243 M)) = V_n; and
   2^(V_n) <= (243 M)^n ||P_n||_1.
7. Every slope (section 7 of the proof). For run lengths
   c j + d + (j mod 2) with (c, d) = (1, 4), (1, 1), (2, 4), (3, 2), (4, 5):
   at n = 1, ..., 6 (n = 2, 4, 6 when c = 1) the valuation (15), the
   integrality of P_n with the power Q_n of (16), and the margin (17); and
   for n <= 200 the bounds of that section for R_n, E_n, Q_n and for the
   threshold of the finite prefix. At slope 1 and every size
   n = 2, ..., 9 the formula holds except at n = 5; with the full run it
   also fails at n = 11.
8. The least assignments at slope 1, for n <= 7, by listing every
   assignment of the row factor: for even n the reverse assignment is the
   only least one, by a margin of 2; for odd n the least ones are the
   reverse assignment with any set of disjoint adjacent swaps, and their
   signed number is 1, -1, 0, 1 at n = 1, 3, 5, 7.

The margins of checks 3 and 7 are compared in integers, as
2^A 3^B >= ||P_n||_1^m with the exponents given in the functions.

What the run cannot show: the claim is for every n; the run tests its
formulas at small sizes. The program reads no input and writes no file. Exit
status 0 means every check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13539_alternating_ramp_exclusion/evidence/main.py

Runtime: under a minute; a few seconds with --quick.
"""

from __future__ import annotations

import itertools
import math
import sys
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

Q = Fraction(3, 2)


def phases(slope: int, base: int, eps: int, count: int) -> list[int]:
    """Return p_0, ..., p_count for run lengths slope j + base + eps (j mod 2)."""
    out = [0]
    for a in range(1, count + 1):
        out.append(out[-1] + slope * a + base + eps * (a % 2))
    return out


def determinant(matrix: list[list[Fraction]]) -> Fraction:
    """Return the determinant of a square rational matrix."""
    size = len(matrix)
    rows = [row[:] for row in matrix]
    det = Fraction(1)
    for col in range(size):
        pivot = next((r for r in range(col, size) if rows[r][col] != 0), None)
        if pivot is None:
            return Fraction(0)
        if pivot != col:
            rows[col], rows[pivot] = rows[pivot], rows[col]
            det = -det
        det *= rows[col][col]
        for r in range(col + 1, size):
            if rows[r][col] != 0:
                factor = rows[r][col] / rows[col][col]
                rows[r] = [a - factor * b for a, b in zip(rows[r], rows[col])]
    return det


def interpolate(values: list[Fraction]) -> list[Fraction]:
    """Return the coefficients of the polynomial of degree below len(values) with P(k) = values[k]."""
    size = len(values)
    coeffs = [Fraction(0)] * size
    for k, value in enumerate(values):
        basis = [Fraction(1)]
        denom = Fraction(1)
        for other in range(size):
            if other != k:
                basis = [(basis[i - 1] if i else 0) - other * (basis[i] if i < len(basis) else 0)
                         for i in range(len(basis) + 1)]
                denom *= k - other
        for i, c in enumerate(basis):
            coeffs[i] += value * c / denom
    return coeffs


def grid_polynomial(p: list[int], n: int) -> list[Fraction]:
    """Return the coefficients in X of Z_n(3/2, X)."""
    slopes = {s: Q ** p[s] for s in range(3 * n)}
    consts = {s: -sum(2**a * Q ** (p[s] - p[a]) for a in range(s + 1)) for s in range(3 * n)}
    values = []
    for x in range(n + 1):
        matrix = [[slopes[i + 2 * j] * x + consts[i + 2 * j] for j in range(n)] for i in range(n)]
        values.append(determinant(matrix))
    return interpolate(values)


def source(p: list[int], bits: int) -> int:
    """Return f modulo 2^bits."""
    modulus = 1 << bits
    inverse3 = pow(3, -1, modulus)
    total, a = 0, 0
    while a + p[a] < bits:
        total = (total + pow(2, a + p[a], modulus) * pow(inverse3, p[a], modulus)) % modulus
        a += 1
    return total


def valuation_at(coeffs: list[int], point: int, bits: int) -> int:
    """Return the 2-adic valuation of an integer polynomial at a point known modulo 2^bits, or -1."""
    modulus = 1 << bits
    value = 0
    for c in reversed(coeffs):
        value = (value * point + c) % modulus
    return (value & -value).bit_length() - 1 if value else -1


def formula_r(p: list[int], slope: int, eps: int, n: int) -> int:
    """Return R_n."""
    return sum(r + p[r] + 3 * slope * (n - r) * r - eps * ((n - r) % 2) * (r % 2) for r in range(1, n + 1))


def grid_valuation(p: list[int], n: int) -> int:
    """Return v_2(Z_n(3/2, f))."""
    coeffs = grid_polynomial(p, n)
    common = math.lcm(*(c.denominator for c in coeffs))
    integers = [int(c * common) for c in coeffs]
    bits = 40 * n**3 + 40 * n * n + 2000
    return valuation_at(integers, source(p, bits), bits) - ((common & -common).bit_length() - 1)


def integer_form(p: list[int], n: int) -> list[int] | None:
    """Return the coefficients of P_n, or None when they are not integers."""
    e_n = sum(p[3 * i] for i in range(n))
    q_n = sum(8 * j * (j // 2) - 6 * (j // 2) ** 2 for j in range(n))
    scaled = [c * 2**e_n / Fraction(3) ** q_n for c in grid_polynomial(p, n)]
    return [int(c) for c in scaled] if all(c.denominator == 1 for c in scaled) else None


def dominates(two: int, three: int, norm: int, power: int) -> bool:
    """Return whether 2^two 3^three >= norm^power, in integers."""
    left, right = 3**three, norm**power
    if two >= 0:
        left *= 2**two
    else:
        right *= 2 ** (-two)
    return left >= right


def check_identity(checker: Checker) -> None:
    """Check the phase identity on the tape and on the arithmetic ramp."""
    for eps in (1, 0):
        p = phases(4, 5, eps, 130)
        good = all(p[s + r] - p[s] - p[r] == 4 * s * r - eps * (s % 2) * (r % 2)
                   for s in range(60) for r in range(60))
        good = good and all(p[j] == 2 * j * j + 7 * j + eps * ((j + 1) // 2) for j in range(130))
        checker.check(f'the phase identity and the formula for p_j, eps = {eps}', good)


def check_series(checker: Checker) -> None:
    """Check that the series gives the word and that F(h) = 9 f."""
    bits = 1000
    modulus = 1 << bits
    p = phases(4, 5, 1, 400)
    f_mod = source(p, bits)
    rho = (-f_mod * pow(243, -1, modulus)) % modulus
    value = (32 * rho - 1) % modulus
    good, used = True, 0
    for j in range(20):
        for _ in range(4 * j + 5 + j % 2):
            good = good and value % 2 == 1
            value = (3 * value + 1) // 2
            used += 1
        good = good and value % 2 == 0
        value //= 2
        used += 1
    checker.check(f'32 rho - 1 follows the word through 20 runs ({used} steps, modulo 2^1000)',
                  good and used <= bits - 40)
    inverse3 = pow(3, -1, modulus)

    def power_h(exponent: int) -> int:
        return pow(2, 8 * exponent, modulus) * pow(inverse3, 8 * exponent, modulus) % modulus

    total, k = 0, 0
    while 8 * (k * k + 2 * k) + k < bits:
        total += pow(6, k, modulus) * (9 * power_h(k * k + 2 * k) + 8 * power_h(k * k + 3 * k + 1))
        k += 1
    checker.check('F(h) = 9 f modulo 2^1000, for h = 256/6561', (total - 9 * f_mod) % modulus == 0)


def check_determinant(checker: Checker, top: int) -> None:
    """Check the valuation, the integrality and the margin for n up to top.

    The margin V_n - log2 ||P_n||_1 >= delta n^3 - 10 n^2, with
    delta = (52 - 31 log2 3)/6, is the integer inequality
    2^(6 V_n - 52 n^3 + 60 n^2) 3^(31 n^3) >= ||P_n||_1^6.
    """
    for eps in (1, 0):
        p = phases(4, 5, eps, 40 * top + 600)
        found, good_form, good_margin = [], True, True
        good_value = True
        for n in range(1, top + 1):
            value = grid_valuation(p, n)
            found.append(value)
            expected = formula_r(p, 4, eps, n) + 3 * n * (n - 1) // 2
            good_value = good_value and value == expected
            form = integer_form(p, n)
            good_form = good_form and form is not None
            if form is not None:
                v_n = sum(p[3 * i] for i in range(n)) + expected
                norm = sum(abs(c) for c in form)
                good_margin = good_margin and dominates(6 * v_n - 52 * n**3 + 60 * n * n, 31 * n**3, norm, 6)
                bits = v_n + 400
                good_value = good_value and valuation_at(form, source(p, bits), bits) == v_n
        name = 'the tape' if eps else 'the ramp 4j + 5'
        checker.check(f'{name}, n <= {top}: v_2(Z_n(f)) = R_n + H_n; the values are {found}', good_value)
        checker.check(f'{name}, n <= {top}: P_n has integer coefficients', good_form)
        checker.check(f'{name}, n <= {top}: V_n - log2 ||P_n||_1 >= delta n^3 - 10 n^2', good_margin)
        if eps and top >= 6:
            checker.check('on the tape the values are 11, 50, 137, 282, 509, 824',
                          found[:6] == [11, 50, 137, 282, 509, 824])


def check_bounds(checker: Checker) -> None:
    """Check the explicit bounds of sections 4 and 5 for n up to 300."""
    p = phases(4, 5, 1, 1000)
    good, previous = True, 0
    for n in range(1, 301):
        r_n = formula_r(p, 4, 1, n)
        e_n = sum(p[3 * i] for i in range(n))
        q_n = sum(8 * j * (j // 2) - 6 * (j // 2) ** 2 for j in range(n))
        u = 3 * (n - 1)
        good = (good and 3 * r_n >= 8 * n**3 and e_n <= 6 * n**3 + 3 * n * n
                and 6 * q_n >= 5 * n**3 - 18 * n * n and u + p[u] <= 18 * n * n
                and r_n - previous <= 12 * n * n)
        closed = sum(r + p[r] for r in range(1, n + 1)) + 2 * (n**3 - n) - (n // 2 if n % 2 == 0 else 0)
        good = good and r_n == closed
        previous = r_n
    checker.check('n <= 300: the closed form of R_n and the five explicit bounds of sections 4 and 5', good)


def check_constants(checker: Checker) -> None:
    """Check the constants in ball arithmetic."""
    ctx.prec = 200
    alpha = arb(3).log() / arb(2).log()
    delta = (52 - 31 * alpha) / 6
    checker.check('3^5 < 2^8', 3**5 < 2**8)
    checker.check('delta = (52 - 31 log2 3)/6 = 0.4777... > 2/5',
                  bool(abs(delta - arb('0.4777')) < arb('1e-4')) and bool(delta > arb(2) / 5))
    checker.check('delta/16 = 0.0298...; delta 64^2 - 640 > 64^2/5',
                  bool(abs(delta / 16 - arb('0.0298')) < arb('1e-4')) and bool(delta * 4096 - 640 > arb(4096) / 5))


def check_prefix(checker: Checker) -> None:
    """Check the finite clause on the least starts with 8 and 16 runs."""
    p = phases(4, 5, 1, 700)
    for k in (8, 16):
        n = k // 4
        steps = 5 + p[k - 1] + k
        modulus = 1 << steps
        bank = (-source(p, steps) * pow(243, -1, modulus)) % modulus
        start = (32 * bank - 1) % modulus
        value, good = start, start > 0
        for j in range(k):
            for _ in range(4 * j + 5 + j % 2):
                good = good and value % 2 == 1
                value = (3 * value + 1) // 2
            good = good and value % 2 == 0
            value //= 2
        m = (start + 1) // 32
        form = integer_form(p, n)
        v_n = sum(p[3 * i] for i in range(n)) + formula_r(p, 4, 1, n) + 3 * n * (n - 1) // 2
        number = sum(c * (-243 * m) ** i for i, c in enumerate(form))
        exact = number != 0 and (abs(number) & -abs(number)).bit_length() - 1 == v_n
        size = 2**v_n <= (243 * m) ** n * sum(abs(c) for c in form)
        checker.check(
            f'k = {k}: the least start with the first {k} runs has {start.bit_length()} bits (N = {steps});'
            f' v_2(P_{n}(-243 M)) = V_{n} = {v_n}; 2^V <= (243 M)^n ||P||_1',
            good and exact and size and (start + 1) % 32 == 0,
        )


def general_power(slope: int, base: int, n: int) -> int:
    """Return Q_n of display (16) of the proof."""
    total = 0
    for j in range(n):
        m = j // 2
        total += 2 * slope * m * j - slope * m * (3 * m + 1) // 2 + base * m
    return total


def check_slopes(checker: Checker, full: bool) -> None:
    """Check section 7 of the proof at several slopes.

    With alpha = log2 3, the margin (17) is
    V_n - log2 ||P_n||_1 >= delta_c n^3 - C_2 n^2 - C_1 n. Multiplied by 48
    it is the integer inequality 2^A 3^B >= ||P_n||_1^48 with
    A = 48 V_n - 104 c n^3 + (12 - 72 d) n^2 + (24 c + 216) n and
    B = 62 c n^3 + (72 d + 36 + 27 c) n^2 + 36 d n.
    """
    for slope, base in ((1, 4), (1, 1), (2, 4), (3, 2), (4, 5)):
        p = phases(slope, base, 1, 900)
        sizes = [2, 4, 6] if slope == 1 else [1, 2, 3, 4, 5, 6]
        if not full:
            sizes = [n for n in sizes if n <= 4]
        good = True
        for n in sizes:
            expected = formula_r(p, slope, 1, n) + 3 * n * (n - 1) // 2
            good = good and grid_valuation(p, n) == expected
            e_n = sum(p[3 * i] for i in range(n))
            q_n = general_power(slope, base, n)
            scaled = [c * 2**e_n / Fraction(3) ** q_n for c in grid_polynomial(p, n)]
            good = good and all(c.denominator == 1 for c in scaled)
            norm = sum(abs(int(c)) for c in scaled)
            two = (48 * (e_n + expected) - 104 * slope * n**3 + (12 - 72 * base) * n * n
                   + (24 * slope + 216) * n)
            three = 62 * slope * n**3 + (72 * base + 36 + 27 * slope) * n * n + 36 * base * n
            good = good and dominates(two, three, norm, 48)
        checker.check(f'run lengths {slope} j + {base} + (j mod 2), n in {sizes}: the valuation (15), the'
                      ' integrality of P_n with the power (16), and the margin (17)', good)
        bounds, previous = True, 0
        for n in range(1, 201):
            r_n = formula_r(p, slope, 1, n)
            e_n = sum(p[3 * i] for i in range(n))
            q_n = general_power(slope, base, n)
            u = 3 * (n - 1)
            bounds = (bounds and 6 * r_n >= 4 * slope * n**3 - 3 * (slope + 1) * n
                      and 4 * e_n <= 6 * slope * n**3 + (6 * base + 3) * n * n
                      and 48 * q_n >= 10 * slope * n**3 - 27 * slope * n * n - 36 * base * n
                      and 2 * (u + p[u] + r_n - previous) <= 13 * slope * n * n + 2 * (2 * slope + 4 * base + 9) * n)
            previous = r_n
        checker.check(f'run lengths {slope} j + {base} + (j mod 2), n <= 200: the bounds of section 7 for'
                      ' R_n, E_n, Q_n and the threshold of the finite prefix', bounds)
    p = phases(1, 4, 1, 900)
    sizes = [2, 3, 4, 5, 6, 7, 8, 9] + ([11] if full else [])
    holds = {n: grid_valuation(p, n) == formula_r(p, 1, 1, n) + 3 * n * (n - 1) // 2 for n in sizes}
    expected = {n: n % 6 != 5 for n in sizes}
    checker.check(f'slope 1, every size: the formula holds at {[n for n in sizes if holds[n]]} and fails at'
                  f' {[n for n in sizes if not holds[n]]}', holds == expected)


def check_ties(checker: Checker) -> None:
    """Check the least assignments of the row factor at slope 1, for n up to 7.

    The cost of a bijection sigma from the rows 0, ..., n - 1 to the levels
    1, ..., n is the sum of e(i, sigma(i)) with e(i, r) = i r - (i mod 2)(r mod 2).
    """
    good, signed = True, {}
    for n in range(1, 8):
        costs = {sigma: sum(i * r - (i % 2) * (r % 2) for i, r in enumerate(sigma))
                 for sigma in itertools.permutations(range(1, n + 1))}
        least = min(costs.values())
        ties = {sigma for sigma, cost in costs.items() if cost == least}
        reverse = tuple(n - i for i in range(n))
        swapped, total = set(), 0
        for mask in range(1 << (n - 1)):
            if mask & (mask << 1):
                continue
            sigma = list(reverse)
            for a in range(n - 1):
                if mask >> a & 1:
                    sigma[a], sigma[a + 1] = sigma[a + 1], sigma[a]
            swapped.add(tuple(sigma))
            total += (-1) ** bin(mask).count('1')
        if n % 2 == 0:
            others = [cost for sigma, cost in costs.items() if sigma != reverse]
            good = good and ties == {reverse} and min(others) == least + 2
        else:
            good = good and ties == swapped
            signed[n] = total
    checker.check('slope 1, n <= 7: for even n the reverse assignment is the only least one, by a margin of 2;'
                  ' for odd n the least ones are the reverse with disjoint adjacent swaps', good)
    checker.check(f'slope 1, odd n: the signed number of least assignments is {signed}',
                  signed == {1: 1, 3: -1, 5: 0, 7: 1})


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_identity(checker)
    check_series(checker)
    check_determinant(checker, 4 if args.quick else 6)
    check_bounds(checker)
    check_constants(checker)
    check_prefix(checker)
    check_slopes(checker, not args.quick)
    check_ties(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
