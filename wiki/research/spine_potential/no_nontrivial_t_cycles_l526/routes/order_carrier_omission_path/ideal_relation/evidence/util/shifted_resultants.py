"""Exact finite controls for shifted resultants and integer interpolation.

Called by the owner's main.py. Small polynomials use rational arithmetic;
the large scalar lift uses integers and never constructs its full resultant.
Its strict budget failure follows from the proved integer-spacing bound and
the exact inequalities checked here. These are author checks, not a test of
the unknown positive integral complement or of the unproved coupling there.
"""

from __future__ import annotations

from fractions import Fraction
from math import comb, factorial, gcd, lcm, prod

from tools import Checker


def word_data(word: tuple[int, ...]) -> tuple[int, int, int, int, int]:
    """Compute the literal original numerator and gcd without factoring."""
    rho, power, total = 0, 1, 0
    for exponent in word:
        rho = 3 * rho + power
        power <<= exponent
        total += exponent
    delta = power - 3 ** len(word)
    return len(word), total, delta, rho, gcd(delta, rho)


def orbit(word: tuple[int, ...]) -> list[Fraction]:
    """The actual rational unit-forcing fixed point, with its full denominator."""
    _, _, delta, rho, _ = word_data(word)
    value = Fraction(rho, delta)
    result = []
    for exponent in word:
        result.append(value)
        value = (3 * value + 1) / 2**exponent
    if value != result[0]:
        raise ValueError('The rational orbit did not close.')
    return result


def multiply(left: list[Fraction], right: list[Fraction]) -> list[Fraction]:
    """Multiply small polynomials in ascending coefficient order."""
    result = [Fraction(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def root_polynomial(points: list[Fraction]) -> list[Fraction]:
    """Construct the complete monic polynomial, not a selected component."""
    result = [Fraction(1)]
    for point in points:
        result = multiply(result, [-point, Fraction(1)])
    return result


def linear_substitution(
    polynomial: list[Fraction], slope: Fraction, offset: Fraction
) -> list[Fraction]:
    """Compose a small polynomial with its stated affine argument."""
    result = [Fraction(0)]
    for coefficient in reversed(polynomial):
        result = multiply(result, [offset, slope])
        result[0] += coefficient
    while len(result) > 1 and not result[-1]:
        result.pop()
    return result


def determinant(matrix: list[list[Fraction]]) -> Fraction:
    """Rational elimination on the small Cauchy and interpolation matrices."""
    work = [list(row) for row in matrix]
    result = Fraction(1)
    for column in range(len(work)):
        pivot_row = next(
            (row for row in range(column, len(work)) if work[row][column]), None
        )
        if pivot_row is None:
            return Fraction(0)
        if pivot_row != column:
            work[pivot_row], work[column] = work[column], work[pivot_row]
            result = -result
        pivot = work[column][column]
        result *= pivot
        for row in range(column + 1, len(work)):
            factor = work[row][column] / pivot
            for j in range(column + 1, len(work)):
                work[row][j] -= factor * work[column][j]
    return result


def v2(value: int) -> int:
    """The exact valuation of a nonzero integer."""
    value = abs(value)
    if value == 0:
        raise ValueError('A zero valuation input has no finite value.')
    return (value & -value).bit_length() - 1


def pair_data(points: list[Fraction], shift: Fraction) -> tuple[Fraction, Fraction]:
    """Direct discriminant and ordered resultant, including diagonal terms."""
    disc = prod((x - y) ** 2 for i, x in enumerate(points) for y in points[i + 1 :])
    resultant = prod(x + shift - y for x in points for y in points)
    return Fraction(disc), Fraction(resultant)


def check_small_controls(checker: Checker) -> None:
    """Full branch, sign, conductor-scaling and translation controls."""
    controls = (
        ((1, 1, 1, 2, 1, 4), 295, 745, 5, 59),
        ((1,) + (2,) * 7, 26207, 30581, 1, 26207),
        ((1, 1, 1, 2, 1, 1, 4), -139, 2363, 139, 1),
        ((2,), 1, 1, 1, 1),
        ((2,) * 5, 781, 781, 781, 1),
    )
    identity = branches = monicity = pair_transport = anchors = scaling = True
    interpolation = determinants = valuations = signs = True
    minus_denominator = 0
    for word, expected_delta, expected_rho, expected_g, expected_q in controls:
        k, a, delta, rho, g = word_data(word)
        points = orbit(word)
        outputs = points[1:] + points[:1]
        polynomial = root_polynomial(points)
        identity &= (delta, rho, g, abs(delta) // g) == (
            expected_delta,
            expected_rho,
            expected_g,
            expected_q,
        )
        monicity &= all(c.denominator == 1 for c in polynomial) == (expected_q == 1)
        source_product = target_product = [Fraction(1)]
        for exponent in sorted(set(word)):
            indices = [i for i, e in enumerate(word) if e == exponent]
            source = root_polynomial([points[i] for i in indices])
            target = root_polynomial([outputs[i] for i in indices])
            left = linear_substitution(
                source, Fraction(2**exponent, 3), Fraction(-1, 3)
            )
            branches &= [3 ** len(indices) * c for c in left] == [
                2 ** (exponent * len(indices)) * c for c in target
            ]
            source_product = multiply(source_product, source)
            target_product = multiply(target_product, target)
        branches &= source_product == target_product == polynomial

        for forcing in (1, 7):
            sources = [forcing * x for x in points]
            targets = [forcing * y for y in outputs]
            for i in range(k):
                for j in range(k):
                    for shift in (Fraction(0), Fraction(1), Fraction(2, 3)):
                        pair_transport &= 3 * (sources[i] - sources[j] + shift) == (
                            2 ** word[i] * targets[i]
                            - 2 ** word[j] * targets[j]
                            + 3 * shift
                        )
                anchors &= (sources[i] + 1) / sources[i] == (
                    (2 ** word[i] * targets[i] - forcing + 3)
                    / (2 ** word[i] * targets[i] - forcing)
                )
        boundary = prod((x + 1) / x for x in points)
        anchors &= boundary == Fraction(2**a, 3**k) * prod(
            1 + Fraction(2, 2**e) / y for e, y in zip(word, outputs, strict=True)
        )
        disc, resultant = pair_data(points, Fraction(1))
        disc_rho, resultant_rho = pair_data(
            [delta * x for x in points], Fraction(delta)
        )
        scaling &= disc_rho == delta ** (k * (k - 1)) * disc
        scaling &= resultant_rho == delta ** (k * k) * resultant
        if len(set(points)) != k:
            signs &= word == (2,) * 5 and disc == 0 and resultant == 1
            continue
        if not resultant:
            raise ValueError('A named distinct-root shift resultant vanished.')
        cauchy = [[1 / (x + 1 - y) for y in points] for x in points]
        derivatives = [
            prod(x - y for j, y in enumerate(points) if i != j)
            for i, x in enumerate(points)
        ]
        translation = [
            [
                prod(x + 1 - y for y in points) * cauchy[i][j] / derivatives[j]
                for j in range(k)
            ]
            for i, x in enumerate(points)
        ]
        interpolation &= all(
            sum(translation[i][j] * points[j] ** power for j in range(k))
            == (x + 1) ** power
            for i, x in enumerate(points)
            for power in range(k)
        )
        determinants &= determinant(translation) == 1
        determinants &= (
            determinant(cauchy) == (-1) ** (k * (k - 1) // 2) * disc / resultant
        )
        if expected_q == 1:
            signs &= all(x.denominator == 1 and x.numerator % 2 for x in points)
            determinants &= determinant(cauchy) == disc / abs(resultant)
            valuations &= all(
                v2(entry.numerator) - v2(entry.denominator)
                == -v2(derivatives[j].numerator)
                for row in translation
                for j, entry in enumerate(row)
            )
            if delta < 0:
                minus_denominator = lcm(
                    *(x.denominator for row in translation for x in row)
                )
                signs &= all(x < -1 for x in points) and 0 < boundary < 1
                signs &= boundary == Fraction(1289945088, 1574702129)
            else:
                signs &= word == (2,) and boundary == 2 and disc / abs(resultant) == 1
    checker.check(
        'shifted-resultant controls retain original gcds and denominators', identity
    )
    checker.check('complete monic branch polynomial identities', branches and monicity)
    checker.check(
        'branchwise pair transport cancels the exact forcing constant', pair_transport
    )
    checker.check('anchored identities retain their exact forcing constant', anchors)
    checker.check('both homogeneous conductor scaling exponents', scaling)
    checker.check(
        'point-specific translation and both determinant identities',
        interpolation and determinants,
    )
    checker.check(
        'exact translation valuations and attained minus-control denominator',
        valuations and minus_denominator == 121225724928000,
    )
    checker.check(
        'positive, negative and repeated-root exceptions remain distinct', signs
    )


def check_interpolation_costs(checker: Checker) -> None:
    """Exact parity, factorial, and degree controls beyond the cycle fixtures."""
    spacing = denominator = degree = two_point = True
    for k in range(2, 13):
        points = [Fraction(2 * i + 1) for i in range(k)]
        disc, resultant = pair_data(points, Fraction(1))
        ratio = disc / abs(resultant)
        bound = prod((1 - Fraction(1, 4 * r * r)) ** (-(k - r)) for r in range(1, k))
        valuation_bound = k * (k - 1) + 2 * sum(v2(factorial(j)) for j in range(1, k))
        spacing &= 1 < ratio <= bound
        denominator &= (
            resultant.numerator % 2 != 0
            and v2(ratio.numerator) >= valuation_bound
            and ratio.denominator > 1
            and ratio.denominator * bound >= 2**valuation_bound
        )
    for r in range(1, 9):
        gap = 2**r
        points = [Fraction(1), Fraction(1 + gap)]
        disc, resultant = pair_data(points, Fraction(1))
        ratio = disc / abs(resultant)
        translation = [
            [1 - Fraction(1, gap), Fraction(1, gap)],
            [-Fraction(1, gap), 1 + Fraction(1, gap)],
        ]
        two_point &= (
            ratio == Fraction(gap * gap, gap * gap - 1)
            and ratio.denominator == gap * gap - 1
            and determinant(translation) == 1
            and lcm(*(x.denominator for row in translation for x in row)) == gap
        )
        degree &= (
            all(comb(gap, j) % 2 == 0 for j in range(1, gap)) and comb(gap, gap) == 1
        )
    checker.check('exact spacing products on eleven odd integer root sets', spacing)
    checker.check('reduced denominator and factorial valuation costs', denominator)
    checker.check('two-point height and translation denominator witnesses', two_point)
    checker.check(
        'integer-valued separation threshold at degrees 2 through 256', degree
    )


def decorated_word(n: int) -> tuple[int, ...]:
    """The literal L725 word at p=n and q=n+1."""
    count = 2 * n * (n + 1)
    bits = [
        int(
            (j % 2 == 0 and j // 2 % n == 0)
            or (j % 2 == 1 and (j - 1) // 2 % (n + 1) == 0)
        )
        for j in range(count)
    ]
    return tuple(
        e for j in range(count) for e in (2, 1, 2 + bits[(j + 1) % count] - bits[j])
    )


def check_modular_controls(checker: Checker) -> None:
    """Test arbitrary modular lifts and the stronger common-forcing witness."""
    word = decorated_word(10)
    k, _, delta, _, g = word_data(word)
    residue = 0
    lifts = []
    for i, exponent in enumerate(word):
        odd_lift = residue if residue % 2 else residue + g
        lifts.append(2 * g * i + odd_lift)
        residue = (3 * residue + 1) * pow(2**exponent, -1, g) % g
    checker.check(
        'modular lift closes even when the original gcd and denominator share a prime',
        gcd(delta // g, g) == 11
        and residue == 0
        and len(set(lifts)) == k
        and all(x > 0 and x % 2 for x in lifts)
        and all(
            (2**e * lifts[(i + 1) % k] - 3 * lifts[i] - 1) % g == 0
            for i, e in enumerate(word)
        ),
    )

    n = 64
    word = decorated_word(n)
    k, a, delta, rho, g = word_data(word)
    q_w = delta // g
    fp = 32 ** (2 * n) - 27 ** (2 * n)
    fq = 32 ** (2 * (n + 1)) - 27 ** (2 * (n + 1))
    quotient = Fraction(29, 2) * (
        Fraction(1, 5)
        + Fraction(27 ** (2 * n - 1), fp)
        + Fraction(32 * 27 ** (2 * n), fq)
    )
    entrance = (
        (k, a) == (24960, 41600)
        and quotient == Fraction(rho, delta)
        and Fraction(29, 10) < quotient < 3
        and gcd(q_w, g) == 1
        and (g.bit_length(), q_w.bit_length()) == (40319, 1282)
    )
    checker.check(
        'literal n=64 original modulus, denominator and geometric formula', entrance
    )
    if not entrance:
        raise ValueError('The large-control entrance failed before scalar inversion.')
    multiplier = pow(q_w, -1, g)
    if multiplier % 2 == 0:
        multiplier += g
    forcing = multiplier * q_w
    start = multiplier * (rho // g)
    value = start
    seen = set()
    close_pair = []
    edges = True
    for index, exponent in enumerate(word):
        edges &= value > 0 and value % 2 == 1
        seen.add(value)
        if index in (6, 9):
            close_pair.append(value)
        next_value, remainder = divmod(3 * value + forcing, 2**exponent)
        edges &= remainder == 0 and (2**exponent * next_value - 3 * value - 1) % g == 0
        value = next_value
    checker.check(
        '24960 distinct positive odd entries with exact common forcing',
        edges and value == start and len(seen) == k,
    )
    prefix_length = 0
    prefix_sum = 0
    while word[(6 + prefix_length) % k] == word[(9 + prefix_length) % k]:
        prefix_sum += word[(6 + prefix_length) % k]
        prefix_length += 1
        if prefix_length == k:
            raise ValueError('The selected word pair had no first differing exponent.')
    next_minimum = min(word[6 + prefix_length], word[9 + prefix_length])
    checker.check(
        'matched exponent prefixes realize the integer-valued degree charge',
        (prefix_length, prefix_sum, next_minimum) == (374, 623, 2)
        and v2(close_pair[0] - close_pair[1]) == prefix_sum + next_minimum == 625,
    )
    checker.check(
        'unit forcing holds only modulo the original gcd, not exactly or modulo Delta',
        forcing > 1
        and forcing % 2 == 1
        and (forcing - 1) % g == 0
        and (forcing - 1) % delta != 0,
    )
    lower, upper = a - 10 * (2 * n + 1) - 1, 46
    checker.check(
        'strict failure of the proposed 64-budget on the modular relaxation',
        lower == 40309
        and g > 2**lower
        and 2 * a * k * (k + 1) < 2**upper
        and (lower - 64 * upper) * 56 > 81 * k,
    )


def check_shifted_resultants(checker: Checker) -> None:
    """Run the finite checks; the owner propagates Checker.finish()."""
    check_small_controls(checker)
    check_interpolation_costs(checker)
    check_modular_controls(checker)
