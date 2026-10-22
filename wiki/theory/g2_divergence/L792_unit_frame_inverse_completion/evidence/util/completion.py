"""Finite-ring boundary formulas. Every division is inversion of a checked unit."""

from __future__ import annotations


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def matmul(a: list[list[int]], b: list[list[int]], modulus: int) -> list[list[int]]:
    if not a:
        return []
    require(bool(b) and len(a[0]) == len(b), 'incompatible matrix product')
    return [
        [sum(x * y for x, y in zip(row, column)) % modulus for column in zip(*b)]
        for row in a
    ]


def inverse(a: list[list[int]], q: int) -> list[list[int]]:
    """Unit-row-pivot inversion, refusing a singular parity matrix."""
    modulus, n = 1 << q, len(a)
    require(q >= 1 and all(len(row) == n for row in a), 'invalid inverse input')
    work = [
        [value % modulus for value in row] + [int(i == j) for j in range(n)]
        for i, row in enumerate(a)
    ]
    for k in range(n):
        pivot = next((i for i in range(k, n) if work[i][k] % 2), None)
        require(pivot is not None, 'matrix has no unit pivot')
        work[k], work[pivot] = work[pivot], work[k]
        unit = pow(work[k][k], -1, modulus)
        work[k] = [x * unit % modulus for x in work[k]]
        for i in range(n):
            if i != k:
                coefficient = work[i][k]
                work[i] = [
                    (x - coefficient * y) % modulus for x, y in zip(work[i], work[k])
                ]
    result = [row[n:] for row in work]
    require(
        not n
        or matmul(a, result, modulus)
        == [[int(i == j) for j in range(n)] for i in range(n)],
        'inverse control failed',
    )
    return result


def boundary_value(
    a: list[list[int]],
    b: list[list[int]],
    binv: list[list[int]],
    determinant_b: int,
    distance: int,
    direction: str,
    q: int,
    determinant,
) -> int:
    """Consume the explicit unit-frame inputs, not an unproved wall oracle."""
    modulus, n, d = 1 << q, len(a), distance
    require(q >= 1 and d >= 1 and determinant_b % 2 == 1, 'nonunit or invalid boundary')
    require(direction in ('top', 'bottom', 'left', 'right'), 'invalid frame direction')
    if direction == 'top':
        core = n - d
        require(core >= 0 and len(b) == core, 'wrong top core size')
        if core:
            u = [row[core:] for row in a[:core]]
            v = [row[:core] for row in a[core:]]
            product = matmul(matmul(v, binv, modulus), u, modulus)
        else:
            product = [[0] * d for _ in range(d)]
        small = [
            [(a[core + i][core + j] - product[i][j]) % modulus for j in range(d)]
            for i in range(d)
        ]
        return determinant_b * determinant(small) % modulus
    if direction == 'bottom':
        require(len(b) == n + d, 'wrong bottom frame size')
        small = [row[n:] for row in binv[n:]]
        return determinant_b * determinant(small) % modulus
    require(len(b) == n, 'wrong side frame size')
    if d >= n:
        return determinant(a) % modulus
    if direction == 'left':
        order = list(range(d, n)) + list(range(d))
        positions = list(range(n - d, n))
    else:
        order = list(range(n - d, n)) + list(range(n - d))
        positions = list(range(d))
    c = [[row[j] for j in order] for row in b]
    cinv = [binv[j] for j in order]
    difference = [[(a[i][j] - c[i][j]) % modulus for j in positions] for i in range(n)]
    product = matmul(cinv, difference, modulus)
    small = [
        [(int(i == j) + product[position][j]) % modulus for j in range(d)]
        for i, position in enumerate(positions)
    ]
    sign = -1 if d * (n - d) % 2 else 1
    return sign * determinant_b * determinant(small) % modulus
