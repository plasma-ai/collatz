"""Exact finite tests for L10103, L10104 and their stated coverage limits.

From the repository root:
  uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10103_common_multiplier_lattice/evidence/main.py

Domains and exact inputs are specified in evidence/_index.md. Uses integers,
Fractions and tools.Checker; no external data or output files. Expected runtime
under one minute. These finite first tests do not prove an unbounded theorem;
the claim proofs supply that argument. Every obligation survives python -O.
"""

from fractions import Fraction
from itertools import product
from math import gcd

from tools import Checker, evidence_parser


CHECKER = Checker(quiet=True)


def require(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise ValueError(message)


def affine(word):
    p = q = 1
    n = 0
    for t in word:
        n = 3**t * n + (1 << (t + 5)) * q
        p *= 3**t
        q <<= t + 8
    return p, q, n


def core23(value):
    require(value > 0, 'positive input to smooth-factor removal')
    for prime in (2, 3):
        while value % prime == 0:
            value //= prime
    return value


def cyclic_coordinates(blocks, indices):
    multiplier = Fraction(1)
    intercept = Fraction(0)
    for j in indices:
        p, q, n = blocks[j]
        multiplier *= Fraction(p, q)
        intercept = Fraction(p, q) * intercept + Fraction(n, q)
    require(multiplier != 1, 'unique affine cyclic fixed point')
    u = intercept / (1 - multiplier)
    coordinates = []
    for j in indices:
        coordinates.append(u)
        p, q, n = blocks[j]
        u = (p * u + n) / q
    require(u == coordinates[0], 'exact cyclic replay includes closing row')
    return coordinates


def adjacent_swaps():
    pairs = replays = 0
    for length in range(2, 7):
        for word in product((11, 13, 14, 16), repeat=length):
            p, q, n = affine(word)
            if p >= q:
                continue
            for i in range(length - 1):
                if word[i] == word[i + 1]:
                    continue
                swapped = list(word)
                swapped[i], swapped[i + 1] = swapped[i + 1], swapped[i]
                other_p, other_q, other_n = affine(swapped)
                require((p, q) == (other_p, other_q), 'common block multiplier')
                a, b = sorted(word[i:i + 2])
                difference = abs(n - other_n)
                expected = (
                    (1 << (a + 5 + sum(t + 8 for t in word[:i])))
                    * 3 ** (a + sum(word[i + 2:]))
                    * (3 ** (b - a) - 2 ** (b - a))
                )
                require(difference == expected, 'exact adjacent-swap difference')
                require(
                    core23(difference) == 3 ** (b - a) - 2 ** (b - a) < p < q,
                    'normalized range is smaller than common denominator',
                )
                pairs += 1
                if pairs <= 16:
                    for count in range(2, 7):
                        for indices in product((0, 1), repeat=count):
                            if min(indices) == max(indices):
                                continue
                            coordinates = cyclic_coordinates(
                                [(p, q, n), (p, q, other_n)], indices,
                            )
                            require(
                                any(u.denominator != 1 for u in coordinates),
                                'mixed itinerary has a noninteger boundary',
                            )
                            replays += 1
    require(pairs == 12008, 'complete declared adjacent-pair domain')
    require(replays == 1824, 'complete declared mixed-replay domain')
    print(f'Checked {pairs} adjacent pairs and {replays} mixed cyclic replays.')


def long_cancellation_control():
    m, n = 4563, 3085
    word = [13 + (j + 1) * n // m - j * n // m for j in range(m)]
    rotation = pow(n, -1, m)
    other = word[rotation:] + word[:rotation]
    changed = [j for j in range(m) if word[j] != other[j]]
    require(len(changed) == 2, 'two changed positions in the mechanical rotation')
    require(changed[1] == changed[0] + 1, 'changed positions are adjacent')
    require(word[changed[0]] == other[changed[1]], 'mechanical rotation exchanges letters')
    p, q, first_n = affine(word)
    other_p, other_q, second_n = affine(other)
    require((p, q) == (other_p, other_q) and p < q, 'contracting common multiplier')
    require(core23(abs(first_n - second_n)) == 1, 'long normalized range is one')
    d = q - p
    require(gcd(d, first_n) == gcd(d, second_n) == 1, 'constant centers have no cancellation')
    require(d > 1, 'constant centers are noninteger')
    whole_n = (p + q) * (p * p * first_n + q * q * second_n)
    whole_d = q**4 - p**4
    common = gcd(whole_d, whole_n)
    require(common % (p + q) == 0, 'complete four-block common geometric factor')
    require(common.bit_length() == 98912, 'large raw gcd retained exactly')
    require(whole_n % whole_d != 0, 'four-block control remains noninteger')
    print('Checked the 4563-letter block pair and its 98912-bit raw-gcd control.')


def surviving_controls():
    mixed = cyclic_coordinates([(3, 4, 1), (3, 4, 8)], [1, 0])
    require(mixed == [Fraction(4), Fraction(5)], 'surviving mixed ordinary affine cycle')
    require(core23(8 - 1) == 3 + 4, 'mixed control attains the sharp range threshold')
    positive = cyclic_coordinates([(3, 4, 1), (3, 4, 2)], [0, 0, 0])
    negative = cyclic_coordinates([(3, 4, -2), (3, 4, -1)], [0, 0, 0])
    require(positive == [Fraction(1)] * 3, 'positive constant cycle survives')
    require(negative == [Fraction(-2)] * 3, 'negative constant cycle survives')

    # Here S=2^10*3^7 and the normalized intercepts are 0,1,4.
    smooth = 2**10 * 3**7
    blocks = [(27, 64, -111 + j * smooth) for j in (0, 1, 4)]
    count = 0
    for length in range(2, 5):
        for indices in product(range(3), repeat=length):
            if min(indices) == max(indices):
                continue
            coordinates = cyclic_coordinates(blocks, indices)
            require(any(u.denominator > 1 for u in coordinates), 'finite-family mixed exclusion')
            count += 1
    require(count == 108, 'complete three-intercept finite test domain')
    print('Checked mixed, constant, signed, and three-intercept affine controls.')


def sharp_threshold_tests():
    # These normalized ranges lie in [Q,P+Q), beyond the first C<Q test.
    families = [(3, 4, (1, 2, 6)), (3, 4, (1, 2, 7)), (27, 64, (1, 2, 91))]
    count = 0
    for p, q, numerators in families:
        require(gcd(numerators[1] - numerators[0], numerators[2] - numerators[0]) == 1,
                'normalized smooth factor is one')
        require(q <= max(numerators) - min(numerators) < p + q,
                'test lies strictly in the added range')
        blocks = [(p, q, n) for n in numerators]
        for length in range(2, 7):
            for indices in product(range(3), repeat=length):
                if min(indices) == max(indices):
                    continue
                coordinates = cyclic_coordinates(blocks, indices)
                require(any(u.denominator > 1 for u in coordinates),
                        'sharp-threshold mixed itinerary is nonintegral')
                count += 1
    require(count == 3222, 'complete added-range replay domain')
    print(f'Checked {count} mixed replays with normalized range in [Q,P+Q).')


def single_defect_control():
    m, n = 11, 5
    mechanical = [13 + (j + 1) * n // m - j * n // m for j in range(m)]
    p, q, first_n = affine(mechanical)
    require(gcd(q - p, first_n) == 1, 'mechanical control is coprime')
    word = mechanical[:]
    word[3], word[4] = word[4], word[3]
    require(word == [13, 13, 14, 14, 13, 13, 14, 13, 14, 13, 14], 'retained one-swap word')
    p, q, numerator = affine(word)
    denominator = q - p
    require(denominator > 0 and gcd(denominator, numerator) == 7, 'one-swap coprimality supplier fails')
    require(gcd(sum(word), len(word)) == 1, 'coprime total and length')
    common = gcd(denominator, numerator)
    denominator //= common
    numerator //= common
    high_prefix = [1, 1, 1, 1, 1, 3, 3, 1, 3, 3]
    exponents = []
    for tour in range(2):
        for j, t in enumerate(word):
            exponents.extend(
                [1] * t if (j + tour * len(word)) % 2 == 0
                else high_prefix + [7] + [1] * (t - 12) + [3]
            )
    start = value = 6 * numerator - denominator
    shifted_gcd = 0
    values = set()
    for exponent in exponents:
        require(value > denominator, 'physical phase is greater than one')
        require(value % 2 == 1 and gcd(value, denominator) == 1, 'common reduced odd numerator')
        values.add(value)
        shifted_gcd = gcd(shifted_gcd, value + denominator)
        following = 3 * value + denominator
        require((following & -following).bit_length() - 1 == exponent, 'exact physical valuation')
        value = following >> exponent
    require(value == start, 'physical closing equality')
    require(len(values) == len(exponents) == 296, 'primitive physical period')
    require(shifted_gcd == 6, 'shifted gcd preserves the positive rational control')
    print('Checked the one-swap raw-gcd-seven control and all 296 physical phases.')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    adjacent_swaps()
    long_cancellation_control()
    surviving_controls()
    sharp_threshold_tests()
    single_defect_control()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
