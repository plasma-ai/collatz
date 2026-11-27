"""Normalized local Padé systems and full evaluated integer heights."""
from fractions import Fraction as F
from math import gcd, lcm
from checks import require
from core import v2


def solve(matrix, rhs):
    """Fraction-free elimination, followed by exact rational back substitution."""
    original = [[F(x) for x in row] for row in matrix]
    target = [F(x) for x in rhs]
    a = []
    for row, value in zip(original, target):
        den = lcm(*(x.denominator for x in row), value.denominator)
        a.append([int(x * den) for x in row] + [int(value * den)])
    n = len(a)
    previous = 1
    for k in range(n - 1):
        pivot_row = next((i for i in range(k, n) if a[i][k]), None)
        if pivot_row is None:
            return None
        if pivot_row != k:
            a[k], a[pivot_row] = a[pivot_row], a[k]
        pivot = a[k][k]
        for i in range(k + 1, n):
            multiplier = a[i][k]
            for j in range(k + 1, n + 1):
                value, rem = divmod(pivot * a[i][j] - multiplier * a[k][j], previous)
                require(rem == 0, 'exact Bareiss division')
                a[i][j] = value
            a[i][k] = 0
        previous = pivot
    if not a[-1][-2]:
        return None
    result = [F(0)] * n
    for i in range(n - 1, -1, -1):
        result[i] = (F(a[i][-1]) - sum(a[i][j] * result[j] for j in range(i + 1, n))) / a[i][i]
    require(all(sum(x * y for x, y in zip(row, result)) == value
                for row, value in zip(original, target)), 'original rational system residual')
    return result

def row(bits, m, n):
    q, z = (F(8, 9), F(128, 243))
    C = [0]
    for bit in bits:
        C.append(C[-1] + bit)
    matrix = [[q ** (-k * i + k * (k + 1) // 2 + C[m + i - k] - C[m + i]) for k in range(1, n + 1)] for i in range(1, n + 1)]
    sol = solve(matrix, [-1] * n)
    if sol is None:
        return {'m': m, 'n': n, 'singular': True}
    R = [F(1)] + sol
    end = m + n + 12
    nums, exps = ({}, {})
    partial, previous_exponent = (1, 0)
    for j in range(1, end + 1):
        exponent = j * (j - 1) // 2 + C[j]
        D, E = (3 * exponent + 7 * j, 2 * exponent + 5 * j)
        partial = partial * 3 ** (E - previous_exponent) + 2 ** D
        previous_exponent = E
        if m - n <= j <= m or j == end:
            nums[j], exps[j] = (partial, E)
    nums[0], exps[0] = (1, 0)
    den = 1
    for c in R:
        den = lcm(den, c.denominator)
    ints = [int(c * den) for c in R]
    common = 0
    for i in ints:
        common = gcd(common, i)
    ints = [i // common for i in ints]
    normalized_bits = max((abs(i) for i in ints)).bit_length()
    hs = [k * (2 * m + 5) for k in range(n + 1)]
    gs = [k * (3 * m + 7) for k in range(n + 1)]
    outer = max(hs[-1], max((hs[k] + exps[m - k] for k in range(n + 1))))
    A = sum((ints[k] * 2 ** gs[k] * nums[m - k] * 3 ** (outer - hs[k] - exps[m - k]) for k in range(n + 1)))
    B = sum((ints[k] * 2 ** gs[k] * 3 ** (hs[-1] - hs[k]) for k in range(n + 1)))
    B *= 3 ** (outer - hs[-1])
    common = gcd(A, B)
    A, B = (A // common, B // common)
    value = v2(B * nums[end] - A * 3 ** exps[end])
    last = 3 * (end * (end - 1) // 2 + C[end]) + 7 * end
    require(value is not None and value < v2(B) + last, 'value is not None and value < v2(B) + last')
    height = max(abs(A), abs(B)).bit_length()
    return {'m': m, 'n': n, 'height_bits': height, 'valuation': value, 'gain_lower': value - height, 'normalized_Q_height_bits': normalized_bits}
