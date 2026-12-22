"""Check the paired tree calculation with exact powers and rational arithmetic."""

from fractions import Fraction as F
from math import ceil
from pathlib import Path


def coefficients():
    unit, grid = 2**24, 2**16
    # Growth entries correspond to alpha=189/200, b0=11/2000.
    lower = {
        (6, 0): 329518,
        (2, 0): 4526611,
        (4, 0): 1221311,
        (2, 1): 12734946,
        (3, 1): 6614907,
        (1, 1): 24517177,
    }
    for (t, j), c in lower.items():
        if not (c**2000 * 2 ** (1890 * t + 11 * j) <= unit**2000 * 3 ** (1890 * j)):
            raise ArithmeticError(
                'c**2000 * 2**(1890*t+11*j) <= unit**2000 * 3**(1890*j)'
            )
    # Extra saving b-b0=11/20000 after the split.
    if not (999618**20000 * 2**11 <= 1000000**20000):
        raise ArithmeticError('999618**20000 * 2**11 <= 1000000**20000')

    with Path('upper.txt').open() as source:
        for t, j in sorted(lower, key=lambda pair: pair[::-1]):
            left = grid**284 * 3 ** (20 * j)
            right = unit**256 * 2 ** (20 * t + 3 * j)
            for i in range(grid + 1):
                z = int(next(source))
                if not (0 <= z < 2**25 and z**256 * left >= i**284 * right):
                    raise ArithmeticError(
                        '0 <= z < 2**25 and z**256 * left >= i**284 * right'
                    )
        if not (not source.read().strip()):
            raise ArithmeticError('not source.read().strip()')


L = 345
A = F('1.585')
e = F('.055')
lam, beta, slope, b = F(1, 16), F(3, 8), F(7, 2), F('0.00605')
C, Dmin, T = 16, 16, 52
D0 = F('.0852') * (L + 2) + F('8.2')
a = L - slope * (D0 + 4) - T
K = D0 - e * L + 4 + lam * (D0 + 6)
E = 1 - e * slope
height = 12006


def crossing_sum():
    def price(k):
        p = ceil(10**6 * k ** (-15 / 16))
        if not (p**16 * k**15 >= 10**96):
            raise ArithmeticError('p**16 * k**15 >= 10**96')
        return p

    prices = [(k, price(k)) for k in range(24, 1536)]

    def possible(k, u):
        return (
            (k < 32 and u % 4 == 2)
            or (k < 64 and u % 8 == 5)
            or (k < 96 and u % 4 == 0)
            or (k < 384 and u % 16 == 0)
            or u % 64 == 0
        )

    if not (pow(3, 16, 64) == 1):
        raise ArithmeticError('pow(3, 16, 64) == 1')
    maximum = max(
        sum(p for k, p in prices if possible(k, v + k * q))
        for q in (pow(3, j, 64) for j in range(16))
        for v in range(64)
    )
    if not (maximum < 873000):
        raise ArithmeticError('maximum < 873000')
    print(f'Crossing sum <= {maximum}/1000000')


def eliminate(n, delta):
    """Bound F_n - delta*z_n by backward substitution."""
    m, p, t = F(1), delta, F(0)
    if not (0 <= delta < 1 / slope):
        raise ArithmeticError('0 <= delta < 1/slope')
    for _ in range(n - 1):
        x = (m * b + p * beta) / A
        y = m * lam - slope * x
        t += m * lam * C + 24 * A * x
        if not (x >= m * lam * e and m >= 0 and p >= 0):
            raise ArithmeticError('x >= m*lam*e and m >= 0 and p >= 0')
        if y <= 0:
            t -= y * Dmin + x * a
            p += x
        else:
            t += (y * e / E - x) * a
            p += x - y * e / E
            m += y / E
    if not (p >= 0 and m >= 0):
        raise ArithmeticError('p >= 0 and m >= 0')
    return (m * K + t + delta * (E * height - a)) / (1 - slope * delta)


def check():
    if not (2**1584 < 3**1000 < 2**1585):
        raise ArithmeticError('2**1584 < 3**1000 < 2**1585')
    if not (64**2500 * 5**2287 < 2**20500):
        raise ArithmeticError('64**2500 * 5**2287 < 2**20500')
    if not (20100000 <= 16 * 1260527):
        raise ArithmeticError('20100000 <= 16*1260527')
    if not (349268736**8 < 20100000**8 * 2**33):
        raise ArithmeticError('349268736**8 < 20100000**8 * 2**33')
    if not (5**3 < 2**7):
        raise ArithmeticError('5**3 < 2**7')
    if not (L + 7 + F(5, 2) * F(7, 3) + F('25.423') < 384):
        raise ArithmeticError('L+7+F(5, 2)*F(7, 3)+F("25.423") < 384')
    if not (3**20 < 2**90):
        raise ArithmeticError('3**20 < 2**90')
    if not (a - slope * Dmin > 90):
        raise ArithmeticError('a-slope*Dmin > 90')
    if not (F(2, 1) / F('1.584') < 2):
        raise ArithmeticError('F(2, 1)/F("1.584") < 2')
    if not (6 / F('1.584') < 4):
        raise ArithmeticError('6/F("1.584") < 4')
    if not (F('.325') ** 32 * 2**T > 1):
        raise ArithmeticError('F(".325")**32 * 2**T > 1')
    trit_bound = ceil(height / F('1.584'))
    if not (trit_bound == 7580 and 3**trit_bound > 2**height):
        raise ArithmeticError('trit_bound == 7580 and 3**trit_bound > 2**height')
    if not (sum(F(1, j) for j in range(1, 64)) / 3 < F('1.58')):
        raise ArithmeticError('sum(F(1, j) for j in range(1, 64))/3 < F("1.58")')
    bad = (
        F(384, 48000) / F('.484')
        + F('1.8') * F('.325')
        + F('1.58') * trit_bound / 2**C
        + F(trit_bound, 2 ** (Dmin + 1))
        + F(3, 2**6)
    )
    if not (bad < F('.89')):
        raise ArithmeticError('bad < F(".89")')
    if not (48000 + (7206 - a + slope * Dmin) / beta < 10 * 7200 and 1 / beta < 10):
        raise ArithmeticError(
            '48000 + (7206-a+slope*Dmin)/beta < 10*7200 and 1/beta < 10'
        )

    choices = [F(d, 10**6) for d in (0, 1171, 1872, 2730, 5070, 6655, 14034, 36179)]
    n, z = 1, 0
    costs = []
    while z + a - slope * Dmin <= height:
        costs.append(min(eliminate(n, d) for d in choices) + F(33, 8))
        z += beta * ((z + a - slope * Dmin) / A - 24)
        n += 1
    if not (max(costs) < 72):
        raise ArithmeticError('max(costs) < 72')
    print(
        f'At most {len(costs)} blocks, maximum cost {float(max(costs)):.6f}, '
        f'retained probability >= {float(1 - bad):.6f}'
    )


if __name__ == '__main__':
    check()
    crossing_sum()
    coefficients()
