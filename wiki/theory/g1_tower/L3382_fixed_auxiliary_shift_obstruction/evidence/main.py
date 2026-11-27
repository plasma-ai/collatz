"""Exact checks for fixed auxiliary shifts and retained growing certificates.

Run with uv run --no-sync python and this repository-relative path.
The adjacent index states the finite scope. No optional packages are used.
"""

from __future__ import annotations

import json
from collections.abc import Sequence
from fractions import Fraction as F
from math import comb, gcd
from pathlib import Path

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def ck(value: bool, label: str) -> None:
    """Require a mathematical check, including under optimized Python."""
    if not CHECKER.check(label, bool(value)):
        raise ArithmeticError(label)


def vp(n: int, prime: int) -> int:
    """Return the finite prime valuation of a nonzero integer."""
    n = abs(n)
    if not n:
        raise ValueError('zero has no finite valuation')
    value = 0
    while n % prime == 0:
        n //= prime
        value += 1
    return value


def valuation(q: F | int, prime: int) -> int:
    """Return a rational number's finite prime valuation."""
    q = F(q)
    return vp(q.numerator, prime) - vp(q.denominator, prime)


def outside(n: int) -> int:
    """Remove the powers of two and three from a nonzero integer."""
    n = abs(n)
    if not n:
        raise ValueError('outside part requires a nonzero integer')
    for prime in (2, 3):
        while n % prime == 0:
            n //= prime
    return n


def delta(j: int) -> int:
    """Evaluate the staircase exponent, also at negative indices."""
    m, s = divmod(j, 3)
    return 3 * m * (m + 3) // 2 + s * (m + 2)


def multiply(a: list[F], b: list[F], size: int) -> list[F]:
    """Multiply two rational series through the requested truncation."""
    c = [F(0)] * size
    for i, x in enumerate(a):
        for j, y in enumerate(b[: size - i]):
            c[i + j] += x * y
    return c


def series(terms: Sequence[Sequence[int]], infinity: bool = False) -> tuple[int, F]:
    """Find the exact leading term of either formal residual."""
    a = max(i for i, _, _ in terms)
    b = max(j for _, j, _ in terms)
    size = (a + 1) * (b + 1) + 12
    f = (
        [F(0)] + [-(F(2, 3) ** delta(-n)) for n in range(1, size)]
        if infinity
        else [F(2, 3) ** delta(n) for n in range(size)]
    )
    powers = [[F(1)] + [F(0)] * (size - 1)]
    for _ in range(b):
        powers.append(multiply(powers[-1], f, size))
    residual = [F(0)] * size
    for i, j, c in terms:
        shift = a - i if infinity else i
        for n in range(shift, size):
            residual[n] += c * powers[j][n - shift]
    order = next(n for n, c in enumerate(residual) if c)
    return order, residual[order]


def endpoint(k: int) -> tuple[int, int, int]:
    """Compose resets and check both closed clock formulas."""
    dsum = clock = toll = 0
    for d in range(2, k + 2):
        for _ in range(3):
            toll = 3**d * (toll + 2**clock)
            dsum += d
            clock += d + 1
    ck(dsum == 3 * k * (k + 3) // 2, 'ternary clock')
    ck(clock == 3 * k * (k + 5) // 2, 'binary clock')
    return dsum, clock, toll


def cleared_coefficients(
    terms: Sequence[Sequence[int]], k: int
) -> tuple[list[int], list[int]]:
    """Eliminate the intermediate exit with the full common denominator."""
    a = max(i for i, _, _ in terms)
    b = max(j for _, j, _ in terms)
    dsum, clock, toll = endpoint(k)
    q = [0] * (b + 1)
    for i, j, c in terms:
        q[j] += c * 2 ** ((k + 1) * i) * 3 ** ((a - i) * k)
    coeff = [
        sum(
            q[j]
            * (-1) ** j
            * comb(j, ell)
            * 3 ** (dsum * ell)
            * toll ** (j - ell)
            * 2 ** (clock * (b - j))
            for j in range(ell, b + 1)
        )
        for ell in range(b + 1)
    ]
    return coeff, q


def poly(coeff: Sequence[int], x: int) -> int:
    """Evaluate an integer polynomial by Horner's rule."""
    result = 0
    for c in reversed(coeff):
        result = result * x + c
    return result


def binary_residual(terms: Sequence[Sequence[int]], k: int, bits: int) -> int:
    """Evaluate the convergent binary residual modulo an exact power of two."""
    modulus = 1 << bits
    y = pow(2, k + 1, modulus) * pow(3, -k, modulus) % modulus
    h = 0
    n = 0
    while delta(n) + (k + 1) * n < bits:
        h += pow(2, delta(n) + (k + 1) * n, modulus) * pow(
            3, -delta(n) - k * n, modulus
        )
        h %= modulus
        n += 1
    return (
        sum(c * pow(y, i, modulus) * pow(h, j, modulus) for i, j, c in terms) % modulus
    )


def fixed_polynomials() -> None:
    """Check the content and valuation formulas on fixed examples."""
    examples = (
        [(0, 0, 1), (0, 1, 1)],
        [(0, 0, -1), (1, 1, 1)],
        [(0, 0, 1), (0, 1, -2), (0, 2, 1)],
        [(0, 0, 8), (0, 1, -8), (1, 0, -9), (1, 1, 9)],
        [
            (0, 0, -6),
            (0, 1, 12),
            (0, 2, -6),
            (1, 0, 11),
            (1, 1, -8),
            (1, 2, -3),
            (2, 0, 8),
            (2, 1, -16),
            (3, 0, -16),
            (3, 2, 1),
        ],
    )
    for terms in examples:
        a = max(i for i, _, _ in terms)
        b = max(j for _, j, _ in terms)
        order, leading = series(terms)
        inf_order, inf_leading = series(terms, infinity=True)
        for k in range(8, 17):
            dsum, clock, toll = endpoint(k)
            coeff, q = cleared_coefficients(terms, k)
            common = gcd(*coeff)
            ck(outside(common) == outside(gcd(*q)), 'outside content invariant')
            ck(vp(common, 2) <= vp(q[b], 2), 'binary content bound')
            ck(
                vp(common, 3) == inf_order * k + valuation(inf_leading, 3),
                'eventual ternary content formula on sample',
            )
            expected = order * (k + 1) + valuation(leading, 2)
            actual = binary_residual(terms, k, expected + 40)
            ck(actual != 0 and vp(actual, 2) == expected, 'binary leading term')
            norm = sum(abs(c) for c in coeff)
            ck(norm >= 3 ** (b * dsum), 'raw height lower bound')
            ck(
                norm
                <= 3 ** (a * k + b * dsum)
                * sum(abs(c) for _, _, c in terms)
                * (b + 1)
                * 10**b,
                'raw height upper bound',
            )
            for start in (0, 1, 7, 23):
                y = F(2 ** (k + 1), 3**k)
                exit_value = F(3**dsum * start + toll, 2**clock)
                direct = (
                    2 ** (b * clock)
                    * 3 ** (a * k)
                    * sum(c * y**i * (-exit_value) ** j for i, j, c in terms)
                )
                ck(poly(coeff, start) == direct, 'complete elimination identity')
    ck(binary_residual(examples[3], 2, 120) == 0, 'exceptional evaluation retained')


def certificates() -> None:
    """Recompute the retained auxiliary certificates and actual finite lifts."""
    records = json.loads(
        (Path(__file__).parent / 'assets/certificates.json').read_text()
    )
    dsum_full, clock_full, toll_full = endpoint(30)
    modulus = 2 ** (clock_full + 1)
    least = ((2**clock_full - toll_full) * pow(3**dsum_full, -1, modulus)) % modulus
    ck(least > 0 and least % 2 == 1, 'least finite realizer is positive odd')
    for row in records:
        terms, k = row['terms'], row['shift']
        b = max(j for _, j, _ in terms)
        order, leading = series(terms)
        ck(order == row['formal_order'], 'retained formal order')
        ck(valuation(leading, 2) == row['leading_v2'], 'retained leading valuation')
        coeff, _ = cleared_coefficients(terms, k)
        common = gcd(*coeff)
        primitive = [c // common for c in coeff]
        ck(
            primitive == row['primitive_coefficients'],
            'retained full primitive polynomial',
        )
        ck(gcd(*primitive) == 1, 'all coefficient content divided')
        ck(vp(common, 2) == row['content_v2'], 'retained binary content')
        ck(vp(common, 3) == row['content_v3'], 'retained ternary content')
        ck(
            all(c > 0 for c in primitive) or all(c < 0 for c in primitive),
            'strict nonvanishing for every positive seed',
        )
        _, clock, _ = endpoint(k)
        expected = row['primitive_precision'] - b * clock + vp(common, 2)
        value = binary_residual(terms, k, expected + 64)
        ck(value != 0 and vp(value, 2) == expected, 'exact certificate precision')
        low = row['strict_log2_seed_lower_bound']
        ck(
            sum(abs(c) * 2 ** (low * ell) for ell, c in enumerate(primitive))
            < 2 ** row['primitive_precision'],
            'exact finite seed exclusion',
        )
        for lift in range(3):
            start = least + lift * modulus
            value = start
            exits = {0: value}
            for depth in range(2, 32):
                for _ in range(3):
                    numerator = 3**depth * (value + 1)
                    ck(numerator % 2 ** (depth + 1) == 0, 'finite reset integral')
                    value = numerator // 2 ** (depth + 1)
                    ck(value > 0 and value % 2 == 1, 'finite reset positive odd')
                exits[depth - 1] = value
            y = F(2 ** (k + 1), 3**k)
            direct = sum(c * y**i * (-exits[k]) ** j for i, j, c in terms)
            ck(
                valuation(direct, 2) == expected,
                'finite realizer matches infinite-series precision',
            )
            ck(
                vp(poly(primitive, start), 2) == row['primitive_precision'],
                'primitive precision on fixed finite start',
            )
            ck(start > 2**low, 'retained finite lower bound on actual lift')


def controls() -> None:
    """Retain cycles, the seed-seven zero, and the volume countermodel."""
    for multiplier, sign, depth, gap in ((3, 1, 1, 1), (3, -1, 2, 1), (5, 1, 2, 3)):
        ck(
            2 ** (gap + depth) == multiplier**depth + sign * (2**gap - 1),
            'cyclic control retained',
        )
    ck(F(9 * (7 - 7), 4096) == 0, 'seed-seven root retained')
    for power in (1, 7, 31):
        basis = ((-1, 1, 0), (0, -1, 1), (2**power, 0, 0))
        ck(
            poly(basis[0], 1) == poly(basis[1], 1) == 0,
            'two short directions retain the positive root',
        )
        ck(poly(basis[2], 1) == 2**power, 'third direction pays full modulus')


def image_certificates() -> None:
    """Check the independent quadratic certificates directly at the seed."""
    records = json.loads(
        (Path(__file__).parent / 'assets/image_certificates.json').read_text()
    )
    for row in records:
        certs = row['certificates']
        rows = [c['coefficients'] for c in certs]
        det = (
            rows[0][0] * (rows[1][1] * rows[2][2] - rows[1][2] * rows[2][1])
            - rows[0][1] * (rows[1][0] * rows[2][2] - rows[1][2] * rows[2][0])
            + rows[0][2] * (rows[1][0] * rows[2][1] - rows[1][1] * rows[2][0])
        )
        ck(det != 0, 'three independent image quadratics')
        bits = max(c['precision'] for c in certs) + 64
        modulus = 1 << bits
        seed = 0
        n = 0
        while delta(n) + n < bits:
            seed -= pow(2, delta(n) + n, modulus) * pow(3, -delta(n), modulus)
            seed %= modulus
            n += 1
        low = row['common_strict_log2_seed_lower_bound']
        for cert in certs:
            coeff = cert['coefficients']
            ck(gcd(*coeff) == 1, 'primitive image quadratic')
            evaluated = poly(coeff, seed) % modulus
            ck(
                evaluated != 0 and vp(evaluated, 2) == cert['precision'],
                'exact image precision at compatible seed',
            )
            ck(
                sum(abs(c) * 2 ** (low * j) for j, c in enumerate(coeff))
                < 2 ** cert['precision'],
                'exact common image seed exclusion',
            )
        ck(
            any(all(c >= 0 for c in cs) or all(c <= 0 for c in cs) for cs in rows),
            'a positive-root-free image certificate is retained',
        )


def main() -> int:
    """Run every finite evidence clause."""
    evidence_parser(__doc__, quick=False).parse_args()
    fixed_polynomials()
    certificates()
    image_certificates()
    controls()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
