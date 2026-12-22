"""Exact constant and polynomial checks for the power-mean argument."""

from fractions import Fraction as F
from math import ceil
from pathlib import Path


def coefficient_table():
    # Upper bounds for an exponential moment, rounded up at denominator 2^24.
    # Floating point only chooses candidates for the exact integer inequalities.
    B, M = 2**24, 2**16
    if not (4550204**800 * 4**753 <= B**800):
        raise ArithmeticError('4550204**800 * 4**753 <= B**800')
    if not (12742066**800 * 4**753 * 2**5 <= B**800 * 3**753):
        raise ArithmeticError('12742066**800 * 4**753 * 2**5 <= B**800 * 3**753')
    if not (24467204**800 * 2**753 * 2**5 <= B**800 * 3**753):
        raise ArithmeticError('24467204**800 * 2**753 * 2**5 <= B**800 * 3**753')
    with Path('upper.txt').open('w') as out:
        for d in (4, 2):
            for y in range(M):
                q = (M - y) / M
                u = 1 + ceil(B * q ** (71 / 64) * 4 ** (5 / 64))
                v = 1 + ceil(
                    B * (1 - q) ** (71 / 64) * (d / 3) ** (5 / 64) * 2 ** (3 / 256)
                )
                if not (u**64 * M**71 >= B**64 * (M - y) ** 71 * 4**5):
                    raise ArithmeticError('u**64 * M**71 >= B**64 * (M-y)**71 * 4**5')
                if not (v**256 * M**284 * 3**20 >= B**256 * y**284 * d**20 * 2**3):
                    raise ArithmeticError(
                        'v**256 * M**284 * 3**20 >= B**256 * y**284 * d**20 * 2**3'
                    )
                if not (0 < max(u, v) < 2**25):
                    raise ArithmeticError('0 < max(u, v) < 2**25')
                print(u, v, file=out)


L = 330
A = F('1.585')
e = F('.05875')
lam, beta, slope, b = F(1, 16), F(3, 8), F(7, 2), F(1, 160)
C, Dmin, T = 14, 16, 53
D0 = F('.0852') * (L + 2) + F('8.2')
a = L - slope * D0 - T
K = D0 - e * L + F('8.2') + lam * (D0 + 9)
E = 1 - e * slope


def eliminate(n, height, delta):
    """Bound F_n - delta*z_n by backward substitution."""
    m, p, t = F(1), delta, F(0)
    if not (0 <= delta < 1 / slope):
        raise ArithmeticError('0 <= delta < 1/slope')
    for _ in range(n - 1):
        x = (m * b + p * beta) / A
        y = m * lam - slope * x
        t += m * lam * C + 22 * A * x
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


def check(upper, loss, retained):
    if not (2**1584 < 3**1000 < 2**1585):
        raise ArithmeticError('2**1584 < 3**1000 < 2**1585')
    if not (64**2500 * 5**2287 < 2**20500):
        raise ArithmeticError('64**2500 * 5**2287 < 2**20500')
    if not (351636992**5 < 1282709**5 * 2**41):
        raise ArithmeticError('351636992**5 < 1282709**5 * 2**41')
    if not (5**3 < 2**7):
        raise ArithmeticError('5**3 < 2**7')
    if not (L + 7 + F(5, 2) * F(7, 3) + F('25.423') < 369):
        raise ArithmeticError('L+7+F(5, 2)*F(7, 3)+F("25.423") < 369')
    if not (3**20 < 2**90):
        raise ArithmeticError('3**20 < 2**90')
    if not (a - slope * Dmin > 90):
        raise ArithmeticError('a-slope*Dmin > 90')
    if not (1 + F('.416') / F('1.584') < 2):
        raise ArithmeticError('1 + F(".416") / F("1.584") < 2')
    if not (F(2, 1) / F('1.584') < 2):
        raise ArithmeticError('F(2, 1) / F("1.584") < 2')
    # 2^(-T/32) < .318, so the retained probability exceeds the target.
    if not (F('.318') ** 32 * 2**T > 1):
        raise ArithmeticError('F(".318")**32 * 2**T > 1')
    height = upper + 2
    trit_bound = ceil(height / F('1.584'))
    if not (3**trit_bound > 2**height):
        raise ArithmeticError('3**trit_bound > 2**height')
    bad = (
        F(369, 48000) / F('.484')
        + F(35671, 20017) * F('.318')
        + F(11 * trit_bound, 18 * 2**C)
        + F(trit_bound, 2 ** (Dmin + 1))
        + F(3, 2**9)
    )
    if not (bad < 1 - retained):
        raise ArithmeticError('bad < 1-retained')
    if not (48000 + (7202 - a + slope * Dmin) / beta < 10 * 7200 and 1 / beta < 10):
        raise ArithmeticError(
            '48000 + (7202-a+slope*Dmin)/beta < 10*7200 and 1/beta < 10'
        )

    # All multipliers are rational, chosen only to make elimination effective.
    choices = [
        F(d, 10**6)
        for d in (0, 2197, 3015, 4020, 5260, 8680, 13960, 17640, 30000, 50000)
    ]
    n, z = 1, 0
    costs = []
    while z + a - slope * Dmin <= height:
        costs.append(min(eliminate(n, height, d) for d in choices))
        z += beta * ((z + a - slope * Dmin) / A - 22)
        n += 1
    if not (max(costs) < loss):
        raise ArithmeticError('max(costs) < loss')
    print(
        f'H <= {upper}, at most {len(costs)} blocks, maximum cost '
        f'{float(max(costs)):.6f}, retained probability >= {float(1 - bad):.6f}'
    )


if __name__ == '__main__':
    check(10400, 72, F(1, 10))
    check(12000, 75, F(1, 20))
    coefficient_table()
