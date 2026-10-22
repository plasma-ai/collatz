"""Finite controls for L765; infinite claims are proved in the adjacent proof.

All inputs are explicit integers below. No files are written. The full run
uses 16384 bits, and --quick uses 2048. A failing check gives a nonzero exit.
"""

from __future__ import annotations

import itertools
import sys

from tools import Checker, evidence_parser

M = (
    (0, 1, 0, 0, 0),
    (0, 0, 1, 0, 0),
    (0, 0, 0, 1, 0),
    (0, 0, 0, 0, 1),
    (1, 1, 0, 0, 0),
)
WITNESS_W = (30, 35, 41, 48, 56)
WITNESS_N = (40, 47, 55, 64, 75)
INITIAL_ROWS = (
    (5, 6, 7, 8, 9),
    (2, 2, 2, 3, 3),
    (11, 13, 15, 19, 18),
    (14, 17, 20, 21, 27),
    (3, 3, 1, 6, 4),
    (1, 2, 3, 2, 3),
)


def recurrence(initial: tuple[int, ...], size: int) -> list[int]:
    values = list(initial)
    while len(values) < size:
        j = len(values) - 5
        values.append(values[j + 1] + values[j])
    return values


def rows(w: list[int], n: list[int]) -> tuple[list[int], ...]:
    d = [b - a for a, b in zip(w, w[1:])]
    g = [n[j + 1] - n[j] - value for j, value in enumerate(d)]
    q = [3 * d[j + 1] - 2 * g[j] for j in range(len(d) - 1)]
    drop = [5 * d[j] - value for j, value in enumerate(q)]
    dq = [b - a for a, b in zip(q, q[1:])]
    dh = [3 * d[j] - 2 * (n[j + 1] - n[j]) for j in range(len(d))]
    return d, g, drop, q, dq, dh


def multiply(a: tuple[tuple[int, ...], ...], b: tuple[tuple[int, ...], ...]):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(5)) for j in range(5))
        for i in range(5)
    )


def matrix_power(exponent: int):
    result = tuple(tuple(int(i == j) for j in range(5)) for i in range(5))
    for _ in range(exponent):
        result = multiply(result, M)
    return result


def apply_matrix(matrix, column):
    return tuple(sum(a * b for a, b in zip(row, column)) for row in matrix)


def determinant(matrix) -> int:
    result = 0
    for perm in itertools.permutations(range(5)):
        inversions = sum(perm[i] > perm[j] for i in range(5) for j in range(i + 1, 5))
        term = (-1) ** inversions
        for i, j in enumerate(perm):
            term *= matrix[i][j]
        result += term
    return result


def polynomial_remainder(divisor: tuple[int, ...]) -> tuple[int, ...]:
    # Ascending coefficient order, over F_3; p=X^5-X-1.
    result = [2, 2, 0, 0, 0, 1]
    while len(result) >= len(divisor):
        coefficient = result[-1]
        shift = len(result) - len(divisor)
        for j, value in enumerate(divisor):
            result[shift + j] = (result[shift + j] - coefficient * value) % 3
        while result and result[-1] == 0:
            result.pop()
    return tuple(result)


def word_prefix(w: list[int], n: list[int], bits: int) -> list[int]:
    result: list[int] = []
    for j in range(len(w) - 1):
        d = w[j + 1] - w[j]
        g = n[j + 1] - n[j] - d
        result.extend([1] * min(d, bits - len(result)))
        result.extend([0] * min(g, bits - len(result)))
        if len(result) == bits:
            return result
    raise ValueError("recurrence window did not reach the requested prefix")


def literal_sums(word: list[int], modulus: int) -> tuple[int, int]:
    # running = 2^t / 3^{O_t}; the second calculation uses the carry.
    inverse_three = pow(3, -1, modulus)
    running = 1
    total = 0
    carry = 0
    ones = 0
    for t, bit in enumerate(word):
        if bit:
            running = running * inverse_three % modulus
            total = (total + running) % modulus
            carry = (3 * carry + (1 << t)) % modulus
            ones += 1
        running = 2 * running % modulus
    from_carry = carry * pow(3, -ones, modulus) % modulus
    return total, from_carry


def block_sum(w: list[int], n: list[int], bits: int) -> int:
    modulus = 1 << bits
    total = 0
    for j in range(len(w) - 1):
        r = n[j] - n[0]
        if r >= bits:
            return total % modulus
        d = w[j + 1] - w[j]
        a = w[j] - w[0]
        first = (1 << r) * pow(3, -a, modulus)
        exit_term = 0 if r + d >= bits else (1 << (r + d)) * pow(3, -a - d, modulus)
        total = (total + first - exit_term) % modulus
    raise ValueError("block sum did not reach its zero tail")


def monomial_step(point: tuple[int, ...], modulus: int) -> tuple[int, ...]:
    x, y = point[:5], point[5:]
    return (*x[1:], x[0] * x[1] % modulus, *y[1:], y[0] * y[1] % modulus)


def carrier_sum(w: list[int], n: list[int], bits: int) -> tuple[int, int, int]:
    # Multiplication by c divides by 2^N_0: keep N_0 extra digits first.
    extended_bits = bits + n[0]
    modulus = 1 << extended_bits
    first = tuple((1 << n[i + 1]) * pow(3, -w[i + 1], modulus) % modulus for i in range(5))
    second = tuple(
        (1 << (n[i] + w[i + 1] - w[i])) * pow(3, -w[i + 1], modulus) % modulus
        for i in range(5)
    )
    point = first + second
    f1 = f2 = 0
    for j in range(len(w) - 1):
        if min(n[j + 1], n[j] + w[j + 1] - w[j]) >= extended_bits:
            scaled = (f1 - f2) * pow(3, w[0], modulus) % modulus
            if scaled % (1 << n[0]):
                raise ValueError("carrier normalization is not divisible by 2^N_0")
            correct = (1 + (scaled >> n[0])) % (1 << bits)
            missing_normalization = (1 + f1 - f2) % (1 << bits)
            return correct, missing_normalization, j
        f1 = (f1 + point[0]) % modulus
        f2 = (f2 + point[5]) % modulus
        point = monomial_step(point, modulus)
    raise ValueError("carrier sum did not reach its zero tail")


def realizes(seed: int, word: list[int]) -> bool:
    value = seed
    for bit in word:
        if value % 2 != bit:
            return False
        value = (3 * value + 1) // 2 if bit else value // 2
    return True


def check_case(checker: Checker, label: str, iw: tuple[int, ...], inn: tuple[int, ...], bits: int):
    w, n = recurrence(iw, 80), recurrence(inn, 80)
    streams = rows(w, n)
    checker.check(f"{label}: six positive initial rows", all(min(row[:5]) > 0 for row in streams))
    checker.check(f"{label}: positive finite propagation", all(min(row) > 0 for row in streams))
    checker.check(
        f"{label}: each derived stream obeys the recurrence",
        all(all(row[j + 5] == row[j + 1] + row[j] for j in range(len(row) - 5)) for row in streams),
    )
    d, g, drop, q, _, _ = streams
    checker.check(
        f"{label}: signed-stream state columns",
        apply_matrix(M, inn) == tuple(n[1:6])
        and apply_matrix(M, iw) == tuple(w[1:6])
        and tuple(n[i] + d[i] for i in range(5)) == tuple(n[i + 1] - g[i] for i in range(5)),
    )
    checker.check(
        f"{label}: (M-I)(N-W) is the gap column",
        tuple(a - b for a, b in zip(apply_matrix(M, tuple(n[i] - w[i] for i in range(5))),
                                   tuple(n[i] - w[i] for i in range(5)))) == tuple(g[:5]),
    )
    checker.check(
        f"{label}: anchor score drops and endpoint growth",
        all(3 * d[j + 1] - 2 * (n[j + 1] - n[0])
            - (3 * d[j] - 2 * (n[j] - n[0])) == -drop[j] for j in range(30))
        and all(3 * (w[j] - w[0]) >= 2 * (n[j] - n[0]) for j in range(40)),
    )
    # A finite future-maximum control, not a proof about the uncomputed tail.
    horizon = n[22] - n[0]
    depths = []
    for j in range(22):
        depths.extend(range(d[j], 0, -1))
        depths.extend([0] * g[j])
    scores = [3 * depth - 2 * t for t, depth in enumerate(depths)]
    suffix = scores.copy()
    for t in range(horizon - 2, -1, -1):
        suffix[t] = max(suffix[t], suffix[t + 1])
    exact = True
    mutation_fires = False
    for j in range(20):
        r, e = n[j] - n[0], n[j] - n[0] + d[j]
        exact = exact and suffix[e] + 2 * e == q[j]
        for t in range(r, n[j + 1] - n[0]):
            observed = scores[t] == suffix[t]
            predicted = depths[t] > 0 and 5 * depths[t] >= q[j]
            exact = exact and observed == predicted
            mutation_fires = mutation_fires or observed != (depths[t] > 0 and 4 * depths[t] >= q[j])
    checker.check(f"{label}: finite clearance and pd-depth formula", exact)
    checker.check(f"{label}: replacing 5a by 4a is detected", mutation_fires)

    word = word_prefix(w, n, bits)
    modulus = 1 << bits
    per_one, cylinder = literal_sums(word, modulus)
    blocks = block_sum(w, n, bits)
    carrier, mutant, count = carrier_sum(w, n, bits)
    checker.check(f"{label}: literal, cylinder, block, carrier agreement at {bits} bits ({count} carrier terms)",
                  per_one == cylinder == blocks == carrier)
    checker.check(f"{label}: natural residue realizes the full prefix", realizes(-per_one % modulus, word))
    checker.check(f"{label}: wrong seed sign is detected", not realizes(per_one, word))
    checker.check(f"{label}: missing normalization is detected", mutant != per_one)


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    bits = 2048 if args.quick else 16384
    checker = Checker()
    checker.check("det(M)=1", determinant(M) == 1)
    fifth = matrix_power(5)
    checker.check("M^5=M+I", all(fifth[i][j] == M[i][j] + int(i == j) for i in range(5) for j in range(5)))
    checker.check("M^17 is strictly positive", all(value > 0 for row in matrix_power(17) for value in row))
    checker.check("p has no root modulo 3", all((a**5 - a - 1) % 3 == 2 for a in range(3)))
    checker.check("p has no irreducible quadratic factor modulo 3",
                  tuple(polynomial_remainder(divisor) for divisor in ((1, 0, 1), (2, 1, 1), (2, 2, 1)))
                  == ((2,), (2, 1), (2, 1)))
    w, n = recurrence(WITNESS_W, 12), recurrence(WITNESS_N, 12)
    checker.check("displayed six-row witness certificate", tuple(tuple(row[:5]) for row in rows(w, n)) == INITIAL_ROWS)
    checker.check("displayed first five carrier exponents",
                  tuple(n[1:6]) == (47, 55, 64, 75, 87)
                  and tuple(n[i] + w[i + 1] - w[i] for i in range(5)) == (45, 53, 62, 72, 84)
                  and tuple(w[1:6]) == (35, 41, 48, 56, 65))
    transposed = tuple(zip(*M))
    checker.check("transposed-matrix mutation is detected", apply_matrix(transposed, WITNESS_W) != tuple(w[1:6]))
    check_case(checker, "witness", WITNESS_W, WITNESS_N, bits)
    check_case(checker, "double", tuple(2 * x for x in WITNESS_W), tuple(2 * x for x in WITNESS_N), bits)
    check_case(checker, "nonproportional", (301, 350, 410, 480, 560), (400, 470, 550, 640, 750), bits)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
