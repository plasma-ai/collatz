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
raw = Path(sys.argv[1]).read_text().strip()
if not raw == 'n=4149 clock=51212 units=27767429':
    raise ArithmeticError("raw == 'n=4149 clock=51212 units=27767429'")


# A removal charge of 40 units works simultaneously at all four caps.
if not ceil(4499 * R) + 15 < 7200:
    raise ArithmeticError('ceil(4499 * R) + 15 < 7200')
if not 4499 * (R - L) + 16 + R < 22:
    raise ArithmeticError('4499 * (R - L) + 16 + R < 22')
if not 3**2499 > 2**155:
    raise ArithmeticError('3 ** 2499 > 2 ** 155')
for b, last, cap in [(88, 24, 40), (110, 33, 56), (125, 39, 67), (155, 51, 89)]:
    if not R * last < b - 22:
        raise ArithmeticError('R * last < b - 22')
    w = F(27, 4) * 9**last * F(2) ** (cap - 2 * (b - 22))
    if not (0 < w < 1 and w / ((1 - w) * F('.693')) < F(40, U)):
        raise ArithmeticError("0 < w < 1 and w / ((1 - w) * F('.693')) < F(40, U)")
    error = (F(last, 9 * 2**13) + F(7200, 9 * 2**22) + F(1, 2**15)) / F('.693')
    if not error < F('.002'):
        raise ArithmeticError("error < F('.002')")

# A short interval for the end of each bad prefix. At most 10 mark counts.
d = 7200
B = F(1, 32)
if not F(22, 3 * 2**11) < B / 8:
    raise ArithmeticError('F(22, 3 * 2 ** 11) < B / 8')
if not 2 * (1 - F(2, 3) ** 8) * F(8, 5) > 3:
    raise ArithmeticError('2 * (1 - F(2, 3) ** 8) * F(8, 5) > 3')
if not 4 * d * F(8, 5) < 3**10:
    raise ArithmeticError('4 * d * F(8, 5) < 3 ** 10')
if not (F(10, 2) + F(3, 2) * F(8, 5)) / (3 * F(7, 8) - F(1, 4)) < 4:
    raise ArithmeticError(
        '(F(10, 2) + F(3, 2) * F(8, 5)) / (3 * F(7, 8) - F(1, 4)) < 4'
    )
ratio = (1 + B / 3 + F(1, 2**15)) / (1 - F(4 * d, 339000))
if not ratio**20 < 2**3:
    raise ArithmeticError('ratio ** 20 < 2 ** 3')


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
if not 26121 + F('.41504') * 25500 < 36705 < 53953 < C - 2 * rmax + 4 + L * n:
    raise ArithmeticError(
        "26121 + F('.41504') * 25500 < 36705 < 53953 < C - 2 * rmax + 4 + L * n"
    )
if not F('3.47606') * sum((F(2, (2 * i + 1) * 7 ** (2 * i + 1)) for i in range(6))) > 1:
    raise ArithmeticError(
        "F('3.47606') * sum((F(2, (2 * i + 1) * 7 ** (2 * i + 1)) for i in range(6))) > 1"
    )
if not C + 3815 + 399922 == 454949:
    raise ArithmeticError('C + 3815 + 399922 == 454949')
if not F('.0852') * 454949 + 14 < 38776:
    raise ArithmeticError("F('.0852') * 454949 + 14 < 38776")
cost = C - rmin * L + e * R * n + 60 + F('4.17') + 266
if not cost == F('49131.764035'):
    raise ArithmeticError("cost == F('49131.764035')")
if not (ceil(cost) == 49132 and ceil(cost - 194) == 48938):
    raise ArithmeticError('ceil(cost) == 49132 and ceil(cost - 194) == 48938')
print('Crossing margin >', float(F(x, U) - e * R * n - 62))
print('Exponent cost <', float(cost))
print('Timed exponent', ceil(cost), 'limiting exponent', ceil(cost - 194))
