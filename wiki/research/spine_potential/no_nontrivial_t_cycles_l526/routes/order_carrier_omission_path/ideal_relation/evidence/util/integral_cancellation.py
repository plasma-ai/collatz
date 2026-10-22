"""Exact controls for integral splitting, selected minors and signed traces.

The owner pages prove the general identities and scope the failed extensions.
This finite replay uses integers, fractions and exact SymPy determinants and
cyclotomic reduction. It never constructs a full-conductor permutation matrix.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb, factorial, gcd, lcm, prod

from sympy import Matrix, Poly, Symbol, cyclotomic_poly, divisors, mobius

from tools import Checker

from .affine_trace import binary_affine, binary_word, word_data

Matrix2 = tuple[tuple[Fraction | int, Fraction | int], ...]

CONTROLS = (
    ('noncoprime rational', (1, 1, 1, 2, 1, 4), 1, (295, 745, 5, 59)),
    ('near-trivial rational', (1, 2, 2, 2, 2, 2, 2, 2), 1, (26207, 30581, 1, 26207)),
    ('attained minus', (1, 1, 1, 2, 1, 1, 4), -1, (-139, 2363, 139, 1)),
    ('trivial', (2,), 1, (1, 1, 1, 1)),
    ('repeated trivial', (2,) * 5, 1, (781, 781, 781, 1)),
)


def multiply(left: Matrix2, right: Matrix2) -> Matrix2:
    """Literal 2 by 2 multiplication, independent of the word formula."""
    return tuple(
        tuple(sum(left[i][k] * right[k][j] for k in range(2)) for j in range(2))
        for i in range(2)
    )


def shear(value: Fraction | int) -> Matrix2:
    """Return the rational eigenbasis shear at one cut."""
    return ((1, value), (0, 1))


def projector(value: Fraction | int) -> Matrix2:
    """Return the exact second-eigenline projector."""
    return ((0, value), (0, 1))


def states(word: tuple[int, ...], forcing: int) -> list[Fraction]:
    """Propagate the literal signed fixed point and require exact closure."""
    _, _, delta, rho = word_data(word)
    value = Fraction(forcing * rho, delta)
    result = []
    for exponent in word:
        result.append(value)
        value = (3 * value + forcing) / 2**exponent
    if value != result[0]:
        raise ValueError('The signed affine candidate did not close.')
    return result


def check_splitting(checker: Checker) -> None:
    """Check the marked matrix identities and formal unmarked controls."""
    data_ok = products_ok = splits_ok = denominators_ok = cuts_ok = True
    centralizers_ok = projector_algebra_ok = True
    for _, word, forcing, expected in CONTROLS:
        period, total, delta, rho = word_data(word)
        original_g = gcd(delta, rho)
        denominator = abs(delta) // original_g
        data_ok &= (delta, rho, original_g, denominator) == expected
        points = states(word, forcing)
        value = points[0]
        matrix: Matrix2 = ((1, 0), (0, 1))
        for exponent in word:
            matrix = multiply(((3, forcing), (0, 2**exponent)), matrix)
        products_ok &= matrix == ((3**period, forcing * rho), (0, 2**total))
        diagonal = ((3**period, 0), (0, 2**total))
        splits_ok &= multiply(multiply(shear(-value), matrix), shear(value)) == diagonal
        denominators_ok &= (
            value.denominator == denominator
            and lcm(*(point.denominator for point in points)) == denominator
            and lcm(
                *(
                    Fraction(entry).denominator
                    for row in projector(value)
                    for entry in row
                )
            )
            == denominator
        )
        for i, exponent in enumerate(word):
            successor = points[(i + 1) % period]
            branch = ((3, forcing), (0, 2**exponent))
            cuts_ok &= multiply(
                multiply(shear(-successor), branch), shear(points[i])
            ) == ((3, 0), (0, 2**exponent))
            cuts_ok &= multiply(branch, projector(points[i])) == multiply(
                projector(successor), branch
            )
        for r in range(-2, 3):
            for s in range(-2, 3):
                for t in range(-2, 3):
                    for lower in range(-1, 2):
                        trial = ((r, t), (lower, s))
                        centralizers_ok &= (
                            multiply(matrix, trial) == multiply(trial, matrix)
                        ) == (lower == 0 and delta * t == forcing * rho * (s - r))
                centralizers_ok &= (Fraction(value * (s - r)).denominator == 1) == (
                    (s - r) % denominator == 0
                )
        for left in points:
            for right in points:
                projector_algebra_ok &= multiply(projector(left), projector(right)) == (
                    projector(left)
                )
                difference: Matrix2 = ((0, left - right), (0, 0))
                projector_algebra_ok &= multiply(difference, difference) == (
                    (0, 0),
                    (0, 0),
                )
    checker.check(
        'splitting controls retain signed data and original denominators', data_ok
    )
    checker.check('literal branch products give the marked monodromy', products_ok)
    checker.check(
        'rational splitting and integral-projector denominator agree',
        splits_ok and denominators_ok,
    )
    checker.check('every marked cut retains its exact signed branch equation', cuts_ok)
    checker.check(
        'integer commutation agrees with the exact centralizer description',
        centralizers_ok,
    )
    checker.check(
        'ordinary cut-projector products obey the linear closure identities',
        projector_algebra_ok,
    )

    family_ok = True
    for period in range(9, 25):
        total = 2 * period - 1
        delta = 2**total - 3**period
        for value in (1, 5, 21):
            matrix = ((3**period, delta * value), (0, 2**total))
            family_ok &= multiply(multiply(shear(-value), matrix), shear(value)) == (
                (3**period, 0),
                (0, 2**total),
            )
        family_ok &= (
            period < total < 2 * period
            and gcd(period, total) == 1
            and delta > 2 ** (total - 1)
            and delta**8 > 2 ** (7 * total + 8)
        )
    checker.check(
        'formal split-family bases exceed the signed margin bound exactly', family_ok
    )


def vandermonde(points: list[Fraction]) -> Fraction:
    """Evaluate the signed Vandermonde product in the supplied order."""
    return prod(
        (right - left for i, left in enumerate(points) for right in points[i + 1 :]),
        start=Fraction(1),
    )


def kernel_determinant(
    left: list[Fraction], right: list[Fraction], degree: int
) -> Fraction:
    """Evaluate a selected tensor minor by exact matrix elimination."""
    matrix = Matrix([[(1 + x * y) ** degree for y in right] for x in left])
    return Fraction(matrix.det())


def check_tensor_minors(checker: Checker) -> None:
    """Check nonlinear minors, their failed transfer and their scaling cost."""
    factorization_ok = numerator_ok = denominator_ok = repetitions_ok = True
    for _, word, forcing, _ in CONTROLS:
        _, _, delta, rho = word_data(word)
        original_g = gcd(delta, rho)
        denominator = abs(delta) // original_g
        points = states(word, forcing)
        for degree in range(1, min(3, len(points) - 1) + 1):
            left, right = points[: degree + 1], points[-degree - 1 :]
            weight = prod(comb(degree, j) for j in range(degree + 1))
            determinant = kernel_determinant(left, right, degree)
            factorization_ok &= determinant == weight * vandermonde(left) * vandermonde(
                right
            )
            principal = kernel_determinant(left, left, degree)
            factorization_ok &= principal == weight * vandermonde(left) ** 2
            power = degree * (degree + 1)
            denominator_ok &= (principal * denominator**power).denominator == 1
            numerators = [point * abs(delta) for point in left]
            cleared = kernel_determinant(numerators, numerators, degree)
            numerator_ok &= (
                all(point.denominator == 1 for point in numerators)
                and cleared == abs(delta) ** power * principal
                and cleared.denominator == 1
                and cleared.numerator % (original_g**power) == 0
            )
            if len(set(left)) == 1:
                repetitions_ok &= principal == cleared == 0
    checker.check(
        'principal and mixed tensor minors have the exact Vandermonde factors',
        factorization_ok,
    )
    checker.check(
        'numerator scaling retains exactly the displayed whole-gcd power', numerator_ok
    )
    checker.check(
        'rational minor denominator bound uses the original reduced denominator',
        denominator_ok,
    )
    checker.check(
        'repeated trivial states yield zero minors, not binomial witnesses',
        repetitions_ok,
    )

    points = states((1, 1, 1, 2, 1, 1, 4), -1)
    minus_ok = points == list(map(Fraction, (17, 25, 37, 55, 41, 61, 91)))
    spacing_ok = True
    for degree in range(1, 7):
        chosen = points[: degree + 1]
        determinant = kernel_determinant(chosen, chosen, degree)
        weight = prod(comb(degree, j) for j in range(degree + 1))
        minus_ok &= (
            determinant == weight * vandermonde(chosen) ** 2
            and determinant.denominator == 1
            and gcd(determinant.numerator, 139) == 1
        )
        spacing_ok &= abs(vandermonde(chosen)) >= (
            2 ** (degree * (degree + 1) // 2)
            * prod(factorial(j) for j in range(1, degree + 1))
        )
    checker.check(
        'all six nonzero integral-minus tensor minors are units modulo original 139',
        minus_ok,
    )
    checker.check('integer spacing exposes the retained height charge', spacing_ok)


def literal_numerators(total: int, period: int) -> list[int]:
    """Fixed-weight expansion by literal branch composition."""
    result = []
    for odd_positions in combinations(range(total), period):
        bits = [0] * total
        for position in odd_positions:
            bits[position] = 1
        multiplier, numerator = binary_affine(tuple(bits))
        if multiplier != 3**period:
            raise ValueError('The fixed-weight enumeration changed its slope.')
        result.append(numerator)
    return result


def ramanujan(modulus: int, numerator: int) -> int:
    """Evaluate the exact integer divisor formula for a character sum."""
    return sum(
        int(e) * int(mobius(modulus // int(e)))
        for e in divisors(gcd(modulus, numerator))
    )


def cyclotomic_trace(numerators: list[int], modulus: int) -> int:
    """Sum primitive-character phases by exact polynomial reduction."""
    frequencies = [a for a in range(modulus) if gcd(a, modulus) == 1]
    residues = Counter(value % modulus for value in numerators)
    coefficients: Counter[int] = Counter()
    for residue, count in residues.items():
        for frequency in frequencies:
            coefficients[residue * frequency % modulus] += count
    variable = Symbol('X')
    polynomial = Poly.from_dict(
        {(exponent,): coefficient for exponent, coefficient in coefficients.items()},
        variable,
        domain='ZZ',
    )
    remainder = polynomial.rem(cyclotomic_poly(modulus, variable, polys=True))
    if remainder.degree() > 0:
        raise ValueError('The complete primitive-character sum is not rational.')
    return int(remainder.eval(0))


def check_conductor_traces(checker: Checker) -> None:
    """Check complete small cells and all specified conductor layers."""
    tables_ok = phases_ok = totals_ok = True
    specifications = (
        (
            10,
            6,
            295,
            {1: 210, 5: 60, 59: 10, 295: 0},
            {1: 210, 5: 90, 59: 380, 295: -680},
            {1: 140, 5: 60, 59: 10},
        ),
        (
            12,
            7,
            1909,
            {1: 792, 23: 24, 83: 0, 1909: 0},
            {1: 792, 23: -240, 83: -792, 1909: 240},
            {1: 768, 23: 24},
        ),
    )
    for (
        total,
        period,
        modulus,
        expected_counts,
        expected_traces,
        expected_gcds,
    ) in specifications:
        values = literal_numerators(total, period)
        ds = list(map(int, divisors(modulus)))
        counts = {d: sum(value % d == 0 for value in values) for d in ds}
        traces = {
            d: sum(e * int(mobius(d // e)) * counts[e] for e in ds if d % e == 0)
            for d in ds
        }
        gcds = Counter(gcd(value, modulus) for value in values)
        tables_ok &= (
            2**total - 3**period == modulus
            and len(values) == comb(total, period)
            and counts == expected_counts
            and traces == expected_traces
            and gcds == expected_gcds
        )
        for d in ds:
            phases_ok &= cyclotomic_trace(values, d) == traces[d]
            phases_ok &= sum(ramanujan(d, -value) for value in values) == traces[d]
        totals_ok &= sum(traces.values()) == modulus * counts[modulus]
    checker.check(
        'two exact positive cells refute the specified blockwise sign bounds', tables_ok
    )
    checker.check(
        'cyclotomic phase sums independently verify every signed trace entry', phases_ok
    )
    checker.check(
        'all conductor blocks together recover the full returning count', totals_ok
    )

    prime_power_ok = True
    # 5^2 divides 2^8-3^4; the repeated-trivial boundary retains this layer.
    values = literal_numerators(8, 4)
    prime_power_ok &= (2**8 - 3**4) % 25 == 0
    for modulus in (5, 25):
        lower = modulus // 5
        count = sum(value % modulus == 0 for value in values)
        lower_count = sum(value % lower == 0 for value in values)
        prime_power_ok &= cyclotomic_trace(values, modulus) == (
            modulus * count - lower * lower_count
        )
    checker.check(
        'an actual prime-power cell retains both 5-adic conductor layers',
        prime_power_ok,
    )

    original_ok = full_ok = True
    for _, word, forcing, expected in CONTROLS:
        period, total, delta, rho = word_data(word)
        _, _, original_g, denominator = expected
        modulus = abs(delta)
        _, numerator = binary_affine(binary_word(word))
        original_ok &= numerator == rho
        original_ok &= (
            sum(ramanujan(int(d), forcing * numerator) for d in divisors(original_g))
            == original_g
        )
        full_ok &= sum(
            ramanujan(int(d), forcing * numerator) for d in divisors(modulus)
        ) == (modulus if denominator == 1 else 0)
        translation = forcing * numerator * pow(2, -total, modulus) % modulus
        full_ok &= modulus // gcd(translation, modulus) == denominator
    checker.check('mandatory words act identically at their original gcds', original_ok)
    checker.check(
        'full-modulus character traces retain each original translation denominator',
        full_ok,
    )

    actual = {1: 140, 5: 60, 59: 10, 295: 0}
    alternative = {1: 150, 5: 50, 59: 0, 295: 10}
    projected_ok = all(
        sum(count for g, count in actual.items() if g % d == 0)
        == sum(count for g, count in alternative.items() if g % d == 0)
        for d in (1, 5, 59)
    )
    projected_ok &= (
        actual[295] != alternative[295]
        and all(count % 10 == 0 for count in alternative.values())
        and all(gcd(g % 295, 295) == g for g in alternative)
    )
    checker.check(
        'proper-divisor count projection loses the full joint condition', projected_ok
    )


def check_integral_cancellation(checker: Checker) -> None:
    """Run every new finite control and preserve the caller's verdict."""
    check_splitting(checker)
    check_tensor_minors(checker)
    check_conductor_traces(checker)
