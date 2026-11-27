"""Exact projected-polynomial and value-coset arithmetic.

The driver supplies finite domains. No asymptotic assertion or search for an
integer realizer is made here. HNF transformations and lattice containment are
checked before the returned coset witness is used.
"""

from __future__ import annotations

import random
from collections.abc import Callable, Iterable
from fractions import Fraction
from itertools import combinations
from math import gcd

import projected_minors as original
from flint import fmpq, fmpq_mat, fmpz_mat

from tools import Checker

Noise = Callable[[int], int]
Projection = tuple[int, tuple[int, ...], list[int]]


def require(checker: Checker, label: str, condition: bool) -> None:
    """Record a check and stop dependent work if it fails, including under -O."""
    if not checker.check(label, condition):
        raise ArithmeticError(label)


def noise_function(name: str) -> Noise:
    """Thue bits, or a fully specified pseudorandom binary tape, with bit zero 0."""
    if name == 'thue':
        return lambda m: m.bit_count() % 2
    rng = random.Random(int(name.removeprefix('rand')))
    cache = [0]

    def bit(m: int) -> int:
        while len(cache) <= m:
            cache.append(rng.randint(0, 1))
        return cache[m]

    return bit


def recent_matrix(
    n: int, a: int, eta: int, noise: Noise, recent: int
) -> list[list[Fraction]]:
    """Retain exactly the last 'recent' carry terms in each constant B_m."""
    q = Fraction(a, 2)
    values = [Fraction(0)]
    for m in range(1, 4 * (n - 1) + 1):
        total, factor = Fraction(0), Fraction(1)
        for k in range(m, max(0, m - recent), -1):
            total -= eta * factor * q ** noise(k) / 2
            if k >= 2:
                factor *= q ** (noise(k) + 1 + (k + 1) // 3) / 2
        values.append(total)
    rows = [1 + (i + 2) // 3 for i in range(n)]
    maximum, last = max(rows), n - 1
    return [
        [values[i + 3 * j] for j in range(n)] + [eta * q ** (maximum - rows[i])]
        for i in range(n)
    ] + [[q ** (last - j) for j in range(n)] + [q ** (maximum + last)]]


def left_kernel(checker: Checker, tail: list[list[Fraction]]) -> list[list[Fraction]]:
    """Return and check a rational left-kernel basis using exact RREF."""
    matrix = fmpq_mat(
        [[fmpq(x.numerator, x.denominator) for x in col] for col in zip(*tail)]
    )
    reduced, rank = matrix.rref()
    columns = matrix.ncols()
    pivots = [next(j for j in range(columns) if reduced[i, j]) for i in range(rank)]
    result = []
    for j in range(columns):
        if j in pivots:
            continue
        vector = [Fraction(0)] * columns
        vector[j] = Fraction(1)
        for i, pivot in enumerate(pivots):
            entry = reduced[i, j]
            vector[pivot] = -Fraction(int(entry.p), int(entry.q))
        result.append(vector)
    require(
        checker,
        'exact rational tail annihilation',
        all(
            sum(v[i] * tail[i][j] for i in range(columns)) == 0
            for v in result
            for j in range(matrix.nrows())
        ),
    )
    return result


def evaluate(coefficients: list[int], bank: int, modulus: int) -> int:
    """Evaluate an integer polynomial modulo a specified integer modulus."""
    value = 0
    for coefficient in reversed(coefficients):
        value = (value * bank + coefficient) % modulus
    return value


def column_sets(n: int, h: int, family: str) -> Iterable[tuple[int, ...]]:
    """Return the specified complete, exchange, sliding or first-column family."""
    first = tuple(range(h, 2 * h))
    if family == 'first':
        return [first]
    if family == 'all':
        return combinations(range(h, n), h)
    if family == 'exchange':
        return [first] + [
            tuple(sorted((set(first) - {i}) | {j}))
            for i in first
            for j in range(2 * h, n)
        ]
    if family == 'sliding':
        return [tuple(range(j, j + h)) for j in range(h, n - h + 1)]
    raise ValueError(family)


def projections(
    checker: Checker,
    n: int,
    noise: Noise,
    *,
    a: int = 3,
    eta: int = 1,
    recent: int = 1,
    family: str = 'all',
) -> tuple[int, int, int, list[Projection]]:
    """Rebuild every selected primitive minor and certify its finite bank value."""
    h = (n + 2) // 3
    slopes, constants, leading = original.affine_matrices(n, a, eta, noise)
    retained = recent_matrix(n, a, eta, noise, recent)
    if recent == 1:
        require(
            checker, 'one carry is the original leading matrix', retained == leading
        )
    if recent >= 4 * (n - 1):
        require(
            checker, 'all carries are the full constant matrix', retained == constants
        )
    kernel = left_kernel(checker, [row[h:] for row in retained])
    require(checker, 'specified tail has full column rank', len(kernel) == h)
    projected = [
        [
            [sum(kernel[i][k] * matrix[k][j] for k in range(n + 1)) for j in range(n)]
            for i in range(h)
        ]
        for matrix in (slopes, constants)
    ]
    precision = n**3 + 512
    bank = original.compatible_bank(a, eta, precision, noise)
    modulus = 1 << precision
    records = []
    for columns in column_sets(n, h, family):
        coefficients, rational = original.polynomial(
            [original.determinant(*projected, columns, x) for x in range(h + 1)]
        )
        require(checker, 'nonzero polynomial minor', bool(coefficients))
        require(
            checker,
            'independent interpolation point',
            rational(h + 1) == original.determinant(*projected, columns, h + 1),
        )
        require(checker, 'complete coefficient gcd removed', gcd(*coefficients) == 1)
        value = evaluate(coefficients, bank, modulus)
        require(checker, 'finite bank valuation below precision', value != 0)
        valuation = (value & -value).bit_length() - 1
        coefficients += [0] * (h + 1 - len(coefficients))
        records.append((valuation, columns, coefficients))
    return h, bank, precision, records


def nearest_plane(target: list[int], basis: list[list[int]]) -> list[int]:
    """An exact integer coset reduction, with no shortest-vector claim."""
    stars, norms = [], []
    for row in basis:
        v = [Fraction(x) for x in row]
        for star, norm in zip(stars, norms):
            multiplier = sum(x * y for x, y in zip(v, star)) / norm
            v = [x - multiplier * y for x, y in zip(v, star)]
        stars.append(v)
        norms.append(sum(x * x for x in v))
    result = target[:]
    for row, star, norm in reversed(list(zip(basis, stars, norms))):
        multiplier = round(sum(x * y for x, y in zip(result, star)) / norm)
        result = [x - multiplier * y for x, y in zip(result, row)]
    return result


def rounded_coordinates(target: list[int], basis: list[list[int]]) -> list[int]:
    """An explicit representative within half the sum of the basis 1-norms."""
    coordinates = fmpq_mat([target]) * fmpq_mat(basis).inv()
    integers = [round(Fraction(int(x.p), int(x.q))) for x in coordinates.entries()]
    return [
        target[j] - sum(integers[i] * basis[i][j] for i in range(len(basis)))
        for j in range(len(target))
    ]


def value_coset(
    checker: Checker, bank: int, precision: int, records: list[Projection], a: int = 3
) -> dict[str, int | bool | tuple[int, ...] | list[str]]:
    """Construct the FULL kernel of the least-value character and reduce its coset."""
    anchor = min(records, key=lambda r: r[0])
    exponent, columns, target = anchor
    size = len(target)
    character_modulus = 1 << (exponent + 1)
    generators = [[2 * c for c in target]]
    for _, _, polynomial in records:
        character = evaluate(polynomial, bank, character_modulus) >> exponent
        generators.append([x - character * y for x, y in zip(polynomial, target)])
    matrix = fmpz_mat(generators)
    hermite, transform = matrix.hnf(transform=True)
    require(checker, 'HNF transformation membership', hermite == transform * matrix)
    basis = [
        [int(hermite[i, j]) for j in range(size)]
        for i in range(hermite.nrows())
        if any(hermite[i, j] for j in range(size))
    ]
    require(checker, 'full coefficient rank', len(basis) == size)
    containment = fmpq_mat(matrix) * fmpq_mat(basis).inv()
    require(
        checker,
        'HNF contains every input generator',
        all(x.q == 1 for x in containment.entries()),
    )
    basis_matrix = fmpz_mat(basis)
    determinant = abs(int(basis_matrix.det()))
    ambient = fmpz_mat([row[2] for row in records]).hnf()
    ambient_basis = fmpz_mat(
        [[int(ambient[i, j]) for j in range(size)] for i in range(size)]
    )
    require(
        checker,
        'value kernel has index two',
        determinant == 2 * abs(int(ambient_basis.det())),
    )
    reduced, change = basis_matrix.lll(transform=True)
    require(
        checker,
        'LLL lattice identity',
        reduced == change * basis_matrix and abs(change.det()) == 1,
    )
    short = [[int(reduced[i, j]) for j in range(size)] for i in range(size)]
    require(
        checker,
        'every reduced row has zero value character',
        all(evaluate(row, bank, character_modulus) == 0 for row in short),
    )
    twice_radius = sum(sum(abs(c) for c in row) for row in short)
    rounded = rounded_coordinates(target, short)
    require(
        checker,
        'explicit fundamental-parallelepiped norm bound',
        2 * sum(abs(c) for c in rounded) <= twice_radius,
    )
    # Full coefficient rank also permits a translate into the positive cone.
    center = (twice_radius + 1) // 2
    cone_residual = rounded_coordinates([c - center for c in target], short)
    cone = [c + center for c in cone_residual]
    require(
        checker,
        'positive-cone translate and norm bound',
        all(c >= 0 for c in cone) and 2 * sum(cone) <= 2 * size * center + twice_radius,
    )
    require(
        checker,
        'positive-cone polynomial retains exact value character',
        evaluate(cone, bank, character_modulus) == 1 << exponent,
    )
    cone_coordinates = (
        fmpq_mat([[x - y for x, y in zip(cone, target)]]) * fmpq_mat(basis).inv()
    )
    require(
        checker,
        'positive-cone polynomial belongs to the exact coset',
        all(x.q == 1 for x in cone_coordinates.entries()),
    )
    cone_content = gcd(*cone)
    cone_primitive = [c // cone_content for c in cone]
    cone_value = evaluate(cone_primitive, bank, 1 << precision)
    require(checker, 'positive-cone primitive value is finite', cone_value != 0)
    cone_valuation = (cone_value & -cone_value).bit_length() - 1
    require(
        checker,
        'positive-cone primitive valuation accounts for full content',
        cone_valuation == exponent - ((cone_content & -cone_content).bit_length() - 1),
    )
    cone_norm = sum(cone_primitive)
    candidates = [rounded, nearest_plane(target, short)]
    result = min(candidates, key=lambda row: sum(abs(c) for c in row))
    require(
        checker,
        'nonzero value character retained',
        evaluate(result, bank, character_modulus) == 1 << exponent,
    )
    # The exact membership check is stronger than a modular character check.
    coset_coordinates = (
        fmpq_mat([[x - y for x, y in zip(result, target)]]) * fmpq_mat(basis).inv()
    )
    require(
        checker,
        'selected polynomial lies in the required coset',
        all(x.q == 1 for x in coset_coordinates.entries()),
    )
    content = gcd(*result)
    primitive = [c // content for c in result]
    value = evaluate(primitive, bank, 1 << precision)
    require(checker, 'primitive value remains finite', value != 0)
    valuation = (value & -value).bit_length() - 1
    content_v2 = (content & -content).bit_length() - 1
    require(
        checker,
        'primitive valuation accounts for full content',
        valuation == exponent - content_v2,
    )
    norm = sum(abs(c) for c in primitive)
    index_v2 = (determinant & -determinant).bit_length() - 1
    residual, index_va = determinant >> index_v2, 0
    while residual % a == 0:
        residual //= a
        index_va += 1
    return {
        'anchor_columns': columns,
        'anchor_value': exponent,
        'degree': max(i for i, c in enumerate(primitive) if c),
        'value': valuation,
        'norm_bits': norm.bit_length(),
        'margin_lower': valuation - norm.bit_length(),
        'cover_margin_lower': exponent + 1 - twice_radius.bit_length(),
        'positive_margin': (1 << valuation) > norm,
        'positive_cover_margin': (1 << (exponent + 1)) > twice_radius,
        'cone_value': cone_valuation,
        'cone_norm_bits': cone_norm.bit_length(),
        'cone_margin_lower': cone_valuation - cone_norm.bit_length(),
        'cone_positive_margin': (1 << cone_valuation) > cone_norm,
        'cone_coefficients': [str(c) for c in cone_primitive],
        'index_v2': index_v2,
        'index_va': index_va,
        'away_index_bits': residual.bit_length(),
        'coefficients': [str(c) for c in primitive],
    }
