#!/usr/bin/env python3
"""Check a qualifying scalar C-removal failure and its polynomial repair.

Input: assets/removal.json.gz contains the literal seven sign periods,
the prefix at r=891, and the exact order-basis columns G,H,R,P. No cached
verdict, LLL run, source download or private artifact is consumed.

Coverage: the rational series identity; balanced degrees, order and monomial
determinant; actual F_5 jump with separate recurrence rank checks; full and
untrapped ranks; complete signed-run scan; two short nonzero collapsed pairs;
one C factor; primitive scalar multipliers, content one and height above
2^(5r); the integral polynomial repair, degree/order/height and sum 2 mod 5;
and corruptions rejected by the same mathematical guards. The retained
r569/570 columns are separately checked for order, degrees and monomial
determinant, not for freshly replayed window eligibility in this driver.

Dependencies: standard Python, python-flint (one thread), tools.Checker and
evidence_parser, and the unchanged primitive_order_basis/evidence/util/
primitive.py. The r569/570 calibration reads that owner's literal asset.
Exact integer and prime-field arithmetic only. Nothing is written.
From repository root: uv run --no-sync python <this file> [--quick]
Expected runtime: several seconds. --quick has the same finite coverage.
No infinite selector, optimal-height lower bound or independent tier is tested.
"""

from __future__ import annotations

import gzip
import importlib.util
import json
from collections.abc import Callable
from math import gcd
from pathlib import Path
from types import ModuleType
from typing import Any

from flint import ctx, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
HERE = Path(__file__).resolve().parent
SELECTION = HERE.parents[1]
C = fmpz_poly([-128, 243])


def require(condition: bool, message: str) -> None:
    """A guard that is not removed by Python -O."""
    if not condition:
        raise ArithmeticError(message)


def helper_module() -> ModuleType:
    """Load the unchanged finite-window helper named in the evidence manifest."""
    path = SELECTION / 'primitive_order_basis/evidence/util/primitive.py'
    spec = importlib.util.spec_from_file_location('removal_windows', path)
    if spec is None or spec.loader is None:
        raise ArithmeticError('window helper')
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    return helper


def height(poly: fmpz_poly) -> int:
    """Return the coefficient height, including for the zero polynomial."""
    return max((abs(int(value)) for value in poly.coeffs()), default=0)


def determinant(first: list[fmpz_poly], second: list[fmpz_poly]) -> fmpz_poly:
    """Return the polynomial determinant of two order columns."""
    return first[0] * second[1] - first[1] * second[0]


def pair_content(pair: list[fmpz_poly]) -> int:
    """Return the nonnegative common content of both components."""
    return gcd(int(pair[0].content()), int(pair[1].content()))


def order_pair(
    pair: list[fmpz_poly],
    series: fmpz_poly,
    degree: int,
    order: int,
) -> None:
    """Check the degree and every prescribed order equation."""
    require(max(poly.degree() for poly in pair) <= degree, 'pair degree')
    require((pair[0] * series - pair[1]).truncate(order).is_zero(), 'pair order')


def scaled_value(poly: fmpz_poly, degree: int) -> int:
    """Evaluate at 128/243 after clearing the specified homogeneous degree."""
    require(poly.degree() <= degree, 'homogenizing degree')
    return sum(int(poly[j]) * 128**j * 243 ** (degree - j) for j in range(degree + 1))


def rejected(operation: Callable[[], None]) -> bool:
    """Check that a deliberate corruption fails the mathematical guard."""
    try:
        operation()
    except ArithmeticError:
        return True
    return False


def verify(data: dict[str, Any], helper: ModuleType, checker: Checker) -> None:
    """Verify the literal window, scalar failure and polynomial repair."""
    r, prime, jump = data['r'], data['prime'], data['jump']
    require((r, prime, jump) == (891, 5, 1781), 'finite domain')
    order, degree = 3 * r + 1, 2 * r
    a, periods, words = data['a'], data['periods'], data['words']
    require(periods == [17, 19, 23, 29, 31, 37, 41], 'period lengths')
    require([len(word) for word in words] == periods, 'literal word lengths')
    require(all(value in (-1, 1) for word in words for value in word), 'sign alphabet')
    rebuilt = [1] + [
        words[(j - 1) % 7][((j - 1) // 7) % periods[(j - 1) % 7]]
        for j in range(1, order)
    ]
    require(a == rebuilt, 'literal prefix')
    series = fmpz_poly(a)
    x = fmpz_poly([0, 1])
    gen = 1 - x**7
    for period in periods:
        gen *= sum((x ** (7 * j) for j in range(period)), fmpz_poly())
    numerator = gen
    for i, (period, word) in enumerate(zip(periods, words, strict=True), 1):
        quotient, remainder = divmod(gen, 1 - x ** (7 * period))
        require(remainder.is_zero(), 'period denominator divides G')
        block = sum((value * x ** (7 * j) for j, value in enumerate(word)), fmpz_poly())
        numerator += x**i * block * quotient
    G, H, R, P = (fmpz_poly(data[key]) for key in ('G', 'H', 'R', 'P'))
    require((gen, numerator) == (G, H), 'exact rational series identity')
    A, B = [G, H], [R, P]
    delta = data['cross_scalar']
    require(delta != 0, 'nonzero basis determinant')
    monomial = fmpz_poly([delta]).left_shift(order)
    require(determinant(A, B) == monomial, 'monomial determinant')
    require(
        [p.degree() for p in (G, H, R, P)] == [1337, 1336, 1336, 1337],
        'balanced independent leading columns',
    )
    require(pair_content(A) == pair_content(B) == 1, 'primitive basis columns')
    require(2 * (degree - 1337 + 1) == r + 1, 'full rational span dimension')
    for pair in (A, B):
        order_pair(pair, series, degree, order)
    require(
        [height(G).bit_length(), height(R).bit_length()] == [23, 457],
        'basis denominator heights',
    )
    checker.check('literal source, rational identity and balanced order basis', True)

    require(243**250 > 2**1981, 'strict logarithm enclosure')
    low = helper.signed_runs(a, r)
    require(low == data['low'], 'complete signed-scan witness')
    require(
        low['runs'] == 1786943
        and low['maximum']
        == {
            'bound': 11690,
            'i': 6,
            'k': 4,
            'R': 8,
            'sign': -1,
        },
        'complete scan scope and maximum',
    )
    require(low['eligible'] and 25 * r > 11690, 'low-collision inequality')
    checker.check('complete low-collision scan on the same window', True)

    differences = [a[j] - a[j - 1] for j in range(2, len(a))]
    profile = helper.complexity_profile(differences, prime)
    require(
        (jump + 2) // 2 == r and [profile[jump], profile[jump + 1]] == [890, 892],
        'actual jump',
    )
    for length, complexity in ((jump, 890), (jump + 1, 892)):
        at = helper.recurrence_ranks(differences[:length], complexity, prime)
        below = helper.recurrence_ranks(differences[:length], complexity - 1, prime)
        require(
            at[0] == at[1] and below[0] < below[1],
            'recurrence existence and minimality',
        )
    require(helper.window_ranks(a, r, prime) == [r, r + 1], 'full and untrapped ranks')
    checker.check('actual F_5 jump, minimality and both window ranks', True)

    k, scale = data['k'], data['scale']
    require((k, scale) == (445, 2**864 + 1), 'constructor parameters')
    f = fmpz_poly([scale]) + x**k
    g = f + 1
    U = [f * A[j] + C * B[j] for j in range(2)]
    V = [g * A[j] + 2 * C * B[j] for j in range(2)]
    for pair in (U, V):
        order_pair(pair, series, degree, order)
        require(
            height(pair[0]).bit_length() == 887 and height(pair[0]) < 2**r,
            'input height in original box',
        )
        require(pair_content(pair) == 1, 'primitive input column')
    require(
        determinant(U, V) == C * (f - 1) * monomial, 'exactly one evaluation factor'
    )
    require(
        scale > 1 and scaled_value(G, G.degree()) != 0,
        'both input evaluations nonzero and residual factor nonzero',
    )
    checker.check('two primitive short collapsed pairs with C-valuation one', True)

    u, v = scaled_value(U[0], degree), scaled_value(V[0], degree)
    common = gcd(u, v)
    aa, bb = v // common, -u // common
    require(
        (aa, bb) == ((scale + 1) * 243**k + 128**k, -(scale * 243**k + 128**k)),
        'primitive multipliers',
    )
    require(
        gcd(aa, bb) == 1 and abs(aa).bit_length() == abs(bb).bit_length() == 4391,
        'multiplier sizes and content',
    )
    raw = []
    for j in range(2):
        quotient, remainder = divmod(aa * U[j] + bb * V[j], C)
        require(remainder.is_zero(), 'integral C quotient')
        raw.append(quotient)
    sk = fmpz_poly([243**j * 128 ** (k - 1 - j) for j in range(k)])
    require(C * sk == 243**k * x**k - 128**k, 'geometric quotient')
    coefficient = (1 - scale) * 243**k - 128**k
    require(
        raw == [sk * A[j] + coefficient * B[j] for j in range(2)],
        'explicit scalar output',
    )
    require(pair_content(raw) == 1, 'no primitive cancellation')
    order_pair(raw, series, degree, order)
    require(
        height(raw[0]).bit_length() == 4847 and height(raw[0]) > 2 ** (5 * r),
        'scalar output exceeds full budget',
    )
    checker.check('scalar removal content one and height above 2^(5r)', True)

    T = [V[j] - U[j] for j in range(2)]
    J = [(1 - f) * B[j] for j in range(2)]
    require([A[j] + C * B[j] for j in range(2)] == T, 'short row difference')
    require(
        all(U[j] - f * T[j] == C * J[j] for j in range(2)),
        'polynomial removal identity',
    )
    require(
        f.degree() + max(p.degree() for p in T) == degree + 1,
        'precise degree allowance',
    )
    for pair in (T, J):
        order_pair(pair, series, degree, order)
    require(
        determinant(T, J) == (1 - f) * monomial, 'evaluated-independent repaired pair'
    )
    require(
        height(T[0]) < 2**r
        and height(J[0]).bit_length() == 1321
        and height(J[0]) ** 2 < 2 ** (3 * r),
        'repaired height budget',
    )
    require(int(J[0](1)) % 5 == 2, 'actual integral prime escape')
    checker.check('polynomial repair preserves degree/order and escapes modulo 5', True)
    require(
        (scale + 1) * 243**k + 128**k > 1 and aa % 3 != 0,
        'original ratio has an obstructing denominator prime',
    )
    checker.check('row difference repairs the polynomial-ratio denominator', True)

    require(
        rejected(lambda: order_pair([R + 1, P], series, degree, order)),
        'corrupt basis row accepted',
    )
    bad = U[0] - (f + 1) * T[0]
    require(scaled_value(bad, degree + 1) != 0, 'bad repair accidentally vanishes')
    checker.check('corrupt order row and polynomial cancellation are rejected', True)


def main() -> int:
    """Run the retained certificate and separate order-basis calibration."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        helper = helper_module()
        with gzip.open(HERE / 'assets/removal.json.gz', 'rt') as source:
            data = json.load(source)
        verify(data, helper, checker)
        with gzip.open(
            SELECTION / 'primitive_order_basis/evidence/assets/qualifying_pg.json.gz',
            'rt',
        ) as source:
            controls = json.load(source)
        for order in (1708, 1711):
            snap = controls['snapshots'][str(order)]
            columns = [[fmpz_poly(row) for row in col] for col in snap['columns']]
            helper.validate_basis(controls['a'], columns, snap['nu'], order)
        checker.check(
            'r569/570 order-basis calibration, with no new eligibility claim', True
        )
    except (ArithmeticError, ValueError, TypeError, KeyError, OSError) as error:
        checker.check('all declared obligations', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
