"""Exact finite evidence for the positive Schur source test.

Run from the repository root:
uv run --no-sync python \
wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/\
decoder_determinant_conditioning/evidence/main.py

Default and --quick check the same 40 approximation orders, in a few seconds.
Uses stdlib exact integers/Fraction and tools; writes no files. Reconstructs
24 positions of the changed-carrier ramp and 16 of the literal analytic ramp;
checks finite telescopes, Schur coefficient divisions, full polynomial
contact, primitive evaluated values, and the retained rational parameters.
Infinite H1 and the all-order numerator obstruction rest on the owning proofs.
The literal control is not asserted to have a natural binary value. No
natural H1 exclusion or uniform primitive height upper bound is tested.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import gcd, lcm, prod
from pathlib import Path

from tools import Checker, evidence_parser


def need(ok: bool, message: str) -> None:
    """Enforce a mathematical check in every Python execution mode."""
    if not ok:
        raise ArithmeticError(message)


def valuation(value: Fraction | int) -> int:
    """Return the binary valuation of a nonzero rational."""
    value = Fraction(value)
    need(value != 0, 'nonzero binary valuation input')
    n, d = abs(value.numerator), value.denominator
    return (n & -n).bit_length() - (d & -d).bit_length()


def input_coefficients(length: int, changed: bool) -> tuple[list[Fraction], list[int]]:
    """Construct coefficients of Z(2z) and certify the changed states."""
    result = [Fraction(0)] * length
    y, depth, position, ones = 32, 5, 0, 0
    carriers = []
    partial = Fraction(32)
    while position < length:
        need(valuation(y) == depth, 'specified complete run depth')
        for _ in range(depth):
            if position == length:
                return result, carriers
            need(y % 2 == 0, 'integral one step')
            y = 3 * y // 2
            position += 1
            ones += 1
            need(partial == Fraction(2**position * y, 3**ones), 'one-step telescope')
        if position == length:
            return result, carriers
        need(y % 2 == 1, 'odd zero entry')
        modulus = 2 ** (depth + 3)
        residue = (2 ** (depth + 2) - y) % modulus
        choices = [residue + j * modulus for j in range(3)]
        carrier = next(u for u in choices if u > 0 and u % 3)
        need(carrier % 2 == 1 and carrier < 3 * modulus, 'positive unit carrier bound')
        carriers.append(carrier)
        term = Fraction(carrier * 2**position, 3**ones)
        result[position] = term if changed else Fraction(2**position, 3**ones)
        partial += term
        y = (y + carrier) // 2
        position += 1
        need(partial == Fraction(2**position * y, 3**ones), 'zero-step telescope')
        depth += 1
    return result, carriers


def schur_step(coefficients: list[Fraction]) -> tuple[Fraction, list[Fraction]]:
    """Solve the coefficient equations for one formal Schur division."""
    gamma = coefficients[0]
    need(0 <= gamma < 1, 'real parameter range')
    result = []
    for k in range(len(coefficients) - 1):
        value = coefficients[k + 1]
        value += gamma * sum(coefficients[j] * result[k - j] for j in range(1, k + 1))
        result.append(value / (1 - gamma**2))
    return gamma, result


def trim(polynomial: list[Fraction]) -> list[Fraction]:
    """Remove trailing zero coefficients in place."""
    while len(polynomial) > 1 and not polynomial[-1]:
        polynomial.pop()
    return polynomial


def combine(
    a: Fraction, p: list[Fraction], b: Fraction, q: list[Fraction]
) -> list[Fraction]:
    """Form an exact rational polynomial linear combination."""
    return trim(
        [
            a * (p[k] if k < len(p) else 0) + b * (q[k] if k < len(q) else 0)
            for k in range(max(len(p), len(q)))
        ]
    )


def inverse_polynomials(parameters: list[Fraction]) -> tuple[list[int], list[int]]:
    """Construct and primitively reduce the full rational approximant."""
    numerator, denominator = [Fraction(0)], [Fraction(1)]
    for gamma in reversed(parameters):
        shifted = [Fraction(0), *numerator]
        numerator, denominator = (
            combine(gamma, denominator, Fraction(1), shifted),
            combine(Fraction(1), denominator, gamma, shifted),
        )
    clearing = lcm(*(c.denominator for p in (numerator, denominator) for c in p))
    raw = [[int(c * clearing) for c in p] for p in (numerator, denominator)]
    content = gcd(*(abs(c) for p in raw for c in p))
    need(content > 0, 'nonzero full polynomial column')
    primitive = [[c // content for c in p] for p in raw]
    need(
        gcd(*(abs(c) for p in primitive for c in p)) == 1,
        'full polynomial content removed',
    )
    return primitive[0], primitive[1]


def check_control(control: dict, changed: bool) -> tuple[int, int]:
    """Check every retained contact order for one specified infinite family."""
    length = control['length']
    need(control['initial_depth'] == 5, 'specified infinite control')
    need(length == (24 if changed else 16), 'retained finite coverage')
    a, normalization = control['a'], control['normalization']
    need(
        (a, normalization) == ((32, 257) if changed else (2, 3)),
        'specified normalization',
    )
    source, carriers = input_coefficients(length, changed)
    if changed:
        need(carriers == control['carriers'], 'named carrier witnesses')
    source = [c / normalization for c in source]
    source[0] += Fraction(a, normalization)
    coefficients = source[:]
    parameters = []
    for j in range(length):
        for k, coefficient in enumerate(coefficients):
            need(coefficient >= 0, 'nonnegative transformed coefficient')
            if coefficient:
                floor = max(1, j) if k == 0 else j + k
                need(valuation(coefficient) >= floor, 'coefficient valuation induction')
                need(
                    max(
                        abs(coefficient.numerator).bit_length(),
                        coefficient.denominator.bit_length(),
                    )
                    < 32768,
                    'exact arithmetic diagnostic ceiling',
                )
        gamma, coefficients = schur_step(coefficients)
        parameters.append(gamma)
        if str(j) in control['parameters']:
            need(
                gamma == Fraction(*control['parameters'][str(j)]),
                'retained exact parameter',
            )
        if j in {1, 2, 3, 4, 6, 7, 8, 9}:
            need(gamma == 0, 'specified initial parameter gaps')
        value = Fraction(0)
        for parameter in reversed(parameters):
            value = (parameter + value) / (1 + parameter * value)
        plus = prod(1 + parameter for parameter in parameters)
        minus = prod(1 - parameter for parameter in parameters)
        need(value == (plus - minus) / (plus + minus), 'commuting product evaluation')
        numerator, denominator = inverse_polynomials(parameters)
        order = j + 1
        for k in range(order):
            contact = sum(
                denominator[h] * source[k - h]
                for h in range(min(k + 1, len(denominator)))
            )
            contact -= numerator[k] if k < len(numerator) else 0
            need(contact == 0, 'full rational-polynomial coefficient contact')
        need(
            Fraction(sum(numerator), sum(denominator)) == value,
            'primitive polynomial evaluation',
        )
        need(
            0 < value < 1 and value.denominator % 2 == 1,
            'positive primitive rational value',
        )
        if changed:
            need(valuation(value) >= order, 'binary value contact')
            need(value.numerator >= 2**order, 'primitive numerator lower bound')
    return length, len(carriers)


def main() -> int:
    """Run the full finite evidence without writing files."""
    evidence_parser(__doc__).parse_args()
    controls = json.loads(
        (Path(__file__).parent / 'assets' / 'controls.json').read_text()
    )
    checker = Checker()
    q = Fraction(2, 3)
    checker.check(
        'changed-carrier real normalization', 32 + 768 * q**5 / (1 - 6 * q**7) < 257
    )
    checker.check('literal analytic real normalization', 2 + q**5 / (1 - 3 * q**7) < 3)
    checker.check(
        'changed-carrier exact Schur/contact checks',
        check_control(controls['changed_carrier'], True) == (24, 3),
    )
    checker.check(
        'literal analytic exact Schur/contact checks',
        check_control(controls['literal_ramp'], False) == (16, 2),
    )
    checker.check(
        'new odd denominator factor outside initial primes',
        405**2 - 32**2 == 163001 and gcd(163001, 15) == 1,
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
