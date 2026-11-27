# evidence: entry
"""Exact projected coefficient modules and positive cyclic-pencil controls.

Run from the repository root with uv run --no-sync python -O and this path.
Uses python-flint and the local projection builder, with no saved inputs.
The full domain uses both specified noise tapes through n=24, quotient
closure through n=12, sign/multiplier controls, explicit positive
countermodels through h=10, and Hankel-clock controls through h=4.
Integer Taylor controls reuse the freshly computed Thue jet profiles at
n=6,12,24. The quick domain uses n=6 and countermodel orders at most 2.
The index-scale comparisons concern returned witnesses, not minima.
It proves no H1 supplier or cofinal height rate.
"""

from __future__ import annotations

import json
from itertools import combinations
from math import comb, gcd, lcm, prod
from pathlib import Path

from flint import fmpq, fmpq_mat, fmpz_mat, fmpz_poly
from projected_minors import polynomial as interpolate_primitive
from util.projected_cosets import (
    Projection,
    evaluate,
    noise_function,
    projections,
    require,
    value_coset,
)

from tools import Checker, evidence_parser


def valuation(number: int, prime: int = 2) -> int:
    """Return an exact finite prime valuation, refusing zero."""
    number = abs(int(number))
    if not number:
        raise ArithmeticError('a finite valuation was required')
    result = 0
    while number % prime == 0:
        number //= prime
        result += 1
    return result


def row_basis(checker: Checker, rows: list[list[int]]) -> fmpz_mat:
    """Certify both containments for a full coefficient row basis."""
    matrix = fmpz_mat(rows)
    hermite, transform = matrix.hnf(transform=True)
    require(checker, 'exact HNF transformation', hermite == transform * matrix)
    nonzero = [
        [int(hermite[i, j]) for j in range(hermite.ncols())]
        for i in range(hermite.nrows())
        if any(hermite[i, j] for j in range(hermite.ncols()))
    ]
    require(checker, 'full coefficient row rank', len(nonzero) == matrix.ncols())
    basis = fmpz_mat(nonzero)
    coordinates = fmpq_mat(matrix) * fmpq_mat(basis).inv()
    require(
        checker,
        'every generator has integral basis coordinates',
        all(x.q == 1 for x in coordinates.entries()),
    )
    return basis


def odd_saturation(checker: Checker, basis: fmpz_mat) -> tuple[fmpz_mat, int]:
    """Construct Gamma+2^sigma Z^d and certify its exact odd lifts."""
    size = basis.ncols()
    sigma = valuation(int(basis.det()))
    rows = [[int(basis[i, j]) for j in range(size)] for i in range(size)]
    rows.extend([[int(i == j) << sigma for j in range(size)] for i in range(size)])
    saturated = row_basis(checker, rows)
    require(
        checker,
        'odd saturation retains exactly the dyadic index',
        abs(int(saturated.det())) == 1 << sigma,
    )
    lifts = fmpq_mat(saturated) * fmpq_mat(basis).inv()
    require(
        checker,
        'saturation rows have odd lifts to the original lattice',
        all(int(x.q) % 2 == 1 for x in lifts.entries()),
    )
    inclusion = fmpq_mat(basis) * fmpq_mat(saturated).inv()
    require(
        checker,
        'the original lattice is contained in its saturation',
        all(x.q == 1 for x in inclusion.entries()),
    )
    return saturated, sigma


def jet_minima(
    checker: Checker, rows: list[list[int]], bank: int, precision: int
) -> list[int]:
    """Compute uncapped exact minima using a sufficient bank residue."""
    degree, modulus = len(rows[0]) - 1, 1 << precision
    weights = []
    for k in range(degree + 1):
        values = [
            sum(
                comb(j, k) * row[j] * pow(bank, j - k, modulus)
                for j in range(k, degree + 1)
            )
            % modulus
            for row in rows
        ]
        require(checker, 'at least one uncapped value in each jet', any(values))
        weights.append(min(valuation(value) for value in values if value))
    return weights


def quotient_scale(checker: Checker, rows: list[list[int]]) -> dict[str, int]:
    """Keep actual primitive scalars when testing multiplication closure."""
    polynomial, degree = rows[0], len(rows[0]) - 1
    leading = polynomial[-1]
    require(checker, 'base minor has full degree', leading != 0)
    remainders = [
        [leading * row[j] - row[-1] * polynomial[j] for j in range(degree)]
        for row in rows
    ]
    content = gcd(*(c for row in remainders for c in row))
    require(checker, 'nonzero quotient lattice', content != 0)
    remainders = [[c // content for c in row] for row in remainders]
    basis = fmpq_mat(row_basis(checker, remainders))
    action = fmpq_mat(degree, degree)
    for i in range(degree - 1):
        action[i, i + 1] = 1
    for j in range(degree):
        action[degree - 1, j] = -fmpq(polynomial[j], leading)
    conjugated = basis * action * basis.inv()
    scale = lcm(*(int(x.q) for x in conjugated.entries()))
    require(
        checker,
        'computed quotient scaling clears every entry',
        all((scale * x).q == 1 for x in conjugated.entries()),
    )
    away = scale >> valuation(scale)
    v3 = valuation(away, 3)
    away //= 3**v3
    return {
        'closure_scale_bits': scale.bit_length(),
        'closure_v2': valuation(scale),
        'closure_v3': v3,
        'closure_away_bits': away.bit_length(),
    }


def saturated_certificate(
    checker: Checker, bank: int, precision: int, records: list[Projection], a: int
) -> dict:
    """Certify a primitive value coset in the ORIGINAL generator module."""
    rows = [record[2] for record in records]
    basis = row_basis(checker, rows)
    saturated, sigma = odd_saturation(checker, basis)
    exponent = min(record[0] for record in records)
    modulus = 1 << precision
    sat_records = []
    for i in range(saturated.nrows()):
        row = [int(saturated[i, j]) for j in range(saturated.ncols())]
        value = evaluate(row, bank, modulus)
        # A residue zero at this precision still has zero value character.
        exact_or_lower = valuation(value) if value else precision
        sat_records.append((exact_or_lower, (i,), row))
    require(
        checker,
        'odd saturation preserves the least finite value',
        min(record[0] for record in sat_records) == exponent,
    )
    result = value_coset(checker, bank, precision, sat_records, a=a)
    inverse = fmpq_mat(basis).inv()
    for coefficients_key, value_key in (
        ('coefficients', 'value'),
        ('cone_coefficients', 'cone_value'),
    ):
        primitive = [int(c) for c in result[coefficients_key]]
        value = result[value_key]
        require(
            checker, 'primitive value does not exceed class value', value <= exponent
        )
        scaled = [c << (exponent - value) for c in primitive]
        coordinates = fmpq_mat([scaled]) * inverse
        require(
            checker,
            'primitive direction has an odd lift into the original value class',
            all(int(x.q) % 2 for x in coordinates.entries()),
        )
        require(
            checker,
            'lifted direction has the original exact value character',
            evaluate(scaled, bank, 1 << (exponent + 1)) == 1 << exponent,
        )
    weights = jet_minima(checker, rows, bank, precision)
    defect = sigma - sum(weights)
    require(checker, 'jet-index defect is nonnegative', defect >= 0)
    # Restore the dyadic factor removed by full primitive normalization.
    # This lift belongs to the saturated value-E class, as checked above.
    class_norm_bits = result['norm_bits'] + exponent - result['value']
    require(
        checker,
        'dyadic lift preserves the primitive margin exactly',
        exponent - class_norm_bits == result['margin_lower'],
    )
    return dict(
        gamma_index_v2=sigma,
        jet_minima=weights,
        jet_defect=defect,
        class_norm_bits=class_norm_bits,
        index_scale_error_numerator=class_norm_bits * len(weights) - sigma,
        index_scale_error_denominator=len(weights),
        **result,
    )


def index_scale_comparison(checker: Checker, result: dict) -> None:
    """Check only the stated finite observations about computed witnesses."""
    dimension = len(result['jet_minima'])
    sigma = result['gamma_index_v2']
    require(
        checker,
        'finite primitive witness bit length lies within three of the index scale',
        abs(dimension * result['norm_bits'] - sigma) <= 3 * dimension,
    )
    require(
        checker,
        'finite value-class witness bit length lies within four of the index scale',
        abs(result['index_scale_error_numerator']) <= 4 * dimension,
    )


def taylor_countermodel(
    checker: Checker, bank: int, weights: list[int], defect: int = 0
) -> dict:
    """Realize any profile and defect at an integer bank, without H1."""
    h, exponent = len(weights) - 1, weights[0]
    precision = max(weights) + 16
    rows = [
        [
            (1 << weight) * comb(k, j) * (-bank) ** (k - j) if j <= k else 0
            for j in range(h + 1)
        ]
        for k, weight in enumerate(weights)
    ]
    require(
        checker,
        'Taylor basis has the asserted exact index',
        abs(int(fmpz_mat(rows).det())) == 1 << sum(weights),
    )
    for k, row in enumerate(rows):
        for j in range(h + 1):
            jet = sum(comb(i, j) * row[i] * bank ** (i - j) for i in range(j, h + 1))
            require(
                checker,
                'integer Taylor basis has its single prescribed nonzero jet',
                jet == ((1 << weights[k]) if j == k else 0),
            )
    if defect:
        require(checker, 'a positive defect uses two Taylor coordinates', h >= 1)
        rows[0] = [x + y for x, y in zip(rows[0], rows[1])]
        rows[1] = [x << defect for x in rows[1]]
    require(
        checker,
        'the Taylor-coordinate congruence realizes exactly the prescribed defect',
        abs(int(fmpz_mat(rows).det())) == 1 << (sum(weights) + defect),
    )
    records = [
        (exponent if k == 0 else precision, (k,), row) for k, row in enumerate(rows)
    ]
    result = saturated_certificate(checker, bank, precision, records, 3)
    require(
        checker,
        'integer Taylor model retains the complete profile and prescribed defect',
        result['jet_minima'] == weights
        and result['jet_defect'] == defect
        and result['gamma_index_v2'] == sum(weights) + defect,
    )
    for coefficient_key, value_key in (
        ('coefficients', 'value'),
        ('cone_coefficients', 'cone_value'),
    ):
        coefficients = list(map(int, result[coefficient_key]))
        actual = sum(c * bank**j for j, c in enumerate(coefficients))
        norm = sum(abs(c) for c in coefficients)
        require(
            checker,
            'integer Taylor witness has the exact nonzero value and ceiling',
            actual != 0
            and valuation(actual) == result[value_key]
            and (1 << result[value_key]) <= abs(actual) <= norm * bank**h,
        )
    return dict(kind='taylor_countermodel', bank=str(bank), h=h, **result)


def countermodel(checker: Checker, a: int, h: int, offset: int) -> dict:
    """Replay the proved positive cyclic-pencil family, not a reset orbit."""
    slopes = [a ** (offset + i) for i in range(1, h + 1)]
    exponents = [s.bit_length() for s in slopes]
    constants = [(1 << b) - s for b, s in zip(exponents, slopes)]
    factors = [fmpz_poly([c, s]) for c, s in zip(constants, slopes)]
    base = prod(factors, start=fmpz_poly([1]))
    polynomials = [base]
    for i in range(h):
        other = factors[:]
        other[i] += 1 << exponents[i]
        polynomials.append(prod(other, start=fmpz_poly([1])))
    rows = [list(map(int, polynomial.coeffs())) for polynomial in polynomials]
    require(
        checker,
        'every countermodel minor is primitive with positive coefficients',
        all(gcd(*row) == 1 and all(c > 0 for c in row) for row in rows),
    )
    exponent = sum(exponents)
    sigma = sum((h - i) * b for i, b in enumerate(exponents))
    require(
        checker,
        'countermodel base attains the exact integer norm ceiling',
        sum(rows[0]) == 1 << exponent,
    )
    require(
        checker,
        'countermodel exchanges have the next value valuation',
        all(sum(row) == 1 << (exponent + 1) for row in rows[1:]),
    )
    resultants = [
        abs(slopes[i] * constants[j] - slopes[j] * constants[i])
        for i in range(h)
        for j in range(i + 1, h)
    ]
    determinant = abs(int(fmpz_mat(rows).det()))
    require(
        checker,
        'whole coefficient determinant equals the resultant formula',
        determinant == prod(slopes) * (1 << exponent) * prod(resultants),
    )
    require(checker, 'exact countermodel dyadic index', valuation(determinant) == sigma)
    weights = jet_minima(checker, rows, 1, exponent + 16)
    require(
        checker,
        'every jet bound is attained and there is no local defect',
        weights == [sum(exponents[: h - k]) for k in range(h + 1)]
        and sum(weights) == sigma,
    )
    diagonal = [-fmpq(c, s) for c, s in zip(constants, slopes)]
    exchange = [fmpq(1 << b, s) for b, s in zip(exponents, slopes)]
    krylov = fmpq_mat(
        [[diagonal[i] ** k * exchange[i] for i in range(h)] for k in range(h)]
    )
    require(
        checker,
        'bounded negative operator and bounded exchange vector have full Krylov rank',
        all(-1 < t < 0 for t in diagonal)
        and all(1 < w < 2 for w in exchange)
        and krylov.det() != 0,
    )
    # Actual column-replacement determinants, independently of the product builder.
    for x in (0, 1, 2):
        matrix = fmpq_mat(
            [[int(i == j) * factors[i](x) for j in range(h)] for i in range(h)]
        )
        require(checker, 'base pencil determinant', matrix.det() == base(x))
        for i in range(h):
            replaced = fmpq_mat(matrix)
            for k in range(h):
                replaced[k, i] = factors[k](x) + (1 << exponents[k])
            require(
                checker,
                'actual one-column exchange minor',
                replaced.det() == polynomials[i + 1](x),
            )
    # Retain a nonzero value class: a zero polynomial cannot explain its failure.
    records = [(exponent + bool(i), (i,), row) for i, row in enumerate(rows)]
    certificate = saturated_certificate(checker, 1, exponent + 16, records, a)
    require(
        checker,
        'saturated countermodel has no false positive primitive margin',
        not certificate['positive_margin'] and not certificate['cone_positive_margin'],
    )
    require(
        checker,
        'small mean index coexists with the integer obstruction',
        exponent * (h + 1) - (sigma + 1) > 0,
    )
    return {
        'kind': 'countermodel',
        'a': a,
        'h': h,
        'offset': offset,
        'E': exponent,
        'sigma': sigma,
        'jet_weights': weights,
        'mean_gap_numerator': exponent * (h + 1) - (sigma + 1),
        'mean_gap_denominator': h + 1,
    }


def clock_countermodel(checker: Checker, a: int, h: int) -> dict:
    """Retain Hankel overlap and H1 clocks; explicitly reject the carry law."""
    slopes, constants, odd_clock, clock = [1], [0], [0], [0]
    for j in range(1, 3 * h - 1):
        s = 20 + (j - 1) * (j + 2) // 2
        t = j * (j + 5) // 2
        slope = a**s
        rounded = (((1 << (j + 1)) - 1) * slope) // (1 << (t + j))
        rounded -= 1 - rounded % 2
        if rounded % a == 0:
            rounded -= 2
        constant = (1 << t) * rounded - slope
        require(
            checker,
            'clock model has a positive multiplier-unit constant and an odd bank value',
            constant > 0 and gcd(constant, a) == 1 and rounded > 0 and rounded % 2 == 1,
        )
        require(
            checker,
            'clock model uses the depth and gap clock identities',
            s - odd_clock[-1] == (20 if j == 1 else j) and t - clock[-1] == j + 2,
        )
        require(
            checker,
            'clock model has the stated real rounding bound',
            (1 << (t + j + 4)) < slope,
        )
        require(
            checker,
            'normalized constants strictly increase and stay below one',
            constants[-1] * slope < constant * slopes[-1] and constant < slope,
        )
        slopes.append(slope)
        constants.append(constant)
        odd_clock.append(s)
        clock.append(t)
    require(
        checker,
        'clock control explicitly fails the first reset carry equation',
        constants[1] != 1,
    )
    rows = []
    for columns in combinations(range(2 * h), h):

        def determinant(x: int, columns: tuple[int, ...] = columns) -> fmpq:
            return fmpq_mat(
                [
                    [slopes[i + j] * x + constants[i + j] for j in columns]
                    for i in range(h)
                ]
            ).det()

        coefficients, raw = interpolate_primitive(
            [determinant(x) for x in range(h + 1)]
        )
        require(
            checker,
            'clock control interpolation and nonzero primitive polynomial',
            bool(coefficients) and raw(h + 1) == determinant(h + 1),
        )
        raw_value = determinant(1)
        require(
            checker,
            'clock control minor has its unique reverse-assignment valuation',
            raw_value.q == 1
            and raw_value != 0
            and valuation(int(raw_value.p))
            == sum(clock[i + columns[h - 1 - i]] for i in range(h)),
        )
        value, norm = sum(coefficients), sum(abs(c) for c in coefficients)
        require(
            checker,
            'clock control keeps the nonzero integer value and its ceiling',
            value != 0 and (1 << valuation(value)) <= abs(value) <= norm,
        )
        rows.append(coefficients + [0] * (h + 1 - len(coefficients)))
    _, rank = fmpq_mat(rows).rref()
    require(
        checker, 'finite clock-control family has full coefficient rank', rank == h + 1
    )
    return {
        'kind': 'clock_countermodel',
        'a': a,
        'h': h,
        'minors': len(rows),
        'coefficient_rank': rank,
        'first_carry_residual': constants[1] - 1,
    }


def main() -> int:
    """Run the declared finite tests; all assertions remain live under -O."""
    parser = evidence_parser(__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    checker, reports = Checker(), []
    orders = (6,) if args.quick else (6, 9, 12, 18, 24)
    for name in ('thue', 'rand1'):
        for n in orders:
            _, bank, precision, records = projections(
                checker, n, noise_function(name), family='exchange'
            )
            result = saturated_certificate(checker, bank, precision, records, 3)
            index_scale_comparison(checker, result)
            require(
                checker,
                'saturated projected class has positive finite certificates',
                result['positive_margin']
                and result['positive_cover_margin']
                and result['cone_positive_margin'],
            )
            if n <= 12:
                closure = quotient_scale(checker, [r[2] for r in records])
                require(
                    checker,
                    'integer quotient closure fails but its obstruction is odd',
                    closure['closure_scale_bits'] > 1 and closure['closure_v2'] == 0,
                )
                result.update(closure)
            reports.append(
                dict(kind='projection', noise=name, n=n, a=3, eta=1, **result)
            )
            if name == 'thue' and n in (6, 12, 24):
                for integer_bank in (1, 3, 27, (1 << 61) - 1):
                    for defect in sorted({0, result['jet_defect']}):
                        reports.append(
                            dict(
                                profile_n=n,
                                **taylor_countermodel(
                                    checker, integer_bank, result['jet_minima'], defect
                                ),
                            )
                        )
    for a, eta in ((3, -1), (5, 1)):
        for n in (6,) if args.quick else (6, 9, 12):
            _, bank, precision, records = projections(
                checker, n, noise_function('thue'), a=a, eta=eta, family='exchange'
            )
            result = saturated_certificate(checker, bank, precision, records, a)
            index_scale_comparison(checker, result)
            require(
                checker,
                'rebuilt sign or multiplier control retains a positive finite class',
                result['positive_margin'] and result['cone_positive_margin'],
            )
            reports.append(
                dict(kind='projection', noise='thue', n=n, a=a, eta=eta, **result)
            )
    for a in (3, 5):
        for h in (1, 2) if args.quick else (1, 2, 3, 6, 10):
            for offset in (1, h * h):
                reports.append(countermodel(checker, a, h, offset))
        for h in (1, 2) if args.quick else (1, 2, 3, 4):
            reports.append(clock_countermodel(checker, a, h))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(reports, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
