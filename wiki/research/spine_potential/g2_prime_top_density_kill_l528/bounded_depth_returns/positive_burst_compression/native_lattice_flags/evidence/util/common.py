"""Exact native matrices, covolumes and saturated integral kernels."""
import math
import random
from fractions import Fraction

import flint

flint.ctx.threads = 1


def require(ok, message):
    if not ok:
        raise ValueError(message)


def exponent(bits, n):
    positions = list(range(1 - 2 * n, n - 2))
    require(len(bits) == len(positions), 'Local word length')
    eps = dict(zip(positions, map(int, bits)))
    return {
        t: t * (t - 1) // 2 + (
            sum(eps[k] for k in range(t)) if t >= 0
            else -sum(eps[k] for k in range(t, 0))
        ) for t in range(1 - 2 * n, n - 1)
    }


def setup(name, n):
    length = 21 * n + 10
    if name == 'TM':
        bits = [j.bit_count() % 2 for j in range(length)]
    elif name.startswith('r'):
        rng = random.Random(int(name[1:]))
        bits = [rng.randrange(2) for _ in range(length)]
    else:
        period = '1010010101' if name == 'P10' else name[1:]
        require(bool(period) and set(period) <= {'0', '1'}, 'Binary period')
        bits = [int(period[j % len(period)]) for j in range(length)]
    anchor = 18 * n if bits[18 * n - 1] >= bits[18 * n - 2] else 18 * n + 1
    require(bits[anchor - 1] >= bits[anchor - 2], 'Strict anchor')
    local = bits[anchor + 1 - 2 * n:anchor + n - 2]
    return anchor, exponent(local, n)


def matrix(u, n, columns=None, rows=None, denominator=9):
    columns = list(range(2, 2 * n + 1)) if columns is None else list(columns)
    rows = list(range(1, n + 1)) if rows is None else list(rows)
    largest = max(u.values())
    return flint.fmpz_mat([
        [flint.fmpz(8) ** u[i - k] * flint.fmpz(denominator) ** (largest - u[i - k])
         for k in columns] for i in rows
    ])


def restrict(a, columns):
    return flint.fmpz_mat([[a[i, j] for j in columns] for i in range(a.nrows())])


def divisor(a):
    h = a.transpose().hnf()
    result = math.prod(int(h[i, i]) for i in range(a.nrows()))
    require(result != 0, 'Full row rank')
    return abs(result)


def covol_squared(a):
    d = divisor(a)
    result = Fraction(int((a * a.transpose()).det()), d * d)
    require(result.denominator == 1 and result > 0, 'Integral primitive Gram determinant')
    return result.numerator


def valuation(x, prime):
    x = abs(int(x))
    require(x != 0, 'Nonzero valuation input')
    result = 0
    while x % prime == 0:
        x //= prime
        result += 1
    return result


def core(x):
    return abs(int(x)) // (2 ** valuation(x, 2) * 3 ** valuation(x, 3))


def saturated_kernel(a, n):
    rows, columns = a.nrows(), a.ncols()
    weight = flint.fmpz(2) ** (64 + 8 * n * n)
    augmented = flint.fmpz_mat([
        [weight * a[i, j] for i in range(rows)] + [int(k == j) for k in range(columns)]
        for j in range(columns)
    ]).lll()
    indices = [i for i in range(columns) if all(augmented[i, j] == 0 for j in range(rows))]
    require(len(indices) == columns - rows, 'Full zero-prefix kernel rank')
    k = flint.fmpz_mat([[augmented[i, rows + j] for j in range(columns)] for i in indices]).lll()
    require(k.rank() == columns - rows, 'Independent kernel vectors')
    require(not any((k * a.transpose()).entries()), 'Exact original kernel equations')
    gram = k * k.transpose()
    determinant = int(gram.det())
    require(determinant == covol_squared(a), 'Saturated integral kernel')
    return k, gram, determinant


def minimum_data(gram):
    r = gram.nrows()
    determinants = [1] + [int(flint.fmpz_mat([
        [gram[i, j] for j in range(s)] for i in range(s)
    ]).det()) for s in range(1, r + 1)]
    least = min(Fraction(determinants[i], determinants[i - 1]) for i in range(1, r + 1))
    require(least > 0, 'Positive Gram-Schmidt lower bound')
    minkowski_squared = Fraction(r ** r * determinants[-1], 1) / least ** (r - 1)
    return least, minkowski_squared


def log2_fraction(value):
    value = Fraction(value)
    return math.log2(value.numerator) - math.log2(value.denominator)
