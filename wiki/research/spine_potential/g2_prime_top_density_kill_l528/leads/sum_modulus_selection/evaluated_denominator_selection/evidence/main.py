#!/usr/bin/env python3
"""Check evaluated denominator and corrected jet certificates on a G2 window.

The sole mathematical asset is the public c_local_removal witness
../c_local_removal/evidence/assets/removal.json.gz (relative to this owner's
parent). Reconstruct its signs, rational series, integral contact basis,
actual F_5 jump, both ranks, and complete signed-score bound. Then check
actual-degree simple-root certificates, repeated-root endpoint certificates,
an invalid uncorrected second derivative, a paid higher-contact variant,
paid root corrections, and a primitive tangent-jet carrier recovering the
entire reduced denominator. The complete short box has evaluated rank two
because two displayed members do; no enumeration of that box is claimed.

Exact integer, rational and prime-field arithmetic; Python standard library,
python-flint (one thread), tools.Checker/evidence_parser, and the public
primitive_order_basis/evidence/util/primitive.py qualification helper.
No private input, cached verdict, discovery search, output file or network.
From the repository root: uv run --no-sync python -O <this file>.
Expected runtime: about a minute. --quick has the same finite coverage.
These author checks prove no unbounded occurrence or source-uniform supplier.
"""

from __future__ import annotations

import gzip
import importlib.util
import json
from fractions import Fraction
from math import comb, gcd
from pathlib import Path
from types import ModuleType

from flint import ctx, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
HERE = Path(__file__).resolve().parent
SELECTION = HERE.parents[1]
X = fmpz_poly([0, 1])
C = 243 * X - 128


def require(condition: bool, message: str) -> None:
    """Keep mathematical obligations active under Python optimization."""
    if not condition:
        raise ArithmeticError(message)


def height(poly: fmpz_poly) -> int:
    """Coefficient infinity norm, including zero."""
    return max((abs(int(value)) for value in poly.coeffs()), default=0)


def degree(row: list[fmpz_poly]) -> int:
    """The maximum degree of the WHOLE row in (P,Q) order."""
    return max(poly.degree() for poly in row)


def determinant(first: list[fmpz_poly], second: list[fmpz_poly]) -> fmpz_poly:
    """Return PV-UQ for rows (P,Q),(U,V)."""
    return first[0] * second[1] - second[0] * first[1]


def homogeneous_value(poly: fmpz_poly, cap: int) -> int:
    """Evaluate its degree-cap homogenization at (128,243)."""
    require(poly.degree() <= cap, 'homogeneous degree too small')
    result, power = 0, 1
    for index in range(cap, -1, -1):
        result = 128 * result + int(poly[index]) * power
        power *= 243
    return result


def y_jet(poly: fmpz_poly, cap: int, order: int) -> int:
    """Integral Y Hasse derivative of the homogeneous polynomial."""
    require(poly.degree() <= cap and order >= 0, 'jet domain')
    return sum(
        comb(cap - j, order) * int(poly[j]) * 128**j * 243 ** (cap - j - order)
        for j in range(cap - order + 1)
    )


def tangent_polynomial(poly: fmpz_poly, cap: int) -> fmpz_poly:
    """Substitute (128-59T,243-112T); its determinant is one."""
    require(poly.degree() <= cap, 'tangent degree')
    first, second = 128 - 59 * X, 243 - 112 * X
    result, power = fmpz_poly(), fmpz_poly([1])
    for index in range(cap, -1, -1):
        result = first * result + int(poly[index]) * power
        power *= second
    return result


def check_row(row: list[fmpz_poly], series: fmpz_poly, cap: int, contact: int) -> None:
    """Check original numerator, degree and every contact equation."""
    require(degree(row) <= cap, 'original row degree')
    require((row[1] * series - row[0]).truncate(contact).is_zero(), 'contact')
    require(row[0] == (row[1] * series).truncate(cap + 1), 'original truncation')


def pair_data(first: list[fmpz_poly], second: list[fmpz_poly]) -> tuple:
    """Return actual degrees, homogeneous entries, gcd and reduced denominator."""
    d, e = degree(first), degree(second)
    ph, qh = (homogeneous_value(poly, d) for poly in first)
    uh, vh = (homogeneous_value(poly, e) for poly in second)
    require(qh != 0 and vh != 0 and ph * vh == uh * qh, 'common nonzero model')
    common = gcd(qh, vh)
    denominator = Fraction(ph, qh).denominator
    require(denominator == common // gcd(common, gcd(ph, uh)), 'exact denominator')
    return d, e, ph, qh, uh, vh, common, denominator


def endpoint_jet(first: list[fmpz_poly], second: list[fmpz_poly], order: int) -> int:
    """Subtract every middle product from the total determinant derivative."""
    d, e, ph, qh, uh, vh, _, _ = pair_data(first, second)
    endpoint = (
        ph * y_jet(second[1], e, order)
        + y_jet(first[0], d, order) * vh
        - uh * y_jet(first[1], d, order)
        - y_jet(second[0], e, order) * qh
    )
    middle = sum(
        y_jet(first[0], d, j) * y_jet(second[1], e, order - j)
        - y_jet(second[0], e, j) * y_jet(first[1], d, order - j)
        for j in range(1, order)
    )
    total = y_jet(determinant(first, second), d + e, order)
    require(total == endpoint + middle, 'Hasse product rule')
    return endpoint


def quotient(poly: fmpz_poly, divisor: fmpz_poly) -> fmpz_poly:
    """Require exact integral polynomial division."""
    result, remainder = divmod(poly, divisor)
    require(remainder.is_zero(), 'integral quotient')
    return result


def certificate(common: int, integer: int) -> int:
    """Positive divisor; a zero derivative gives one."""
    return common // gcd(common, integer)


def valuation(value: int, prime: int) -> int:
    """Finite valuation only; zero is not an admissible input here."""
    require(value != 0, 'infinite valuation')
    count = 0
    while value % prime == 0:
        count += 1
        value //= prime
    return count


def helper_module() -> ModuleType:
    """Read the public qualification helper at its original location."""
    path = SELECTION / 'primitive_order_basis/evidence/util/primitive.py'
    spec = importlib.util.spec_from_file_location('denominator_qualification', path)
    require(spec is not None and spec.loader is not None, 'qualification helper')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def verify(checker: Checker) -> None:
    """Check the declared finite domain and each arithmetic replacement."""
    sample = fmpz_poly([2, 3, -5])
    rational = sum(Fraction(int(sample[j])) * Fraction(128, 243) ** j for j in range(3))
    for cap in (2, 3, 5):
        require(
            homogeneous_value(sample, cap) == rational * 243**cap, 'value calibration'
        )
    checker.check(
        'homogeneous normalization against independent rational arithmetic', True
    )

    with gzip.open(
        SELECTION / 'c_local_removal/evidence/assets/removal.json.gz', 'rt'
    ) as stream:
        data = json.load(stream)
    require((data['r'], data['prime'], data['jump']) == (891, 5, 1781), 'finite domain')
    r, contact, cap = 891, 2674, 1782
    periods, words = data['periods'], data['words']
    require(periods == [17, 19, 23, 29, 31, 37, 41], 'periods')
    require([len(word) for word in words] == periods, 'word lengths')
    require(all(a in (-1, 1) for word in words for a in word), 'sign alphabet')
    signs = [1] + [
        words[(j - 1) % 7][((j - 1) // 7) % periods[(j - 1) % 7]]
        for j in range(1, contact)
    ]
    require(signs == data['a'], 'literal source')
    series = fmpz_poly(signs)
    G = 1 - X**7
    for period in periods:
        G *= sum((X ** (7 * j) for j in range(period)), fmpz_poly())
    H = G
    for i, (period, word) in enumerate(zip(periods, words, strict=True), 1):
        block = fmpz_poly()
        for j, value in enumerate(word):
            block += value * X ** (7 * j)
        H += X**i * block * quotient(G, 1 - X ** (7 * period))
    require(fmpz_poly(data['G']) == G and fmpz_poly(data['H']) == H, 'periodic model')
    A = [H, G]
    B = [fmpz_poly(data['P']), fmpz_poly(data['R'])]
    base = determinant(A, B)
    require(
        base == -data['cross_scalar'] * X**contact and not base.is_zero(),
        'base determinant',
    )
    require([p.degree() for p in A + B] == [1336, 1337, 1337, 1336], 'balanced degrees')
    for row in (A, B):
        check_row(row, series, cap, contact)
        require(height(row[1]) < 2**r, 'basis price')
    require(homogeneous_value(base, 2674) != 0, 'whole box evaluated rank two')
    checker.check(
        'literal sign model and two members separating the entire short span', True
    )

    helper = helper_module()
    require(243**250 > 2**1981, 'logarithm bound')
    low = helper.signed_runs(signs, r)
    require(low == data['low'] and low['runs'] == 1786943, 'complete signed scan')
    require(low['maximum']['bound'] == 11690 and 25 * r > 11690, 'low score')
    differences = [signs[j] - signs[j - 1] for j in range(2, len(signs))]
    profile = helper.complexity_profile(differences, 5)
    require([profile[1781], profile[1782]] == [890, 892], 'actual jump')
    for length, complexity in ((1781, 890), (1782, 892)):
        at = helper.recurrence_ranks(differences[:length], complexity, 5)
        below = helper.recurrence_ranks(differences[:length], complexity - 1, 5)
        require(at[0] == at[1] and below[0] < below[1], 'minimal recurrence')
    require(helper.window_ranks(signs, r, 5) == [891, 892], 'same-prime ranks')
    checker.check('actual full/untrapped F_5 jump and complete low-score domain', True)

    f = 2**864 + 1 + X**445
    for multiplicity in (1, 2, 3):
        first = [f * A[i] + C**multiplicity * B[i] for i in range(2)]
        second = [(f + 1) * A[i] + 2 * C**multiplicity * B[i] for i in range(2)]
        for row in (first, second):
            check_row(row, series, cap, contact)
            require(
                height(row[1]).bit_length() == 887 and height(row[1]) < 2**r,
                'input price',
            )
        delta = determinant(first, second)
        require(delta == C**multiplicity * (f - 1) * base, 'root multiplicity identity')
        d, e, _, _, _, _, common, denominator = pair_data(first, second)
        s = d + e - contact - 1
        remainder = quotient(quotient(delta, X**contact), C)
        sh = homogeneous_value(remainder, s)
        first_jet = y_jet(delta, d + e, 1)
        require(
            first_jet == -(128 ** (contact + 1)) * sh, 'homogeneous derivative factor'
        )
        original = certificate(common, first_jet)
        corrected = certificate(common, endpoint_jet(first, second, multiplicity))
        require(
            denominator % original == 0 and denominator % corrected == 0,
            'valid divisors',
        )
        require(denominator.bit_length() == 10588, 'common model denominator')
        require(
            original.bit_length() == (10574 if multiplicity == 1 else 1),
            'first certificate',
        )
        require(
            corrected == denominator if multiplicity > 1 else corrected == original,
            'corrected certificate',
        )
        require(230 % corrected != 0, 'finite denominator separation')
        changed = [second[i] - first[i] for i in range(2)]
        repaired = [
            quotient(first[i] - f * changed[i], C**multiplicity) for i in range(2)
        ]
        require(repaired == [(1 - f) * p for p in B], 'paid row-change identity')
        for row in (changed, repaired):
            check_row(row, series, cap, contact)
            require(height(row[1]) ** 2 < 2 ** (3 * r), 'complete correction price')
        require(height(repaired[1]).bit_length() == 1321, 'correction height')
        require(
            homogeneous_value(
                determinant(changed, repaired), degree(changed) + degree(repaired)
            )
            != 0,
            'repaired independence',
        )
        checker.check(
            f'root multiplicity {multiplicity}: same-row divisor and paid repair', True
        )

    first, second = A, [A[i] + C * B[i] for i in range(2)]
    d, e, _, _, _, _, common, denominator = pair_data(first, second)
    require((d, e, second[1].degree()) == (1337, 1338, 1337), 'unequal actual degrees')
    unequal = certificate(common, endpoint_jet(first, second, 1))
    require(
        denominator % unequal == 0 and 230 % unequal != 0, 'unequal-degree certificate'
    )
    checker.check(
        'numerator degree is retained in an unequal-degree simple-root pair', True
    )

    for shift in (0, 444):
        first = [(A[i] + C * B[i]).left_shift(shift) for i in range(2)]
        second = [((1 + C) * A[i] + C * B[i]).left_shift(shift) for i in range(2)]
        for row in (first, second):
            check_row(row, series, cap, contact)
            require(
                height(row[1]).bit_length() == 465 and height(row[1]) < 2**r,
                'double-root price',
            )
            require(
                (row[1] * series - row[0]).truncate(contact + shift).is_zero(),
                'paid extra contact',
            )
        d, e, _, _, _, _, common, denominator = pair_data(first, second)
        delta = determinant(first, second)
        require(delta == -(C**2) * base.left_shift(2 * shift), 'double root')
        total = y_jet(delta, d + e, 2)
        endpoint = endpoint_jet(first, second, 2)
        naive, corrected = certificate(common, total), certificate(common, endpoint)
        require(
            naive // gcd(naive, denominator) == 27, 'invalid raw higher-jet divisor'
        )
        require(
            [valuation(value, 3) for value in (common, total, endpoint)] == [5, 2, 5],
            'missing middle valuation',
        )
        require(
            corrected == denominator // 23 and 230 % corrected != 0,
            'corrected higher-jet divisor',
        )
        recovered_a = [quotient(second[i] - first[i], C) for i in range(2)]
        recovered_b = [quotient(first[i] - recovered_a[i], C) for i in range(2)]
        for row in (recovered_a, recovered_b):
            check_row(row, series, cap, contact)
            require(height(row[1]) < 2**r, 'paid difference and division')
        require(recovered_a == [p.left_shift(shift) for p in A], 'recover A')
        require(recovered_b == [p.left_shift(shift) for p in B], 'recover B')
        checker.check(
            f'raw second derivative fails at extra contact {shift}; both repairs paid',
            True,
        )

    carrier = 187 - 355 * X
    first, second = A, [carrier * p for p in A]
    for row in (first, second):
        check_row(row, series, cap, contact)
        require(height(row[1]) < 2**r, 'carrier price')
    require(height(second[1]) <= 542 * height(first[1]), 'constant multiplier price')
    require(determinant(first, second).is_zero(), 'dependent carrier rows')
    d, e, ph, qh, uh, vh, common, denominator = pair_data(first, second)
    require(
        (d, e) == (1337, 1338) and (ph, qh) == (uh, vh), 'carrier degrees and values'
    )
    pjet, qjet = (tangent_polynomial(p, d) for p in first)
    ujet, vjet = (tangent_polynomial(p, e) for p in second)
    require(
        ujet == (1 + X) * pjet and vjet == (1 + X) * qjet, 'tangent carrier identity'
    )
    require(qjet.content() == 1 and qjet[0] == qh, 'primitive tangent coefficients')
    endpoint_polynomial = ph * vjet + vh * pjet - uh * qjet - qh * ujet
    require(endpoint_polynomial == X * (ph * qjet - qh * pjet), 'all endpoint jets')
    divisor = certificate(common, int(endpoint_polynomial.content()))
    require(
        divisor == denominator and 230 % divisor != 0, 'complete-jet exact denominator'
    )
    checker.check(
        'paid primitive tangent carrier recovers the full denominator without a determinant',
        True,
    )

    try:
        check_row([A[0], A[1] + 1], series, cap, contact)
    except ArithmeticError:
        pass
    else:
        raise ArithmeticError('corrupt original row accepted')
    require(
        Fraction(ph, qh).denominator == denominator, 'independent denominator check'
    )
    checker.check(
        'contact corruption rejected and certificate read against reduced rational value',
        True,
    )


def main() -> int:
    """Run the complete finite check; propagate every failure."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        verify(checker)
    except (ArithmeticError, ValueError, TypeError, KeyError, OSError) as error:
        checker.check('all declared finite obligations', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
