"""Exact one-defect identities; floating checks of their analytic bound."""

from fractions import Fraction
import cmath
import math


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def real_offset(word):
    height = 0
    result = Fraction(0)
    for j, a in enumerate(word):
        height += a
        result += Fraction(3**j, 2**height)
    return result


def modular(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def certificates():
    records = []
    count = 0
    for m in (2, 4, 8, 16):
        words = [tuple(3 if j == position else 2 for j in range(m))
                 for position in range(m)]
        values = [real_offset(word) for word in words]
        differences = [values[j + 1] - values[j] for j in range(m - 1)]
        for j, delta in enumerate(differences):
            require(delta == Fraction(3**j, 2**(2*j + 3)), "adjacent defect difference")
        coefficients = [(-1)**j * math.comb(m - 2, j) for j in range(m - 1)]
        scalar = sum(c * d for c, d in zip(coefficients, differences))
        require(scalar == Fraction(1, 2**(2*m - 1)), "unit finite-difference identity")
        square_sum = sum(c*c for c in coefficients)
        require(square_sum == math.comb(2*m - 4, m - 2), "binomial square identity")
        event_mass = Fraction(m, 2**(2*m + 1))
        gain = event_mass / (m*m*square_sum)
        require(gain == Fraction(1, 2**(2*m+1)*m*math.comb(2*m-4,m-2)),
                "original-law observation coefficient")
        for k in (m, m + 2):
            modulus = 3**k
            residues = [modular(value, modulus) for value in values]
            for xi in (1, 2, 4, 5, 16, 2**k):
                z = sum(cmath.exp(-2j * math.pi * ((xi*r) % modulus) / modulus)
                        for r in residues) / m
                phase = cmath.exp(-2j * math.pi * ((xi*modular(scalar, modulus)) % modulus)
                                  / modulus)
                require(1 - abs(z)**2 + 1e-12 >= abs(1 - phase)**2/(m*m*square_sum),
                        "floating observation diagnostic")
                count += 1
        records.append({"leaves": m, "event_mass": str(event_mass),
                        "finite_difference": str(scalar), "coefficient": str(gain),
                        "binomial_square_sum": square_sum})
    return {"exact_families": records, "floating_checks": count,
                      "scope": "Exact algebra and weights; finite complex diagnostics only."}
