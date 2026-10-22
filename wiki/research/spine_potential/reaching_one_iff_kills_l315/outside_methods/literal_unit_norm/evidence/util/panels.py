"""Exact natural trajectories and signed depth panels, without source imports."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import pairwise


def require(ok: bool, label: str) -> None:
    """Reject a failed obligation even with Python optimization enabled."""
    if not ok:
        raise ValueError(label)


def step(n: int) -> int:
    """Apply the literal positive shortcut map."""
    require(n > 0, 'positive state')
    return (3 * n + 1) // 2 if n % 2 else n // 2


def valuation(n: int, prime: int) -> int:
    """Return the finite prime valuation of a nonzero integer."""
    require(n != 0 and prime > 1, 'valuation domain')
    n = abs(n)
    exponent = 0
    while n % prime == 0:
        n //= prime
        exponent += 1
    return exponent


def depth(n: int) -> int:
    """Return the literal checkpoint depth."""
    return valuation(n + 1, 2)


def trajectory(n: int, steps: int) -> list[int]:
    """Produce the states through an exact finite time."""
    states = [n]
    for _ in range(steps):
        states.append(step(states[-1]))
    return states


def zero_coefficients(n: int, count: int) -> list[int]:
    """Produce the literal zero coefficients before the requested cutoff."""
    result = []
    unit = 1
    for _ in range(count):
        even = n % 2 == 0
        result.append(unit if even else 0)
        if even:
            unit *= 3
        n = step(n)
    return result


def reciprocal(coefficients: list[int]) -> list[int]:
    """Invert a unit-constant integer series to the same truncation."""
    require(bool(coefficients) and coefficients[0] == 1, 'literal reciprocal unit')
    result = [1]
    for degree in range(1, len(coefficients)):
        result.append(-sum(result[i] * coefficients[degree - i] for i in range(degree)))
    return result


def determinant(matrix: list[list[int]]) -> int:
    """Compute a square integer determinant with exact Bareiss divisions."""
    size = len(matrix)
    require(size > 0 and all(len(row) == size for row in matrix), 'square matrix')
    work = [row[:] for row in matrix]
    sign, previous = 1, 1
    for col in range(size - 1):
        pivot = next((row for row in range(col, size) if work[row][col]), None)
        if pivot is None:
            return 0
        if pivot != col:
            work[col], work[pivot] = work[pivot], work[col]
            sign = -sign
        value = work[col][col]
        for row in range(col + 1, size):
            for other in range(col + 1, size):
                numerator = work[row][other] * value - work[row][col] * work[col][other]
                require(numerator % previous == 0, 'exact determinant division')
                work[row][other] = numerator // previous
            work[row][col] = 0
        previous = value
    return sign * work[-1][-1]


@dataclass
class Panel:
    """Keep the original matrix beside its separate inverse construction."""

    depths: list[int]
    cores: list[int]
    matrix: list[list[int]]
    kernel: list[list[int]]
    inverse: list[int]
    value: int
    threshold: int


def panel(states: list[int]) -> Panel:
    """Construct a natural panel by both original entries and its integer kernel."""
    depths = [depth(state) for state in states]
    require(depths[0] > 0, 'positive first depth')
    require(
        all(left < right for left, right in pairwise(depths)),
        'strictly increasing depths',
    )
    size = len(states)
    matrix, kernel = [], []
    for i, state in enumerate(states):
        coefficients = zero_coefficients(state, depths[-1] + 1)
        orbit = trajectory(state, depths[-1] + 1)
        zeros = [0]
        for value in orbit[:-1]:
            zeros.append(zeros[-1] + (value % 2 == 0))
        row = []
        for d in depths:
            numerator = 3 ** zeros[d + 1] * (orbit[d + 1] + 1)
            require(numerator % 3 == 0, 'integral quotient entry')
            row.append(numerator // 3)
        matrix.append(row)
        transfers = []
        for j in range(size):
            total = 0
            if j > i:
                for k in range(depths[j - 1] + 1, depths[j] + 1):
                    exponent = k - depths[i] + i - j
                    require(exponent >= 0, 'restored integer weight')
                    total += coefficients[k] * 2**exponent * 3 ** (depths[j] - k)
                require(total % 3 == 0, 'ternary transfer lattice')
            transfers.append(total)
        kernel.append(transfers)
    inverse = [1]
    for j in range(1, size):
        inverse.append(-sum(inverse[i] * kernel[i][j] for i in range(j)))
    cores = [(state + 1) // 2**d for state, d in zip(states, depths)]
    value = determinant(matrix)
    numerator = 1 + 3 ** depths[0] * sum(
        2**i * inverse[i] * cores[i] for i in range(size)
    )
    require(2**size * value == numerator, 'same determinant and core pairing')
    modulus = 3 ** depths[0]
    residue = pow(2, -size, modulus)
    threshold = min(residue, modulus - residue)
    require(value % modulus == residue, 'same-value residue')
    require(value != 0 and abs(value) >= threshold, 'integer threshold')
    return Panel(depths, cores, matrix, kernel, inverse, value, threshold)


def one_run_panel(seed: int, rank: int) -> Panel:
    """Use the first rank states in reverse order within one odd run."""
    require(rank <= depth(seed), 'one-run rank')
    return panel(trajectory(seed, rank - 1)[::-1])


def certified_scores(seed: int, prefix: int) -> tuple[list[int], list[int]]:
    """Certify all future score maxima through prefix using the natural bound."""
    states = trajectory(seed, prefix)
    # Beyond this horizon the general bound is strictly below s_prefix.
    horizon = prefix + 1
    while 2 ** (3 * depth(states[prefix])) * 32**horizon <= (
        seed + 1
    ) ** 3 * 27**horizon * 2 ** (2 * prefix):
        horizon += 1
        require(horizon < 10000, 'future-score horizon exhausted')
    states.extend(trajectory(states[-1], horizon - prefix)[1:])
    scores = [3 * depth(state) - 2 * t for t, state in enumerate(states)]
    maxima = [0] * len(scores)
    maxima[-1] = scores[-1]
    for t in range(len(scores) - 2, -1, -1):
        maxima[t] = max(scores[t], maxima[t + 1])
    return scores[: prefix + 1], maxima[: prefix + 1]


def evaluated_reciprocal(coefficients: list[int]) -> Fraction:
    """Evaluate a finite reciprocal polynomial, with its exact rational weight."""
    return sum(
        (Fraction(value * 2**i, 3**i) for i, value in enumerate(coefficients)),
        start=Fraction(0),
    )
