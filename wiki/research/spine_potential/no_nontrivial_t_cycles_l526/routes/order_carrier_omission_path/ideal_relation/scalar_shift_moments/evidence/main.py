"""Exact scalar pencils and quadratic-moment saturation on nine fixed words.

Run from the repository root:
uv run --no-sync python -O wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/scalar_shift_moments/evidence/main.py

The deterministic full run takes a few seconds and writes no files. It uses
exact integers and Fractions, the shared Checker, and the explicitly imported
algebra helpers in all_cut_cancellation/evidence/main.py. It checks whole
multiplication norms, the coprime-cell valuation formula, integer carry
polynomials, a certified all-integer scalar minimum for one rational word,
and the complete image of the integer linear-relation lattice under the
quadratic moment. The general statements are proved on the owning page.
This is author corroboration, not independent verification or cycle exclusion.
"""

from __future__ import annotations

from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from itertools import pairwise
from math import comb, gcd
from pathlib import Path

from tools import Checker, evidence_parser

HELPER = Path(__file__).resolve().parents[2] / 'all_cut_cancellation/evidence/main.py'
SPEC = spec_from_file_location('scalar_moment_algebra', HELPER)
if SPEC is None or SPEC.loader is None:
    raise ImportError(f'Cannot load declared algebra helper {HELPER}')
algebra_helpers = module_from_spec(SPEC)
SPEC.loader.exec_module(algebra_helpers)
Algebra = algebra_helpers.Algebra
require = algebra_helpers.require
valuation = algebra_helpers.valuation


def odd_part(value: Fraction | int) -> Fraction:
    """Strip exactly the dyadic valuation, retaining every odd denominator."""
    value = Fraction(value)
    require(value != 0, 'nonzero odd-part input')
    return value / Fraction(2) ** valuation(value)


def interpolate(values: list[Fraction]) -> list[Fraction]:
    """Interpolate at consecutive integer nodes by exact differences."""
    differences = list(values)
    result = [Fraction(0)] * len(values)
    basis = [Fraction(1)]
    for j in range(len(values)):
        for i, value in enumerate(basis):
            result[i] += differences[0] * value
        differences = [y - x for x, y in pairwise(differences)]
        if j + 1 < len(values):
            following = [Fraction(0)] * (len(basis) + 1)
            for i, value in enumerate(basis):
                following[i] -= Fraction(j, j + 1) * value
                following[i + 1] += value / (j + 1)
            basis = following
    return result


def evaluate(coefficients: list[Fraction], value: Fraction | int) -> Fraction:
    """Evaluate an ascending polynomial."""
    result = Fraction(0)
    for coefficient in reversed(coefficients):
        result = result * value + coefficient
    return result


def bezout(values: list[int]) -> tuple[int, list[int]]:
    """Return a positive gcd and exact signed integer Bezout coefficients."""
    common, coefficients = 0, []
    for value in values:
        old_r, remainder = common, abs(value)
        old_s, s, old_t, t = 1, 0, 0, 1
        while remainder:
            quotient = old_r // remainder
            old_r, remainder = remainder, old_r - quotient * remainder
            old_s, s = s, old_s - quotient * s
            old_t, t = t, old_t - quotient * t
        coefficients = [old_s * entry for entry in coefficients]
        coefficients.append(old_t if value >= 0 else -old_t)
        common = old_r
    require(
        sum(x * y for x, y in zip(values, coefficients)) == common, 'Bezout identity'
    )
    return common, coefficients


def moment_lattice(word: tuple[int, ...], states: list[Fraction]) -> dict:
    """Construct the full moment image, including its attaining relation."""
    length, denominator = len(word), states[0].denominator
    require(
        all(x.denominator == denominator for x in states), 'common reduced denominator'
    )
    numerators = [int(x * denominator) for x in states]
    common, entrance = bezout(numerators)
    require(common == 1, 'primitive integer state numerators')
    squared = [value * value for value in numerators]
    center = sum(x * y for x, y in zip(entrance, squared))
    images = [value * value - value * center for value in numerators]
    image_gcd, coefficients = bezout(images)
    contraction = sum(x * y for x, y in zip(coefficients, numerators))
    relation = [x - contraction * y for x, y in zip(coefficients, entrance)]
    minors = [
        x * y * (y - x) for i, x in enumerate(numerators) for y in numerators[i + 1 :]
    ]
    minor_gcd = gcd(*minors) if minors else 0
    require(image_gcd == minor_gcd, 'image equals the gcd of all two-row minors')
    require(
        sum(x * y for x, y in zip(relation, numerators)) == 0,
        'attaining linear relation',
    )
    require(
        sum(x * y for x, y in zip(relation, squared)) == image_gcd,
        'attaining quadratic image',
    )
    require(
        (image_gcd == 0) == (len(set(states)) == 1),
        'zero image exactly at constant states',
    )
    if image_gcd:
        optimum = odd_part(image_gcd) / denominator**2
        require(
            odd_part(sum(x * y * y for x, y in zip(relation, states))) == optimum,
            'exact normalized optimum attained',
        )
    else:
        optimum = None
    difference_gcd = gcd(*(value - numerators[0] for value in numerators))
    exponent_gcd = gcd(*(exponent - min(word) for exponent in word))
    if length % 2 and image_gcd:
        require(
            image_gcd == difference_gcd,
            'odd-period image equals the state-difference gcd',
        )
        require(
            exponent_gcd > 0,
            'nonconstant odd-period word has positive exponent spread gcd',
        )
        require(
            (2 ** min(word) * (2**exponent_gcd - 1)) % image_gcd == 0,
            'exact exponent-difference bound',
        )
        if exponent_gcd == 1:
            require(
                optimum == Fraction(1, denominator**2),
                'unit exponent-difference gcd saturates exactly',
            )
    return {
        'q': denominator,
        'p': numerators,
        'd': image_gcd,
        'h': difference_gcd,
        'r': exponent_gcd,
        'relation': relation,
        'optimum': optimum,
    }


def reconstruct(word: tuple[int, ...]) -> dict:
    """Reconstruct every actual cut and keep the entire quotient algebra."""
    length, total = len(word), sum(word)
    delta = 2**total - 3**length
    algebra = Algebra(length, total)
    add, scale, multiply = algebra.add, algebra.scale, algebra.multiply
    cuts = []
    for i in range(length):
        coefficients, prefix = [Fraction(0)] * length, 0
        for j in range(length):
            coefficients[length - 1 - j] = Fraction(2**prefix)
            prefix += word[(i + j) % length]
        cuts.append(tuple(coefficients))
    states = [evaluate(list(cut), 3) / delta for cut in cuts]
    require(
        all(
            2 ** word[i] * states[(i + 1) % length] == 3 * states[i] + 1
            for i in range(length)
        ),
        'every unit-forcing row, including closure',
    )
    require(all(valuation(state) == 0 for state in states), 'odd dyadic-unit states')
    lattice = moment_lattice(word, states)
    record = {'word': word, 'states': states, 'delta': delta, 'lattice': lattice}
    if len(set(word)) == 1:
        require(lattice['d'] == 0, 'constant-word exception retained')
        return record
    gammas = [
        tuple(
            -cuts[i][j] * states[(i + length - 1 - j) % length] for j in range(length)
        )
        for i in range(length)
    ]
    defining = [Fraction(-(2**total))] + [Fraction(0)] * (length - 1) + [Fraction(1)]
    for i, gamma in enumerate(gammas):
        polynomial = [Fraction(0)] * (length + 1)
        for j, coefficient in enumerate(gamma):
            polynomial[j] += 3 * coefficient
            polynomial[j + 1] -= coefficient
        polynomial = [x - states[i] * y for x, y in zip(polynomial, defining)]
        require(polynomial == [*cuts[i], 0], 'unreduced cut-cofactor identity')
    factor = algebra_helpers.polynomial_gcd(list(cuts[0]), defining)
    degree = len(factor) - 1
    quotients = []
    for cut in cuts:
        quotient, remainder = algebra_helpers.divide(list(cut), factor)
        require(not remainder, 'common factor at every ordered cut')
        quotients.append(quotient)
    matrix = [
        [quotients[i][j] for i in range(length)]
        + [Fraction(3 if j == 0 else -1 if j == 1 else 0)]
        for j in range(length - degree)
    ]
    _, basis = algebra_helpers.kernel(matrix)
    vector = next(vector for vector in basis if vector[-1])
    lam, constant = vector[:-1], vector[-1]
    require(
        sum(x * y for x, y in zip(lam, states)) == 0,
        'all-cut relation evaluates to zero',
    )
    psi, upsilon = algebra.scalar(0), algebra.scalar(0)
    for coefficient, cut, gamma in zip(lam, cuts, gammas):
        psi = add(psi, scale(coefficient, multiply(cut, cut)))
        upsilon = add(upsilon, scale(coefficient, multiply(gamma, gamma)))
    h = add(algebra.scalar(3), scale(-1, algebra.basis(1)))
    h2 = multiply(h, h)
    require(
        algebra.norm(h) == -delta and psi == multiply(h2, upsilon),
        'full original-conductor factorization',
    )
    polynomial = interpolate(
        [algebra.norm(add(psi, scale(value, h2))) for value in range(length + 1)]
    )
    require(
        all(value.denominator == 1 for value in polynomial)
        and polynomial[-1] == delta**2,
        'integer full-norm polynomial and leading coefficient',
    )
    integral = lattice['q'] == 1
    if integral:
        require(
            all(value.denominator == 1 for gamma in gammas for value in gamma),
            'global integral cofactors',
        )
        require(
            all((value / delta**2).denominator == 1 for value in polynomial),
            'every norm-polynomial coefficient retains the conductor square',
        )
    for value in (
        Fraction(0),
        Fraction(1),
        Fraction(-1),
        Fraction(4),
        Fraction(-64),
        Fraction(1, 2),
        Fraction(5, 4),
    ):
        norm = algebra.norm(add(psi, scale(value, h2)))
        require(
            norm == evaluate(polynomial, value),
            'interpolated pencil agrees with a direct determinant',
        )
        require(
            norm == delta**2 * algebra.norm(add(upsilon, algebra.scalar(value))),
            'complete norm transfer at a scalar shift',
        )
        if norm:
            normalized = odd_part(norm)
            require(normalized.denominator == 1, 'normalized norm is an odd integer')
            if integral:
                require(
                    int(normalized) % delta**2 == 0,
                    'whole conductor retained under dyadic normalization',
                )
    unit_norm = evaluate(polynomial, 1)
    require(
        unit_norm != 0 and valuation(unit_norm) == 0,
        'unit shift repairs nonvanishing at every rank',
    )
    moment = sum(coefficient * state**2 for coefficient, state in zip(lam, states))
    numerator = sum(
        coefficient * evaluate(list(cut), 3) ** 2 for coefficient, cut in zip(lam, cuts)
    )
    require(
        numerator == delta**2 * moment and numerator.denominator == 1,
        'direct unreduced quadratic evaluation',
    )
    if integral:
        require(moment.denominator == 1, 'globally integral direct moment')
    record.update(
        {
            'factor': factor,
            'lambda': lam,
            'c': constant,
            'polynomial': polynomial,
            'upsilon': upsilon,
            'moment': moment,
            'normalized_moment': None if not moment else odd_part(moment),
        }
    )
    if gcd(length, total) == 1 and any(upsilon[1:]):
        mu = min(
            valuation(value) + Fraction(j * total, length)
            for j, value in enumerate(upsilon)
            if j and value
        )
        level = -((-mu.numerator) // mu.denominator)
        scalar = upsilon[0]
        modulus = 2**level
        centered = (-scalar.numerator * pow(scalar.denominator, -1, modulus)) % modulus
        if centered > modulus // 2:
            centered -= modulus
        carry = (scalar + centered) / modulus
        exponent = length * mu
        require(exponent.denominator == 1, 'integral complete norm valuation ceiling')
        for value in (
            centered,
            centered + modulus,
            centered - modulus,
            0,
            1,
            Fraction(1, 2),
        ):
            constant_term = scalar + value
            predicted = length * (
                mu if not constant_term else min(valuation(constant_term), mu)
            )
            actual = evaluate(polynomial, value)
            require(
                actual != 0 and valuation(actual) == predicted,
                'coprime-cell unique-minimum valuation formula',
            )
        carry_polynomial = [
            sum(
                polynomial[j] * comb(j, i) * centered ** (j - i) * modulus**i
                for j in range(i, length + 1)
            )
            / (delta**2 * Fraction(2) ** exponent)
            for i in range(length + 1)
        ]
        require(
            valuation(carry_polynomial[0]) == 0
            and all(
                not value or valuation(value) >= 1 for value in carry_polynomial[1:]
            ),
            'odd constant and even nonconstant dyadic carry coefficients',
        )
        if integral:
            require(
                carry.denominator == 1
                and all(value.denominator == 1 for value in carry_polynomial),
                'ordinary integer carry and polynomial use global q=1',
            )
        record.update(
            {
                'mu': mu,
                'level': level,
                'centered': centered,
                'carry': carry,
                'carry_polynomial': carry_polynomial,
            }
        )
    return record


def integer_control_minimum(record: dict) -> Fraction:
    """Certify the minimum over all integer shifts for the fixed cubic."""
    coefficients = record['polynomial']
    require(
        coefficients == [8650752, -2641920, 218304, 25], 'literal cubic coefficients'
    )
    require(3 * record['mu'] == 23, 'all-integer valuation ceiling')
    radius, target = 20000, 33
    # For t >= radius the expression below is a lower bound on |P(b)|.
    bracket = (
        25 * radius - 218304 - Fraction(2641920, radius) - Fraction(8650752, radius**2)
    )
    require(
        bracket > 0 and radius**2 * bracket > target * 2**23,
        'certified two-sided infinite integer tails',
    )
    best = None
    for value in range(-radius, radius + 1):
        norm = ((25 * value + 218304) * value - 2641920) * value + 8650752
        require(
            norm != 0 and valuation(norm) <= 23,
            'finite integer window keeps the proved valuation ceiling',
        )
        normalized = abs(odd_part(norm))
        if best is None or normalized < best:
            best = normalized
    require(
        best == target and abs(odd_part(evaluate(coefficients, 0))) == target,
        'exact all-integer minimum attained at zero',
    )
    return best / record['delta'] ** 2


def main() -> int:
    """Check the finite controls and their explicitly different domains."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    words = (
        (1, 2),
        (1, 2, 2),
        (1, 2, 1, 2, 2),
        (3, 1, 1),
        (1, 1, 1, 3, 1, 3),
        (1, 1, 1, 2, 1, 1, 4),
        (2, 3, 2, 1),
        (1, 2, 2, 1, 2, 2, 2, 1, 2, 2, 1, 2),
        (2, 2, 2),
    )
    records = [reconstruct(word) for word in words]
    for record in records:
        checker.check(
            f'exact scalar and complete moment interfaces at {record["word"]}',
            bool(record['states']),
        )
    minus, plus, five, failure, six, seven, rank_one, rank_three, repeated = records
    checker.check(
        'signed integral carry polynomial is exact',
        minus['carry_polynomial'] == [-73, -296, 2] and minus['carry'] == -74,
    )
    checker.check(
        'positive rational carry polynomial keeps its denominator',
        plus['carry_polynomial']
        == [Fraction(127, 25), Fraction(-924, 25), Fraction(1668, 25), 2]
        and plus['carry'] == Fraction(278, 25),
    )
    checker.check(
        'maximal dyadic valuation need not minimize the full normalized norm',
        integer_control_minimum(plus)
        == Fraction(33, 25)
        < abs(odd_part(evaluate(plus['polynomial'], plus['centered']))) / 25
        == Fraction(127, 25),
    )
    checker.check(
        'small signed direct moments on the initial positive controls',
        [record['normalized_moment'] for record in (plus, five, six)]
        == [Fraction(21, 25), Fraction(165, 169), Fraction(2079, 3481)],
    )
    checker.check(
        'positive primitive unit-forcing control refutes the unrestricted fixed-direction estimate',
        failure['states'] == [Fraction(49, 5), Fraction(19, 5), Fraction(31, 5)]
        and min(failure['states']) > 3
        and failure['lambda'] == [2, 3, -5]
        and failure['normalized_moment'] == Fraction(27, 5),
    )
    checker.check(
        'complete relation optimization attains the stated rational minima',
        plus['lattice']['optimum'] == Fraction(1, 25)
        and failure['lattice']['optimum'] == Fraction(3, 25),
    )
    checker.check(
        'negative odd-period integral control saturates at one',
        seven['lattice']['q'] == 1
        and seven['lattice']['r'] == 1
        and seven['lattice']['optimum'] == 1
        and all(state < 0 for state in seven['states']),
    )
    checker.check(
        'even-period exception is real',
        minus['lattice']['d'] == 70
        and minus['lattice']['h'] == 2
        and minus['lattice']['optimum'] == 35,
    )
    checker.check(
        'rank-loss controls use complete norms and a nonzero unit shift',
        len(rank_one['factor']) == 2
        and len(rank_three['factor']) == 4
        and evaluate(rank_one['polynomial'], 0) == 0
        and evaluate(rank_three['polynomial'], 0) == 0
        and evaluate(rank_one['polynomial'], 1) != 0
        and evaluate(rank_three['polynomial'], 1) != 0,
    )
    checker.check(
        'constant positive integral control keeps the zero-image alternative',
        repeated['states'] == [1, 1, 1]
        and repeated['lattice']['d'] == 0
        and repeated['lattice']['optimum'] is None,
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
