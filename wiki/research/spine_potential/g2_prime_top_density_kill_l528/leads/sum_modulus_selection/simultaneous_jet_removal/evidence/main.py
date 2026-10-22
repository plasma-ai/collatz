#!/usr/bin/env python3
"""Check the complete multiplier lattice at a qualifying two-jet control.

Replay the qualifying-window verify function in c_local_removal/evidence/main.py.
Its separate r569/570 calibration is not run by this driver.
Construct the one- and two-factor pairs at that literal r=891 window.
For each, compute the entire integer multiplier kernel, its integral
Q-image, and the index of that image in its saturation. Check the exact
all-output lower bound and the inexpensive row-change repair. Also check
a pair within the filtered degree allowance, where direct removal is cheap.

Runtime imports: standard Python, python-flint (one thread), tools.Checker
and evidence_parser, c_local_removal/evidence/main.py and its declared
primitive_order_basis/evidence/util/primitive.py helper. Input:
c_local_removal/evidence/assets/removal.json.gz. Nothing is written.
No universal source estimate or minimum-index family theorem is tested.
Run from repository root: uv run --no-sync python <this file> [--quick]
Both modes have identical finite coverage. Expected runtime: under a minute.
"""

from __future__ import annotations

import gzip
import importlib.util
import json
from fractions import Fraction
from math import comb
from pathlib import Path
from types import ModuleType

from flint import ctx, fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
HERE = Path(__file__).resolve().parent
SELECTION = HERE.parents[1]
INPUT = SELECTION / 'c_local_removal/evidence/assets/removal.json.gz'
X = fmpz_poly([0, 1])
C = 243 * X - 128
ALPHA = Fraction(128, 243)


def require(condition: bool, message: str) -> None:
    """Keep mathematical checks active under Python -O."""
    if not condition:
        raise ArithmeticError(message)


def load_original() -> ModuleType:
    """Import the unchanged checker by the path in the manifest."""
    path = SELECTION / 'c_local_removal/evidence/main.py'
    spec = importlib.util.spec_from_file_location('jet_removal_input', path)
    if spec is None or spec.loader is None:
        raise ArithmeticError('input checker import')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def value(poly: fmpz_poly) -> Fraction:
    """Exact rational evaluation."""
    result = Fraction(0)
    for coefficient in reversed(poly.coeffs()):
        result = result * ALPHA + int(coefficient)
    return result


def full_image(
    first: list[fmpz_poly], second: list[fmpz_poly], f: fmpz_poly, m: int, degree: int
) -> fmpz_mat:
    """Compute the entire integral jet kernel and its denominator image."""
    polys = [X**j * f for j in range(m + 1)] + [X**j * (f + 1) for j in range(m + 1)]
    top = f.degree() + m
    jet = fmpz_mat(
        [
            [
                sum(
                    comb(j, t) * int(poly[j]) * 128 ** (j - t) * 243 ** (top - j)
                    for j in range(t, poly.degree() + 1)
                )
                for t in range(m)
            ]
            for poly in polys
        ]
    )
    hnf, transform = jet.hnf(transform=True)
    require(transform * jet == hnf and abs(transform.det()) == 1, 'unimodular jet HNF')
    require(jet.rank() == m, 'independent jet conditions')
    require(
        all(hnf[i, j] == 0 for i in range(m, hnf.nrows()) for j in range(m)),
        'zero HNF rows give complete kernel',
    )
    kernel = fmpz_mat(
        [[transform[i, j] for j in range(2 * (m + 1))] for i in range(m, 2 * (m + 1))]
    )
    # Reduce the tiny coefficient matrix before forming long polynomials.
    # This avoids intermediate coefficient swell without changing the lattice.
    kernel, change = kernel.lll(transform=True)
    require(
        abs(change.det()) == 1 and (kernel * jet).is_zero(), 'integral kernel basis'
    )
    rows = []
    for i in range(kernel.nrows()):
        a = fmpz_poly([kernel[i, j] for j in range(m + 1)])
        b = fmpz_poly([kernel[i, j + m + 1] for j in range(m + 1)])
        pair = []
        for component in range(2):
            quotient, remainder = divmod(
                a * first[component] + b * second[component], C**m
            )
            require(
                remainder == 0 and quotient.degree() <= degree, 'integral jet quotient'
            )
            pair.append(quotient)
        rows.append([pair[0][j] for j in range(degree + 1)])
    image = fmpz_mat(rows)
    require(image.rank() == m + 2, 'injective denominator image')
    # Row operations of the transpose preserve the gcd of maximal minors.
    # Its nonzero square HNF block therefore gives the saturation index.
    reduced = image.transpose().hnf()
    require(
        all(
            reduced[i, j] == 0
            for i in range(m + 2, reduced.nrows())
            for j in range(m + 2)
        ),
        'complete nonzero HNF block',
    )
    block = fmpz_mat([[reduced[i, j] for j in range(m + 2)] for i in range(m + 2)])
    require(abs(block.det()) == 1, 'entire Q-image is saturated')
    return image


def main() -> int:
    """Check complete lattices and the distinct filtered-family control."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        original = load_original()
        with gzip.open(INPUT, 'rt') as stream:
            data = json.load(stream)
        original.verify(data, original.helper_module(), checker)
        r, k, scale = data['r'], data['k'], data['scale']
        degree, order = 2 * r, 3 * r + 1
        series = fmpz_poly(data['a'])
        base = [fmpz_poly(data[key]) for key in ('G', 'H')]
        other = [fmpz_poly(data[key]) for key in ('R', 'P')]
        delta = int(data['cross_scalar'])
        f = scale + X**k
        monomial = fmpz_poly([delta]).left_shift(order)
        require(original.determinant(base, other) == monomial, 'basis determinant')
        for m in (1, 2):
            first = [f * base[j] + C**m * other[j] for j in range(2)]
            second = [(f + 1) * base[j] + 2 * C**m * other[j] for j in range(2)]
            for pair in (first, second):
                original.order_pair(pair, series, degree, order)
                require(
                    max(poly.degree() for poly in pair) == degree, 'full input degree'
                )
                require(original.height(pair[0]) < 2**r, 'input box height')
                require(original.pair_content(pair) == 1, 'primitive input')
            require(
                original.determinant(first, second) == C**m * (f - 1) * monomial,
                'exact determinant multiplicity',
            )
            require(value(base[0]) != 0 and value(f - 1) != 0, 'nonzero local factors')
            image = full_image(first, second, f, m, degree)
            require(image.nrows() == m + 2, 'whole lattice rank')
            lower = Fraction(
                abs(delta) * 115 * (scale - 1) * 243 ** (k - m),
                243
                * (base[0].degree() + 1)
                * ((degree + 1) * original.height(base[0]) + original.height(base[1])),
            )
            require(
                lower > 2 ** (5 * r),
                'every escaping primitive output exceeds rate five',
            )
            checker.check(
                f'complete m={m} jet lattice, saturation and all-output lower bound',
                True,
            )

            low_row = [second[j] - first[j] for j in range(2)]
            repair = []
            for j in range(2):
                quotient, remainder = divmod(first[j] - f * low_row[j], C**m)
                require(
                    remainder == 0 and quotient == (1 - f) * other[j],
                    'row-change repair',
                )
                repair.append(quotient)
            original.order_pair(repair, series, degree, order)
            require(
                original.height(repair[0]).bit_length() == 1321, 'paid repair height'
            )
            require(
                value(original.determinant(first, repair)) != 0,
                'repair evaluation escape',
            )
            checker.check(
                f'm={m} unequal-degree row change repairs the same source', True
            )

        # ceil(2 log_2(2r+1)) is checked using integer powers.
        spare = 22
        require(
            2 ** (spare - 1) < (2 * r + 1) ** 2 <= 2**spare, 'exact filtered degree'
        )
        filtered_degree = (order + 1) // 2 + spare
        small_f, m = scale + X**spare, 2
        first = [small_f * base[j] + C**m * other[j] for j in range(2)]
        second = [(small_f + 1) * base[j] + 2 * C**m * other[j] for j in range(2)]
        for pair in (first, second):
            original.order_pair(pair, series, filtered_degree, order)
            require(original.height(pair[0]) < 2**r, 'filtered input height')
        allowance = degree + m - filtered_degree
        require(spare <= allowance, 'both direct multipliers fit filtered allowances')
        repair = []
        for j in range(2):
            quotient, remainder = divmod(
                -(small_f + 1) * first[j] + small_f * second[j], C**m
            )
            require(
                remainder == 0 and quotient == (small_f - 1) * other[j],
                'filtered repair',
            )
            repair.append(quotient)
        original.order_pair(repair, series, degree, order)
        require(
            original.height(repair[0]).bit_length() == 1321, 'filtered repair height'
        )
        require(
            value(original.determinant(first, repair)) != 0, 'filtered repair escape'
        )
        checker.check(
            'filtered-degree control has an affordable direct two-factor removal', True
        )
    except (ArithmeticError, ValueError, TypeError, KeyError, OSError) as error:
        checker.check('all declared obligations', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
