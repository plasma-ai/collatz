"""A fully saturated two-direction image in the one original TM source."""

from __future__ import annotations

import itertools
import math

import dyadic
import source_auxiliary as sa
from flint import fmpz_mat

sh = dyadic.sh
require = dyadic.require


def bezout(a: int, b: int) -> tuple[int, int, int]:
    """Return a nonnegative gcd and exact Bezout coefficients."""
    old_r, r, old_s, s, old_t, t = a, b, 1, 0, 0, 1
    while r:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
    sign = 1 if old_r >= 0 else -1
    return sign * old_r, sign * old_s, sign * old_t


def minor_gcd(rows: list[list[int]]) -> int:
    """Return the gcd of all maximal minors of a rank-two plane."""
    return math.gcd(
        *(
            rows[0][i] * rows[1][j] - rows[0][j] * rows[1][i]
            for i, j in ((0, 1), (0, 2), (1, 2))
        )
    )


def gauss(first: list[int], second: list[int]) -> tuple[list[int], list[int]]:
    """Reduce a two-dimensional Euclidean lattice with exact quotients."""
    while True:
        first_norm = sum(x * x for x in first)
        second_norm = sum(x * x for x in second)
        if first_norm > second_norm:
            first, second = second, first
            first_norm = second_norm
        quotient = int(  # noqa: RUF046 -- python-flint round returns fmpz.
            round(sh.Q(sum(x * y for x, y in zip(first, second)), first_norm))
        )
        if not quotient:
            return first, second
        second = [y - quotient * x for x, y in zip(first, second)]


def certificate() -> dict[str, object]:
    """Reconstruct the lost contact, saturated plane and one guarded witness."""
    columns = [(i, j) for i in range(3) for j in range(3)]
    terms = sa.terms(22)
    constant = terms[0]
    terms[0] = sh.Q(0)
    source_series = sh.Poly(terms)
    powers = [sh.Poly([1]), source_series, (source_series * source_series).truncate(22)]
    rows = [
        [powers[i][n - j] if n >= j else sh.Q(0) for i, j in columns] for n in range(8)
    ]
    rank, kernel = sa.nullspace(rows[:7])
    rank8, kernel8 = sa.nullspace(rows)
    require(
        (rank, len(kernel), rank8, len(kernel8)) == (7, 2, 8, 1),
        'one contact buys a second free direction',
    )
    require(
        any(sum(a * b for a, b in zip(rows[7], vector)) for vector in kernel),
        'eighth cancellation is not imposed',
    )
    scale = 16 * sh.csk.C7
    original = []
    for vector in kernel:
        polynomial = sh.Poly(
            [
                sum(vector[k] for k, (i, _) in enumerate(columns) if i == e)
                for e in range(3)
            ]
        )
        original.append(
            polynomial(sh.Poly([-sh.Q(35) / scale - constant, -sh.Q(27) / scale]))
        )
    normal = [
        original[0][1] * original[1][2] - original[0][2] * original[1][1],
        original[0][2] * original[1][0] - original[0][0] * original[1][2],
        original[0][0] * original[1][1] - original[0][1] * original[1][0],
    ]
    denominator = math.lcm(*(int(x.q) for x in normal))
    normal_integer = [int(x * denominator) for x in normal]
    content = math.gcd(*normal_integer)
    require(content != 0, 'rank-two original image')
    a, b, c = [x // content for x in normal_integer]
    g, u, v = bezout(a, b)
    require(
        a * u + b * v == g and math.gcd(g, c) == 1,
        'primitive normal and Bezout identity',
    )
    basis = [[b // g, -a // g, 0], [-c * u, -c * v, g]] if g else [[1, 0, 0], [0, 1, 0]]
    reduced = fmpz_mat(basis).lll()
    basis = [[int(reduced[i, j]) for j in range(3)] for i in range(2)]
    require(minor_gcd(basis) == 1, 'full integer saturation')
    require(
        all(a * x + b * y + c * z == 0 for x, y, z in basis),
        'saturated basis lies in original plane',
    )

    # A rational nullspace twice does not promise the same integer lattice.
    den = math.lcm(*(int(p[i].q) for p in original for i in range(3)))
    matrix = fmpz_mat([[int(p[i] * den) for i in range(3)] for p in original])
    complement = matrix.nullspace()[0]
    complement_rows = [
        [int(complement[i, j]) for i in range(3)]
        for j in range(complement.ncols())
        if any(complement[i, j] for i in range(3))
    ]
    double = fmpz_mat(complement_rows).nullspace()[0]
    double_rows = [
        [int(double[i, j]) for i in range(3)]
        for j in range(double.ncols())
        if any(double[i, j] for i in range(3))
    ]
    old_index = minor_gcd(double_rows)
    require(old_index > 1, 'double rational nullspace is not saturated in this example')

    bits, target = 4096, 1199
    modulus = 1 << bits
    source = sh.source(bits, 'tm')
    values = [sh.evalmod(sh.Poly(row), source, modulus) for row in basis]
    require(all(values), 'basis source values resolved')
    valuations = [sh.valuation(value, 2) for value in values]
    if valuations[0] > valuations[1]:
        basis.reverse()
        values.reverse()
        valuations.reverse()
    if valuations[0] < target:
        congruence = 1 << (target - valuations[0])
        shift = (
            -(values[1] >> valuations[0])
            * pow(values[0] >> valuations[0], -1, congruence)
        ) % congruence
        first = [congruence * x for x in basis[0]]
        second = [shift * x + y for x, y in zip(*basis)]
    else:
        first, second = basis
    first, second = gauss(first, second)
    candidates = []
    for i, j in itertools.product(range(-3, 4), repeat=2):
        if not (i or j):
            continue
        coefficients = [i * x + j * y for x, y in zip(first, second)]
        gcd = math.gcd(*coefficients)
        coefficients = [x // gcd for x in coefficients]
        if coefficients[-1] < 0:
            coefficients = [-x for x in coefficients]
        degree = max(k for k, x in enumerate(coefficients) if x)
        if degree == 0:
            continue
        value = sh.evalmod(sh.Poly(coefficients), source, modulus)
        require(value != 0, 'finite candidate source value resolved')
        height = sh.valuation(value, 2)
        norm = sum(abs(x) for x in coefficients)
        candidates.append(
            ((height - math.log2(norm)) / degree, height, norm, coefficients)
        )
    gain, height, norm, coefficients = max(candidates)
    polynomial = sh.Poly(coefficients)
    require(math.gcd(*coefficients) == 1, 'full witness coefficient gcd')
    require(
        a * coefficients[0] + b * coefficients[1] + c * coefficients[2] == 0,
        'witness remains in the one-source image',
    )
    require(
        sa.integer_root_obstruction(polynomial) == 3,
        'no integer root by modulo-three guard',
    )
    for precision in (8192, 8449):
        value = sh.evalmod(polynomial, sh.source(precision, 'tm'), 1 << precision)
        require(
            value and sh.valuation(value, 2) == height,
            'independent ordinary-word witness precision',
        )
    require(height == 1203 and norm < (1 << height), 'retained positive finite witness')
    return {
        'formal_contact': 7,
        'one_direction_contact': 8,
        'image_rank': 2,
        'primitive_normal': [str(a), str(b), str(c)],
        'saturated_basis': [[str(x) for x in row] for row in basis],
        'unsaturated_index': str(old_index),
        'unsaturated_index_bits': old_index.bit_length(),
        'target_order': target,
        'H': height,
        'norm_bits': math.log2(norm),
        'gain_per_degree': gain,
        'guard_prime': 3,
        'coefficients': [str(x) for x in coefficients],
    }
