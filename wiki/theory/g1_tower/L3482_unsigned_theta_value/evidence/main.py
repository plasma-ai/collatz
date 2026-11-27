"""Exact finite checks for the directional theta-value theorem L3482.

Run from the repository root with uv run --no-sync python and this path.
Domain: the four displayed phases, r=3k,m=2k, and the listed p=3,5 controls.
Arithmetic: Python integers, sparse integer polynomials, certified modular tails.
Dependencies: stdlib and repository tools. Runtime: several seconds.
The infinite conclusion is proved in prose, not inferred from these checks.
"""

from __future__ import annotations

import math

from tools import Checker, evidence_parser

Poly = dict[int, int]


def add(a: Poly, b: Poly) -> Poly:
    """Add sparse integer polynomials, discarding zero coefficients."""
    out = a.copy()
    for i, c in b.items():
        out[i] = out.get(i, 0) + c
    return {i: c for i, c in out.items() if c}


def shift(a: Poly, degree: int, scalar: int = 1) -> Poly:
    """Multiply an integer polynomial by a scalar monomial."""
    return {i + degree: scalar * c for i, c in a.items() if scalar * c}


def gaussian(m: int) -> list[Poly]:
    """Build the Gaussian row by its elementary polynomial recurrence."""
    row = [{0: 1}]
    for n in range(1, m + 1):
        row = [
            add(row[j] if j < n else {}, shift(row[j - 1], n - j) if j else {})
            for j in range(n + 1)
        ]
    return row


def evaluate(poly: Poly, p: int, degree: int) -> int:
    """Return p^degree times the evaluation at 2/p."""
    value, two = 0, 1
    for i in range(degree + 1):
        value = p * value + poly.get(i, 0) * two
        two *= 2
    return value


def specialize(coefficients: list[Poly], e: int) -> Poly:
    """Substitute X=q^12,Y=16q^e into a polynomial in Y."""
    out: Poly = {}
    for n, poly in enumerate(coefficients):
        out = add(out, {12 * i + e * n: c * 16**n for i, c in poly.items()})
    return out


def theta_mod(e: int, p: int, precision: int) -> int:
    """Sum exactly modulo 2^precision, bounding every omitted term."""
    value, n = 0, 0
    modulus = 1 << precision
    while 12 * n * n + (e + 4) * n < precision:
        exponent = 12 * n * n + e * n
        valuation = exponent + 4 * n
        value += pow(p, -exponent, 1 << (precision - valuation)) << valuation
        n += 1
    return value % modulus


def order(x: int) -> int:
    """Return the dyadic order of a nonzero integer."""
    if not x:
        raise ValueError('zero has no finite dyadic order')
    return (abs(x) & -abs(x)).bit_length() - 1


def main() -> int:
    """Check the explicit auxiliaries and propagate every failed obligation."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    check = Checker()
    cases = [(k, 5, 3) for k in (1, 2, 4, 8)]
    cases += [(4, e, 3) for e in (11, 17, 23)] + [(8, 5, 5)]
    check.check('exact leading multiplier comparison', 2**21 > 3**13 and 2**21 < 5**13)
    for k, e, p in cases:
        r, m = 3 * k, 2 * k
        label = f'k={k}, e={e}, p={p}'
        gauss = gaussian(m)
        coefficients = [
            {(2 * r + 1) * j + 2 * i: (-1) ** j * c for i, c in poly.items()}
            for j, poly in enumerate(gauss)
        ]
        product: list[Poly] = [{0: 1}]
        for i in range(1, m + 1):
            product = [
                add(
                    product[j] if j < len(product) else {},
                    shift(product[j - 1], 2 * (r + i), -1) if j else {},
                )
                for j in range(len(product) + 1)
            ]
        check.check(
            label + ': finite product identity',
            product == [shift(a, j * j) for j, a in enumerate(coefficients)],
        )
        b: list[Poly] = []
        window_ok, leading_ok = True, True
        for n in range(r + m + 4):
            c: Poly = {}
            for j in range(min(m, n) + 1):
                c = add(c, shift(coefficients[j], (n - j) ** 2))
            if n <= r:
                b.append(c)
            elif n <= r + m:
                window_ok = window_ok and not c
            else:
                mu = (n - m) ** 2 + (2 * r + 1) * m
                leading_ok = leading_ok and bool(c) and min(c) == mu
                leading_ok = leading_ok and c.get(mu) == (-1) ** m
        check.check(label + ': complete cancellation window', window_ok)
        check.check(label + ': first surviving coefficients', leading_ok)
        aq, bq = specialize(coefficients, e), specialize(b, e)
        degree = 12 * (r * r + m * m + m) + e * r
        valuation = 12 * ((r + 1) ** 2 + (2 * r + 1) * m)
        valuation += (e + 4) * (r + m + 1)
        check.check(
            label + ': exact denominator degree', max(max(aq), max(bq)) == degree
        )
        av, bv = evaluate(aq, p, degree), evaluate(bq, p, degree)
        content = math.gcd(av, bv)
        check.check(
            label + ': real signs and primitive content',
            av > 0 and bv > 0 and content % 2 == 1,
        )
        residue = (av * theta_mod(e, p, valuation + 12) - bv) % (1 << (valuation + 12))
        check.check(
            label + ': exact dyadic residual valuation',
            bool(residue) and order(residue) == valuation,
        )
        margin_ok = (
            (1 << valuation) > av + bv
            if p == 3
            else (1 << valuation) * content < av + bv
        )
        check.check(label + ': multiplier control after full content', margin_ok)
        # Changing a_0 by 1 leaves X^((r+1)^2) in the first window coefficient.
        changed = add(coefficients[0], {0: 1})
        mutated: Poly = shift(changed, (r + 1) ** 2)
        for j in range(1, m + 1):
            mutated = add(mutated, shift(coefficients[j], (r + 1 - j) ** 2))
        check.check(
            label + ': coefficient mutation rejected', mutated == {(r + 1) ** 2: 1}
        )
        print(
            f'{label}: primitive floor bits {valuation + math.log2(content) - math.log2(av + bv):.6f}'
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
