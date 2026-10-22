"""Exact digits and directly computed ANL (3.1) Toeplitz walls.

No frame recurrence is used to construct a wall. The determinant cache keys
are the actual digit diagonals, including their length, never a guessed
symmetry or a residue of a determinant.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from fractions import Fraction
from itertools import permutations, product

from tools import Checker


def require(ok: bool, message: str) -> None:
    """A computation guard that remains live under Python -O."""
    if not ok:
        raise ValueError(message)


def bareiss(matrix: list[list[int]], stats: Counter | None = None) -> int:
    """Fraction-free elimination with row pivoting and checked divisions."""
    size = len(matrix)
    require(all(len(row) == size for row in matrix), 'nonsquare matrix')
    if not size:
        return 1
    a = [row[:] for row in matrix]
    sign, previous = 1, 1
    for k in range(size - 1):
        if a[k][k] == 0:
            pivot_row = next((i for i in range(k + 1, size) if a[i][k]), None)
            if pivot_row is None:
                if stats is not None:
                    stats['singular_early'] += 1
                return 0
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign
            if stats is not None:
                stats['row_swaps'] += 1
        pivot = a[k][k]
        top = a[k]
        for i in range(k + 1, size):
            row, left = a[i], a[i][k]
            for j in range(k + 1, size):
                numerator = pivot * row[j] - left * top[j]
                quotient, remainder = divmod(numerator, previous)
                if remainder:
                    raise ArithmeticError(f'Bareiss nonexact division at {k,i,j}')
                row[j] = quotient
            row[k] = 0
        if stats is not None:
            stats['exact_divisions'] += (size - k - 1) ** 2
        previous = pivot
    return sign * a[-1][-1]


def rational_det(matrix: list[list[int]]) -> Fraction:
    """Independent ordinary Gaussian elimination over Q, for small controls."""
    a = [[Fraction(x) for x in row] for row in matrix]
    answer = Fraction(1)
    for k in range(len(a)):
        row = next((i for i in range(k, len(a)) if a[i][k]), None)
        if row is None:
            return Fraction(0)
        if row != k:
            a[k], a[row] = a[row], a[k]
            answer = -answer
        pivot = a[k][k]
        answer *= pivot
        for i in range(k + 1, len(a)):
            factor = a[i][k] / pivot
            a[i] = [x - factor * y for x, y in zip(a[i], a[k])]
    return answer


def permutation_det(matrix: list[list[int]]) -> int:
    """Leibniz expansion, independent of both elimination algorithms."""
    total = 0
    for perm in permutations(range(len(matrix))):
        inversions = sum(perm[i] > perm[j]
                         for i in range(len(perm)) for j in range(i + 1, len(perm)))
        term = (-1) ** inversions
        for i, j in enumerate(perm):
            term *= matrix[i][j]
        total += term
    return total


def toeplitz(segment: tuple[int, ...]) -> list[list[int]]:
    require(len(segment) % 2 == 1, 'Toeplitz diagonal segment must have odd length')
    m = len(segment) // 2
    return [[segment[m + j - i] for j in range(m + 1)] for i in range(m + 1)]


@dataclass
class Determinants:
    values: dict[tuple[int, ...], int] = field(default_factory=dict)
    stats: Counter = field(default_factory=Counter)

    def get(self, segment: tuple[int, ...]) -> int:
        if segment in self.values:
            self.stats['cache_hits'] += 1
            return self.values[segment]
        value = bareiss(toeplitz(segment), self.stats)
        self.values[segment] = value
        self.stats['distinct_matrices'] += 1
        return value


@dataclass(frozen=True)
class Stream:
    modulus: int
    base: int
    period: int
    digits: tuple[int, ...]

    def digit(self, n: int) -> int:
        # Legal only after make_stream has checked the return of the state.
        return self.digits[n % self.period]

    def segment(self, m: int, n: int) -> tuple[int, ...]:
        return tuple(self.digit(i) for i in range(n - m, n + m + 1))


def make_stream(modulus: int, base: int, period: int, through: int,
                checker: Checker) -> Stream:
    """Check every prefix identity and the recorded return, not minimality."""
    require(modulus > 1 and modulus % 2 == 1 and 0 < base < modulus,
            'invalid rational digit anchor')
    require(period > 0, 'invalid recorded return length')
    state, prefix, digits, states = base, 0, [], [base]
    bound = max(period, through)
    for n in range(bound):
        digit = state % 2
        numerator = state + modulus * digit
        require(numerator % 2 == 0, 'digit step is not integral')
        state = numerator // 2
        prefix += digit << n
        digits.append(digit)
        states.append(state)
        require(0 < state < modulus, 'digit state left canonical section')
        require(modulus * prefix + base == (state << (n + 1)),
                f'prefix identity failed for D={modulus}, b={base}, N={n+1}')
    checker.check(f'digits D={modulus} b={base}: {bound} exact prefix identities', True)
    require(states[period] == base, f'recorded period does not return: {modulus,base}')
    checker.check(f'D={modulus} b={base}: state returns at P={period}', True)
    require(all(digits[n] == digits[n % period] for n in range(bound)),
            'periodic extension disagrees with streamed positive digits')
    checker.check(f'D={modulus} b={base}: streamed extension agrees', True)
    return Stream(modulus, base, period, tuple(digits[:period]))


@dataclass
class Wall:
    stream: Stream
    sign: int
    low: int
    high: int  # exclusive
    last_row: int
    first_row: int
    rows: list[list[int]]
    valuations: dict[int, int | None]

    @classmethod
    def build(cls, stream: Stream, sign: int, low: int, high: int,
              last_row: int, first_row: int, determinants: Determinants) -> Wall:
        rows = []
        for m in range(last_row + 1):
            if m >= stream.period:
                # Columns 0 and P agree in any (m+1)-square, by digit periodicity.
                rows.append([0] * (high - low))
                determinants.stats['period_zero_cells'] += high - low
            else:
                rows.append([determinants.get(stream.segment(m, n))
                             for n in range(low, high)])
        values = {x for row in rows for x in row} | {0, 1}
        valuations = {x: None if x == 0 else (abs(x) & -abs(x)).bit_length() - 1
                      for x in values}
        return cls(stream, sign, low, high, last_row, first_row, rows, valuations)

    def has(self, m: int, n: int) -> bool:
        return self.first_row <= m <= self.last_row and self.low <= n < self.high

    def at(self, m: int, n: int) -> int:
        require(self.has(m, n), f'wall read outside declared support: {m,n}')
        if m == -1:
            return 1
        if m < -1:
            return 0
        return self.rows[m][n - self.low]

    def patch(self, m: int, n: int, radius: int) -> tuple[int, ...]:
        return tuple(self.at(i, j)
                     for i in range(m - radius, m + radius + 1)
                     for j in range(n - radius, n + radius + 1))

    @property
    def label(self) -> str:
        return f'D={self.stream.modulus},sign={self.sign:+d},b={self.stream.base}'


def symbol(value: int, q: int | None) -> int | tuple[int, int, bool]:
    """q=None means pure F_2; otherwise the explicitly augmented finite A_q."""
    if q is None:
        return value % 2
    valuation = q if value == 0 else min(q, (abs(value) & -abs(value)).bit_length() - 1)
    return value % (1 << q), valuation, value == 0


def determinant_controls(cache: Determinants, checker: Checker) -> None:
    """All binary Toeplitz segments through row 3, plus signed pivot controls."""
    count = 0
    for m in range(4):
        for segment in product((0, 1), repeat=2 * m + 1):
            matrix = toeplitz(segment)
            value = cache.get(segment)
            require(value == permutation_det(matrix) == rational_det(matrix),
                    f'independent determinant controls failed: {segment}')
            hankel = [list(reversed(matrix))[i] for i in range(m + 1)]
            require(value == (-1) ** (m * (m + 1) // 2) * permutation_det(hankel),
                    'Hankel reversal sign control failed')
            count += 1
    checker.check('170 exhaustive small binary Toeplitz determinant controls', count == 170)
    stats = Counter()
    matrices = [[], [[0, 1], [1, 0]], [[1, 1, 0], [1, 1, 1], [0, 1, 0]],
                [[0, 0, 1], [1, 0, 0], [0, 1, 0]], [[0, 1], [0, 2]]]
    for size in range(2, 6):
        for seed in range(7):
            matrices.append([[(i * i + 3 * i * j + j * j + seed * (i + j + 1)) % 7 - 3
                              for j in range(size)] for i in range(size)])
    for matrix in matrices:
        require(bareiss(matrix, stats) == rational_det(matrix) == permutation_det(matrix),
                f'signed/pivot determinant control failed: {matrix}')
    checker.check('signed, singular, empty and row-pivot determinant controls',
                  stats['row_swaps'] > 0 and stats['singular_early'] > 0)


def wall_controls(wall: Wall, cache: Determinants, checker: Checker) -> dict:
    count = 0
    for m in range(9):
        for n in (64, 65, 76):
            require(wall.at(m, n) == rational_det(toeplitz(wall.stream.segment(m, n))),
                    f'wall independent control failed: {wall.label}, {m,n}')
            count += 1
    shortcut = 0
    if wall.stream.period <= wall.last_row:
        for m in (wall.stream.period, wall.stream.period + 1):
            for n in range(wall.low, wall.low + wall.stream.period):
                require(cache.get(wall.stream.segment(m, n)) == wall.at(m, n) == 0,
                        'periodic repeated-column shortcut failed direct control')
                shortcut += 1
    checker.check(f'{wall.label}: rational determinant and period-zero controls', True)
    return {'rational_determinants': count, 'direct_period_zero': shortcut}
