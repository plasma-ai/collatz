"""Price the two time windows for the shorter visit pack."""

from __future__ import annotations

from fractions import Fraction as Q
from math import isqrt
from pathlib import Path

X = 26000
cap = Q(376, 1000)
scale = 10**12
path = Path(__file__).resolve().parents[1] / 'assets' / 'calendar.txt'
rows = [tuple(map(int, line.split())) for line in path.read_text().splitlines()]
if not (len(rows) == 260 and all((len(row) == 5 and min(row) >= 0 for row in rows))):
    raise ArithmeticError(
        'len(rows) == 260 and all((len(row) == 5 and min(row) >= 0 for row in rows))'
    )
D, L, H, Y, fees = zip(*rows, strict=True)
if not (D[144] == 818752 and D[147] == 943393 and (H[144] == 66354)):
    raise ArithmeticError('D[144] == 818752 and D[147] == 943393 and (H[144] == 66354)')
if not (Y[144] == 31839273599 and Y[144] >= 31 * scale // 1000):
    raise ArithmeticError('Y[144] == 31839273599 and Y[144] >= 31 * scale // 1000')
if not all((31 * Y[j] <= 33 * Y[144] for j in range(99, 144))):
    raise ArithmeticError('all((31 * Y[j] <= 33 * Y[144] for j in range(99, 144)))')
if not 3**200 < 2**317:
    raise ArithmeticError('3 ** 200 < 2 ** 317')
if not (Q(3163, 10) ** 2 > 100000 and Q(16, 10) ** 2 > Q(5, 2)):
    raise ArithmeticError('Q(3163, 10) ** 2 > 100000 and Q(16, 10) ** 2 > Q(5, 2)')
if not Q(3163 + 16, 20) < 159:
    raise ArithmeticError('Q(3163 + 16, 20) < 159')
if not (Q(27, 10) ** 18 > 50000000 and Q(27, 10) ** 32 > 10**12):
    raise ArithmeticError('Q(27, 10) ** 18 > 50000000 and Q(27, 10) ** 32 > 10 ** 12')


def ceil_root(x):
    return isqrt(int(x)) + 1


def price(j, times, c, raw):
    bands = 10
    m = D[j + 3] - D[j]
    n = D[j + 4] - D[j]
    cut = [m + i * (n - m) // bands for i in range(bands + 1)]
    energy = Q(0)
    for l, u in zip(cut, cut[1:]):
        h = (317 * u + 199) // 200
        w = ceil_root(Q(7 * (c + 1) * h, 20))
        low, high = (h + 1) // 2 - w, h // 2 + w
        if not (0 < l < u and 0 <= low <= high and (l - high >= 1158)):
            raise ArithmeticError(
                '0 < l < u and 0 <= low <= high and (l - high >= 1158)'
            )
        energy += Q(1, (l - high) ** 4) - Q(1, (l + 1 - low) ** 4)
    energy *= Q(6716 + 7000 * c, 2616) * Q(159**2, 4)
    cost = Q(ceil_root(scale**2 * cap * raw * times * energy), scale)
    return cost + cap * times * bands * Q(2, 2**c)


early = Q(0)
for j in range(102, 144):
    k = D[147] - D[j]
    radius = ceil_root(72 * k)
    times = max(0, L[j] - X + radius)
    if not times <= L[j] + H[j] + 1:
        raise ArithmeticError('times <= L[j] + H[j] + 1')
    if j == 102:
        if not times == 0:
            raise ArithmeticError('times == 0')
    else:
        early += price(j, times, 34, Q(33, 1000))
    early += cap * (1 + Q(2 * k, radius)) / 50_000_000
if not 4500**2 >= 64 * (2 * (D[147] - D[144]) + 4500):
    raise ArithmeticError('4500 ** 2 >= 64 * (2 * (D[147] - D[144]) + 4500)')
early += cap * (L[144] + H[144] + 1) / 10**12

late = Q(0)
for j in range(144, 253):
    late += price(j, L[j] + H[j] + 1, 48, Q(35, 1000))
    late += Q(fees[j], scale)

net = Q(49, 100) * (Q(31, 1000) - early) - late
for label, value in (('early', early), ('late', late), ('net', net)):
    print(label, f'{float(value):.10f}')
if not early < Q(18634, 1000000):
    raise ArithmeticError('early < Q(18634, 1000000)')
if not late < Q(1374, 1000000):
    raise ArithmeticError('late < Q(1374, 1000000)')
if not net > Q(4, 1000):
    raise ArithmeticError('net > Q(4, 1000)')
