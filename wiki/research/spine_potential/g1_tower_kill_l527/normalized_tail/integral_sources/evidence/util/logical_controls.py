"""Exact finite controls for the logical-scope statements."""

from fractions import Fraction

from checks import require
from lattice2 import minima1


def run():
    m, index = 4, 65537
    power = 2**m
    ambient = minima1((-power, 1), (power**2, 0))
    restricted = minima1((power**2, 0), (-index * power, index))
    require(ambient[:2] == (16, 17), 'balanced Dirichlet control')
    require(restricted[:2] == (256, 65553), 'odd source-index anisotropy control')
    for degree in range(1, 129):
        carry = 1
        coefficients = [0] * (degree + 1)
        for i in range(degree, 0, -1):
            digit = next(b for b in (-1, 0, 1) if (carry - b * 2**i) % 3 == 0)
            coefficients[i] = digit
            carry = (carry - digit * 2**i) // 3
        coefficients[0] = carry
        require(carry in (-1, 1), 'unit constant in small real-value polynomial')
        require(
            sum(b * 2**i * 3 ** (degree - i) for i, b in enumerate(coefficients)) == 1,
            'exact value of ternary-digit polynomial',
        )
    q = Fraction(3, 2)
    fixed = -Fraction(27, 11)
    require((fixed + 1) * q**3 / 2 == fixed, 'constant depth-three rational carry')
    require(
        fixed.denominator != 1 and fixed.denominator % 2 == 1,
        '2-adic integrality does not imply ordinary integrality',
    )
    return dict(
        ambient_minima=ambient[:2],
        restricted_minima=restricted[:2],
        real_value_degrees=128,
        rational_carry=str(fixed),
    )
