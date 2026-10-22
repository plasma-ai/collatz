"""Exact unit-forcing and affine-permutation trace controls.

The general trace and norm arguments are proved on the owner pages. These
checks reconstruct the rational witness, compare independent finite trace
calculations, and check the integer bases of the stated tail comparisons.
They do not establish a trace upper bound on the integral complement.
"""

from __future__ import annotations

from fractions import Fraction
from math import comb, gcd, isqrt

from tools import Checker


def word_data(word: tuple[int, ...]) -> tuple[int, int, int, int]:
    """Return the literal period, total, conductor and numerator."""
    total = rho = 0
    for exponent in word:
        rho = 3 * rho + 2**total
        total += exponent
    return len(word), total, 2**total - 3 ** len(word), rho


def is_primitive(word: tuple[int, ...]) -> bool:
    """Check every possible proper divisor period."""
    length = len(word)
    divisors = set()
    for divisor in range(1, isqrt(length) + 1):
        if length % divisor == 0:
            divisors.update((divisor, length // divisor))
    return all(
        word != word[:divisor] * (length // divisor)
        for divisor in divisors
        if divisor < length
    )


def binary_word(word: tuple[int, ...]) -> tuple[int, ...]:
    """Expand odd-map exponents to shortcut-map branch labels."""
    return tuple(bit for exponent in word for bit in (1, *((0,) * (exponent - 1))))


def binary_affine(bits: tuple[int, ...]) -> tuple[int, int]:
    """Compose the actual rational shortcut branches, without reduction."""
    multiplier = 1
    numerator = 0
    for position, bit in enumerate(bits):
        if bit:
            multiplier *= 3
            numerator = 3 * numerator + 2**position
    return multiplier, numerator


def trace_counts(length: int, modulus: int) -> list[int]:
    """Enumerate every binary word and count its affine fixed residues."""
    divisors = [gcd(2**length - 3**ones, modulus) for ones in range(length + 1)]
    counts = [0] * (length + 1)
    stack = [(0, 0, 0)]
    while stack:
        position, ones, numerator = stack.pop()
        if position == length:
            divisor = divisors[ones]
            if numerator % divisor == 0:
                counts[ones] += divisor
        else:
            stack.append((position + 1, ones, numerator))
            stack.append((position + 1, ones + 1, 3 * numerator + 2**position))
    return counts


def weighted_trace(counts: list[int], odd_weight: int, denominator: int) -> Fraction:
    """Apply exact Bernoulli weights to the fixed-point counts."""
    length = len(counts) - 1
    return Fraction(
        sum(
            count * odd_weight**j * (denominator - odd_weight) ** (length - j)
            for j, count in enumerate(counts)
        ),
        denominator**length,
    )


def transition_power(
    length: int, modulus: int, odd_weight: int, denominator: int, sign: int = 1
) -> list[list[int]]:
    """Independent path propagation on the finite permutation graph."""
    inv2 = pow(2, -1, modulus)
    targets = [
        (inv2 * x % modulus, inv2 * (3 * x + sign) % modulus) for x in range(modulus)
    ]
    result = []
    for origin in range(modulus):
        row = [int(x == origin) for x in range(modulus)]
        for _ in range(length):
            successor = [0] * modulus
            for x, value in enumerate(row):
                even, odd = targets[x]
                successor[even] += (denominator - odd_weight) * value
                successor[odd] += odd_weight * value
            row = successor
        result.append(row)
    return result


def rational_control() -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Reconstruct the first-return-to-one cycle of the 3x+9829 map."""
    forcing = 9829
    value = 1
    seen: set[int] = set()
    values = []
    word = []
    while value not in seen:
        if len(word) >= 10000 or value <= 0 or value % 2 != 1:
            raise ValueError('The retained rational control left its stated domain.')
        seen.add(value)
        values.append(value)
        successor = 3 * value + forcing
        exponent = (successor & -successor).bit_length() - 1
        word.append(exponent)
        value = successor >> exponent
    if value != 1:
        raise ValueError('The retained rational orbit did not return to its start.')
    return tuple(word), tuple(values)


def check_unit_forcing(checker: Checker) -> None:
    """Reconstruct the rational witness and check affine commutator formulas."""
    word, values = rational_control()
    period, total, delta, rho = word_data(word)
    conductor = gcd(delta, rho)
    checker.check(
        'small-numerator rational control: exact cell and first return',
        (period, total) == (777, 1524)
        and len(set(values)) == period
        and gcd(period, total) == 3
        and period < total < 2 * period
        and is_primitive(word),
    )
    checker.check(
        'small-numerator control retains the original gcd and denominator',
        delta == 9829 * rho
        and conductor == rho
        and delta // conductor == 9829
        and (delta.bit_length(), conductor.bit_length()) == (1524, 1511),
    )
    checker.check(
        'all rational-control rows retain exact forcing and reduced numerators',
        min(values) == 1
        and max(values) == 4122737
        and max(word) == 16
        and all(gcd(value, 9829) == 1 for value in values)
        and all(
            2 ** word[i] * values[(i + 1) % period] == 3 * values[i] + 9829
            for i in range(period)
        ),
    )
    checker.check(
        'the numerator-only polynomial minimum extension fails at its cutoff',
        period >= 342 and min(values) < period**16 and Fraction(1, 9829) < 1,
    )

    def multiply(
        left: tuple[Fraction, Fraction], right: tuple[Fraction, Fraction]
    ) -> tuple[Fraction, Fraction]:
        a, b = left
        c, d = right
        return a * c, a * d + b

    def invert(pair: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        a, b = pair
        return 1 / a, -b / a

    def commutator(
        left: tuple[Fraction, Fraction], right: tuple[Fraction, Fraction]
    ) -> tuple[Fraction, Fraction]:
        return multiply(multiply(multiply(left, right), invert(left)), invert(right))

    formulas = True
    for control in (
        (1, 1, 1, 2, 1, 4),
        (1,) + (2,) * 7,
        (1, 1, 1, 2, 1, 1, 4),
        (2,),
        (2,) * 5,
    ):
        k, a, d, r = word_data(control)
        rotated_r = word_data(control[1:] + control[:1])[3]
        first = (Fraction(3**k, 2**a), Fraction(r, 2**a))
        second = (first[0], Fraction(rotated_r, 2**a))
        translation = (Fraction(1), Fraction(1))
        for depth in range(1, 5):
            translation = commutator(first, translation)
            formulas &= translation == (1, Fraction(-d, 2**a) ** depth)
        formulas &= commutator(first, second) == (
            1,
            Fraction(d * (r - rotated_r), 2 ** (2 * a)),
        )
    checker.check('unit and two-cut commutators with exact clearing costs', formulas)


def check_affine_trace(checker: Checker) -> None:
    """Compare permutation, affine, and collision formulas exactly."""
    traces = stochastic = collisions = signs = True
    for modulus in (5, 7, 11, 13):
        for length in range(1, 7):
            counts = trace_counts(length, modulus)
            for odd_weight in (2, 3):
                denominator = 5
                matrix = transition_power(length, modulus, odd_weight, denominator)
                scale = denominator**length
                actual = Fraction(sum(matrix[x][x] for x in range(modulus)), scale)
                traces &= actual == weighted_trace(counts, odd_weight, denominator)
                stochastic &= all(sum(row) == scale for row in matrix) and all(
                    sum(row[j] for row in matrix) == scale for j in range(modulus)
                )
                hs_squared = Fraction(
                    sum(value**2 for row in matrix for value in row), scale**2
                )
                collision = (
                    Fraction(
                        odd_weight**2 + (denominator - odd_weight) ** 2, denominator**2
                    )
                    ** length
                )
                collisions &= hs_squared >= modulus * collision
                negative = transition_power(
                    length, modulus, odd_weight, denominator, -1
                )
                signs &= all(
                    matrix[x][y] == negative[-x % modulus][-y % modulus]
                    for x in range(modulus)
                    for y in range(modulus)
                )
    checker.check(
        '48 exact affine traces equal independent permutation propagation', traces
    )
    checker.check(
        'finite trace matrices preserve both constant and mean-zero spaces', stochastic
    )
    checker.check(
        'word collision probabilities give the exact Hilbert-Schmidt lower bound',
        collisions,
    )
    checker.check(
        'plus and minus traces are conjugate at the original finite modulus', signs
    )

    norm_vectors = True
    for modulus in (5, 7, 11, 13, 295):
        center = -pow(4, -1, modulus) % modulus
        vector = [modulus * (x == center) - 1 for x in range(modulus)]
        inv2 = pow(2, -1, modulus)
        left = [vector[inv2 * x % modulus] for x in range(modulus)]
        right = [vector[inv2 * (3 * x + 1) % modulus] for x in range(modulus)]
        norm_vectors &= (
            not sum(vector)
            and any(vector)
            and left == right
            and sum(value**2 for value in vector) == sum(value**2 for value in left)
        )
    checker.check(
        'explicit mean-zero vectors attain one-step operator norm one', norm_vectors
    )

    composition = orders = rotations = True
    controls = (
        ((1, 1, 1, 2, 1, 4), 5, 59),
        ((1,) + (2,) * 7, 1, 26207),
        ((1, 1, 1, 2, 1, 1, 4), 139, 1),
        ((2,), 1, 1),
        ((2,) * 5, 781, 1),
    )
    for word, expected_g, expected_q in controls:
        k, a, delta, rho = word_data(word)
        bits = binary_word(word)
        full = abs(delta)
        g = gcd(delta, rho)
        q = full // g
        slope, translation = binary_affine(bits)
        composition &= (slope, translation) == (3**k, rho) and (g, q) == (
            expected_g,
            expected_q,
        )
        if full > 1:
            shift = translation * pow(2**a, -1, full) % full
            orbit = set()
            value = 0
            for _ in range(q):
                orbit.add(value)
                value = (value + shift) % full
            orders &= value == 0 and len(orbit) == q and gcd(full, shift) == g
        else:
            orders &= q == 1
        rotation_count = len({bits[j:] + bits[:j] for j in range(a)})
        rotations &= rotation_count == (a if is_primitive(word) else 2)
        composition &= translation % g == 0 and (slope - 2**a) % g == 0
    checker.check(
        'all mandatory controls retain original gcd in the affine action', composition
    )
    checker.check(
        'full-conductor translations recover the exact rational denominator', orders
    )
    checker.check(
        'primitive words supply A binary rotations; repetitions do not', rotations
    )

    cells = (
        (3, 5),
        (4, 7),
        (5, 8),
        (5, 9),
        (6, 10),
        (6, 11),
        (7, 12),
        (7, 13),
        (8, 13),
        (8, 14),
        (8, 15),
    )
    finite = True
    for k, a in cells:
        full = 2**a - 3**k
        counts = trace_counts(a, full)
        finite &= counts[k] == 0 and weighted_trace(counts, k, a) < a
    checker.check(
        'eleven stated positive full-conductor cells: finite trace comparison only',
        finite,
    )
    negative_counts = trace_counts(11, 139)
    checker.check(
        'attained minus control has eleven returning binary words',
        negative_counts[7] == 11 * 139
        and weighted_trace(negative_counts, 7, 11)
        == Fraction(48917568473, 25937424601),
    )
    original_counts = trace_counts(10, 5)
    full_counts = trace_counts(10, 295)
    checker.check(
        'g=5 and full conductor 295 have different literal returning populations',
        original_counts[6] == 60 * 5
        and full_counts[6] == 0
        and weighted_trace(original_counts, 6, 10) == Fraction(11120701, 9765625)
        and weighted_trace(full_counts, 6, 10) == Fraction(7621501, 9765625),
    )
    checker.check(
        'the trivial ring does not provide an integral-word test',
        trace_counts(15, 1)[8] == comb(15, 8),
    )

    boundary = 16384
    j = 14
    checker.check(
        'exact bases and monotonic increments for both full-conductor tail margins',
        (2 * boundary + 2) ** 5 * 27**boundary < 32**boundary
        and 27 * (boundary + 2) ** 5 < 32 * (boundary + 1) ** 5
        and boundary > 500 + 700 * (j + 1)
        and boundary > 700
        and 26**25 > 2 * 25**25
        and boundary // 25 > 10 + 15 * (j + 1)
        and boundary // 25 > 15
        and boundary > 12 + 17 * (j + 1)
        and boundary > 17,
    )
    n = 128
    d = 2 * n * (n + 1)
    cost = 10 * (2 * n + 1) + 1
    checker.check(
        'L725 implies an exponential original-gcd trace at n=128',
        d % 8 == 0
        and (3 * d, 5 * d) == (99072, 165120)
        and 3456**8 > 2 * 3125**8
        and d // 8 - cost == 1557,
    )
