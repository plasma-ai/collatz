"""Exact controls for full-carrier division and conductor-local integrality.

The owner pages give the all-parameter proofs. The finite-field checks use
literal quotient multiplication, including a nilpotent factor; no floating
roots, large factorization, or finite census of integral survivors is used.
"""

from __future__ import annotations

from collections.abc import Sequence
from fractions import Fraction
from itertools import product
from math import comb, gcd, lcm

from sympy import Matrix

from tools import Checker

from .affine_trace import word_data
from .cofactor import decorated_word, literal
from .integral_cancellation import CONTROLS

Scalar = int | Fraction
Element = tuple[Scalar, ...]


def ring_multiply(
    left: Sequence[Scalar],
    right: Sequence[Scalar],
    prime: int,
    relation: Sequence[int],
) -> Element:
    """Multiply modulo X^n+sum relation[i] X^i, over F_p or Q."""
    degree = len(relation)
    result = [0] * (2 * degree - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    for i in range(2 * degree - 2, degree - 1, -1):
        for j, coefficient in enumerate(relation):
            result[i - degree + j] -= result[i] * coefficient
    return tuple(x % prime if prime else x for x in result[:degree])


def ring_power(
    value: Element, exponent: int, prime: int, relation: Sequence[int]
) -> Element:
    """Binary powering in the specified complete quotient or local factor."""
    result = (1,) + (0,) * (len(relation) - 1)
    while exponent:
        if exponent % 2:
            result = ring_multiply(result, value, prime, relation)
        value = ring_multiply(value, value, prime, relation)
        exponent //= 2
    return result


def evaluate(
    coefficients: Sequence[Scalar],
    value: Element,
    prime: int,
    relation: Sequence[int],
) -> Element:
    """Evaluate ascending polynomial coefficients by Horner's rule."""
    result = (0,) * len(relation)
    for coefficient in reversed(coefficients):
        result = ring_multiply(result, value, prime, relation)
        result = (result[0] + coefficient, *result[1:])
        if prime:
            result = tuple(x % prime for x in result)
    return result


def divided_difference(
    coefficients: Sequence[int],
    left: Element,
    right: Element,
    prime: int,
    relation: Sequence[int],
) -> Element:
    """Evaluate the polynomial (F(X)-F(Y))/(X-Y), also on the diagonal."""
    zero = (0,) * len(relation)
    result = quotient = zero
    right_power = (1,) + (0,) * (len(relation) - 1)
    for coefficient in coefficients[1:]:
        shifted = ring_multiply(left, quotient, prime, relation)
        quotient = tuple(
            (a + b) % prime for a, b in zip(shifted, right_power, strict=True)
        )
        result = tuple(
            (a + coefficient * b) % prime for a, b in zip(result, quotient, strict=True)
        )
        right_power = ring_multiply(right_power, right, prime, relation)
    return result


def null_power(field_size: int, exponent: int) -> list[int]:
    """Coefficients of (X^field_size-X)^exponent over the integers."""
    coefficients = [0] * (field_size * exponent + 1)
    for j in range(exponent + 1):
        coefficients[j * field_size + exponent - j] = (-1) ** (exponent - j) * comb(
            exponent, j
        )
    return coefficients


def prime_parameters(period: int, prime: int) -> tuple[int, int, int]:
    """Ramification index, largest residue degree, and residue field size."""
    e, kappa = 1, period
    while kappa % prime == 0:
        e *= prime
        kappa //= prime
    f = 1
    if kappa > 1:
        residue = prime % kappa
        while residue != 1:
            residue = residue * prime % kappa
            f += 1
    return e, f, prime**f


def gamma_polynomial(word: tuple[int, ...]) -> tuple[Fraction, ...]:
    """The literal h^{-1} beta in the eta power basis, without projection."""
    data = literal(word)
    return tuple(-Fraction(b, data['q']) for b in reversed(data['b']))


def minimal_polynomial(
    value: Element, prime: int, relation: Sequence[int]
) -> tuple[list[Scalar], list[Element]]:
    """First Krylov dependence by exact elimination over the prime field."""
    degree = len(relation)
    basis = {}
    powers = []
    value_power = (1,) + (0,) * (degree - 1)
    for j in range(degree + 1):
        powers.append(value_power)
        vector = list(value_power)
        combination = [0] * (degree + 1)
        combination[j] = 1
        for pivot in sorted(basis):
            old_vector, old_combination = basis[pivot]
            multiplier = vector[pivot]
            vector = [
                (a - multiplier * b) % prime
                for a, b in zip(vector, old_vector, strict=True)
            ]
            combination = [
                (a - multiplier * b) % prime
                for a, b in zip(combination, old_combination, strict=True)
            ]
        pivot = next((i for i, x in enumerate(vector) if x), None)
        if pivot is None:
            return combination[: j + 1], powers
        inverse = pow(vector[pivot], -1, prime)
        basis[pivot] = (
            [(x * inverse) % prime for x in vector],
            [(x * inverse) % prime for x in combination],
        )
        value_power = ring_multiply(value_power, value, prime, relation)
    raise ValueError('Krylov powers exceeded the dimension without a dependence.')


def multiplication_matrix(value: Element, relation: Sequence[int]) -> Matrix:
    """Multiplication in a rational power basis; its determinant is the norm."""
    degree = len(relation)
    columns = []
    for i in range(degree):
        basis = tuple(int(i == j) for j in range(degree))
        columns.append(ring_multiply(value, basis, 0, relation))
    return Matrix(columns).T


def check_universal_division(checker: Checker) -> None:
    """Test null powers, divided differences, and all mandatory moduli."""
    data_ok = first_degree = transfer = degree_table = True
    expected_degrees = {(6, 5): (25, 50), (7, 139): (19321, 38642)}
    for _, word, _, expected in CONTROLS:
        period, total, delta, rho = word_data(word)
        g = gcd(delta, rho)
        data_ok &= (delta, rho, g, abs(delta) // g) == expected
        primes = (
            {5} if g == 5 else {139} if g == 139 else {11, 71} if g == 781 else set()
        )
        for prime in primes:
            e, _, field_size = prime_parameters(period, prime)
            ordinary, strong = e * field_size, (e + 1) * field_size
            degree_table &= ordinary > period and strong > ordinary
            if (period, prime) in expected_degrees:
                degree_table &= (ordinary, strong) == expected_degrees[period, prime]
            if period == 5:
                degree_table &= (ordinary, strong) == (prime, 2 * prime)
            relation = (-pow(2, total, prime),) + (0,) * (period - 1)
            eta = (0, 1) + (0,) * (period - 2)
            first_degree &= (ring_power(eta, prime, prime, relation) == eta) == (
                field_size == prime
            )
            # Reduce the numerator modulo p*g before exact division by p.
            raw = (pow(g, field_size, prime * g) - g) % (prime * g)
            transfer &= raw % prime == 0 and raw // prime != 0
            for x in range(-2, 3):
                values = []
                for argument in (x, x + g):
                    raw = (pow(argument, field_size, prime * g) - argument) % (
                        prime * g
                    )
                    numerator = pow(raw, e + 1, prime * g)
                    transfer &= numerator % prime == 0
                    values.append(numerator // prime)
                transfer &= values[0] == values[1]
    checker.check(
        'divided calculus retains all five original gcds and denominators', data_ok
    )
    checker.check(
        'first-denominator degrees include all torsion components', degree_table
    )
    checker.check(
        'scalar Fermat degree detects the full residue degree on the controls',
        first_degree,
    )
    checker.check(
        'ordinary division loses the original quotient; repaired scalar controls agree',
        transfer,
    )

    # F_25 = F_5[Y]/(Y^2+2): all 25 elements and all 625 pairs.
    prime, relation = 5, (2, 0)
    values = list(product(range(prime), repeat=2))
    ordinary, strong = null_power(25, 1), null_power(25, 2)
    null_ok = difference_ok = True
    for value in values:
        null_ok &= not any(evaluate(ordinary, value, prime, relation))
        for other in values:
            difference_ok &= not any(
                divided_difference(strong, value, other, prime, relation)
            )
    checker.check(
        'all 25 residue-field elements satisfy the full null polynomial', null_ok
    )
    checker.check(
        'all 625 residue-field pairs satisfy the repaired divided difference',
        difference_ok,
    )
    checker.check(
        'mutation: the first null polynomial has nonzero diagonal divided difference',
        any(divided_difference(ordinary, (0, 0), (0, 0), prime, relation)),
    )

    # A maximal local factor of the K=20 repeated-trivial carrier at p=5.
    period, total, delta, rho = word_data((2,) * 20)
    e, f, field_size = prime_parameters(period, 5)
    ramified_data = (
        (period, total, e, f, field_size) == (20, 40, 5, 1, 5)
        and rho == delta
        and delta % 125 == 0
        and delta % 625 != 0
    )
    relation = (0,) * 5
    ordinary, strong = null_power(5, 5), null_power(5, 6)
    null_ok = difference_ok = True
    count = 0
    for value in product(range(5), repeat=5):
        null_ok &= not any(evaluate(ordinary, value, 5, relation))
        other = (value[0], 0, 0, 0, 0)
        difference_ok &= not any(divided_difference(strong, value, other, 5, relation))
        count += 1
    epsilon, zero = (0, 1, 0, 0, 0), (0,) * 5
    checker.check(
        'ramified original conductor retains its 5-adic third layer', ramified_data
    )
    checker.check(
        'all 3125 local elements and the specified 3125 pairs pass',
        count == 3125 and null_ok and difference_ok,
    )
    checker.check(
        'mutation: dropping nilpotent or divided-difference multiplicity fails',
        any(evaluate(null_power(5, 1), epsilon, 5, relation))
        and divided_difference(ordinary, epsilon, zero, 5, relation) == (0, 0, 0, 0, 4),
    )


def check_marked_division(checker: Checker) -> None:
    """Check the particular-lift replacement and its exact transfer failure."""
    degree_ok = annihilation_ok = True
    expected = (
        (CONTROLS[0][1], 5, 3),
        (CONTROLS[2][1], 139, 7),
        ((2,) * 5, 11, 2),
        ((2,) * 5, 71, 2),
    )
    for word, prime, degree in expected:
        period, total, _, _ = word_data(word)
        gamma = gamma_polynomial(word)
        relation = (-pow(2, total, prime),) + (0,) * (period - 1)
        value = tuple(
            x.numerator * pow(x.denominator, -1, prime) % prime for x in gamma
        )
        polynomial, powers = minimal_polynomial(value, prime, relation)
        degree_ok &= len(polynomial) == degree + 1
        annihilation_ok &= not any(evaluate(polynomial, value, prime, relation))
        if prime == 139:
            degree_ok &= int(Matrix(powers[:period]).T.det()) % prime == 129
            degree_ok &= polynomial == [77, 81, 83, 7, 38, 50, 57, 1]
    checker.check('marked-lift minimal degrees are 3, 7, 2 and 2', degree_ok)
    checker.check(
        'all computed marked annihilators vanish in the full residue algebra',
        annihilation_ok,
    )

    word = CONTROLS[2][1]
    period, total, _, _ = word_data(word)
    relation = (-(2**total),) + (0,) * (period - 1)
    gamma = gamma_polynomial(word)
    coefficients = [77, 81, 83, 7, 38, 50, 57, 1]
    left = evaluate(coefficients, gamma, 0, relation)
    shifted = (gamma[0] + 139, *gamma[1:])
    right = evaluate(coefficients, shifted, 0, relation)
    left = tuple(Fraction(x, 139) for x in left)
    right = tuple(Fraction(x, 139) for x in right)
    lam = sum(gamma[i] * 3**i for i in range(period)) % 139
    derivative = sum(i * coefficients[i] * lam ** (i - 1) for i in range(1, 8)) % 139
    quotient_difference = sum((right[i] - left[i]) * 3**i for i in range(period)) % 139
    checker.check(
        'marked division is integral at both equal-quotient lifts but does not descend',
        all(x.denominator == 1 for x in (*left, *right))
        and lam == 40
        and derivative != 0
        and quotient_difference == derivative,
    )


def check_global_certificate(checker: Checker) -> None:
    """Use global integrality, then expose the canonical height charge."""
    identity_ok = integrality_ok = controls_ok = True
    for label, word, _, _ in CONTROLS:
        period, total, delta, rho = word_data(word)
        g = gcd(delta, rho)
        gamma = gamma_polynomial(word)
        q = lcm(*(value.denominator for value in gamma))
        controls_ok &= q == abs(delta) // g
        if q != 1:
            continue
        relation = (-(2**total),) + (0,) * (period - 1)
        matrix = multiplication_matrix(gamma, relation)
        raw_characteristic = matrix.charpoly().all_coeffs()
        if any(not x.is_Integer for x in raw_characteristic):
            raise ValueError(
                'The integral lift has a nonintegral characteristic coefficient.'
            )
        characteristic = [int(x) for x in reversed(raw_characteristic)]
        reduced = [x % g for x in characteristic[:-1]] + [1]
        reduced = [x - g if 2 * x > g else x for x in reduced[:-1]] + [1]
        error = [(x - y) // g for x, y in zip(characteristic, reduced, strict=True)]
        p_value = evaluate(reduced, gamma, 0, relation)
        error_value = evaluate(error, gamma, 0, relation)
        divided = tuple(
            Fraction(x, g) for x in ring_multiply(p_value, p_value, 0, relation)
        )
        integrality_ok &= all(
            x.denominator == 1 and x.numerator % g == 0 for x in divided
        )
        norm = multiplication_matrix(divided, relation).det()
        error_norm = multiplication_matrix(error_value, relation).det()
        identity_ok &= norm == g**period * error_norm**2
        identity_ok &= p_value == tuple(-g * x for x in error_value)
        if label == 'attained minus':
            controls_ok &= norm != 0 and norm >= g**period
        if label == 'repeated trivial':
            controls_ok &= norm == 0
    checker.check(
        'global divided certificates are integral on the denominator-one controls',
        integrality_ok,
    )
    checker.check(
        'canonical characteristic reduction retains the exact full conductor charge',
        identity_ok,
    )
    checker.check(
        'rational, attained-minus and repeated-trivial exceptions remain distinct',
        controls_ok,
    )

    checker.check(
        'positive integral embedding-height threshold has the exact base and increment',
        10**4 < 2**7 * 3**4
        and 8 * 2**9 == 4096 > 123 + 177 * 16 == 2955
        and 123 + 177 * 15 > 0,
    )


def is_primitive(word: tuple[int, ...]) -> bool:
    """Linear prefix-function period test for the larger literal word."""
    prefixes = [0] * len(word)
    for i in range(1, len(word)):
        j = prefixes[i - 1]
        while j and word[i] != word[j]:
            j = prefixes[j - 1]
        if word[i] == word[j]:
            j += 1
        prefixes[i] = j
    period = len(word) - prefixes[-1]
    return period == len(word) or len(word) % period != 0


def check_coprime_denominators(checker: Checker) -> None:
    """Two literal members of the proved infinite coprime-denominator family."""
    word_ok = coprime_ok = local_ok = height_ok = margin_ok = True
    for n in (1, 2):
        p, q = 8**n, 9**n
        word = decorated_word(p, q)
        period, total, delta, rho = word_data(word)
        fp, fq = 32 ** (2 * p) - 27 ** (2 * p), 32 ** (2 * q) - 27 ** (2 * q)
        bound = fp * fq // 295
        point = Fraction(29, 2) * (
            Fraction(1, 5)
            + Fraction(27 ** (2 * p - 1), fp)
            + Fraction(32 * 27 ** (2 * q - 2), fq)
        )
        g = gcd(delta, rho)
        denominator = delta // g
        word_ok &= (period, total) == (6 * p * q, 10 * p * q) and is_primitive(word)
        word_ok &= Fraction(rho, delta) == point and Fraction(29, 10) < point < 3
        coprime_ok &= gcd(fp, fq) == 295 and delta % bound == 0
        coprime_ok &= gcd(bound, delta // bound) == gcd(g, denominator) == 1
        coprime_ok &= denominator > 1 and bound % denominator == 0
        coprime_ok &= 295 % (bound // denominator) == 0
        local_ok &= gcd(denominator, 6 * g) == 1
        prefixes = []
        prefix = 0
        for exponent in word:
            prefixes.append(prefix)
            prefix += exponent
        weights = [
            prefixes[period - 1 - j] + total * j // period for j in range(period)
        ]
        minimum = min(weights)
        normalized = [x - minimum for x in weights]
        height_ok &= set(normalized) == {0, 1}
        value = point
        for j, exponent in enumerate(word):
            witness = -(2 ** normalized[period - 1 - j]) * value
            height_ok &= -24 < witness < 0 and witness.denominator == denominator
            value = (3 * value + 1) / 2**exponent
        height_ok &= value == point
        if n == 2:
            margin_ok &= total > 80 * (p + q) + 16
            margin_ok &= g**8 > 2 ** (7 * total + 8)
            margin_ok &= (g.bit_length(), denominator.bit_length()) == (50399, 1442)
        # Every finite original-conductor precision is represented; these
        # three exact inverses check the formula, not all precisions by census.
        for precision in (1, 2, 3):
            modulus = g**precision
            multiplier = pow(denominator, -1, modulus)
            if multiplier % 2 == 0:
                multiplier += modulus
            forcing = multiplier * denominator
            local_ok &= multiplier > 0 and multiplier % 2 == 1
            local_ok &= forcing > 1 and forcing % modulus == 1
    checker.check(
        'both coprime-denominator words retain primitivity and exact unit forcing over Q',
        word_ok,
    )
    checker.check(
        'original gcd and omitted denominator are coprime in both literal words',
        coprime_ok,
    )
    checker.check(
        'the full original-gcd localizations and three lifting precisions are legitimate',
        local_ok,
    )
    checker.check(
        'complete normalized witnesses retain spread one and bounded coordinates',
        height_ok,
    )
    checker.check(
        'the second literal word already forbids the three-quarter determinant margin',
        margin_ok,
    )
    checker.check(
        'the prime-29 exception is absent because the relevant ratio has order seven',
        pow(24, 7, 29) == 1 and 24 != 1,
    )


def check_divided_calculus(checker: Checker) -> None:
    """Run every finite control belonging to the new division attempts."""
    check_universal_division(checker)
    check_marked_division(checker)
    check_global_certificate(checker)
    check_coprime_denominators(checker)
