"""Price the weighted comparison and the early terminal dates."""

from fractions import Fraction as Q
from math import factorial, isqrt
from pathlib import Path
from runpy import run_path

old = run_path(str(Path(__file__).with_name('calendar_bounds.py')))
D, L, H, Y, late = (old[name] for name in ('D', 'L', 'H', 'Y', 'late'))
Y = [Q(y, 10**12) for y in Y]
cap = Q(376, 1000)
scale = 10**25


def up(x):
    return Q(isqrt(int(x * scale**2)) + 1, scale)


def down(x):
    return Q(isqrt(int(x * scale**2)), scale)


# Count-weighted head collision estimate.
def head():
    stop = 1100
    tab = [1]
    totals = [0] * 3
    cut = 4**stop
    powers = [3**i for i in range(stop + 1)]
    for i in range(stop):
        for k, v in enumerate(tab):
            if v:
                t = 2 * k - i + 1 - 48
                for a in range(3):
                    totals[a] += v * t ** (2 * a) << (2 * (stop - i))
        tab = [v + 3 * u for u, v in zip([0] + tab, tab + [0])]
        while powers[len(tab) - 1] >= 2 ** (i + 1 + 34):
            tab.pop()
    h = 13000
    m0, m2, m4 = [Q(v, 2 * cut) + 48 ** (2 * a) for a, v in enumerate(totals)]
    late_heads = Q(300000 * 80 * sum(tab), 2 * cut)
    total = m0 + (m0 + m2 / h) / 4 + (3 * m0 + 6 * m2 / h + m4 / h**2) / 64 + late_heads
    print('weighted collision', float(total))
    if not (total < 122):
        raise ArithmeticError('total < 122')


# Total variation and first absolute moment of each primitive coefficient.
def moments():
    if not (Q(646, 10**8) ** 2 * 1158**5 < 295**2):
        raise ArithmeticError('Q(646, 10 ** 8) ** 2 * 1158 ** 5 < 295 ** 2')
    for l, u, b in [
        (1158, 3000, 53),
        (3000, 7000, 58),
        (7000, 20000, 62),
        (20000, 50000, 65),
        (50000, 100000, 68),
    ]:
        z = Q(b, 10)
        exp_lower = sum((z * z / 2) ** i / factorial(i) for i in range(65))
        cost = 295 * (z * up(2) + (z * z + 1) / down(l))
        cost += 2 * u**2 * (3 + 2 * up(2 * u) / z) / exp_lower
        if not (cost <= (3000 if u <= 20000 else 3400)):
            raise ArithmeticError('cost <= (3000 if u <= 20000 else 3400)')


def groups(j):
    # For each band, sum the quadratic in the norm of the smoothed difference.
    m, n = D[j + 3] - D[j], D[j + 4] - D[j]
    cut = [m + i * (n - m) // 10 for i in range(11)]
    coeffs = [0, 0, 0]
    for l, u in zip(cut, cut[1:]):
        h = (317 * u + 199) // 200
        if not (13000 <= h <= 300000):
            raise ArithmeticError('13000 <= h <= 300000')
        w = isqrt((7 * 35 * h) // 20) + 1
        lo, hi = (h + 1) // 2 - w, h // 2 + w
        if not (
            0 < l < u and 0 <= lo <= hi and (l - hi >= 1158) and (u - lo <= 100000)
        ):
            raise ArithmeticError(
                '0 < l < u and 0 <= lo <= hi and (l - hi >= 1158) and (u - lo <= 100000)'
            )
        if not ((8 * h + (2 * w + 48) ** 2) ** 2 <= 80 * (8 * h) ** 2):
            raise ArithmeticError(
                '(8 * h + (2 * w + 48) ** 2) ** 2 <= 80 * (8 * h) ** 2'
            )
        for a in range(lo, hi + 1, 16):
            b = min(a + 15, hi)
            r = l + 1 - b
            v = max(0, 2 * a - h - 48, h + 48 - 2 * b)
            inv = Q((b + 1 - a) * (8 * h) ** 2, (8 * h + v * v) ** 2)
            amp_sq = Q(5, 2 * r**5)
            osc = Q(3000 if u - a <= 20000 else 3400, r**2)
            for i, s in enumerate([amp_sq, 2 * up(amp_sq) * osc, osc**2]):
                x = inv * s * scale
                coeffs[i] += x.numerator // x.denominator + 1
    return [Q(z, scale) for z in coeffs]


def cost(j, K, terms):
    n = L[j] + H[j] + 1
    q = K - D[j + 4]
    if not (q >= 16000 and Y[j - 3] > 0):
        raise ArithmeticError('q >= 16000 and Y[j - 3] > 0')
    g2 = Q(204, 1000) / down(q)
    a, b, c = terms
    energy = 122 * (a * n + b * up(n * g2) + c * g2)
    return up(cap * Y[j - 3] * energy) + cap * n * 10 * Q(2, 2**34)


def sweep():
    X = 13000
    if not (390000 + X + 1 > Q(416, 1000) * 960000):
        raise ArithmeticError('390000 + X + 1 > Q(416, 1000) * 960000')
    if not (D[90] == 81423 and L[87] == 10948):
        raise ArithmeticError('D[90] == 81423 and L[87] == 10948')
    if not (D[147] == 943393 and H[144] == 66354):
        raise ArithmeticError('D[147] == 943393 and H[144] == 66354')
    r = 11800 - L[87]
    m = D[90] - D[87]
    if not (r * r >= 72 * m):
        raise ArithmeticError('r * r >= 72 * m')
    early_tail = cap * (1 + Q(2 * m, r)) / 50000000
    high_tail = cap * (L[144] + H[144] + 1) / 10**12
    prices = {j: groups(j) for j in range(87, 144)}
    bounds = [
        960000,
        1500000,
        2500000,
        4000000,
        7000000,
        12000000,
        25000000,
        50000000,
        100000000,
        400000000,
    ]
    b = (X - 11800) // 2
    if not (X == 11800 + 2 * b and bounds[0] - D[90] - b >= b * b):
        raise ArithmeticError('X == 11800 + 2 * b and bounds[0] - D[90] - b >= b * b')
    for u, v in zip(bounds, bounds[1:]):
        n = v - D[90] - b
        p = Q(1, 2) + Q(b - 1, 2) * (1 - Q(b * b, 3 * n)) / up(n)
        errors = sum(cost(j, u, prices[j]) for j in range(87, 144))
        lower = (
            Q(99, 100) * Y[144]
            - (1 - p) * Y[87]
            - early_tail
            - high_tail
            - errors
            - late * Y[144] / Q(31, 1000)
        )
        print(u, v, 'gain %.6f  errors %.8f  net %.8f' % (p, errors, lower))
        if not (lower > Q(4416, 1000000)):
            raise ArithmeticError('lower > Q(4416, 1000000)')


head()
moments()
sweep()

price = old['price']
start, stop = 123, 144
if not (D[start + 3] == 354678 and D[stop + 4] == 994898):
    raise ArithmeticError('D[start + 3] == 354678 and D[stop + 4] == 994898')
if not (Q(416, 1000) * D[start + 3] < 135000 + 13001):
    raise ArithmeticError('Q(416, 1000) * D[start + 3] < 135000 + 13001')
if not (4223 < 135000 - 68):
    raise ArithmeticError('4223 < 135000 - 68')
if not (D[stop + 3] <= 960000 <= D[stop + 4]):
    raise ArithmeticError('D[stop + 3] <= 960000 <= D[stop + 4]')
if not (all((D[i] < D[i + 1] for i in range(87, stop + 4)))):
    raise ArithmeticError('all((D[i] < D[i + 1] for i in range(87, stop + 4)))')
if not (all((y > 0 for y in Y[84 : stop + 1]))):
    raise ArithmeticError('all((y > 0 for y in Y[84:stop + 1]))')
m = D[90] - D[87]
x = 11800 - L[87]
if not (x * x >= 72 * m and x > 0):
    raise ArithmeticError('x * x >= 72 * m and x > 0')
epsilon = cap * (1 + Q(2 * m, x)) / 50000000
terms = {i: groups(i) for i in range(87, stop)}


def raw(i):
    return price(i, L[i] + H[i] + 1, 34, Y[i - 3])


for j in range(start, stop + 1):
    u, v = D[j + 3], D[j + 4]
    b = min(600, isqrt(u - D[90] - 600))
    if not (1 < b and 11800 + 2 * b <= 13000 and (u - D[90] - b >= b * b)):
        raise ArithmeticError(
            '1 < b and 11800 + 2 * b <= 13000 and (u - D[90] - b >= b * b)'
        )
    n = v - D[90] - b
    p = Q(1, 2) + Q(b - 1, 2) * (1 - Q(b * b, 3 * n)) / up(n)
    errors = sum(
        cost(i, u, terms[i]) if u - D[i + 4] >= 16000 else raw(i) for i in range(87, j)
    )
    if not (H[j] + 100000 <= 170000):
        raise ArithmeticError('H[j] + 100000 <= 170000')
    if not (100000**2 >= 64 * (2 * (v - D[j]) + 100000)):
        raise ArithmeticError('100000 ** 2 >= 64 * (2 * (v - D[j]) + 100000)')
    eta = cap * (L[j] + H[j] + 1) / 10**12
    net = Y[j] - (1 - p) * Y[87] - epsilon - errors - raw(j) - eta
    print(j, u, v, 'gain %.6f  net %.8f' % (p, net))
    if not (net > Q(412, 100000)):
        raise ArithmeticError('net > Q(412, 100000)')
