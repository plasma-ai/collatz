"""Exact word polynomials, resultants and coefficient interpolation."""

from fractions import Fraction
from functools import reduce
from itertools import combinations
from math import gcd

import sympy as sp

X = sp.Symbol('X')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def prefixes(word):
    out = [0]
    for exponent in word:
        out.append(out[-1] + exponent)
    return out


def numerator(word, multiplier=3):
    return sum(
        multiplier ** (len(word) - 1 - j) * Fraction(2) ** total
        for j, total in enumerate(prefixes(word)[:-1])
    )


def source(word, multiplier=3, forcing=1):
    denominator = 2 ** sum(word) - multiplier ** len(word)
    require(denominator != 0, 'zero closure denominator')
    values = [forcing * numerator(word, multiplier) / denominator]
    for exponent in word[:-1]:
        values.append((multiplier * values[-1] + forcing) / Fraction(2) ** exponent)
    require(
        multiplier * values[-1] + forcing == Fraction(2) ** word[-1] * values[0],
        'literal closure',
    )
    return denominator, values


def primitive(word):
    return all(word[j:] + word[:j] != word for j in range(1, len(word)))


def phase_polynomials(word, forcing=1):
    out = []
    for j in range(len(word)):
        rotated = word[j:] + word[:j]
        out.append(sp.Poly.from_list(
            [forcing * 2**s for s in prefixes(rotated)[:-1]], X, domain=sp.ZZ,
        ))
    return out


def oddpart(value):
    value = abs(int(value))
    require(value != 0, 'odd part of zero')
    return value // (value & -value)


def valuation(value, prime):
    value = abs(int(value))
    require(value != 0, 'valuation of zero')
    out = 0
    while value % prime == 0:
        value //= prime
        out += 1
    return out


def cyclic_data(word, multiplier=3, forcing=1):
    k, total = len(word), sum(word)
    denominator, values = source(word, multiplier, forcing)
    polynomials = phase_polynomials(word, forcing)
    original = sp.Poly(X**k - 2**total, X)
    added = sp.Poly(X ** (k + 1) - multiplier * 2**total, X)
    norms = []
    for j, polynomial in enumerate(polynomials):
        require(
            2**word[j] * polynomials[(j + 1) % k]
            == sp.Poly(X, X) * polynomial - forcing * original,
            'cyclic affine polynomial transport',
        )
        require(polynomial.eval(multiplier) == denominator * values[j], 'phase value')
        norms.append(oddpart(sp.resultant(added, polynomial)))
    common = reduce(gcd, norms, 0)
    actual = gcd(denominator, int(forcing * numerator(word, multiplier)))
    require(common % actual == 0, 'actual closure divisor divides every norm')
    return denominator, values, polynomials, norms, common


def interpolate(values):
    """Newton differences in the binomial basis, converted exactly to powers."""
    degree = len(values) - 1
    differences = list(values)
    basis = [Fraction(1)]
    coefficients = [Fraction(0)] * (degree + 1)
    for j in range(degree + 1):
        for i, value in enumerate(basis):
            coefficients[i] += differences[0] * value
        differences = [b - a for a, b in zip(differences, differences[1:])]
        updated = [Fraction(0)] * (len(basis) + 1)
        for i, value in enumerate(basis):
            updated[i] -= j * value / (j + 1)
            updated[i + 1] += value / (j + 1)
        basis = updated
    require(all(value.denominator == 1 for value in coefficients), 'integral pencil')
    result = [int(value) for value in coefficients]
    for point, value in enumerate(values):
        require(evaluate(result, point) == value, 'interpolation point')
    return result


def evaluate(coefficients, point):
    return sum(value * point**j for j, value in enumerate(coefficients))


def pencil(anchor, polynomial, direction):
    # A monic anchor defines the norm in Z[X]/(anchor); use its canonical
    # representatives throughout, including when the original degree is larger.
    require(anchor.LC() == 1, 'monic norm anchor')
    polynomial = polynomial.rem(anchor)
    direction = direction.rem(anchor)
    degree = anchor.degree()
    coefficients = interpolate([
        int(sp.resultant(anchor, polynomial + point * direction))
        for point in range(degree + 1)
    ])
    for point in (-1, degree + 2):
        require(
            evaluate(coefficients, point)
            == int(sp.resultant(anchor, polynomial + point * direction)),
            'extra interpolation point',
        )
    return coefficients


def consecutive_pencils(word):
    k, total = len(word), sum(word)
    polynomial = phase_polynomials(word)[0]
    direction = sp.Poly(X - 3, X)
    return [pencil(sp.Poly(X ** (k + extra) - 3**extra * 2**total, X),
                   polynomial, direction) for extra in (0, 1)]


def content(coefficients):
    return reduce(gcd, coefficients, 0)


def discrepancy(word):
    k, total = len(word), sum(word)
    delta = [k * s - total * j for j, s in enumerate(prefixes(word)[:-1])]
    return sp.Poly(sum(X ** (value - min(delta)) for value in delta), X)


def neutral_norms(word):
    h = discrepancy(word)
    return [abs(int(sp.resultant(sp.Poly(X**degree - base, X), h)))
            for degree, base in ((len(word), 2), (sum(word), 3))]


def compositions(total, parts):
    for cuts in combinations(range(1, total), parts - 1):
        points = (0, *cuts, total)
        yield tuple(points[j + 1] - points[j] for j in range(parts))


def finite_words(maximum):
    for k in range(3, maximum + 1):
        least = (3**k).bit_length()
        for total in range(least, min(least + 2, 2 * k)):
            for word in compositions(total, k):
                if any(word[j:] + word[:j] <= word for j in range(1, k)):
                    continue
                denominator, values = source(word)
                if denominator > 0 and min(values) > 1:
                    yield list(word)


def multiplication_matrix(k, g, u, terms):
    matrix = sp.zeros(k * g)
    for z_degree in range(g):
        for t_degree in range(k):
            column = z_degree * k + t_degree
            for coefficient, t_power, z_power in terms:
                quotient, remainder = divmod(t_degree + t_power, k)
                row = ((z_degree + z_power - u * quotient) % g) * k + remainder
                matrix[row, column] += coefficient * 2**quotient
    return matrix
