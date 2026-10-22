"""Check two explicit additional-relation controls with exact arithmetic.

The actual seed 3 checks its complete rational generating functions. The
bounded-coefficient model checks 64 formal coefficients and the exact binary
residue, with a retained 16-term prefix. Its infinite limit statements and
the separate factorial-gap irrationality argument have written proofs.
No control is presented as a natural H1 example.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from util.companion_checks import multiply, require, zero_coefficients

from tools import Checker


def evaluate(coefficients: list[int]) -> Fraction:
    """Evaluate a finite polynomial at the exact rational 2/3."""
    return sum(
        (value * Fraction(2, 3) ** k for k, value in enumerate(coefficients)),
        start=Fraction(0),
    )


def quotient_coefficients(numerator: list[int], length: int) -> list[int]:
    """Expand a numerator over 1-3X^2 by its coefficient recurrence."""
    result: list[int] = []
    for k in range(length):
        value = numerator[k] if k < len(numerator) else 0
        result.append(value + (3 * result[k - 2] if k >= 2 else 0))
    return result


def check_relations(checks: Checker) -> None:
    """Check the retained rational function and bounded-coefficient model."""
    asset = Path(__file__).resolve().parents[1] / 'assets' / 'additional_relations.json'
    data = json.loads(asset.read_text())
    seed = data['natural_seed']
    require(seed == 3 and data['denominator'] == [1, 0, -3], 'natural rational control')
    nf, ng, denominator = data['numerator_f'], data['numerator_g'], data['denominator']
    length = 16
    c = zero_coefficients({'family': 'natural', 'seed': seed}, length)
    require(c == quotient_coefficients(nf, length), 'actual zero-series coefficients')
    g = quotient_coefficients(ng, length)
    require(all(value > 0 for value in g), 'positive integral natural quotient')
    require(2 * g[0] == seed + 1 + c[0], 'natural constant quotient coefficient')
    require(
        all(2 * g[k] - 3 * g[k - 1] == c[k] for k in range(1, length)),
        'natural quotient recurrence',
    )
    identity = multiply([2, -3], ng)
    expected = nf + [0] * (len(identity) - len(nf))
    for k, value in enumerate(denominator):
        expected[k] += (seed + 1) * value
    require(identity == expected, 'complete rational function identity')
    require(evaluate(nf) / evaluate(denominator) == -4, 'natural binary target')
    value = evaluate(ng) / evaluate(denominator)
    require(
        value == Fraction(*data['g_value']) == Fraction(-112, 9),
        'second quotient value',
    )
    require(
        value.denominator != 1 and (9 * value).denominator == 1,
        'integer carrier fails and odd clearing costs nine',
    )
    checks.check(
        'iterated quotient control', True, 'actual seed 3; second value -112/9'
    )
    length = data['ceiling_length']
    require(length == 64, 'declared bounded-coefficient coverage')
    c, g = [0], [1]
    for _ in range(1, length):
        digit = g[-1] % 2
        c.append(digit)
        g.append((3 * g[-1] + digit) // 2)
    require(
        c[:16] == data['ceiling_coefficients'] and g[:16] == data['ceiling_quotient'],
        'retained bounded-coefficient prefix',
    )
    require(all(value in (0, 1) for value in c), 'bounded nonnegative coefficients')
    require(all(value > 0 for value in g), 'positive integral relaxed quotient')
    require(2 * g[0] == c[0] + 2, 'relaxed quotient constant')
    require(
        all(2 * g[k] - 3 * g[k - 1] == c[k] for k in range(1, length)),
        'relaxed quotient recurrence',
    )
    modulus = 2**length
    binary = (
        sum(value * 2**k * pow(3, -k, modulus) for k, value in enumerate(c)) % modulus
    )
    require(binary == -2 % modulus, 'literal binary value through 64 bits')
    real_partial = evaluate(c)
    real_upper = real_partial + 3 * Fraction(2, 3) ** length
    require(
        Fraction(2, 3) <= real_partial <= real_upper <= 2,
        'positive real interval with a proved geometric tail',
    )
    require(
        all(Fraction(g[k]) * Fraction(2, 3) ** k >= 1 for k in range(length)),
        'quotient terms do not tend to zero in the real embedding',
    )
    require(c[1] == c[3] == 1, 'model fails the successive-powers-of-three condition')
    checks.check(
        'two-place value control',
        True,
        '64 coefficients; limits have a written argument',
    )
