"""Finite controls for the focused Hankel-supplier scope assessment.

From the repository root:
    uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/evidence/verify/hankel_scope/main.py

Standard-library exact arithmetic and the shared tools reporting harness;
normally finishes in a few seconds.
Checks every eight-bit prefix at orders 2--5 for 3x+1, 3x-1 and
5x+1, with eight following zeros to determine all required depths.
Checks full primitive content, the determinant normalization, dyadic
divisibility, sign reflection, and the two stated control cycles.
These finite checks neither certify divergence nor an asymptotic height bound.
"""

from itertools import permutations, product
from math import gcd
import sys

from tools import Checker, evidence_parser


def need(condition, message):
    if not condition:
        raise ArithmeticError(message)


def det(matrix):
    """Fraction-free elimination, including singular matrices."""
    if not matrix:
        return 1
    matrix = [row[:] for row in matrix]
    sign, divisor = 1, 1
    for k in range(len(matrix) - 1):
        pivot = next((j for j in range(k, len(matrix)) if matrix[j][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            matrix[k], matrix[pivot] = matrix[pivot], matrix[k]
            sign = -sign
        value = matrix[k][k]
        for i in range(k + 1, len(matrix)):
            for j in range(k + 1, len(matrix)):
                numerator = matrix[i][j] * value - matrix[i][k] * matrix[k][j]
                need(numerator % divisor == 0, "fraction-free division")
                matrix[i][j] = numerator // divisor
            matrix[i][k] = 0
        divisor = value
    return sign * matrix[-1][-1]


def v2(value):
    need(value != 0, "zero has no finite valuation")
    value = abs(value)
    return (value & -value).bit_length() - 1


def step(value, multiplier, offset):
    return (multiplier * value + offset) // 2 if value % 2 else value // 2


def primitive_form(word, order, multiplier, offset):
    end = 2 * order - 2
    counts = [0]
    for bit in word:
        counts.append(counts[-1] + bit)
    denominator = multiplier ** counts[end]
    deposits = [
        offset * (1 - word[i]) * multiplier ** (counts[end] - counts[i])
        for i in range(end)
    ]
    matrix = [[0] * order for _ in range(order)]
    for i in range(1, order):
        matrix[0][i] = matrix[i][0] = deposits[i - 1]
    for i in range(1, order):
        for j in range(1, order):
            matrix[i][j] = 2 * deposits[i + j - 1] - deposits[i + j - 2]
    alpha = denominator * det([row[1:] for row in matrix[1:]])
    beta = det(matrix)
    coeff = ((multiplier - 2) * alpha, offset * alpha + beta)
    content = gcd(*coeff)
    if not content:
        return None
    pair = tuple(value // content for value in coeff)
    if pair[0] < 0 or (pair[0] == 0 and pair[1] < 0):
        pair = tuple(-value for value in pair)
    depths = []
    for t in range(end + 1):
        u = t
        while word[u]:
            u += 1
        depths.append(u - t)
    minimum = min(
        sum(depths[i + perm[i]] for i in range(order))
        for perm in permutations(range(order))
    )
    precision = end + minimum - v2(content)
    return pair, precision, content, alpha, beta, denominator, deposits


def finite_controls():
    cases = reflections = 0
    for prefix in product((0, 1), repeat=8):
        word = prefix + (0,) * 8
        for order in range(2, 6):
            reflected = {}
            for multiplier, offset in ((3, 1), (3, -1), (5, 1)):
                result = primitive_form(word, order, multiplier, offset)
                reflected[multiplier, offset] = result
                cases += 1
                if result is None:
                    continue
                pair, precision, content, alpha, beta, denominator, deposits = result
                cumulative, odd_count = 0, 0
                for i, bit in enumerate(word):
                    if bit:
                        cumulative = multiplier * cumulative + (1 << i)
                        odd_count += 1
                modulus = 1 << len(word)
                initial = (-offset * cumulative * pow(multiplier ** odd_count, -1, modulus)) % modulus
                initial += modulus
                value = initial
                for bit in word:
                    need(value % 2 == bit, "positive lift realizes the whole prefix")
                    value = step(value, multiplier, offset)
                raw_values = [denominator * ((multiplier - 2) * initial + offset)]
                for i, deposit in enumerate(deposits):
                    raw_values.append(raw_values[-1] + (1 << i) * deposit)
                raw = det([
                    [raw_values[i + j] for j in range(order)]
                    for i in range(order)
                ])
                evaluation = alpha * ((multiplier - 2) * initial + offset) + beta
                need(raw == (1 << ((order - 1) * (order - 2))) * evaluation,
                     "raw and normalized determinants agree")
                need(gcd(*pair) == 1, "full primitive content is removed")
                if precision >= 0:
                    need((pair[0] * initial + pair[1]) % (1 << precision) == 0,
                         "declared dyadic precision")
            plus, minus = reflected[3, 1], reflected[3, -1]
            need((plus is None) == (minus is None), "reflection preserves zero forms")
            if plus is not None:
                expected = (plus[0][0], -plus[0][1])
                need(minus[0] in (expected, tuple(-v for v in expected)),
                     "reflection changes only the constant coefficient sign")
                need(plus[1:3] == minus[1:3], "reflection preserves precision and content")
                reflections += 1
    return cases, reflections


def cycle_controls():
    cases = ((3, -1, (5, 7, 10)), (5, 1, (1, 3, 8, 4, 2)))
    for multiplier, offset, cycle in cases:
        for i, value in enumerate(cycle):
            need(step(value, multiplier, offset) == cycle[(i + 1) % len(cycle)],
                 "literal control cycle")
        values, counts = [], [0]
        for t in range(27):
            value = cycle[t % len(cycle)]
            values.append((multiplier - 2) * value + offset)
            counts.append(counts[-1] + value % 2)
        for order in range(2, 14):
            end = 2 * order - 2
            scaled = [
                (1 << t) * multiplier ** (counts[end] - counts[t]) * values[t]
                for t in range(end + 1)
            ]
            hankel = det([[scaled[i + j] for j in range(order)] for i in range(order)])
            if order > len(cycle):
                need(hankel == 0, "periodic control has eventual Hankel vanishing")
    return len(cases)


if __name__ == "__main__":
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    finite, reflection = finite_controls()
    checker.check("all eight-bit prefixes at orders 2--5 for three maps", finite == 3072)
    cycles = cycle_controls()
    checker.check("both literal control cycles through Hankel order 13", cycles == 2)
    print(f"Coverage: {finite} word/order/map cases, {reflection} nonzero sign reflections, {cycles} cycles.")
    sys.exit(checker.finish())
