"""Full homogeneous profiles, a minimum-class lift and a derivative counterexample.

Finite exact checks only. Inputs resolve inside the evidence tree; no writes.
The full suite takes about two minutes with one thread and under 4 GiB.
Quick mode omits only the four h=12 coefficient matrices.
"""

from __future__ import annotations

import gzip
import json
from functools import cache
from math import gcd
from pathlib import Path

from flint import arb, arb_mat, ctx, fmpq_poly, fmpz_mat, nmod_mat

from tools import Checker

from . import scalar_deformation as S
from .integral_selection_checks import check_minors, coefficient_row_count
from .polynomial_parameter import WEIGHTS
from .real_selection_checks import polynomials
from .scalar_common import bank, vp_int

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
PRIME = 1000000007


def need(condition: bool, message: str) -> None:
    """Keep every mathematical guard active under optimized Python."""
    if not condition:
        raise ValueError(message)


def constant(row: list[int], degree: int) -> int:
    """Evaluate the unscaled integral scalar constant functional."""
    return sum(
        weight * row[(20 * j + e) * (degree + 1)]
        for j in range(4)
        for e, weight in WEIGHTS.items()
    )


@cache
def full_basis() -> tuple[fmpz_mat, list[list[int]], list[int], list[list[fmpq_poly]]]:
    """Check the retained complete primitive basis and every source identity."""
    with gzip.open(
        ASSETS / 'flat_lattice/full_flat_h6_d15_g36.json.gz', 'rt'
    ) as stream:
        data = json.load(stream)
    need(
        (data['h'], data['a'], data['d'], data['gap']) == (6, 3, 15, 36),
        'complete retained flat domain',
    )
    rows = [[int(value, 16) for value in row] for row in data['rows']]
    base = fmpz_mat(rows)
    need((base.nrows(), base.ncols()) == (103, 1280), 'full flat dimensions')
    records = json.loads((ASSETS / 'flat_lattice/primitive_minors.json').read_text())[
        'records'
    ]
    check_minors(base, records)
    cs, outs = S.columns(6, 3)
    pairs, constants = [], []
    for row in rows:
        _, pair = polynomials(row, 15, cs, outs)
        value = constant(row, 15)
        need(
            pair[0][0] == value and all(not pair[0][k] for k in range(1, 36)),
            'all complete flat source identities',
        )
        pairs.append(pair)
        constants.append(value)
    need(gcd(*constants) == 10 * 3**18, 'full unscaled constant ideal')
    return base, rows, constants, pairs


def shifted_rows(rows: list[list[int]], degree: int, top: int) -> list[list[int]]:
    """Shift each full coefficient row without changing its input norm."""
    width = len(rows[0]) // (degree + 1)
    return [
        [
            row[j * (degree + 1) + k - shift] if shift <= k <= shift + degree else 0
            for j in range(width)
            for k in range(degree + top + 1)
        ]
        for shift in range(top + 1)
        for row in rows
    ]


def coefficient_matrix(
    cs: list[list[fmpq_poly]], outs: list[list[fmpq_poly]], degree: int, gap: int
) -> tuple[nmod_mat, int]:
    """Construct all nonzero descent and homogeneous scalar-jet rows."""
    source, _ = S.blocks(cs, degree, PRIME)
    rows = [
        [int(source[i, j]) for j in range(source.ncols())]
        for i in range(source.nrows())
        if any(source[i, j] for j in range(source.ncols()))
    ]
    source_count = coefficient_row_count(cs, degree)
    need(len(rows) == source_count, 'exact nonzero source-row count')
    for k in range(gap):
        row = [
            S.modq(out[0][k - shift], PRIME) if 0 <= k - shift < len(out[0]) else 0
            for out in outs
            for shift in range(degree + 1)
        ]
        if any(row):
            rows.append(row)
    return nmod_mat(rows, PRIME), source_count


def profiles(checker: Checker, quick: bool) -> None:
    """Certify the finite rational dimensions and complete shifted spans."""
    _, rows, constants, pairs = full_basis()
    cs, outs = S.columns(6, 3)
    need(
        nmod_mat(
            [[S.modq(col[e][0], PRIME) for col in cs] for e in range(5)], PRIME
        ).rank()
        == 5,
        'independent constant projection constraints',
    )
    need(constants[0] % PRIME != 0, 'homogeneous elimination pivot')
    inverse = pow(constants[0] % PRIME, -1, PRIME)
    homogeneous = [
        [
            (value - (constants[i] * inverse % PRIME) * pivot) % PRIME
            for value, pivot in zip(rows[i], rows[0])
        ]
        for i in range(1, 103)
    ]
    need(nmod_mat(homogeneous, PRIME).rank() == 102, 'full homogeneous span')
    need(
        pairs[0][0].left_shift(1)[1] == constants[0] != 0,
        'actual nonzero flat output is not closed under shifting',
    )
    for degree, dimension in ((13, 0), (14, 33)):
        matrix, _ = coefficient_matrix(cs, outs, degree, 36)
        rank = matrix.rank()
        need(rank == min(matrix.nrows(), matrix.ncols()), 'exact boundary rank')
        need(matrix.ncols() - rank == dimension, 'homogeneous boundary dimension')
    for degree, expected_shift, expected_full in (
        (15, 102, 102),
        (16, 171, 171),
        (17, 240, 240),
        (18, 309, 309),
        (19, 378, 384),
        (21, 516, 534),
    ):
        matrix, _ = coefficient_matrix(cs, outs, degree, 36)
        rank = matrix.rank()
        need(rank == matrix.nrows(), 'full row rank certifies rational upper bound')
        need(matrix.ncols() - rank == expected_full, 'full homogeneous dimension')
        shifted = shifted_rows(homogeneous, 15, degree - 15)
        need(
            nmod_mat(shifted, PRIME).rank() == expected_shift,
            'shifted homogeneous rank',
        )
        checker.check(
            f'h=6,d={degree}: exact full and shifted homogeneous dimensions', True
        )
    need(
        [
            sum(
                max(0, d - mu + 1) * count
                for mu, count in ((14, 33), (15, 36), (19, 6))
            )
            for d in (13, 14, 15, 16, 17, 18, 19, 21)
        ]
        == [0, 33, 102, 171, 240, 309, 384, 534],
        'h6 predictable-degree profile',
    )
    if quick:
        return
    cs, outs = S.columns(12, 3)
    for degree, ncols, nrows, expected_rank in (
        (38, 4680, 4773, 4680),
        (39, 4800, 4784, 4784),
        (40, 4920, 4789, 4789),
        (41, 5040, 4794, 4794),
    ):
        matrix, _ = coefficient_matrix(cs, outs, degree, 144)
        need(
            (matrix.nrows(), matrix.ncols()) == (nrows, ncols), 'full h12 matrix domain'
        )
        need(
            matrix.rank() == expected_rank == min(nrows, ncols),
            'exact h12 rational rank',
        )
        checker.check(f'h=12,d={degree}: complete homogeneous coefficient rank', True)
        del matrix
    need(
        [16 * max(0, d - 38) + 99 * max(0, d - 39) for d in (38, 39, 40, 41)]
        == [0, 16, 131, 246],
        'h12 predictable-degree profile',
    )


def covering(checker: Checker) -> None:
    """Check the complete homogeneous covering and retained minimum-class input."""
    base, _, constants, _ = full_basis()
    column = fmpz_mat([[value] for value in constants])
    hh, transform = column.hnf(transform=True)
    need(
        transform * column == hh and abs(int(transform.det())) == 1,
        'unimodular constant split',
    )
    k = 10 * 3**18
    need(
        int(hh[0, 0]) == k and all(not hh[i, 0] for i in range(1, 103)),
        'full constant axis',
    )
    coeff = fmpz_mat([[transform[i, j] for j in range(103)] for i in range(1, 103)])
    reduced, unimodular = coeff.lll(transform=True, delta=0.75)
    need(
        reduced == unimodular * coeff and abs(int(unimodular.det())) == 1,
        'homogeneous integer basis preserved',
    )
    need(reduced * column == fmpz_mat(102, 1), 'all homogeneous constants vanish')
    homogeneous = reduced * base
    gram = homogeneous * homogeneous.transpose()
    largest_square = max(int(gram[i, i]) for i in range(102))
    need(
        max(sum(abs(int(homogeneous[i, j])) for j in range(1280)) for i in range(102))
        < 2**192,
        'complete original coefficient one-norm',
    )
    need(largest_square < 2**374, 'homogeneous generator norm')
    need(51**2 * largest_square < 2**386, 'degree15 covering upper bound')
    need(309**2 * largest_square < 4 * 2**388, 'degree18 shift covering upper bound')
    old_precision = ctx.prec
    try:
        ctx.prec = 4096
        gram = base * base.transpose()
        vv = arb_mat(column)
        projection = (vv.transpose() * arb_mat(gram).inv() * vv)[0, 0]
        need(projection > 0, 'positive certified real projection')
        x_square = 1 / projection
        need(arb(2) ** 4 < x_square < arb(2) ** 6, 'real unit layer norm enclosure')
        need(
            arb(2) ** 68 < k * k * x_square < arb(2) ** 70,
            'paid minimum layer distance',
        )
    finally:
        ctx.prec = old_precision
    checker.check('complete homogeneous integral covering and paid real layer', True)

    data = json.loads((ASSETS / 'covering/minimum_class_h6_d15_g36.json').read_text())
    need(
        (data['h'], data['a'], data['d'], data['gap']) == (6, 3, 15, 36),
        'minimum-class witness domain',
    )
    need(len(data['rows']) == 1, 'one complete minimum-class input')
    row = [int(value, 16) for value in data['rows'][0]]
    cs, outs = S.columns(6, 3)
    _, (ff, gg) = polynomials(row, 15, cs, outs)
    need(
        ff[0] == k and all(not ff[j] for j in range(1, 36)),
        'minimum class and exact gap',
    )
    need(sum(map(abs, row)) < 2**192, 'minimum-class input price')
    need(sum(value * value for value in row) < 2**374, 'minimum-class Euclidean price')
    tail = sum(abs(ff[j]) for j in range(36, len(ff)))
    need(tail >= abs(ff[0]), 'minimum-class tail dominance fails')
    normalizer = 2 * 3**508
    f, g = normalizer * ff(1), normalizer * gg(1)
    need(f.q == g.q == 1, 'entire original normalization')
    f, g = int(f), int(g)
    content = gcd(f, g)
    need(content > 0, 'nonzero complete scalar pair')
    f, g = f // content, g // content
    residue = (f * bank(3, 1, 10, 4096) - g) % (1 << 4096)
    need(residue != 0 and vp_int(residue, 2) == 816, 'exact primitive bank valuation')
    need((abs(f) + abs(g)).bit_length() == 966, 'complete primitive pair height')
    checker.check('minimum constant class: H<2^192 and primitive margin minus150', True)


def derivative_counterexample(checker: Checker) -> None:
    """Reconstruct the actual-source precision failure for both offset signs."""
    _, rows, constants, pairs = full_basis()
    c0, c1 = constants[:2]
    u = fmpq_poly([0, 1])
    row = []
    for j in range(80):
        first = fmpq_poly(rows[0][16 * j : 16 * (j + 1)])
        second = fmpq_poly(rows[1][16 * j : 16 * (j + 1)])
        poly = c1 * u * first - c0 * second
        need(all(value.q == 1 for value in poly), 'integer low-block input')
        row.extend(int(poly[k]) for k in range(17))
    cs, outs = S.columns(6, 3)
    _, (ff, gg) = polynomials(row, 16, cs, outs)
    need(
        ff == c1 * u * pairs[0][0] - c0 * pairs[1][0],
        'actual scalar low-block identity',
    )
    need(
        gg == c1 * u * pairs[0][1] - c0 * pairs[1][1],
        'actual numerator low-block identity',
    )
    low = c0 * c1 * (u - 1)
    need(all(not (ff - low)[k] for k in range(36)), 'full middle coefficient gap')
    need(
        low(1) == 0 and low.derivative()(1) != 0 and ff(1) != 0,
        'distinct Taylor orders',
    )
    values = [
        2 * 3**508 * value
        for value in (ff(1), gg(1), ff.derivative()(1), gg.derivative()(1))
    ]
    need(all(value.q == 1 for value in values), 'fully paid derivative pairs')
    f0, g0, f1, g1 = map(int, values)
    modulus = 1 << 4096
    rho = bank(3, 1, 10, 4096)
    residues = [(f0 * rho - g0) % modulus, (f1 * rho - g1) % modulus]
    need(all(residues), 'finite valuations determined below working precision')
    need(
        [vp_int(value, 2) for value in residues] == [821, 93],
        'actual bank-precision failure',
    )
    negative = bank(3, -1, 10, 4096)
    need((negative + rho) % modulus == 0, 'offset-negation bank control')
    need(
        [vp_int((f * negative + g) % modulus, 2) for f, g in ((f0, g0), (f1, g1))]
        == [821, 93],
        'offset-negation value control',
    )
    checker.check(
        'actual low-block derivative: bank precision 821 then93, both signs', True
    )


def run(checker: Checker, quick: bool = False) -> None:
    """Run the complete finite suite, optionally omitting h12 matrices only."""
    profiles(checker, quick)
    covering(checker)
    derivative_counterexample(checker)
