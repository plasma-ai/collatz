"""Check L773's literal qualifying window and finite arithmetic anchors.

Domain: the two literal seed strings in assets/first_stage.json, the first
three period pairs, and the explicit constants used in the written proof.
All arithmetic is integral, rational, or over F_5. Dependencies: python-flint,
the standard library, tools.Checker, and the unchanged primitive-order-basis
helper named below. No outputs are written. Runtime is normally a few seconds.

From the repository root:
  uv run --no-sync python -O \
    wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/\
sum_modulus_selection/nested_antiperiodic/evidence/main.py

This does not enumerate an infinite source, run the exhaustive effective
seed-choice algorithm, or computationally prove the multiscale graph bound.
Those are mathematical arguments in L773/_proof.md.
"""

from __future__ import annotations

import importlib.util
import json
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
from typing import TypedDict

from flint import ctx, nmod_poly

from tools import Checker, evidence_parser

ctx.threads = 1
HERE = Path(__file__).resolve().parent
HELPER = HERE.parents[1] / 'primitive_order_basis/evidence/util/primitive.py'
spec = importlib.util.spec_from_file_location('primitive', HELPER)
if spec is None or spec.loader is None:
    raise RuntimeError('primitive helper unavailable')
primitive = importlib.util.module_from_spec(spec)
spec.loader.exec_module(primitive)


class Expected(TypedDict):
    """Exact finite values supplied with the literal seed strings."""

    prefix_length: int
    initial_complexity: int
    denominator_degree: int
    jump_length: int
    jump_before_after: list[int]
    level: int
    matrix_ranks: list[int]
    selector_exponents: list[int]
    maximum_label_multiplicity: int
    selected_nonloop_edges: int
    signed_runs: int
    maximum_score_numerator: int
    maximum_run: list[int]


class LiteralData(TypedDict):
    """The complete input schema of the retained first-stage witness."""

    L: int
    M: int
    b: str
    c: str
    expected: Expected


def require(condition: bool, message: str) -> None:
    """Reject a failed mathematical obligation, including under python -O."""
    if not condition:
        raise ArithmeticError(message)


def signs(text: str, length: int) -> list[int]:
    """Decode and validate a complete literal sign string."""
    require(len(text) == length and set(text) <= {'+', '-'}, 'literal signs')
    return [1 if value == '+' else -1 for value in text]


def next_periods(stage: int, retained: int) -> tuple[int, int]:
    """The finite search whose termination is proved on the claim page."""
    total = 2
    while True:
        for exponent_a in range(1, total):
            exponent_b = total - exponent_a
            left, right = 11**exponent_a, 2 * 7**exponent_b
            if (
                5 * left >= 4 * right
                and 4 * left <= 5 * right
                and min(left, right) >= max(1000 * retained, 49**stage)
            ):
                return left, right
        total += 1


def squared_polynomial(values: list[int]) -> nmod_poly:
    """Substitute X squared into a finite sign polynomial over F_5."""
    coefficients = [0] * (2 * len(values) - 1)
    coefficients[::2] = values
    return nmod_poly(coefficients, 5)


def order_holds(
    coefficients: list[int], terms: list[tuple[int, int]], start: int, stop: int,
) -> bool:
    """Check every integer coefficient equation in a closed order interval."""
    return all(
        sum(weight * coefficients[position - degree] for degree, weight in terms)
        == 0
        for position in range(start, stop + 1)
    )


def literal_checks(data: LiteralData) -> dict[str, object]:
    """Reconstruct and check every declared property of the finite witness."""
    left, right = data['L'], data['M']
    b, c = signs(data['b'], left), signs(data['c'], right)
    size, minimum = left + right, min(left, right)
    expected = data['expected']
    coefficients, labels = [1], [None]
    for position in range(3 * size):
        coefficients.extend([
            (-1) ** (position // left) * b[position % left],
            (-1) ** (position // right) * c[position % right],
        ])
        labels.extend([('b', position % left), ('c', position % right)])
    require(len(coefficients) - 1 == expected['prefix_length'], 'prefix length')
    degrees = sorted([0, 2 * left, 2 * right, 2 * size])
    require(degrees == expected['selector_exponents'], 'selector exponents')
    require(len(set(degrees)) == 4, 'height one')
    require(4 % 5 != 0 and 4 % 23 != 0, 'escape at both primes')
    terms = [(degree, 1) for degree in degrees]
    require(
        order_holds(coefficients, terms, 2 * size + 1, 6 * size),
        'full integer recurrence interval',
    )

    x = nmod_poly([0, 1], 5)
    seed_b, seed_c = nmod_poly(b, 5), nmod_poly(c, 5)
    top_b, remainder_b = divmod(1 + x**left, 1 + x**(left // 11))
    top_c, remainder_c = divmod(1 + x**right, 1 + x**(right // 7))
    require(remainder_b.is_zero() and remainder_c.is_zero(), 'top factors exact')
    require(
        top_b.degree() == 10 * left // 11
        and top_c.degree() == 6 * right // 7,
        'top degrees',
    )
    require(
        seed_b.gcd(top_b).degree() == seed_c.gcd(top_c).degree() == 0,
        'no top-factor cancellation',
    )
    den_b, den_c = 1 + x**(2 * left), 1 + x**(2 * right)
    require(den_b.gcd(den_c).degree() == 0, 'channel denominators coprime')
    denominator = den_b * den_c
    numerator = squared_polynomial(b) * den_c + x * squared_polynomial(c) * den_b
    degree = denominator.degree() - denominator.gcd(numerator).degree()
    difference_numerator, remainder = divmod(
        (1 - x) * numerator - b[0] * denominator, x,
    )
    require(remainder.is_zero(), 'difference numerator divides by X')
    require(difference_numerator.degree() < denominator.degree(), 'proper series')
    require(
        denominator.degree() - denominator.gcd(difference_numerator).degree() == degree,
        'differencing retains reduced denominator',
    )
    require(degree == expected['denominator_degree'], 'literal denominator degree')
    t = 2 * (left // 11 + right // 7)
    require(degree >= 2 * size - t, 'denominator lower bound')
    differences = [
        coefficients[index] - coefficients[index - 1]
        for index in range(2, len(coefficients))
    ]
    profile = primitive.complexity_profile(differences, 5)
    require(
        profile[2 * minimum - 1] == expected['initial_complexity'] > t,
        'initial complexity',
    )
    require(profile[2 * degree] == degree, 'complexity attained by twice degree')
    jump = next(index for index, value in enumerate(profile) if value == degree)
    require(jump == expected['jump_length'], 'first attainment')
    require(
        profile[jump] > profile[jump - 1]
        and [profile[jump - 1], profile[jump]] == expected['jump_before_after'],
        'actual strict jump',
    )
    require(jump == profile[jump] + profile[jump - 1], 'jump identity')
    level = (jump + 1) // 2
    require(size < level <= 2 * size and level == expected['level'], 'usable level')
    ranks = primitive.window_ranks(coefficients, level, 5)
    require(ranks == expected['matrix_ranks'] == [level, level + 1], 'direct ranks')

    recurrence_certificates = []
    for length in [jump - 1, jump]:
        claimed = profile[length]
        at_claim = primitive.recurrence_ranks(differences[:length], claimed, 5)
        below = primitive.recurrence_ranks(differences[:length], claimed - 1, 5)
        require(at_claim[0] == at_claim[1], 'recurrence exists at claimed order')
        require(below[0] < below[1], 'recurrence impossible one order below')
        recurrence_certificates.append([length, claimed, at_claim, below])

    signed = primitive.signed_runs(coefficients, level)
    maximum = signed['maximum']
    require(signed['runs'] == expected['signed_runs'], 'complete signed-run count')
    require(maximum['bound'] == expected['maximum_score_numerator'], 'maximum score')
    require(
        [maximum[key] for key in ['i', 'k', 'R', 'sign']] == expected['maximum_run'],
        'resolved maximum run',
    )
    require(maximum['bound'] < 25 * level, 'strict low-collision inequality')
    require(243**250 > 2**1981, 'beta exceeds 231/250')

    multiplicity = max(Counter(labels[1:]).values())
    require(multiplicity == expected['maximum_label_multiplicity'] <= 7, 'multiplicity')
    nonloops = 0
    endpoint = 6 * size
    for lag in range(1, endpoint):
        if lag % 2:
            positions = range(1, endpoint + 1 - lag)
        elif (lag // 2) % left:
            positions = range(1, endpoint + 1 - lag, 2)
        else:
            require((lag // 2) % right != 0, 'no common-period lag')
            positions = range(2, endpoint + 1 - lag, 2)
        for position in positions:
            require(labels[position] != labels[position + lag], 'selected edge nonloop')
            nonloops += 1
    require(nonloops == expected['selected_nonloop_edges'], 'all first-stage edges')

    # These alter the checked property, not merely a success-summary field.
    changed = coefficients[:]
    changed[3 * level] *= -1
    require(
        not order_holds(changed, terms, 2 * level + 1, 3 * level),
        'flipped source coefficient must break the order equations',
    )
    require(
        not order_holds(coefficients, terms[:-1], 2 * level + 1, 3 * level),
        'missing selector term must break the order equations',
    )
    require(profile[jump - 1] == profile[jump - 2], 'preceding index is not a jump')
    return {
        'level': level,
        'ranks': ranks,
        'jump': jump,
        'recurrence_certificates': recurrence_certificates,
        'score_numerator': maximum['bound'],
        'nonloop_edges': nonloops,
    }


def constant_checks() -> list[list[int]]:
    """Check the schedule and finite anchors for the written estimates."""
    actual, retained = [], 0
    for stage in range(1, 4):
        left, right = next_periods(stage, retained)
        actual.append([left, right])
        retained = 6 * (left + right)
    require(actual == [
        [121, 98],
        [1771561, 1647086],
        [25937424601, 27682574402],
    ], 'deterministic period search')
    for prime, exponent, order in [(11, 1, 5), (11, 2, 55), (7, 1, 6), (7, 2, 42)]:
        modulus = prime**exponent
        require(pow(5, order, modulus) == 1, 'order divides claimed value')
        require(
            all(pow(5, smaller, modulus) != 1 for smaller in range(1, order)),
            'order is minimal',
        )
    require((5**5 - 1) % 121 != 0 and (5**6 - 1) % 49 != 0, 'lifting valuations')
    require(
        Fraction(47, 231) - Fraction(1, 1000) > Fraction(1, 5),
        'complexity probability exponent',
    )
    require(10**3 < 2**10 and 243**10 > 2**79, 'logarithm comparisons')
    require(
        (Fraction(1, 2) - Fraction(63, 4000) - Fraction(1, 3)) * 11 >= Fraction(1, 2),
        'nonloop inequality at smallest permitted R',
    )
    cutoff = (54 * 128)**2
    require(cutoff == 47775744, 'endpoint cutoff')
    require(6 * 54**6 * 129**5 < 2**79, 'first endpoint block')
    require(Fraction(130, 129)**5 / 2 < Fraction(3, 5), 'endpoint tail ratio')
    stage_tail = Fraction(1, 2**7) / (1 - Fraction(1, 2**470))
    endpoint_tail = Fraction(15 * 54**6 * 129**5, 2**128)
    require(
        stage_tail < Fraction(1, 64)
        and endpoint_tail < Fraction(1, 2**47)
        and stage_tail + endpoint_tail < Fraction(1, 32),
        'total effective bad-event bound',
    )
    require(70 * cutoff < 2 * 49 * 12000**2, 'third-stage eligibility threshold')
    return actual


def three_block_checks() -> int:
    """Compare the new seed formula with literal shortcut parity cylinders."""
    for depths, expected_carry in [([2, 2, 3], 2348), ([3, 2, 2], 1736)]:
        slope, offset = Fraction(1), Fraction(0)
        for depth in depths:
            multiplier = Fraction(3**depth, 2**(depth + 1))
            slope, offset = multiplier * slope, multiplier * offset + Fraction(1, 2)
        require(
            slope == Fraction(2187, 1024) and offset == Fraction(expected_carry, 1024),
            'exact three-block affine map',
        )
    slope, offset = Fraction(1), Fraction(0)
    for _ in range(3):
        slope, offset = Fraction(9, 8) * slope, Fraction(9, 8) * offset + Fraction(1, 2)
    require(
        slope == Fraction(729, 512) and offset == Fraction(217, 128)
        and Fraction(1736, 1024) == offset,
        'varying-composition calibration has a common translation',
    )
    checked = 0
    for length in range(1, 8):
        modulus = 2**(10 * length)
        alpha = 1024 * pow(2187, -1, modulus) % modulus
        for source in product([-1, 1], repeat=length):
            # Independent parity-cylinder carry, in x=z-1 coordinates.
            carry, ones, elapsed = 0, 0, 0
            for sign in source:
                depths = [2, 2, 3] if sign == 1 else [3, 2, 2]
                for depth in depths:
                    for parity in [1] * depth + [0]:
                        carry = 3**parity * carry + parity * 2**elapsed
                        ones += parity
                        elapsed += 1
            require(elapsed == 10 * length and ones == 7 * length, 'block totals')
            cylinder_z = (1 - carry * pow(3**ones, -1, modulus)) % modulus
            series = sum(sign * pow(alpha, index, modulus)
                         for index, sign in enumerate(source)) % modulus
            formula_z = (
                -2042 * pow(1163, -1, modulus)
                -34 * pow(243, -1, modulus) * series
            ) % modulus
            require(cylinder_z == formula_z, 'seed formula versus parity cylinder')
            wrong_sign = (
                -2042 * pow(1163, -1, modulus)
                +34 * pow(243, -1, modulus) * series
            ) % modulus
            require(cylinder_z != wrong_sign, 'reversed source-sign transfer rejected')
            checked += 1
    require(checked == 254, 'complete declared binary source grid')
    require(
        gcd(243, 1163) == gcd(2042, 1163) == gcd(1024, 1163) == 1,
        'modular forcing units',
    )
    require(2187 - 1024 == 1163 and 2187**2 < 2**23, 'modulus and height margin')
    require(2 % 1163 != 0 and 4 % 1163 != 0, 'both selector families escape')
    return checked


def main() -> int:
    """Run the complete finite evidence and propagate every failure."""
    parser = evidence_parser(__doc__, quick=False)
    parser.parse_args()
    checker = Checker()
    data = json.loads((HERE / 'assets/first_stage.json').read_text())
    try:
        result = literal_checks(data)
        checker.check(
            'literal selector, good stage, actual jump, independent minimality ranks, '
            'fullness, nontrapping, complete signed scan, label edges and mutations',
            True,
        )
        print(json.dumps(result, sort_keys=True))
    except (ArithmeticError, KeyError, TypeError, ValueError) as error:
        checker.check('literal finite certificate', False, str(error))
    try:
        periods = constant_checks()
        checker.check('period schedule, field orders and effective-tail constants', True)
        print(f'period pairs: {periods}')
    except ArithmeticError as error:
        checker.check('proof arithmetic anchors', False, str(error))
    try:
        checked = three_block_checks()
        checker.check('three-block affine transfer, parity cylinders and modulus', True)
        print(f'three-block source prefixes checked: {checked}')
    except ArithmeticError as error:
        checker.check('three-block transfer', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
