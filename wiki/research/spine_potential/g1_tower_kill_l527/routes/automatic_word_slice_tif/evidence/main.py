#!/usr/bin/env python3
"""Finite exact checks for the dyadic block word and its seed approximants.

From the repository root:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/main.py

Domain: word indices below 2**17, pd records below 2**14, approximants
J=1..7 at 32768-bit precision, four-series identity at 16384 bits.
Arithmetic: Python integers and Fraction; tools.Checker/evidence_parser.
Runtime: a few seconds. No files are written. A failed check exits nonzero,
including under python -O. This finite probe proves no infinite statement;
the infinite arguments are automatic_word_proof.md and ../seed_irrationality.md.
"""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def word_bit(n: int) -> int:
    """Literal ceil-defined block word, including its initial zero."""
    if n == 0:
        return 0
    start = 1 << (n.bit_length() - 1)
    return int(n < start + (2 * start + 2) // 3)


def machine_bit(n: int) -> int:
    """Read the canonical binary expansion most significant digit first."""
    transitions = ((4, 1), (3, 2), (1, 4), (3, 3), (4, 4))
    outputs = (0, 1, 1, 1, 0)
    state = 0
    for digit in bin(n)[2:]:
        state = transitions[state][int(digit)]
    return outputs[state]


def valuation(n: int) -> int:
    """Exact finite 2-adic valuation; zero is an error, not a sentinel."""
    if n == 0:
        raise ValueError('zero has no finite valuation')
    n = abs(n)
    return (n & -n).bit_length() - 1


def check_word(checker: Checker) -> None:
    """Rebuild the retained machine and suffix-record checks without files."""
    limit, inspected = 1 << 17, 1 << 14
    word = [word_bit(n) for n in range(limit)]
    checker.check('five-state outputs equal literal word below 2^17',
                  all(machine_bit(n) == word[n] for n in range(limit)))
    checker.check('floor mutation disagrees with the machine at index 3',
                  machine_bit(3) == 1 and int(3 < 2 + 4 // 3) == 0)
    depths = [0] * limit
    for n in range(limit - 2, -1, -1):
        depths[n] = depths[n + 1] + 1 if word[n] else 0
    record = -2 * limit
    pd_positions = []
    for n in range(limit - 1, -1, -1):
        score = 3 * depths[n] - 2 * n
        if n < inspected and score >= record:
            pd_positions.append(n)
        record = max(record, score)
    pd_positions.reverse()
    expected = [1, 2, 3] + [1 << m for m in range(3, 14, 2)]
    checker.check('finite pd suffix records below 2^14', pd_positions == expected)
    checker.check('complete later odd anchor supplies score 2',
                  3 * depths[1 << 15] - 2 * (1 << 15) == 2)
    checker.check('late anchor scores alternate 1 and 2', all(
        3 * depths[1 << m] - 2 * (1 << m) == (2 if m % 2 else 1)
        for m in range(2, 17)))
    checker.check('in-run score drops exactly 5', all(
        3 * depths[n + 1] - 2 * (n + 1) == 3 * depths[n] - 2 * n - 5
        for n in range(limit - 1) if word[n] and word[n + 1]))
    ones = 0
    endpoints = []
    for n, bit in enumerate(word):
        ones += bit
        length = n + 1
        if length >= 4 and length & (length - 1) == 0:
            endpoints.append((length, ones))
    checker.check('exact paired and odd boundary counts', all(
        ones == ((2 * length - 2) // 3 + (length.bit_length() - 1) // 2
                 if (length.bit_length() - 1) % 2 == 0 else
                 (2 * length - 1) // 3 + (length.bit_length() - 2) // 2)
        for length, ones in endpoints))
    checker.check('retained endpoint ratios grow on the checked tail', all(
        3 ** (o1 - o0) > 1 << (n1 - n0)
        for (n0, o0), (n1, o1) in zip(endpoints[4:], endpoints[5:])))
    print(f'word range={limit}; pd range={inspected}; pd={pd_positions}')


def check_approximants(checker: Checker) -> None:
    """Compare literal carries with the independent block resummation."""
    precision = 1 << 15
    modulus = 1 << precision
    targets = {4 ** j: j for j in range(1, 8)}
    records = {}
    carry, ones = 0, 0
    for n in range(precision):
        if n in targets:
            records[targets[n]] = (n, carry, ones)
        if word_bit(n):
            carry = 3 * carry + (1 << n)
            ones += 1
    seed = -carry * pow(3, -ones, modulus) % modulus
    for j, (start, prefix_carry, prefix_ones) in sorted(records.items()):
        count = (2 * start - 2) // 3 + j
        depth = (2 * start + 1) // 3
        end = start + depth
        denominator = 3 ** count
        numerator = -prefix_carry - (1 << start)
        inverse = pow(denominator, -1, modulus)
        error = (seed - numerator * inverse) % modulus
        checker.check(f'J={j}: prefix ones', prefix_ones == count)
        checker.check(f'J={j}: first zero and following zero interval',
                      all(word_bit(n) for n in range(start, end)) and
                      all(not word_bit(n) for n in range(end, 2 * start)))
        checker.check(f'J={j}: ordinary numerator height',
                      abs(numerator) < 8 * denominator)
        checker.check(f'J={j}: exact error valuation',
                      error != 0 and valuation(error) == end)
        checker.check(f'J={j}: exponent gap',
                      end - 2 * count == (start + 5) // 3 - 2 * j)
        block_sum = Fraction(0)
        preceding = 0
        for m in range(2 * j):
            block_start = 1 << m
            block_depth = (2 * block_start + 2) // 3
            block_sum += Fraction(1 << block_start, 3 ** preceding)
            block_sum -= Fraction(1 << (block_start + block_depth),
                                  3 ** (preceding + block_depth))
            preceding += block_depth
        checker.check(f'J={j}: literal carry equals finite block sum',
                      block_sum == Fraction(prefix_carry, denominator))
        checker.check(f'J={j}: rational completion identity',
                      -block_sum - Fraction(1 << start, denominator) ==
                      Fraction(numerator, denominator))
        if j == 3:
            mutated_error = (seed - (numerator + (1 << 17)) * inverse) % modulus
            checker.check('numerator mutation changes valuation 107 to 17',
                          end == 107 and mutated_error != 0 and
                          valuation(mutated_error) == 17)
    checker.check('all seven approximants inspected', len(records) == 7)
    print(f'approximants J=1..7; precision={precision}; finite coverage only')


def check_mahler(checker: Checker) -> None:
    """Retain the four-series check; it is not a lifting theorem."""
    precision = 1 << 14
    modulus = 1 << precision
    inverse_three = pow(3, -1, modulus)
    direct, inverse_power, carry, ones = 0, 1, 0, 0
    for n in range(precision):
        if word_bit(n):
            ones += 1
            inverse_power = inverse_power * inverse_three % modulus
            direct = (direct - (1 << n) * inverse_power) % modulus
            carry = (3 * carry + (1 << n)) % modulus
    checker.check('telescope equals cylinder residue at 16384 bits',
                  direct == -carry * pow(3, -ones, modulus) % modulus)

    def exponents(j: int) -> tuple[int, int, int]:
        power = 4 ** j
        return (2 * power - 2) // 3, (4 * power - 1) // 3, (5 * power + 1) // 3

    families: list[list[tuple[int, int, int]]] = [[], [], [], []]
    for j in range(9):
        even, odd, end = exponents(j)
        next_even = exponents(j + 1)[0]
        families[0].append((4 ** j, even, j))
        families[1].append((2 * 4 ** j, odd, j))
        families[2].append((end, odd, j))
        families[3].append((2 * end, next_even, j + 1))

    def series(terms: list[tuple[int, int, int]]) -> int:
        return sum((1 << a) * pow(inverse_three, b + c, modulus)
                   for a, b, c in terms if a < precision) % modulus

    values = [series(terms) for terms in families]
    checker.check('four-series decomposition at 16384 bits',
                  direct == (values[2] + values[3] - values[0] - values[1]) % modulus)
    shifts = [series([(4 * a, 4 * b, c) for a, b, c in terms])
              for terms in families]
    equations = (
        (values[0], 2 + pow(inverse_three, 3, modulus) * shifts[0]),
        (values[1], 4 * inverse_three + pow(inverse_three, 2, modulus) * shifts[1]),
        (2 * values[2], 8 * inverse_three + pow(inverse_three, 2, modulus) * shifts[2]),
        (4 * values[3], 64 * pow(inverse_three, 3, modulus) +
         pow(inverse_three, 3, modulus) * shifts[3]),
    )
    for i, (lhs, rhs) in enumerate(equations, 1):
        checker.check(f'family {i}: cleared functional equation mod 2^16384',
                      lhs % modulus == rhs % modulus)
    print('Mahler check: finite series identities only; no lifting verdict')


def main() -> int:
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    check_word(checker)
    check_approximants(checker)
    check_mahler(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
