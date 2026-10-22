"""Exact controls for the whole-conductor algebra with its torsion coordinate.

Run from the repository root using this file as the evidence entry point.
The full deterministic check takes under a second, uses standard-library
integers and fractions, and remains effective under python -O. Bounded
checks support the owning page's proof; they assert no cycle exclusion.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import gcd, lcm

from tools import Checker, evidence_parser


def bezout(k, a):
    old_r, r = k, a
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
    return old_s, old_t


def determinant(matrix):
    work = [list(row) for row in matrix]
    sign = previous = 1
    for col in range(len(work) - 1):
        pivot_row = next(row for row in range(col, len(work)) if work[row][col])
        if pivot_row != col:
            work[col], work[pivot_row] = work[pivot_row], work[col]
            sign = -sign
        pivot = work[col][col]
        for row in range(col + 1, len(work)):
            for j in range(col + 1, len(work)):
                numerator = work[row][j] * pivot - work[row][col] * work[col][j]
                if numerator % previous:
                    raise ValueError('Bareiss division was not exact.')
                work[row][j] = numerator // previous
            work[row][col] = 0
        previous = pivot
    return sign * work[-1][-1]


def inverse(matrix):
    n = len(matrix)
    rows = [
        [Fraction(x) for x in row] + [Fraction(i == j) for j in range(n)]
        for i, row in enumerate(matrix)
    ]
    for col in range(n):
        pivot_row = next(row for row in range(col, n) if rows[row][col])
        rows[col], rows[pivot_row] = rows[pivot_row], rows[col]
        pivot = rows[col][col]
        rows[col] = [x / pivot for x in rows[col]]
        for row in range(n):
            if row != col:
                factor = rows[row][col]
                rows[row] = [
                    x - factor * y for x, y in zip(rows[row], rows[col], strict=True)
                ]
    return [row[n:] for row in rows]


def carrier(K, A):
    d = gcd(K, A)
    k, a = K // d, A // d
    s, r = bezout(k, a)
    if s * k + r * a != 1:
        raise ValueError('Wrong Bezout coefficients.')
    basis = [(i, j) for i in range(k) for j in range(d)]
    positions = {entry: i for i, entry in enumerate(basis)}
    matrix = [[0] * K for _ in range(K)]
    for column, (i, j) in enumerate(basis):
        matrix[column][column] = 3
        quotient, remainder = divmod(i + a, k)
        target = (remainder, (j - s - r * quotient) % d)
        matrix[positions[target]][column] -= 1 << quotient
    return d, k, a, s, r, positions, matrix


def beta(word, data):
    K = len(word)
    d, k, a, s, r, positions, _ = data
    result = [0] * K
    indices = []
    E = 0
    for j, e in enumerate(word):
        q = K - 1 - j
        quotient, remainder = divmod(a * q, k)
        pos = positions[(remainder, (-s * q - r * quotient) % d)]
        indices.append(pos)
        result[pos] += 1 << (E + quotient)
        E += e
    return result, indices


def rho(word):
    value = E = 0
    K = len(word)
    for j, e in enumerate(word):
        value += 3 ** (K - 1 - j) * (1 << E)
        E += e
    return value


def recover_word(coeffs, data):
    d, k, a, s, r, positions, _ = data
    K, A = len(coeffs), a * d
    prefixes = []
    for j in range(K):
        q = K - 1 - j
        quotient, remainder = divmod(a * q, k)
        pos = positions[(remainder, (-s * q - r * quotient) % d)]
        coefficient = coeffs[pos]
        if coefficient <= 0 or coefficient & (coefficient - 1):
            return None
        prefixes.append(coefficient.bit_length() - 1 - quotient)
    boundaries = [*prefixes, A]
    if prefixes[0] != 0 or any(boundaries[j] >= boundaries[j + 1] for j in range(K)):
        return None
    return tuple(boundaries[j + 1] - boundaries[j] for j in range(K))


def words(K, A):
    for cuts in combinations(range(1, A), K - 1):
        boundaries = (0, *cuts, A)
        yield tuple(boundaries[j + 1] - boundaries[j] for j in range(K))


def witness(coeffs, inv):
    return [
        sum(coefficient * entry for coefficient, entry in zip(coeffs, row, strict=True))
        for row in inv
    ]


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    norms = quotient_images = transversals = images = memberships = denominators = True
    recovery = True
    cells = word_count = 0
    for K in range(1, 11):
        for A in range(K + 1, 2 * K + 1):
            data = carrier(K, A)
            d, k, a, s, r, positions, matrix = data
            delta = (1 << A) - 3**K
            norms &= determinant(matrix) == -delta
            cells += 1
            inv = inverse(matrix)
            modulus = abs(delta)
            g = pow(2, s, modulus) * pow(3, r, modulus) % modulus
            z = pow(2, a, modulus) * pow(3, -k, modulus) % modulus
            quotient_images &= (
                pow(z, d, modulus) == 1 % modulus
                and pow(g, k, modulus) * pow(z, r, modulus) % modulus == 2 % modulus
                and pow(g, a, modulus) * pow(z, -s, modulus) % modulus == 3 % modulus
            )
            candidates = (
                words(K, A)
                if K <= 5
                else [
                    (1,) * (K - 1) + (A - K + 1,),
                    (A - K + 1,) + (1,) * (K - 1),
                ]
            )
            for word in candidates:
                coeffs, indices = beta(word, data)
                transversals &= len(set(indices)) == K
                recovery &= recover_word(coeffs, data) == word
                value = (
                    sum(
                        coeffs[pos] * pow(g, i, modulus) * pow(z, j, modulus)
                        for (i, j), pos in positions.items()
                    )
                    % modulus
                )
                images &= value == rho(word) % modulus
                gamma = witness(coeffs, inv)
                common_denominator = lcm(*(x.denominator for x in gamma))
                memberships &= (common_denominator == 1) == (rho(word) % delta == 0)
                denominators &= common_denominator == modulus // gcd(delta, rho(word))
                word_count += 1
    checker.check('complete specified finite domain', cells == 55 and word_count == 425)
    checker.check('every cell has the full conductor determinant', norms)
    checker.check('every quotient has the specified two unit images', quotient_images)
    checker.check('every word uses each basis position once', transversals)
    checker.check('every coefficient array recovers the exact original word', recovery)
    checker.check('every word image is the original numerator', images)
    checker.check(
        'every tested ideal membership equals original divisibility', memberships
    )
    checker.check(
        'every rational witness retains the exact original denominator', denominators
    )

    word = (1, 1, 1, 2, 1, 4)
    data = carrier(len(word), sum(word))
    coeffs, _ = beta(word, data)
    gamma = witness(coeffs, inverse(data[-1]))
    checker.check(
        'noncoprime control: complete norm, word and denominator',
        determinant(data[-1]) == -295
        and rho(word) == 745
        and coeffs == [64, 128, 256, 64, 128, 64]
        and lcm(*(x.denominator for x in gamma)) == 59
        and all(x < 0 for x in gamma),
    )
    mutated = list(coeffs)
    _, indices = beta(word, data)
    mutated[indices[0]] *= 2
    checker.check(
        'mutation: power-of-two coefficients alone do not ensure a word',
        recover_word(mutated, data) is None,
    )
    checker.check(
        'mutation: the unextended scalar norm loses the conductor',
        (3**3 - 2**5) ** 2 == 25 != abs(determinant(data[-1])),
    )
    d, k, a, s, r, _, _ = data
    modulus = 295
    g = pow(2, s, modulus) * pow(3, r, modulus) % modulus
    z = pow(2, a, modulus) * pow(3, -k, modulus) % modulus
    checker.check(
        'mutation: replacing the torsion image by one breaks the quotient relation',
        d == 2 and z != 1 and pow(z, d, modulus) == 1 and pow(g, k, modulus) != 2,
    )
    for label, word, expected_delta, expected_rho, sign in (
        ('trivial plus cycle', (2,), 1, 1, -1),
        ('attained minus cycle', (1, 1, 1, 2, 1, 1, 4), -139, 2363, 1),
    ):
        data = carrier(len(word), sum(word))
        coeffs, _ = beta(word, data)
        gamma = witness(coeffs, inverse(data[-1]))
        delta = 2 ** sum(word) - 3 ** len(word)
        checker.check(
            label + ': actual membership and witness sign',
            delta == expected_delta
            and rho(word) == expected_rho
            and all(x.denominator == 1 and sign * x > 0 for x in gamma),
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
