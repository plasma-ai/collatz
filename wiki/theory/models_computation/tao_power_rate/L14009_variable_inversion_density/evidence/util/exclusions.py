"""Rational checks for the opening errors and the final timed count."""

from __future__ import annotations

import sys
from fractions import Fraction as F
from math import ceil
from pathlib import Path

U = 65536
root = 4503551994910841
if not root**U < 2 ** (52 * U - 1) < (root + 1) ** U:
    raise ArithmeticError('root ** U < 2 ** (52 * U - 1) < (root + 1) ** U')
L, R = F(4953, 3125), F(317, 200)
if not (2**4953 < 3**3125 and 3**200 < 2**317):
    raise ArithmeticError('2 ** 4953 < 3 ** 3125 and 3 ** 200 < 2 ** 317')
if not 2 * sum((F(1, (2 * j + 1) * 3 ** (2 * j + 1)) for j in range(5))) > F('.693'):
    raise ArithmeticError(
        "2 * sum((F(1, (2 * j + 1) * 3 ** (2 * j + 1)) for j in range(5))) > F('.693')"
    )
source = Path(sys.argv[1])
if not source.read_text().strip() == 'n=4091 clock=44795 units=27444615':
    raise ArithmeticError(
        "source.read_text().strip() == 'n=4091 clock=44795 units=27444615'"
    )
# A removal charge of 48 units works simultaneously at all four caps.
if not ceil(4499 * R) + 15 < 7200:
    raise ArithmeticError('ceil(4499 * R) + 15 < 7200')
if not 4499 * (R - L) + 16 + R < 22:
    raise ArithmeticError('4499 * (R - L) + 16 + R < 22')
if not 3**2499 > 2**155:
    raise ArithmeticError('3 ** 2499 > 2 ** 155')
for b, last, cap in [(88, 24, 40), (110, 33, 56), (125, 39, 67), (155, 51, 89)]:
    if not R * last < b - 22:
        raise ArithmeticError('R * last < b - 22')
    w = F(81, 4) * 9**last * F(2) ** (cap - 2 * (b - 22))
    if not (0 < w < 1 and w / ((1 - w) * F('.693')) < F(48, U)):
        raise ArithmeticError("0 < w < 1 and w / ((1 - w) * F('.693')) < F(48, U)")
    error = (F(last, 9 * 2**11) + F(7200, 9 * 2**22) + F(1, 2**15)) / F('.693')
    if not error < F('.005'):
        raise ArithmeticError("error < F('.005')")

# Re-evaluate the simultaneous displacement bound at the shorter horizon.

D = 7200
eta = F(3, 10 * D)
Q = 1 << 42


def check(b, B, s, rmax, limit):
    if not (0 < s < B and 3 * 3**rmax * 1000 < B * 2**b):
        raise ArithmeticError('0 < s < B and 3 * 3 ** rmax * 1000 < B * 2 ** b')
    v = w = 0
    p = 1
    for t in range(1, D + 1):
        h, rem = divmod((1 << (b + t)) * B.numerator, B.denominator)
        if not rem == 0:
            raise ArithmeticError('rem == 0')
        a = p
        # All discarded powers are below eta even after the denominator doubles.
        while 3 * a * eta.denominator < h * eta.numerator:
            a *= 3
        p = a
        # At each power u=a/h, bound the count of odd units in width h/a.
        while a * 2 < h:
            whole, tail = divmod(h - 1, 6 * a)
            count = 2 * whole + 1 + (tail >= 2 * a)
            weight = (a * Q + h - 1) // h - (eta.numerator * Q // eta.denominator)
            v += max(0, weight) * count
            a *= 3
        if 4 * a < 3 * h:
            w += 1

    c = 3 * (1 - s / B)
    if not (c > 1 and c > eta * D):
        raise ArithmeticError('c > 1 and c > eta * D')
    upper = (F(v, Q) + (c - 1 + F(1, 1000)) * w) / (c - eta * D)
    if not upper <= limit:
        raise ArithmeticError('upper <= limit')
    print(b, w, limit)


check(57, F(1, 2), F(9, 64), 15, 13009)
raw = source.read_text().strip()
n, C, x = (int(w.split('=')[1]) for w in raw.split())
if not raw == f'n={n} clock={C} units={x}':
    raise ArithmeticError("raw == f'n={n} clock={C} units={x}'")
e = F(11, 200)
rmin, rmax = n - 2400, n - 2230
height = 5 + R * n
if not 319 < 4 + L * n < height < 9000:
    raise ArithmeticError('319 < 4 + L * n < height < 9000')
if not F(x, U) - e * R * n > 62:
    raise ArithmeticError('F(x, U) - e * R * n > 62')
if not F('.16') - F('.873') / 12 > F(1, 12):
    raise ArithmeticError("F('.16') - F('.873') / 12 > F(1, 12)")
if not 1536**11 * 2**200 < 3**200:
    raise ArithmeticError('1536 ** 11 * 2 ** 200 < 3 ** 200')
if not 18**100 < 2**417:
    raise ArithmeticError('18 ** 100 < 2 ** 417')
if not 1536 * 3**2400 < 2**3815:
    raise ArithmeticError('1536 * 3 ** 2400 < 2 ** 3815')
if not rmax + 6001 + height * 8 / 3 < 25500 < 65536:
    raise ArithmeticError('rmax + 6001 + height * 8 / 3 < 25500 < 65536')
if not 26121 + F('.41504') * 25500 < 36705 < 47561 < C - 2 * rmax + 4 + L * n:
    raise ArithmeticError(
        "26121 + F('.41504') * 25500 < 36705 < 47561 < C - 2 * rmax + 4 + L * n"
    )
if not F('3.47606') * sum((F(2, (2 * i + 1) * 7 ** (2 * i + 1)) for i in range(6))) > 1:
    raise ArithmeticError(
        "F('3.47606') * sum((F(2, (2 * i + 1) * 7 ** (2 * i + 1)) for i in range(6))) > 1"
    )
if not C + 3815 + 399922 == 448532:
    raise ArithmeticError('C + 3815 + 399922 == 448532')
if not F('.0852') * 448532 + 14 < 38230:
    raise ArithmeticError("F('.0852') * 448532 + 14 < 38230")
cost = C - rmin * L + e * R * n + 60 + F('4.17') + 266
if not cost == F('42801.635565'):
    raise ArithmeticError("cost == F('42801.635565')")
if not (ceil(cost) == 42802 and ceil(cost - 194) == 42608):
    raise ArithmeticError('ceil(cost) == 42802 and ceil(cost - 194) == 42608')
print('Crossing margin >', float(F(x, U) - e * R * n - 62))
print('Exponent cost <', float(cost))
print('Timed exponent', ceil(cost), 'limiting exponent', ceil(cost - 194))
