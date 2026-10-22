"""Exact controls for the arithmetic-height and pair-energy supplier tests.

The unbounded height obstruction is a prose proof. These checks cover only
the three declared literal segments, two point-set counterexamples and the
already retained finite affine cycles. They use no approximate logarithms.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import gcd, prod

from tools import Checker


def step(n: int, offset: int) -> int:
    """Apply the literal parity-driven shortcut map."""
    return (3 * n + offset) // 2 if n % 2 else n // 2


def valuation(n: int, prime: int) -> int:
    """Evaluate a finite valuation, rejecting an unexpected zero."""
    if n == 0:
        raise ValueError('The finite signature fixture evaluated a polynomial at zero')
    n, power = abs(n), 0
    while n % prime == 0:
        n //= prime
        power += 1
    return power


def signature(n: int, fixture: dict) -> list[int]:
    """Evaluate the retained polynomials in ascending coefficient order."""
    result = [n % fixture['modulus']]
    for feature in fixture['features']:
        value = sum(coefficient * n**power
                    for power, coefficient in enumerate(feature['coefficients']))
        result.append(valuation(value, feature['prime']))
    return result


def vandermonde(values: list[int]) -> int:
    """Compute the positive product over all unordered pair differences."""
    return prod(abs(u - v) for u, v in combinations(values, 2))


def mixed_ratio(values: list[int], offset: int) -> Fraction:
    """Compute the mixed-parity side, independently of the image product."""
    odd = [n for n in values if n % 2]
    even = [n for n in values if n % 2 == 0]
    return prod((Fraction(abs(3 * o + offset - z), abs(o - z))
                 for o in odd for z in even), start=Fraction(1))


def cycle_target(values: list[int]) -> Fraction:
    """Return the exact mixed ratio required by an invariant finite set."""
    length = len(values)
    weight = sum(n % 2 for n in values)
    return Fraction(2**(length * (length - 1) // 2),
                    3**(weight * (weight - 1) // 2))


def core6(n: int) -> int:
    """Remove all factors of two and three from a nonzero difference."""
    if n == 0:
        raise ValueError('The point-set fixture contains a repeated value')
    n = abs(n)
    for prime in (2, 3):
        while n % prime == 0:
            n //= prime
    return n


def supplier_checks(checks: Checker, fixtures: dict) -> None:
    """Check each new finite obligation against its literal input."""
    family = fixtures['height_segments']
    offset = family['offset']
    a, h, c = family['a'], family['h'], family['c']
    checks.check('declared finite supplier coverage and family parameters',
                 (offset, a, h, c, family['modulus']) == (1, 2, 2, 45, 35)
                 and family['odd_lengths'] == [24, 48, 72]
                 and len(family['features']) == 8
                 and len(fixtures['pair_energy_sets']) == 2
                 and {item['name'] for item in fixtures['pair_energy_sets']} == {'below', 'above'})
    for b in family['odd_lengths']:
        start = 2**a * (c * 2**b - offset)
        numerator = c * 3**b - offset
        finish, remainder = divmod(numerator, 2**h)
        values, word = [start], []
        for _ in range(a + b + h):
            word.append(values[-1] % 2)
            values.append(step(values[-1], offset))
        checks.check(f'literal growing segment and exact terminal division, b={b}',
                     remainder == 0 and finish % 2 == 1
                     and word == [0] * a + [1] * b + [0] * h
                     and values[-1] == finish > start
                     and min(values) >= c * 2**b - offset > 0
                     and all(gcd(n, 3 * offset) == 1 for n in values)
                     and finish * 2**(a + h + b) > start * 3**b)
        checks.check(f'fixed endpoint polynomial valuations and congruence, b={b}',
                     signature(start, family) == family['start_signature']
                     and signature(finish, family) == family['end_signature'])

    for fixture in fixtures['pair_energy_sets']:
        values, offset = fixture['values'], fixture['offset']
        images = [step(n, offset) for n in values]
        length, weight, minimum = len(values), sum(n % 2 for n in values), min(values)
        checks.check(f"all relaxed minimum and recurrence hypotheses, {fixture['name']}",
                     offset == 1 and (length, weight, minimum) == (5, 3, 5)
                     and len(set(values)) == len(set(images)) == length
                     and sorted(images) == fixture['images']
                     and min(images) == minimum and max(images) == max(values)
                     and sum(images) == sum(values)
                     and [n % 2 for n in sorted(images)] == [n % 2 for n in sorted(values)]
                     and all(gcd(n, 3 * offset) == 1 for n in values + images)
                     and all(core6(u - v) >= offset for u, v in combinations(values, 2))
                     and minimum > offset**2
                     and 2**length * minimum**weight <= (3 * minimum + 1)**weight
                     and 2**length * (minimum + 1)**weight > (3 * minimum + 4)**weight
                     and set(images) != set(values))
        ratio = mixed_ratio(values, offset)
        image_ratio = Fraction(vandermonde(images), vandermonde(values))
        target = cycle_target(values)
        side = fixture['side']
        checks.check(f"pair-energy identity and claimed strict side, {fixture['name']}",
                     ratio == Fraction(*fixture['mixed_ratio'])
                     and image_ratio == Fraction(*fixture['vandermonde_ratio'])
                     and target == Fraction(1024, 27)
                     and image_ratio == ratio / target
                     and side in (-1, 1) and side * (ratio - target) > 0)

    controls = True
    for fixture in fixtures['affine_controls']:
        offset, start = fixture['offset'], fixture['start']
        values, n = [], start
        for _ in fixture['word']:
            values.append(n)
            n = step(n, offset)
        images = [step(n, offset) for n in values]
        controls &= n == start and len(set(values)) == len(values)
        controls &= set(images) == set(values)
        controls &= mixed_ratio(values, offset) == cycle_target(values)
        controls &= vandermonde(images) == vandermonde(values) > 0
    checks.check('pair-energy identity on every retained signed and affine cycle', controls)
