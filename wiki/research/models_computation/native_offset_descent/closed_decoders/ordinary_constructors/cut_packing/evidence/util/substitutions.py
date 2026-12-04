"""Exhaustive one-state comparison and phase-window controls."""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

from .checks import require
from .exact import N
from .phase import J, profile


def words(n, total):
    for cuts in combinations(range(1, total), n - 1):
        cuts = (0,) + cuts + (total,)
        yield tuple(cuts[i + 1] - cuts[i] for i in range(n))


def productions(word, slope, offset):
    result = []
    for exponent in word:
        slope, offset = 3 * slope, 3 * offset + 1
        result.append((slope, offset))
        slope, offset = slope / 2**exponent, offset / 2**exponent
    return result, slope, offset


def run():
    peak = (F(16 * 93312, 39), F(16 * 319, 39) - F(4, 3))
    equal = []
    count = 0
    for pword in words(5, 8):
        for qword in words(7, 11):
            count += 1
            np, nq = N(pword), N(qword)
            mu, nu = F(139 * np + 13 * nq, 13), F(np, 13)
            plines, pa, pb = productions(pword, mu, nu)
            qlines, qa, qb = productions(qword, mu, nu)
            require((pa, pb) == (mu * F(243, 256), nu), 'P affine identity')
            require(
                (qa, qb) == (mu * F(2187, 2048), nu + mu / 2048), 'Q affine identity'
            )
            require((10 * mu + nu).denominator == 1, 'ordinary residue integrality')
            incoming, _, _ = productions(qword, mu * F(2048, 2187), nu - mu / 2187)
            attained = plines + incoming
            if peak in attained:
                equal.append((''.join(map(str, pword)), ''.join(map(str, qword))))
            else:
                require(
                    any(
                        a >= peak[0] and 10 * (a - peak[0]) + b - peak[1] > 0
                        for a, b in attained
                    ),
                    'attained production exceeds source peak for z>=10',
                )
    require(count == 7350, 'all positive word pairs')
    require(
        equal
        == [
            ('12122', '1212122'),
            ('12122', '1212212'),
            ('12212', '1212212'),
            ('12212', '1221212'),
            ('21212', '1221212'),
            ('21212', '2121212'),
            ('21212', '2121221'),
            ('21221', '2121221'),
            ('21221', '2122121'),
            ('22121', '2122121'),
            ('22121', '2212121'),
        ],
        'exact peak-line equality pairs',
    )

    # Deterministic finite controls of the general boundary proof, including
    # words with exponents outside {1,2}. No numerical logarithms are used.
    cases = 0
    for n in range(3, 9):
        for word in product((1, 2, 3), repeat=n):
            total = sum(word)
            if not n < total < 2 * n or gcd(n, total) != 1:
                continue
            f = profile(word)
            r0 = total - n
            for j, exponent in enumerate(word):
                r = j * total % n
                rnext = r + r0
                require(
                    exponent == 1 + f[rnext % n] + rnext // n - f[r],
                    'phase reconstructs each native exponent',
                )
            jumps = J(word)
            for length in range(1, n + 1):
                factors = {
                    tuple(word[(start + j) % n] for j in range(length))
                    for start in range(n)
                }
                require(
                    len(factors) <= 2 * jumps * length, 'phase boundary factor bound'
                )
                cases += 1
    require(cases > 1000, 'nonempty phase control domain')
    print('one-state pairs:', count, 'phase-window controls:', cases)
