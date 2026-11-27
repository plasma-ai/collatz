"""Exact bordered-pair, complete fixed-order window, and corner-divisor tests.

All matrices are rational. The word recurrence uses exact integer division.
Finite observations here are not asymptotic height or irrationality theorems.
"""

from fractions import Fraction as F
from functools import lru_cache
from math import gcd, lcm, prod

from flint import fmpq_mat

from util.transport import fq, rational, valuation

CONTENT_ROWS = {
    ('affine', 4): (359, 63, 63, 1, 297, 344),
    ('affine', 6): (859, 224, 221, 4, 636, 708),
    ('affine', 8): (1638, 530, 530, 1, 1108, 1200),
    ('alternating', 4): (365, 28, 26, 3, 337, 348),
    ('alternating', 6): (867, 104, 102, 3, 763, 714),
    ('alternating', 8): (1648, 258, 254, 5, 1390, 1208),
    ('binary', 4): (369, 7, 7, 1, 363, 352),
    ('binary', 6): (866, 1, 1, 1, 866, 722),
    ('binary', 8): (1650, 1, 1, 1, 1650, 1210),
}
WINDOW_ROWS = {
    ('alternating', 4): (14, 9, 411, 397),
    ('alternating', 6): (-45, 11, 642, 687),
    ('alternating', 8): (-176, 15, 1114, 1290),
    ('binary', 4): (10, 9, 411, 401),
    ('binary', 6): (-131, 21, 1611, 1742),
    ('binary', 8): (-434, 15, 1116, 1550),
}


def unit(value):
    """Absolute numerator after removing the rational powers of 2 and 3."""
    value = F(value)
    return abs(
        (value * F(2) ** -valuation(value, 2) * F(3) ** -valuation(value, 3)).numerator
    )


def primitive_pair(a, b):
    common_denominator = lcm(a.denominator, b.denominator)
    a, b = int(common_denominator * a), int(common_denominator * b)
    content = gcd(a, b)
    a, b = a // content, b // content
    return (a, b) if b > 0 else (-a, -b)


class Borders:
    """Determinants calculated directly from the original rational entries."""

    def __init__(self, bits, check):
        self.check = check
        self.T, self.U = [], []
        cumulative = 0
        for j, bit in enumerate(bits):
            cumulative += bit
            self.T.append(2 * j * j + 8 * j + cumulative)
            self.U.append(2 * j * j + 7 * j + cumulative)
        self.cs = [F(2**t, 3**u) for t, u in zip(self.T, self.U)]
        self.sums = [F(0)]
        for c in self.cs:
            self.sums.append(self.sums[-1] + c)

    @staticmethod
    def det(rows):
        return rational(fmpq_mat([[fq(c) for c in row] for row in rows]).det())

    @lru_cache(None)
    def hankel(self, s, n):
        if not n:
            return F(1)
        return self.det([[self.cs[s + i + j] for j in range(n)] for i in range(n)])

    @lru_cache(None)
    def normalized(self, s, n):
        if not n:
            return 1
        value = (
            self.hankel(s, n)
            * 3 ** sum(self.U[s + 2 * i] for i in range(n))
            / 2 ** (n * self.T[s + n - 1])
        )
        self.check('Hankel normalization integral', value.denominator == 1)
        result = int(value)
        self.check('Hankel normalization prime to six', result % 2 and result % 3)
        return result

    @lru_cache(None)
    def pair(self, s, n):
        rows = [[self.cs[s + i + j] for j in range(n + 1)] for i in range(n)]
        a = self.det(rows + [[self.sums[s + j] for j in range(n + 1)]])
        b = self.det(rows + [[F(1)] * (n + 1)])
        return a, b

    def integers(self, s, n):
        a, b = self.pair(s, n)
        exponent2 = n * self.T[s + n - 1] if n else 0
        exponent3 = sum(self.U[s + 1 + 2 * i] for i in range(n)) + self.U[s - 1]
        x, y = F(3**exponent3, 2**exponent2) * a, F(3**exponent3, 2**exponent2) * b
        self.check('border normalization integral', x.denominator == y.denominator == 1)
        x, y = int(x), int(y)
        self.check('border normalized units', x % 2 and y % 2 and x % 3)
        self.check('border ternary denominator', valuation(y, 3) == self.U[s - 1])
        return x, y

    def content_row(self, s, n, bank_mod, bits):
        x, y = self.integers(s, n)
        content = gcd(x, y)
        a, b = x // content, y // content
        m = s + n
        error_order = (n + 1) * self.T[m] - n * self.T[m - 1]
        precision = error_order + 100
        error = (b * bank_mod(bits, precision) - a) % (1 << precision)
        self.check(
            'border error against reset bank', valuation(error, 2) == error_order
        )
        rows = [[self.cs[s + i + j] for j in range(n + 1)] for i in range(n)]
        cofactors = [
            (-1) ** (n + j) * self.det([row[:j] + row[j + 1 :] for row in rows])
            for j in range(n + 1)
        ]
        self.check(
            'cofactor denominator evaluation', sum(cofactors) == self.pair(s, n)[1]
        )
        self.check(
            'cofactor numerator evaluation',
            sum(cofactors[j] * self.sums[s + j] for j in range(n + 1))
            == self.pair(s, n)[0],
        )
        coefficient_content = gcd(*(unit(c) for c in cofactors))
        self.check(
            'coefficient content divides pair', content % coefficient_content == 0
        )
        adjacent = gcd(self.normalized(s, n), self.normalized(s + 1, n))
        self.check(
            'pair content divides adjacent gcd squared', adjacent**2 % content == 0
        )
        self.check(
            'first error coefficient is Hankel determinant',
            sum(cofactors[j] * self.cs[s + n + j] for j in range(n + 1))
            == self.hankel(s, n + 1),
        )
        return (
            max(abs(x).bit_length(), abs(y).bit_length()),
            content.bit_length(),
            coefficient_content.bit_length(),
            (content // coefficient_content).bit_length(),
            max(abs(a).bit_length(), abs(b).bit_length()),
            error_order,
        )


def shifted_pair(bits, m, n, coefficients, bank_mod, check):
    """Solve a small local core, then evaluate the actual primitive pair."""
    s, q, h, z = m - n, F(16, 81), F(2, 3), F(1024, 19683)
    cumulative = 0
    core = []
    for k in range(2 * n):
        if k:
            cumulative += bits[s + k]
        core.append(q ** (k * (k - 1) // 2) * h**cumulative)
    matrix = fmpq_mat(
        [[fq(core[n + i - j]) for j in range(1, n + 1)] for i in range(n)]
    )
    rhs = fmpq_mat([[-fq(core[n + i])] for i in range(n)])
    solution = matrix.solve(rhs)
    scale = z * q**s
    qs = [F(1)] + [scale**j * rational(solution[j - 1, 0]) for j in range(1, n + 1)]
    cs = coefficients(bits, m + n + 2)
    for k in range(2 * n):
        check('shifted core identity', cs[s + k] == cs[s] * scale**k * core[k])
    for k in range(m, m + n):
        check(
            'shifted core cancellation',
            sum(qs[j] * cs[k - j] for j in range(n + 1)) == 0,
        )
    sums = [F(0)]
    for c in cs[:m]:
        sums.append(sums[-1] + c)
    a, b = primitive_pair(sum(qs[j] * sums[m - j] for j in range(n + 1)), sum(qs))
    predicted = (
        2 * m * m + 4 * m * n + 8 * m + 6 * n + sum(bits[:m]) + (n + 1) * bits[m]
    )
    precision = predicted + 100
    error = valuation((b * bank_mod(bits, precision) - a) % (1 << precision), 2)
    check('complete window exact error', error == predicted)
    check(
        'complete window ternary denominator',
        valuation(b, 3) == 2 * (s - 1) ** 2 + 7 * (s - 1) + sum(bits[:s]),
    )
    check('complete window odd denominator', b % 2)
    height = max(abs(a).bit_length(), abs(b).bit_length())
    return (error - height, m, error, height), (a, b)


def check_condensation(checker, bits, coefficients, bank_mod, quick=False):
    def check(label, condition):
        if not checker.check(label, bool(condition)):
            raise ArithmeticError(label)

    tapes = (
        ('affine', [0] * len(bits)),
        ('alternating', [j % 2 for j in range(len(bits))]),
        ('binary', bits),
    )
    orders = (4,) if quick else (4, 6, 8)
    for name, tape in tapes:
        borders = Borders(tape, check)
        for n in range(1, 3 if quick else 7):
            for s in (1, 2, 3):
                pair = borders.pair(s, n)
                left = borders.pair(s + 2, n - 1)
                right = borders.pair(s + 1, n - 1)
                for k in range(2):
                    check(
                        'coupled bordered condensation',
                        pair[k] * borders.hankel(s + 2, n - 1)
                        == borders.hankel(s, n) * left[k]
                        - borders.hankel(s + 1, n) * right[k],
                    )
                same = borders.pair(s, n - 1)
                next_pair = borders.pair(s + 1, n)
                for other, expected in (
                    (same, borders.hankel(s, n) ** 2),
                    (right, borders.hankel(s, n) * borders.hankel(s + 1, n)),
                    (left, borders.hankel(s + 1, n) ** 2),
                    (next_pair, -borders.hankel(s, n + 1) * borders.hankel(s + 1, n)),
                ):
                    check(
                        'border cross determinant',
                        pair[0] * other[1] - other[0] * pair[1] == expected,
                    )
        for n in orders:
            row = borders.content_row(n, n, bank_mod, tape)
            check(f'{name}/{n} separate content row', row == CONTENT_ROWS[name, n])
            print(
                f'content {name} n={n}: raw,pair,coefficient,extra,reduced,error={row}',
                flush=True,
            )
        if name == 'affine':
            continue
        for n in orders:
            rows = []
            for m in range(n + 1, 10 * n + 5):
                row, pair = shifted_pair(tape, m, n, coefficients, bank_mod, check)
                rows.append(row)
                if m == 2 * n:
                    check(
                        'shifted solve agrees with direct borders',
                        pair == primitive_pair(*borders.pair(n, n)),
                    )
            best = max(rows, key=lambda row: row[0])
            check(f'{name}/{n} complete window maximum', best == WINDOW_ROWS[name, n])
            # A merely negative tail does not certify a negative maximum.
            # Here the quantitative tail bound is strictly below the measured best.
            m = 10 * n + 5
            tail_polynomial = (
                14 * m * m - 124 * m * n + 38 * n * n - 51 * m - 141 * n - 95
            )
            check(
                'quantitative tail polynomial', tail_polynomial == 198 * n * n + 129 * n
            )
            check('tail below reported maximum', -tail_polynomial < 12 * best[0])
            print(
                f'complete windows {name} n={n}: margin,m,error,height={best}',
                flush=True,
            )
    check('rational logarithm lower bound', 3**12 > 2**19)
    check_word_divisors(check, orders, quick)


def check_word_divisors(check, orders, quick):
    @lru_cache(None)
    def determinant(word):
        if not word:
            return 1
        n = len(word) // 2 + 1
        a = (n - 1) * (4 + word[n - 1] - word[n - 2])
        c = 4 * (n - 1) + sum(word[2 * i + 1] - word[2 * i] for i in range(n - 1))
        numerator = (
            2**a * determinant(word[:-2]) * determinant(word[2:])
            - 3**c * determinant(word[1:-1]) ** 2
        )
        divisor = determinant(word[2:-2]) if n > 2 else 1
        check('local word exact division', numerator % divisor == 0)
        result = numerator // divisor
        check('local word unit', result % 2 and result % 3)
        return result

    def affine(n):
        return prod((2 ** (4 * j) - 3 ** (4 * j)) ** (n - j) for j in range(1, n))

    for n in (2, 3, *orders):
        word = tuple((i * i + i // 3) % 2 for i in range(2 * n - 2))
        borders = Borders([0, 0, *word, *([0] * 20)], check)
        check(
            'local word equals original determinant',
            determinant(word) == borders.normalized(1, n),
        )
    for n in range(2, 9 if quick else 17):
        zero = (0,) * (2 * n - 2)
        left, right = (1,) + zero[1:], zero[:-1] + (1,)
        previous = affine(n - 1)
        check('affine normalized determinant', determinant(zero) == affine(n))
        check(
            'left endpoint formula',
            3 * determinant(left) == affine(n) + 2 ** (2 * n * (n - 1) - 1) * previous,
        )
        check(
            'right endpoint formula',
            determinant(right) == 3 * affine(n) - 2 ** (2 * n * (n - 1)) * previous,
        )
        check('left endpoint gcd', gcd(determinant(left), affine(n)) == abs(previous))
        check('right endpoint gcd', gcd(determinant(right), affine(n)) == abs(previous))
    for n in orders:
        length = 2 * n - 1
        coprime = 0
        for value in range(1 << length):
            word = tuple((value >> i) & 1 for i in range(length))
            coprime += gcd(determinant(word[:-1]), determinant(word[1:])) == 1
        check(
            f'coprime adjacent words at {n}', coprime == {4: 90, 6: 1516, 8: 25172}[n]
        )
        print(f'local words n={n}: coprime={coprime}/{1 << length}', flush=True)
        for width in range(1, n + 1):
            lower = abs(affine(n - width))
            minimum = None
            for value in range(1 << width):
                word = tuple((value >> i) & 1 for i in range(width)) + (0,) * (
                    length - width
                )
                common = gcd(determinant(word[:-1]), determinant(word[1:]))
                check('corner lower divisor', common % lower == 0)
                minimum = common if minimum is None else min(minimum, common)
            check(f'sharp finite corner divisor {n}/{width}', minimum == lower)
    if not quick:
        word = (1,) + (0,) * 14
        common = gcd(determinant(word[:-1]), determinant(word[1:]))
        check('aperiodic endpoint witness', common.bit_length() == 353)
        check(
            'endpoint word has no shorter period',
            all(word[p] != word[0] for p in range(1, 15)),
        )
