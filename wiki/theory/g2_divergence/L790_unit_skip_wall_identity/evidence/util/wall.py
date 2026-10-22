"""Direct exact determinant controls and the proved polynomial frame rule."""

from __future__ import annotations


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def determinant(matrix: list[list[int]]) -> int:
    """Pivoted fraction-free elimination over Z, with checked exact divisions."""
    size = len(matrix)
    require(all(len(row) == size for row in matrix), 'nonsquare matrix')
    if not size:
        return 1
    a = [row[:] for row in matrix]
    previous, sign = 1, 1
    for k in range(size - 1):
        if a[k][k] == 0:
            pivot = next((i for i in range(k + 1, size) if a[i][k]), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, size):
            left = a[i][k]
            for j in range(k + 1, size):
                a[i][j], remainder = divmod(pivot * a[i][j] - left * a[k][j], previous)
                require(remainder == 0, 'nonexact integer Bareiss division')
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1]


def rank_mod2(matrix: list[list[int]]) -> int:
    """Row elimination over F_2, represented by exact bit sets."""
    if not matrix:
        return 0
    width = len(matrix[0])
    rows = [sum((entry % 2) << j for j, entry in enumerate(row)) for row in matrix]
    rank = 0
    for column in range(width):
        pivot = next((i for i in range(rank, len(rows)) if rows[i] >> column & 1), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(rank + 1, len(rows)):
            if rows[i] >> column & 1:
                rows[i] ^= rows[rank]
        rank += 1
    return rank


def toeplitz(digits: list[int], m: int, n: int) -> list[list[int]]:
    require(m >= 0 and n - m >= 0 and n + m < len(digits), 'digit halo missing')
    return [[digits[n + j - i] for j in range(m + 1)] for i in range(m + 1)]


class DirectWall:
    """Lazy direct determinants; no frame recurrence constructs any entry."""

    def __init__(self, digits: list[int]):
        self.digits = digits
        self.cache: dict[tuple[int, ...], int] = {}

    def at(self, m: int, n: int) -> int:
        if m == -1:
            return 1
        if m < -1:
            return 0
        require(n - m >= 0 and n + m < len(self.digits), 'wall read lacks digit halo')
        key = tuple(self.digits[n - m : n + m + 1])
        if key not in self.cache:
            self.cache[key] = determinant(toeplitz(self.digits, m, n))
        return self.cache[key]


def skip_parts(at, m: int, n: int) -> tuple[int, int]:
    """Return the integer polynomial numerator and proposed unit denominator."""
    require(m >= 2, 'skip formula begins at row 2')
    t = at(m - 4, n)
    a0, am, ap = (at(m - 3, n + j) for j in (0, -1, 1))
    b0, bm, bp, bmm, bpp = (at(m - 2, n + j) for j in (0, -1, 1, -2, 2))
    c = at(m - 1, n)
    numerator = (
        -t * c * c
        - b0**3
        + 2 * a0 * b0 * c
        + bm * bm * bpp
        + bmm * bp * bp
        - b0 * bmm * bpp
    )
    return numerator, am * ap


def frame_step(at, m: int, n: int, q: int) -> tuple[int, str]:
    """Read residues only. Refuse when neither proved unit condition holds."""
    modulus = 1 << q
    require(q >= 1 and m >= 1, 'invalid finite-ring frame request')
    b = at(m - 2, n) % modulus
    if b % 2:
        numerator = at(m - 1, n) ** 2 - at(m - 1, n - 1) * at(m - 1, n + 1)
        return numerator * pow(b, -1, modulus) % modulus, 'ordinary'
    numerator, denominator = skip_parts(at, m, n)
    require(denominator % 2 == 1, 'uncovered nonunit pivot: no legal branch')
    return numerator * pow(denominator, -1, modulus) % modulus, 'skip'
