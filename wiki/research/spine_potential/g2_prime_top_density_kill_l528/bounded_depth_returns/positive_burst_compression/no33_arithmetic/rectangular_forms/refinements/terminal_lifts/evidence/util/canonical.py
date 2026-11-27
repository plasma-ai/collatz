"""Reconstruct the unique canonical line and pay its actual integer pair."""

from fractions import Fraction as F
from math import gcd

from flint import fmpz_mat

from common import int_rows, local_setup, require, valuation


def check():
    n, m, d, s = 32, 576, 64, -16
    _, c, u = local_setup(n, 'tm')
    rows = int_rows(u, range(1 + s, n + 1), range(d + s + 1))
    matrix = fmpz_mat(rows)
    null, dimension = matrix.nullspace()
    require(dimension == 1, 'The specified canonical space is one dimensional')
    r = [int(null[k, 0]) for k in range(null.nrows())]
    divisor = gcd(*r)
    r = [x // divisor for x in r]
    require(
        all(sum(x * y for x, y in zip(row, r)) == 0 for row in rows),
        'Primitive generator satisfies every original equation',
    )
    r += [0] * (d + 1 - len(r))
    exponents = [j * j + 4 * j + 2 * c[j] for j in range(m + 1)]
    sums = [1]
    for j in range(1, m + 1):
        sums.append(
            sums[-1] * 3 ** (exponents[j] - exponents[j - 1])
            + 2 ** (3 * j * (j - 1) // 2 + 3 * c[j] + 7 * j)
        )
    exponent = m * m + 4 * m + d * d + d + 2 * c[m - d]
    t2, t3 = 3 * m + 7, 2 * m + 5
    a = sum(
        r[k] * 2 ** (k * t2) * sums[m - k] * 3 ** (exponent - k * t3 - exponents[m - k])
        for k in range(d + 1)
    )
    b = sum(r[k] * 2 ** (k * t2) * 3 ** (exponent - k * t3) for k in range(d + 1))
    g = gcd(a, b)
    require(g > 0, 'Nonzero evaluated pair')
    # All later moments have nonnegative valuation. Once the partial tail is
    # below the next i*T, it certifies the valuation of the infinite tail.
    total = F(0)
    terminal = None
    for i in range(n + 1, 3 * n + 4):
        e = max(u[i - k] for k in range(d + 1))
        moment = sum(r[k] * 8 ** u[i - k] * 9 ** (e - u[i - k]) for k in range(d + 1))
        total += F(moment, 9**e) * F(2**t2, 3**t3) ** i
        value = valuation(total)
        if value is not None and value < (i + 1) * t2:
            terminal = i
            break
    require(terminal is not None, 'Certified infinite tail valuation')
    precision = 3 * (m * (m - 1) // 2 + c[m]) + 7 * m + value
    height = max(abs(a), abs(b)) // g
    require(
        exponent == 338752 and precision == 559290, 'Original exponent and precision'
    )
    require(g == 2**2160 * 3**20544, 'Full evaluated gcd, including its two-part')
    require(2**563425 < height < 2**563426, 'Exact actual-height enclosure')
    require(
        precision - valuation(g) - height.bit_length() == -6296,
        'The canonical complete-price bound fails',
    )
    return {'E': exponent, 'V': precision, 'primitive_height_bits': height.bit_length()}
