#!/usr/bin/env python3
"""Check degree-adapted integral cancellation at the retained r=891 window.

Coverage: all 2016 primitive ratios with -10<=u<=10, 1<=v<=10,
u!=0 and allowances 0..3; their least evaluation scale, balanced-digit
representations and exact corrections. Recheck the literal r=891 source,
balanced order, actual jump, both ranks and complete signed scan through
the unchanged c_local_removal checker. Then construct both degree-adapted
outputs, check integral order/degree, determinant, content, height and
escape, and reject invalid scale, denominator and removal directions.

Inputs: c_local_removal/evidence/assets/removal.json.gz. Runtime imports:
that owner's evidence/main.py and its declared primitive_order_basis/
evidence/util/primitive.py helper; standard Python, python-flint (one
thread), and tools.Checker/evidence_parser. No private files or writes.
Exact integer and rational arithmetic only. No universal selector,
optimal output height or whole-family cardinality theorem is tested.
From repository root: uv run --no-sync python <this file> [--quick]
Expected runtime: several seconds. --quick has the same finite coverage.
"""

from __future__ import annotations

import gzip
import importlib.util
import json
from fractions import Fraction
from math import gcd
from pathlib import Path
from types import ModuleType

from flint import ctx, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
HERE = Path(__file__).resolve().parent
SELECTION = HERE.parents[1]
INPUT = SELECTION / 'c_local_removal/evidence/assets/removal.json.gz'
C = fmpz_poly([-128, 243])
ALPHA = Fraction(128, 243)


def require(condition: bool, message: str) -> None:
    """Keep every mathematical guard active under Python -O."""
    if not condition:
        raise ArithmeticError(message)


def load_original() -> ModuleType:
    """Use the unchanged qualifying-window checker by its declared path."""
    path = SELECTION / 'c_local_removal/evidence/main.py'
    spec = importlib.util.spec_from_file_location('degree_removal_input', path)
    if spec is None or spec.loader is None:
        raise ArithmeticError('input checker import')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def value(poly: fmpz_poly) -> Fraction:
    """Evaluate exactly, without a floating-point approximation."""
    result = Fraction(0)
    for coefficient in reversed(poly.coeffs()):
        result = result * ALPHA + int(coefficient)
    return result


def norm(poly: fmpz_poly) -> int:
    """Return the coefficient one-norm."""
    return sum(abs(int(coefficient)) for coefficient in poly.coeffs())


def height(poly: fmpz_poly) -> int:
    """Return the coefficient supremum norm."""
    return max((abs(int(coefficient)) for coefficient in poly.coeffs()), default=0)


def valuation3(number: int) -> int:
    """Return the exact finite 3-adic valuation."""
    require(number != 0, 'finite valuation')
    number = abs(number)
    result = 0
    while number % 3 == 0:
        number //= 3
        result += 1
    return result


def representation(eta: Fraction, degree: int) -> fmpz_poly:
    """Construct the bounded digits for an allowed rational evaluation."""
    require(degree >= 0, 'nonnegative representation degree')
    scaled = eta * 243**degree
    require(scaled.denominator == 1, 'representation denominator')
    rest = scaled.numerator
    coefficients = [0] * (degree + 1)
    for j in range(degree, 0, -1):
        digit = (rest * pow(pow(128, j, 243), -1, 243) + 121) % 243 - 121
        coefficients[j] = digit
        require((rest - digit * 128**j) % 243 == 0, 'digit congruence')
        rest = (rest - digit * 128**j) // 243
    coefficients[0] = rest
    poly = fmpz_poly(coefficients)
    require(poly.degree() <= degree and value(poly) == eta, 'represented value')
    require(norm(poly) <= abs(eta) + 135 + 121 * degree, 'representation norm')
    return poly


def scale(u: int, v: int, ku: int, kv: int) -> Fraction:
    """Compute and check the least admissible nonzero evaluation scale."""
    require(u != 0 and v > 0 and gcd(u, v) == 1, 'primitive nonzero ratio')
    require(min(ku, kv) >= 0, 'multiplier allowances')
    maximum = max(ku, kv)
    exponent = max(
        0,
        5 * (maximum - ku) - valuation3(v),
        5 * (maximum - kv) - valuation3(u),
    )
    result = Fraction(3**exponent, 243**maximum)
    require((result * v * 243**ku).denominator == 1, 'first allowed value')
    require((result * u * 243**kv).denominator == 1, 'second allowed value')
    if exponent:
        require(
            (result * v * 243**ku / 3).denominator != 1
            or (result * u * 243**kv / 3).denominator != 1,
            'minimal 3-adic scale',
        )
    return result


def check_grid(checker: Checker) -> None:
    """Exercise unequal degree allowances and both signs of the ratio."""
    cases = 0
    for u in range(-10, 11):
        for v in range(1, 11):
            if not u or gcd(u, v) != 1:
                continue
            for ku in range(4):
                for kv in range(4):
                    lam = scale(u, v, ku, kv)
                    first = representation(lam * v, ku)
                    second = representation(-lam * u, kv)
                    require(value(first) * u + value(second) * v == 0, 'relation')
                    au = fmpz_poly([1] * ku)
                    bv = fmpz_poly([-2] * kv)
                    changed_a = -2 * first + C * au
                    changed_b = -2 * second + C * bv
                    require(changed_a.degree() <= ku, 'first correction degree')
                    require(changed_b.degree() <= kv, 'second correction degree')
                    require(value(changed_a) == -2 * lam * v, 'first correction')
                    require(value(changed_b) == 2 * lam * u, 'second correction')
                    cases += 1
    require(cases == 2016, 'complete declared coprime-ratio grid')
    checker.check('least scales, digits and corrections on all 2016 grid inputs', True)


def remove(
    first: list[fmpz_poly],
    second: list[fmpz_poly],
    series: fmpz_poly,
    degree: int,
    order: int,
    original: ModuleType,
) -> tuple[list[fmpz_poly], fmpz_poly, fmpz_poly, Fraction, Fraction]:
    """Construct the canonical multipliers and validate their actual output."""
    require(value(second[0]) != 0, 'nonzero ratio component')
    ratio = value(first[0]) / value(second[0])
    u, v = ratio.numerator, ratio.denominator
    require(
        all(value(first[j]) * v == value(second[j]) * u for j in range(2)),
        'common projective ratio',
    )
    ku = degree + 1 - max(poly.degree() for poly in first)
    kv = degree + 1 - max(poly.degree() for poly in second)
    lam = scale(u, v, ku, kv)
    aa, bb = representation(lam * v, ku), representation(-lam * u, kv)
    result = []
    for j in range(2):
        quotient, remainder = divmod(aa * first[j] + bb * second[j], C)
        require(remainder.is_zero(), 'integral cancellation')
        result.append(quotient)
    original.order_pair(result, series, degree, order)
    require(
        C * original.determinant(first, result)
        == bb * original.determinant(first, second),
        'determinant identity',
    )
    require(value(original.determinant(first, result)) != 0, 'factor removed')
    hu, hv = height(first[0]), height(second[0])
    lower = lam * (abs(v) * hu + abs(u) * hv)
    cost = norm(aa) * hu + norm(bb) * hv
    upper = lower + (135 + 121 * ku) * hu + (135 + 121 * kv) * hv
    require(lower <= cost <= upper, 'multiplier cost sandwich')
    require(115 * height(result[0]) <= cost, 'output height certificate')
    return result, aa, bb, lower, upper


def check_window(original: ModuleType, data: dict, checker: Checker) -> None:
    """Recheck eligibility, then the new cancellation and its scope controls."""
    original.verify(data, original.helper_module(), checker)
    r, degree, order = data['r'], 2 * data['r'], 3 * data['r'] + 1
    series = fmpz_poly(data['a'])
    basis_a = [fmpz_poly(data['G']), fmpz_poly(data['H'])]
    basis_b = [fmpz_poly(data['R']), fmpz_poly(data['P'])]
    ff = fmpz_poly([data['scale']]) + fmpz_poly([0, 1]) ** data['k']
    first = [ff * basis_a[j] + C * basis_b[j] for j in range(2)]
    second = [(ff + 1) * basis_a[j] + 2 * C * basis_b[j] for j in range(2)]
    difference = [second[j] - first[j] for j in range(2)]
    raw, aa, bb, lower, upper = remove(
        first,
        second,
        series,
        degree,
        order,
        original,
    )
    content = original.pair_content(raw)
    require(content == 1, 'canonical raw output content')
    require(height(raw[0]).bit_length() == 4840, 'canonical raw output height')
    require(height(raw[0]) > 2 ** (5 * r), 'canonical raw output exceeds budget')
    require(
        (lower.numerator // (115 * lower.denominator)).bit_length() == 5263
        and (upper.numerator // (115 * upper.denominator)).bit_length() == 5263,
        'cost certificate is distinct from actual height',
    )
    checker.check('canonical degree-one output is primitive and above rate five', True)

    fixed, aa_fixed, bb_fixed, _, _ = remove(
        first,
        difference,
        series,
        degree,
        order,
        original,
    )
    require(aa_fixed == 1 and bb_fixed == -ff, 'automatic sparse repair')
    require(fixed == [(1 - ff) * poly for poly in basis_b], 'repaired pair')
    require(
        height(fixed[0]).bit_length() == 1321
        and height(fixed[0]) ** 2 < 2 ** (3 * r)
        and int(fixed[0](1)) % 5 == 2,
        'same-level height and escape',
    )
    checker.check('unequal allowances recover the 1321-bit integral selector', True)

    ell, a1, b1 = -2, 3, -1
    changed = [ell * raw[j] + a1 * first[j] + b1 * second[j] for j in range(2)]
    require(
        all(
            C * changed[j]
            == (ell * aa + C * a1) * first[j] + (ell * bb + C * b1) * second[j]
            for j in range(2)
        ),
        'actual correction coset',
    )
    original.order_pair(changed, series, degree, order)
    require(value(original.determinant(first, changed)) != 0, 'nonzero coset direction')
    old_module = [a1 * first[j] + b1 * second[j] for j in range(2)]
    require(
        value(original.determinant(first, old_module)) == 0,
        'zero coset direction does not remove the evaluation factor',
    )
    require(
        original.rejected(
            lambda: require(
                value(original.determinant(first, old_module)) != 0,
                'removal guard',
            )
        ),
        'zero-direction mutation accepted',
    )
    checker.check('nonzero correction coset and zero-direction negative control', True)


def main() -> int:
    """Run the exact finite checks; analytic counting has its written proof."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        check_grid(checker)
        original = load_original()
        with gzip.open(INPUT, 'rt') as source:
            data = json.load(source)
        check_window(original, data, checker)
        require(
            original.rejected(lambda: representation(Fraction(1, 2), 3)),
            'forbidden denominator accepted',
        )
        lam = scale(1, 9, 0, 1)
        require(lam == Fraction(1, 9), 'unequal-allowance scale control')
        require(
            original.rejected(lambda: representation(lam / 3 * 9, 0)),
            'undersized scale accepted',
        )
        checker.check('forbidden denominator and undersized scale are rejected', True)
    except (ArithmeticError, ValueError, TypeError, KeyError, OSError) as error:
        checker.check('all declared obligations', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
