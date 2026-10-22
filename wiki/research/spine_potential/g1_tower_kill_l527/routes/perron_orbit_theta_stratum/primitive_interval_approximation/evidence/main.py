"""Exact finite evidence for primitive interval approximation.

Run from the repository root with uv run --no-sync python and this path.
The default and --quick both check the complete retained witness set.
Runtime is about twenty seconds; Python integers, Fraction and python-flint
are used. No search, external input, cached result or floating point is used.

Checks: literal seed identity; retained 512-run rows and their exact errors,
height margins and nonvanishing; the failed minimum-degree basis; evaluated
determinant control; two wrong-sign proper rows, including an actual plateau
value; and five instances of the parametric quadratic-delay construction.
Finite checks prove neither uniform row selection nor L527.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import pairwise
from math import gcd
from pathlib import Path

from flint import ctx, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
ASSETS = Path(__file__).resolve().parent / 'assets'


def vprime(value: int, prime: int) -> int:
    """Return a finite valuation, refusing zero."""
    if value == 0:
        raise ValueError('valuation of zero')
    value = abs(value)
    if prime == 2:
        return (value & -value).bit_length() - 1
    count = 0
    while value % prime == 0:
        value //= prime
        count += 1
    return count


def prefix(bits: list[int]) -> list[int]:
    """The last bit belongs to the omitted tail, not this polynomial."""
    coefficients = [1]
    for bit in bits:
        coefficients.append(coefficients[-1] << bit)
    return coefficients[:-1]


def at(coefficients: list[int], point: Fraction) -> Fraction:
    """Evaluate a polynomial over the rationals."""
    result = Fraction(0)
    for coefficient in reversed(coefficients):
        result = result * point + coefficient
    return result


def homogeneous(coefficients: list[int], x: int, den: int, degree: int) -> int:
    """Evaluate at (x,den), allowing trailing zero coefficients."""
    result = 0
    power = 1
    for index in range(degree, -1, -1):
        coefficient = coefficients[index] if index < len(coefficients) else 0
        result = result * x + coefficient * power
        power *= den
    return result


def metrics(
    p: list[int], q: list[int], bits: list[int], depth: int, cancelled: int
) -> dict[str, int | bool]:
    """Price the actual remainder, the omitted tail and the evaluated gcd."""
    m = len(bits)
    h = prefix(bits)
    den = 3**depth
    exponent = den.bit_length() - 3
    x = 1 << exponent
    degree = max(len(p), len(q)) - 1
    ph = homogeneous(p, x, den, degree)
    qh = homogeneous(q, x, den, degree)
    hh = homogeneous(h, x, den, m - 1)
    remainder = qh * hh - ph * den ** (m - 1)
    if not remainder or not qh:
        raise ValueError('the retained exact-error witness must have two nonzero terms')
    error = vprime(remainder, 2)
    tail = m * exponent + sum(bits) + vprime(qh, 2)
    if error == tail:
        raise ValueError(
            'equal valuations do not certify a continuation-independent error'
        )
    left, right = (den - (1 << depth)) * ph, den * qh
    content = gcd(left, right)
    size = (abs(left) + abs(right)) // content
    return {
        'cancelled_z': cancelled,
        'order': m - cancelled,
        'degree_P': len(p) - 1,
        'degree_Q': len(q) - 1,
        'coefficient_bits': max(abs(c).bit_length() for c in p + q),
        'lc_P_v3': vprime(p[-1], 3),
        'remainder_v2': error,
        'tail_v2': tail,
        'formal_margin_floor': (
            exponent * (m - cancelled) - vprime(content, 2) - size.bit_length()
        ),
        'actual_margin_floor': min(error, tail)
        - vprime(content, 2)
        - size.bit_length(),
        'negative_approximant': ph * qh > 0,
        'three_adic_test': len(p) >= len(q) and vprime(p[-1], 3) < depth,
    }


def prefix_height_floor(k: int) -> int:
    """Compute the exact floor of B_k for the specified short-gap prefix."""
    carry, power3, position = 0, 1, 0
    for j in range(k):
        depth = (j + 1).bit_length() - 1 + 6
        block3 = 3**depth
        gap = block3.bit_length() - depth - 3
        carry = block3 * carry + (1 << position) * (block3 - (1 << depth))
        power3 *= block3
        position += depth + gap
    return ((1 << position) + power3 + carry).bit_length() - 1 - position


def primitive(p: fmpz_poly, q: fmpz_poly) -> tuple[fmpz_poly, fmpz_poly]:
    """Cancel joint integer content with a deterministic sign."""
    content = gcd(int(p.content()), int(q.content()))
    if not content:
        raise ValueError('zero row')
    first = next(int(c) for poly in (p, q) for c in poly.coeffs() if c)
    if first < 0:
        content = -content
    return p // content, q // content


def minimum_basis(h: list[int]) -> list[tuple[list[int], list[int], int]]:
    """Reconstruct the specified minimum-degree order basis exactly."""
    hp = fmpz_poly(h)
    rows = [(fmpz_poly([1]), fmpz_poly([])), (fmpz_poly([]), fmpz_poly([1]))]
    z = fmpz_poly([0, 1])
    for n in range(len(h)):
        delta = [int((q * hp - p)[n]) for p, q in rows]
        choices = [i for i in range(2) if delta[i]]
        if not choices:
            raise ValueError('order-basis discrepancy invariant failed')
        pivot = min(
            choices, key=lambda i: (max(rows[i][0].degree(), rows[i][1].degree()), i)
        )
        other = 1 - pivot
        pp, pq = rows[pivot]
        op, oq = rows[other]
        rows[other] = primitive(
            delta[pivot] * op - delta[other] * pp, delta[pivot] * oq - delta[other] * pq
        )
        rows[pivot] = z * pp, z * pq
    result = []
    for p, q in rows:
        p, q = primitive(p, q)
        cancelled = min(i for poly in (p, q) for i, c in enumerate(poly.coeffs()) if c)
        p, q = p // z**cancelled, q // z**cancelled
        result.append(
            (list(map(int, p.coeffs())), list(map(int, q.coeffs())), cancelled)
        )
    return result


def literal_controls(checks: Checker) -> None:
    """Compare the block formula to independent bitwise carry updates."""
    valid = True
    for depth in (6, 8):
        den = 3**depth
        gap = den.bit_length() - depth - 3
        point = Fraction(1 << (depth + gap), den)
        u = Fraction(1 << depth, den)
        for code in range(64):
            bits = [(code >> j) & 1 for j in range(6)]
            carry, ones, position = 0, 0, 0
            for bit in bits:
                for _ in range(depth):
                    carry = 3 * carry + (1 << position)
                    ones += 1
                    position += 1
                position += gap + bit
            for _ in range(depth + 1):
                carry = 3 * carry + (1 << position)
                ones += 1
                position += 1
            literal = Fraction(-carry, 3**ones)
            after = -(1 - Fraction(2, 3) ** (depth + 1))
            local = -(1 - u) * at(prefix(bits), point)
            error = point ** len(bits) * (1 << sum(bits)) * after
            valid &= literal == local + error
            valid &= vprime(error.numerator, 2) == (
                (depth + gap) * len(bits) + sum(bits)
            )
    checks.check('128 independent literal carry and exact-tail controls', valid)
    previous_valid = True
    for depth in (6, 8, 16):
        den = 3**depth
        short_gap = den.bit_length() - depth - 3
        for bit in (0, 1):
            gap = short_gap + bit
            modulus = 1 << (gap + 1)
            w = (pow(den, -1, modulus) * (1 + (1 << gap))) % modulus
            previous = -1 + (1 << depth) * w
            moved = (den * w - 1) // (1 << gap)
            previous_valid &= previous > 0 and moved > 0 and moved % 2 == 1
            previous_valid &= den * (previous + 1) == (
                (1 << depth) * (1 + (1 << gap) * moved)
            )
            previous_valid &= (1 + (1 << gap) * moved) % den == 0
    checks.check(
        'literal preceding runs give the asserted 3-adic congruence', previous_valid
    )


def check_plateaus(checks: Checker, records: list[dict]) -> None:
    """Check exact retained rows and reconstruct the earlier failed basis."""
    checks.check(
        'exact plateau witness domain',
        (
            len(records) == 2
            and {r['label'] for r in records} == {'unbiased', 'changing_bias'}
            and all(
                r['depth'] == 16
                and r['start'] == 1023
                and len(r['bits']) == 512
                and set(r['bits']) <= {'0', '1'}
                and r['degree_bound'] == 320
                for r in records
            )
        ),
    )
    checks.check(
        'exact earlier short-gap height floor is 2603',
        prefix_height_floor(1023) == 2603,
    )
    for record in records:
        label = record['label']
        bits = list(map(int, record['bits']))
        p, q = record['P'], record['Q']
        hp = fmpz_poly(prefix(bits))
        pp, qq = fmpz_poly(p), fmpz_poly(q)
        remainder = qq * hp - pp
        checks.check(
            label + ': primitive row, degree and full formal order',
            (
                gcd(int(pp.content()), int(qq.content())) == 1
                and max(pp.degree(), qq.degree()) <= 320
                and all(remainder[n] == 0 for n in range(512))
            ),
        )
        measured = metrics(p, q, bits, 16, 0)
        checks.check(
            label + ': all retained exact error and height values',
            all(measured[key] == value for key, value in record['expected'].items()),
        )
        checks.check(
            label + ': both nonvanishing tests and finite height repair',
            (
                measured['negative_approximant']
                and measured['three_adic_test']
                and measured['actual_margin_floor'] > 2603
            ),
        )
        # A genuine invalid row must fail the very order condition being used.
        mutated = pp + 1
        checks.check(
            label + ': altered constant coefficient is rejected',
            (qq * hp - mutated)[0] != 0,
        )
        if label == 'changing_bias':
            rows = minimum_basis(prefix(bits))
            margins = [
                metrics(bp, bq, bits, 16, cancelled)['actual_margin_floor']
                for bp, bq, cancelled in rows
            ]
            checks.check(
                'minimum-degree basis still fails on the same word',
                margins == [-3941, -3992],
            )


def determinant_control(checks: Checker) -> None:
    """Exhibit formal independence with proportional evaluations."""
    z = fmpz_poly([0, 1])
    h = fmpz_poly([1, 1, 2, 2])
    p0, q0 = 1 + z**2, 1 - z
    p1, q1 = z - z**2, z - 2 * z**2
    x, den = 1024, 6561
    p2, q2 = p0 + (den * z - x) * p1, q0 + (den * z - x) * q1
    determinant = p0 * q2 - p2 * q0
    checks.check(
        'formally independent order-four rows can evaluate proportionally',
        (
            all((q0 * h - p0)[i] == 0 and (q2 * h - p2)[i] == 0 for i in range(4))
            and determinant == 2 * z**4 * (x - den * z)
            and at(list(map(int, determinant.coeffs())), Fraction(x, den)) == 0
        ),
    )


def sign_controls(checks: Checker, records: list[dict]) -> None:
    """Check proper wrong-sign rows, including an actual plateau point."""
    checks.check(
        'exact proper-sign control domain',
        len(records) == 2 and {r['r'] for r in records} == {5, 8},
    )
    for record in records:
        p, q = record['P'], record['Q']
        coefficients = record['coefficients']
        pp, qq = fmpz_poly(p), fmpz_poly(q)
        rem = qq * fmpz_poly(coefficients) - pp
        point = Fraction(*record['negative_witness']['point'])
        degree, length = record['r'], record['valid_length']
        checks.check(
            f'degree {degree}: proper dyadic contact and wrong sign',
            (
                pp.degree() < qq.degree() == degree
                and pp.gcd(qq).degree() == 0
                and coefficients[0] == 1
                and all(b in (a, 2 * a) for a, b in pairwise(coefficients))
                and all(rem[i] == 0 for i in range(length))
                and Fraction(1, 8) < point < Fraction(1, 4)
                and at(p, point) * at(q, point) < 0
            ),
        )
    # An actual allowed plateau value, not merely a point in the real interval.
    degree5 = next(row for row in records if row['r'] == 5)
    depth = 1990028
    den = 3**depth
    exponent = den.bit_length() - 3
    x = 1 << exponent
    ph = homogeneous(degree5['P'], x, den, 4)
    qh = homogeneous(degree5['Q'], x, den, 5)
    checks.check(
        'wrong sign at an actual depth-1990028 plateau value',
        (exponent == 3154117 and den < 8 * x and 4 * x < den and ph < 0 and qh > 0),
    )
    checks.check(
        'the preceding-run unit condition excludes this positive approximant',
        ph % 3 == 0 and ph % 9 != 0 and qh % 3 != 0,
    )


def delay_controls(checks: Checker) -> None:
    """Recompute five instances of the quadratic delayed-quotient family."""
    z = fmpz_poly([0, 1])
    t = 2 * z**2
    for p, q in ((2, 3), (3, 4), (5, 6), (11, 12), (31, 32)):
        fp, fq = 1 - t**p, 1 - t**q
        den = fp * fq // (1 - t)
        num = (
            (1 + z) * (den // (1 - t))
            + z * t ** (p - 1) * (den // fp)
            + z * t ** (q - 1) * (den // fq)
        )
        coefficients = []
        valid = True
        for i in range(2 * p * q):
            value = int(num[i]) - sum(
                int(den[j]) * coefficients[i - j]
                for j in range(1, min(i, den.degree()) + 1)
            )
            if int(den[0]) != 1:
                raise ValueError('unexpected constant denominator')
            n = i // 2
            expected = 1 << n
            if i % 2:
                expected *= 1 + int(n % p == p - 1) + int(n % q == q - 1)
            valid &= value == expected
            if i and i < 2 * p * q - 1:
                valid &= value in (coefficients[-1], 2 * coefficients[-1])
            coefficients.append(value)
        valid &= coefficients[-1] == 3 * coefficients[-2]
        checks.check(
            f'periods {p},{q}: exact degree and first forbidden quotient',
            (
                valid
                and num.degree() < den.degree() == 2 * (p + q - 1)
                and num.gcd(den).degree() == 0
            ),
        )


def main() -> int:
    """Run every declared finite check and propagate failures."""
    evidence_parser(__doc__ or '').parse_args()
    checks = Checker()
    data = json.loads((ASSETS / 'witnesses.json').read_text())
    literal_controls(checks)
    check_plateaus(checks, data['plateau_rows'])
    determinant_control(checks)
    sign_controls(checks, data['sign_controls'])
    delay_controls(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
