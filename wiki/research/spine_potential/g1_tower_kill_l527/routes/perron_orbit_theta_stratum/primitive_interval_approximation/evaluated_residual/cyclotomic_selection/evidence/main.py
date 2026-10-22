"""Exact evidence for signed growth and the cyclotomic-selector obstruction.

Default and --quick use the same fixed domain. The input trace_word.json
holds one binary word, its finite-field construction and its failed lift.
The checker regenerates them; it never searches binary words, writes files,
or reads cached success. The infinite arguments and the imported logarithmic
form theorem are not replaced by these finite checks.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import comb, gcd, isqrt
from pathlib import Path

from util import finite_field as ff

from tools import Checker, evidence_parser


def evaluate(poly: list[int] | list[Fraction], point: Fraction) -> Fraction:
    """Evaluate exactly in increasing coefficient order."""
    result = Fraction(0)
    for value in reversed(poly):
        result = result * point + value
    return result


def rho(value: Fraction) -> Fraction:
    """Return the real distance from [-2,0]."""
    return max(value, -value - 2, Fraction(0))


def valuation(value: Fraction) -> int:
    """Return the exact finite 2-adic valuation."""
    if not value:
        raise ValueError('zero has no finite valuation')
    numerator, denominator = abs(value.numerator), value.denominator
    return (numerator & -numerator).bit_length() - (
        denominator & -denominator
    ).bit_length()


def parameters(depth: int) -> tuple[int, int, Fraction, Fraction]:
    """Construct D, x, q, u without floating-point logarithms."""
    denominator = 3**depth
    exponent = denominator.bit_length() - 3
    numerator = 1 << exponent
    return (
        denominator,
        numerator,
        Fraction(numerator, denominator),
        Fraction(1 << depth, denominator),
    )


def signed_orbits(checks: Checker) -> None:
    """Check two signs on three prescribed finite rational cylinders."""
    profiles = [
        ([6, 6, 7, 7, 8, 8], [0, 1, 1, 0, 1, 0], 1),
        ([10, 11, 11, 12, 12, 13, 13], [1, 0, 1, 1, 0, 1, 0], 5),
        ([16, 17, 17, 18], [0, 1, 0, 1], 7),
    ]
    for case, (depths, bits, base_denominator) in enumerate(profiles):
        linear, offset, total = 1, 0, 0
        for depth, bit in zip(depths, bits, strict=True):
            denominator, numerator, _, _ = parameters(depth)
            offset = denominator * offset + base_denominator * (
                denominator - (1 << depth)
            ) * (1 << total)
            linear *= denominator
            total += numerator.bit_length() - 1 + bit
        modulus = 1 << (total + 1)
        residue = ((1 << total) - offset) * pow(linear, -1, modulus) % modulus
        for sign, start in [(1, residue + modulus), (-1, residue - 2 * modulus)]:
            current = start
            initial = rho(Fraction(current, base_denominator))
            product = Fraction(1)
            checks.check(f'cylinder {case} sign {sign}: escaped initially', initial > 0)
            for index, (depth, bit) in enumerate(zip(depths, bits, strict=True)):
                denominator, numerator, point, unit = parameters(depth)
                value = Fraction(current, base_denominator)
                divisor = numerator << bit
                dividend = denominator * current + base_denominator * (
                    denominator - (1 << depth)
                )
                if not checks.check(
                    f'cylinder {case}/{sign}/{index}: integer step',
                    dividend % divisor == 0,
                ):
                    return
                following = dividend // divisor
                next_value = Fraction(following, base_denominator)
                multiplier = 1 / (point * (1 << bit))
                product *= multiplier
                checks.check(
                    f'cylinder {case}/{sign}/{index}: exact depth',
                    valuation(value + 1) == depth,
                )
                checks.check(
                    f'cylinder {case}/{sign}/{index}: affine identity',
                    next_value == multiplier * (value + 1 - unit),
                )
                checks.check(
                    f'cylinder {case}/{sign}/{index}: signed expansion',
                    rho(next_value) >= multiplier * rho(value),
                )
                checks.check(
                    f'cylinder {case}/{sign}/{index}: iterated bound',
                    rho(next_value) >= initial * product,
                )
                current = following
    denominator, numerator, point, unit = parameters(6)
    fixed = -Fraction(denominator - 64, denominator - numerator)
    checks.check(
        'fixed-depth negative control', fixed == -Fraction(665, 601) and rho(fixed) == 0
    )
    checks.check('fixed-depth affine identity', (fixed + 1 - unit) / point == fixed)
    checks.check('fixed-depth entrance hypothesis fails', fixed.denominator >= (1 << 6))


def monic_division(dividend: list[int], divisor: list[int]) -> list[int]:
    """Divide exactly by a monic integer polynomial."""
    work = dividend[:]
    quotient = [0] * (len(work) - len(divisor) + 1)
    for index in range(len(quotient) - 1, -1, -1):
        scale = work[index + len(divisor) - 1]
        quotient[index] = scale
        for j, value in enumerate(divisor):
            work[index + j] -= scale * value
    if any(work):
        raise ValueError('non-exact cyclotomic division')
    return quotient


def cyclotomics(maximum: int) -> dict[int, list[int]]:
    """Construct cyclotomic polynomials using their product identity."""
    result: dict[int, list[int]] = {}
    for order in range(1, maximum + 1):
        poly = [-1] + [0] * (order - 1) + [1]
        for divisor in range(1, order):
            if order % divisor == 0:
                poly = monic_division(poly, result[divisor])
        result[order] = poly
    return result


def value_bounds(checks: Checker) -> None:
    """Check the elementary factor estimates at exact rational points."""
    polys = cyclotomics(15)
    orders = [2, 3, 4, 5, 6, 8, 12, 15]
    points = [
        Fraction(1, 8),
        Fraction(1, 2),
        Fraction(99, 100),
        Fraction(1),
        Fraction(101, 100),
        Fraction(2),
        Fraction(8),
    ]
    for order in orders:
        poly = polys[order]
        degree = len(poly) - 1
        checks.check(
            f'Phi_{order}(1) positive integer', evaluate(poly, Fraction(1)) >= 1
        )
        for point in points:
            checks.check(
                f'Phi_{order} bound at {point}',
                abs(evaluate(poly, point)) * 3**degree >= (1 + point) ** degree,
            )
    checks.check(
        'Phi_1 is excluded from the positive-root bound',
        evaluate(polys[1], Fraction(1)) == 0,
    )
    for depth in [6, 17]:
        _, _, point, _ = parameters(depth)
        for order in orders:
            poly = polys[order]
            degree = len(poly) - 1
            for exponent in [-3, 0, 4, 15]:
                for stride in [1, 2, 5]:
                    coefficients = [Fraction(0)] * (stride * degree + 1)
                    for j, coefficient in enumerate(poly):
                        coefficients[stride * j] = coefficient * Fraction(2) ** (
                            exponent * j
                        )
                    norm = sum(
                        abs(value) * Fraction(2) ** (-j)
                        for j, value in enumerate(coefficients)
                    )
                    ratio = abs(evaluate(coefficients, point)) / norm
                    checks.check(
                        f'composition d{depth} m{order} u{exponent} v{stride}',
                        ratio >= (2 * point) ** (stride * degree) / 3**degree,
                    )
        for exponent, stride in [(3, 1), (4, 1), (15, 5), (-3, 2)]:
            checks.check(
                f'binomial nonzero d{depth} u{exponent} v{stride}',
                Fraction(2) ** exponent * point**stride != 1,
            )


def small_field_controls(checks: Checker) -> None:
    """Check complete short periods and the exceptional initial trace."""
    for modulus in [[2, 1, 1], [1, 2, 0, 1]]:
        degree = len(modulus) - 1
        period = (3**degree - 1) // 2
        checks.check(f'field degree {degree}: primitive', ff.is_primitive(modulus))
        signs, bits = ff.trace_word(modulus, period + 1)
        checks.check(
            f'field degree {degree}: normalized start', signs[0] == 1 and signs[-1] == 1
        )
        checks.check(
            f'field degree {degree}: period flip count',
            sum(bits) == 2 * 3 ** (degree - 2),
        )
        checks.check(f'field degree {degree}: gcd', gcd(period, sum(bits)) <= 2)
    checks.check('rank control with row swap', ff.rank([[0, 1], [1, 0]], 5) == 2)
    checks.check('rank deficient control', ff.rank([[1, 2], [2, 4]], 5) == 1)
    checks.check(
        'exact linear solve control', ff.solve([[1, 1], [1, 2]], [1, 0], 3) == [2, 2]
    )


def positive_feedback(checks: Checker) -> None:
    """Check specified matching tails, the empty tail and mixed signs."""
    cases = [
        ([0, 1] * 6, 7, 2),
        ([1] * 7, 4, 1),
        ([0, 1, 0, 1], 3, 1),
        ([0, 1, 1] * 5, 9, 3),
    ]
    for index, (bits, cap, lag) in enumerate(cases):
        count = len(bits) + 1
        coefficients = [1]
        for bit in bits:
            coefficients.append(coefficients[-1] << bit)
        matching = bits[cap + 1 : count - 1] == bits[cap + 1 - lag : count - 1 - lag]
        checks.check(f'feedback {index}: prescribed tail match', matching)
        gamma = coefficients[cap + 1] // coefficients[cap + 1 - lag]
        qpoly = [1] + [0] * (lag - 1) + [-gamma]
        product = [
            coefficients[n] - (gamma * coefficients[n - lag] if n >= lag else 0)
            for n in range(count)
        ]
        checks.check(f'feedback {index}: integer contact', not any(product[cap + 1 :]))
        checks.check(
            f'feedback {index}: height',
            max(map(abs, [*qpoly, *product[: cap + 1]])) <= 1 << cap,
        )
        norm = 1 + Fraction(gamma, 1 << lag)
        checks.check(f'feedback {index}: norm bound', norm <= 2)
        for depth in [6, 17]:
            _, _, point, _ = parameters(depth)
            value = evaluate(qpoly, point)
            eta = (1 - 2 * point) * value / (norm * (2 * point) ** count)
            checks.check(
                f'feedback {index}/d{depth}: positive width',
                value >= 1 - 2 * point and eta > (2 * point) ** (-count) / 8,
            )
    bits = [1, 0, 0, 1, 1, 1, 1, 0]
    coefficients = [1]
    for bit in bits:
        coefficients.append(coefficients[-1] << bit)
    denominator = [1, -10, 24, -16, 16, -16]
    checks.check(
        'mixed-sign control: no repeated tail at degree5',
        all(bits[6:] != bits[6 - lag : 8 - lag] for lag in range(1, 6)),
    )
    checks.check(
        'mixed-sign control: exact degree5 contact9',
        all(
            sum(denominator[j] * coefficients[n - j] for j in range(6)) == 0
            for n in range(6, 9)
        ),
    )
    checks.check(
        'continuous-ratio countercontrol',
        Fraction(1, 2) * 1 + Fraction(1, 2) * 2 == Fraction(3, 2),
    )


def bernstein_polynomial(beta: list[int]) -> list[int]:
    """Expand the integer basis z^j(1-2z)^(L-j)."""
    cap = len(beta) - 1
    result = [0] * (cap + 1)
    for j, value in enumerate(beta):
        for i in range(cap - j + 1):
            result[j + i] += value * comb(cap - j, i) * (-2) ** i
    return result


def bernstein_controls(checks: Checker) -> None:
    """Check the half-degree failure and two exact feasible cone rows."""
    coefficients = [1, 1, 1, 2, 2, 2, 4, 8, 16, 32, 32]
    bad = [1, -10, 24, -16, 16, -16]
    matrix = [[coefficients[n - j] for j in range(6)] for n in range(6, 11)]
    checks.check('half-degree cone control: rank5', ff.rank(matrix, 5) == 5)
    checks.check(
        'half-degree cone control: complete kernel generator',
        all(sum(a * b for a, b in zip(row, bad, strict=True)) == 0 for row in matrix),
    )
    bad_beta = [1, 0, -16, -32, 0, 16]
    checks.check(
        'half-degree cone control: mixed unique coordinates',
        bernstein_polynomial(bad_beta) == bad and min(bad_beta) < 0 < max(bad_beta),
    )
    good_beta = [0, 1, 8, 24, 32, 16, 0]
    good = bernstein_polynomial(good_beta)
    checks.check(
        'degree6 cone control: stated denominator', good == [0, 1, -2, 0, 0, 0, 0]
    )
    good_product = [
        sum(good[j] * coefficients[n - j] for j in range(min(n, 6) + 1))
        for n in range(11)
    ]
    checks.check(
        'degree6 cone control: stated numerator and contact',
        good_product == [0, 1, -1, -1, 0, -2, -2, 0, 0, 0, 0],
    )
    asset = Path(__file__).parent / 'assets' / 'bernstein_row.json'
    data = json.loads(asset.read_text())
    trace = json.loads((asset.parent / 'trace_word.json').read_text())
    checks.check(
        'Bernstein trace-prefix input',
        data['cap'] == 32
        and len(data['bits']) == 63
        and ''.join(map(str, data['bits'])) == trace['bits'][:63],
    )
    beta = [0] * 33
    for j, value in zip(data['support'], data['beta'], strict=True):
        beta[j] = value
    checks.check(
        'Bernstein trace-prefix nonnegative coordinates',
        min(beta) >= 0 and max(beta) > 0,
    )
    qpoly = bernstein_polynomial(beta)
    trace_coefficients = [1]
    for bit in data['bits']:
        trace_coefficients.append(trace_coefficients[-1] << bit)
    product = [
        sum(qpoly[j] * trace_coefficients[n - j] for j in range(min(n, 32) + 1))
        for n in range(64)
    ]
    checks.check('Bernstein trace-prefix exact contact64', not any(product[33:]))
    checks.check(
        'Bernstein trace-prefix primitive height',
        gcd(*qpoly) == 1 and max(map(abs, [*qpoly, *product[:33]])).bit_length() == 90,
    )
    edge_ratio = Fraction(qpoly[-1], qpoly[0])
    numerator, denominator = abs(edge_ratio.numerator), edge_ratio.denominator
    checks.check(
        'Bernstein trace-prefix is outside the cyclotomic class',
        (numerator & (numerator - 1)) != 0 or (denominator & (denominator - 1)) != 0,
    )
    checks.check(
        'Bernstein trace-prefix has mixed feedback signs',
        any(value > 0 for value in qpoly[1:]) and any(value < 0 for value in qpoly[1:]),
    )
    for label, row, count, cap in [('small', good, 11, 6), ('trace', qpoly, 64, 32)]:
        norm = sum(abs(value) * Fraction(2) ** (-j) for j, value in enumerate(row))
        for depth in [6, 17]:
            _, _, point, _ = parameters(depth)
            ratio = evaluate(row, point) / norm
            eta = (1 - 2 * point) * ratio / (2 * point) ** count
            checks.check(
                f'Bernstein {label}/d{depth}: width theorem',
                ratio >= Fraction(4) ** (-cap)
                and eta
                > Fraction(1, 2) * Fraction(4) ** (-cap) * (2 * point) ** (-count),
            )
    mutated = qpoly[:]
    mutated[0] += 1
    checks.check(
        'Bernstein coefficient mutation breaks contact',
        sum(mutated[j] * trace_coefficients[33 - j] for j in range(33)) != 0,
    )


def trace_obstruction(checks: Checker) -> None:
    """Reconstruct the single full-size witness and its failed mod9 lift."""
    path = Path(__file__).parent / 'assets' / 'trace_word.json'
    data = json.loads(path.read_text())
    modulus = data['modulus']
    exponent, depth, start = 17, 17, 2048
    count = (16 * start + depth - 1) // depth
    base_cap = 5 * count // 8
    slack = isqrt(count * count // depth)
    if slack * slack * depth < count * count:
        slack += 1
    cap = base_cap + slack
    order = 3**exponent - 1
    period = order // 2
    small_degree = 1 + exponent * (exponent + 1) // 2
    checks.check(
        'fixed parameter identity',
        (count, base_cap, slack, cap) == (1928, 1205, 468, 1673),
    )
    checks.check('shifted plateau fits', count <= start - 1)
    checks.check(
        'retained input parameters',
        data['field_degree'] == exponent
        and data['count'] == count
        and data['cap'] == base_cap,
    )
    checks.check('fixed field polynomial', modulus == [1, 2] + [0] * 15 + [1])
    if not checks.check(
        'field irreducibility and primitivity', ff.is_primitive(modulus)
    ):
        return
    signs, bits = ff.trace_word(modulus, count)
    checks.check(
        'retained word regenerated',
        ''.join(map(str, bits)) == data['bits'] and len(bits) == count - 1,
    )
    checks.check(
        'no nonnegative-feedback row at enlarged degree',
        all(
            bits[cap + 1 :] != bits[cap + 1 - lag : count - 1 - lag]
            for lag in range(1, cap + 1)
        ),
    )
    trace_zero = ff.trace([1], modulus)
    scale = pow((1 + trace_zero * trace_zero) % 3, -1, 3)
    for index in [0, 1, 16, 17, 18, 53, 309, count - 1]:
        direct = ff.trace(ff.power([0, 1], index, modulus), modulus)
        checks.check(
            f'direct trace at {index}',
            signs[index] == (1 + direct * direct) * scale % 3,
        )
    coefficients, c5, c9 = [1], [1], [1]
    for bit in bits:
        coefficients.append(coefficients[-1] << bit)
        c5.append(c5[-1] * (1 << bit) % 5)
        c9.append(c9[-1] * (1 << bit) % 9)
    checks.check(
        'actual powers of two reduce to the trace word',
        [value % 3 for value in coefficients] == signs,
    )
    checks.check(
        'auxiliary residue streams',
        [value % 5 for value in coefficients] == c5
        and [value % 9 for value in coefficients] == c9,
    )
    den = ff.recurrence(signs[: 2 * small_degree + 4])
    checks.check(
        'retained recurrence regenerated',
        den == data['denominator_mod3']
        and len(den) - 1 == small_degree
        and den[0] == 1,
    )
    num = [
        sum(den[j] * signs[n - j] for j in range(n + 1)) % 3
        for n in range(small_degree)
    ]
    checks.check('retained numerator regenerated', num == data['numerator_mod3'])
    checks.check(
        'complete modular contact',
        all(
            sum(den[j] * signs[n - j] for j in range(small_degree + 1)) % 3 == 0
            for n in range(small_degree, count)
        ),
    )
    checks.check('modular rational function is reduced', ff.gcd(num, den) == [1])
    pole = ff.power([0, 1], order - 2, modulus)
    checks.check(
        'pole has exact order N',
        ff.power(pole, period, modulus) == [1]
        and all(
            ff.power(pole, period // p, modulus) != [1]
            for p in ff.prime_divisors(period)
        ),
    )
    checks.check(
        'noncancelled high-order pole',
        ff.evaluate(den, pole, modulus) == [0]
        and ff.evaluate(num, pole, modulus) != [0],
    )
    checks.check(
        'strict enlarged-degree obstruction',
        cap + small_degree < count and period > 8 * cap * cap,
    )
    ones = 2 * 3 ** (exponent - 2)
    checks.check(
        'global denominator degree premise',
        gcd(period, ones) <= 2 and period // 2 > count - base_cap - 1,
    )
    degree = count - base_cap - 1
    matrix = [[c5[n - j] for j in range(degree + 1)] for n in range(degree + 1, count)]
    actual_rank = ff.rank(matrix, 5)
    checks.check(
        'full degree-722 obstruction modulo5',
        actual_rank == degree + 1 == data['degree_branch_rank_mod5'] == 723,
    )
    residual = [
        sum(den[j] * c9[n - j] for j in range(small_degree + 1)) % 9
        for n in range(small_degree + 1, count)
    ]
    if not checks.check(
        'mod9 lift residual divisible by3', all(value % 3 == 0 for value in residual)
    ):
        return
    matrix = [
        [signs[n - j] for j in range(1, small_degree + 1)]
        for n in range(small_degree + 1, 2 * small_degree + 1)
    ]
    rhs = [(-value // 3) % 3 for value in residual[:small_degree]]
    delta = [0, *ff.solve(matrix, rhs, 3)]
    checks.check('retained unique lift digits', delta == data['lift_delta_mod3'])
    checks.check(
        'lift system solved exactly',
        all(
            sum(a * b for a, b in zip(row, delta[1:], strict=True)) % 3 == value
            for row, value in zip(matrix, rhs, strict=True)
        ),
    )
    lifted = [(a + 3 * b) % 9 for a, b in zip(den, delta, strict=True)]
    failures = [
        n
        for n in range(small_degree + 1, count)
        if sum(lifted[j] * c9[n - j] for j in range(small_degree + 1)) % 9
    ]
    if not checks.check('normalized lift fails', bool(failures)):
        return
    first = failures[0]
    value = sum(lifted[j] * c9[first - j] for j in range(small_degree + 1)) % 9
    checks.check(
        'exact first lift failure',
        first == data['lift_first_failure'] == 309 and value == 6,
    )
    mutated = den[:]
    mutated[0] = (mutated[0] + 1) % 3
    checks.check(
        'denominator mutation breaks modular contact',
        any(
            sum(mutated[j] * signs[n - j] for j in range(small_degree + 1)) % 3
            for n in range(small_degree, count)
        ),
    )


def main() -> int:
    """Run every exact check, including under Python optimization."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    signed_orbits(checks)
    value_bounds(checks)
    small_field_controls(checks)
    positive_feedback(checks)
    bernstein_controls(checks)
    trace_obstruction(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
