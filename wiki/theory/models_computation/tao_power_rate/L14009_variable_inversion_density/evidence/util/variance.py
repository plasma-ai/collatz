"""Integer and rational checks outside the clock recurrence. Run with assertions."""

from __future__ import annotations

from fractions import Fraction as F
from math import ceil
from pathlib import Path

import charged
import digits
import gaussian
import profiles
from policies import radii
from profiles import gaps

U = 65536
root = 4503551994910841
if not (root**U < 2 ** (52 * U - 1) < (root + 1) ** U):
    raise ArithmeticError('root**U < 2**(52*U-1) < (root+1)**U')
L, R = F(4953, 3125), F(317, 200)
if not (2**4953 < 3**3125 and 3**200 < 2**317):
    raise ArithmeticError('2**4953 < 3**3125 and 3**200 < 2**317')
if not (3**22 < 2**35):
    raise ArithmeticError('3**22 < 2**35')

here = Path(__file__).resolve().parents[1] / 'assets'
rows = [
    tuple(map(int, line.split()))
    for line in (here / 'variance.txt').read_text().splitlines()
]
if not (len(rows) == 443):
    raise ArithmeticError('len(rows)==443')
if not (all(profiles.validate(row) is None for row in rows[:105])):
    raise ArithmeticError('all(profiles.validate(row) is None for row in rows[:105])')
if not (all(gaussian.validate(row) for row in rows[105:121])):
    raise ArithmeticError('all(gaussian.validate(row) for row in rows[105:121])')
if not (all(digits.validate(row) is None for row in rows[121:])):
    raise ArithmeticError('all(digits.validate(row) is None for row in rows[121:])')
charged.check()
print('Main policies', len(rows))
for d, h, K, t, s, _, *weights in rows:
    if not (100 * t <= (80 if h <= 81 else 62) * s and 2 * t * (d - h) <= d * s):
        raise ArithmeticError('100*t <= (80 if h <= 81 else 62)*s and 2*t*(d-h) <= d*s')
    if not (1 << 56 <= sum(weights)):
        raise ArithmeticError('1 << 56 <= sum(weights)')
    if not (sum(ceil(F(w, 1 << 26)) for w in weights) <= 1 << 32):
        raise ArithmeticError('sum(ceil(F(w, 1 << 26)) for w in weights) <= 1 << 32')
    if not (106 <= d <= 800 and d - h >= 15 and 2 < K <= 1000):
        raise ArithmeticError('106 <= d <= 800 and d-h >= 15 and 2 < K <= 1000')
    if not (all(w <= 1 << 57 for w in weights)):
        raise ArithmeticError('all(w <= 1 << 57 for w in weights)')
if not ((7490 * 317 + 199) // 200 + 15 + 5 <= 388 * 31):
    raise ArithmeticError('(7490*317+199)//200+15+5 <= 388*31')
if not (7490 * R < 12000):
    raise ArithmeticError('7490*R < 12000')

if not (F('4.124') <= F(270271, U) and F('.0018') <= F(118, U)):
    raise ArithmeticError("F('4.124') <= F(270271, U) and F('.0018') <= F(118, U)")
# ln 2 > .693 and e > 2.718, by their elementary series.
if not (2 * sum(F(1, (2 * j + 1) * 3 ** (2 * j + 1)) for j in range(4)) > F('.693')):
    raise ArithmeticError(
        "2*sum(F(1, (2*j+1)*3**(2*j+1)) for j in range(4)) > F('.693')"
    )
if not (
    sum([F(1), F(1), F(1, 2), F(1, 6), F(1, 24), F(1, 120), F(1, 720)]) > F('2.718')
):
    raise ArithmeticError(
        "sum([F(1), F(1), F(1,2), F(1,6), F(1,24), F(1,120), F(1,720)]) > F('2.718')"
    )
inv = F(1000, 693)
if not (inv / F('2.718') < F('.532')):
    raise ArithmeticError("inv/F('2.718') < F('.532')")

if not (inv < F('1.444')):
    raise ArithmeticError("inv < F('1.444')")
headers = {}
for row in (here / 'headers.txt').read_text().splitlines():
    q, *widths = map(int, row.split())
    headers[q] = widths
if not (sorted(headers) == list(range(1, 23))):
    raise ArithmeticError('sorted(headers) == list(range(1, 23))')
if not (all(headers[q][-1] <= 31 for q in range(1, 13))):
    raise ArithmeticError('all(headers[q][-1] <= 31 for q in range(1,13))')
if not (3**199 > 2**160):
    raise ArithmeticError('3**199 > 2**160')

for d, h, K, t, s, _, *weights in rows[:105]:
    for q, w in enumerate(weights):
        j = q - radii(h)[q] - 1
        if w and gaps().get((q, j, h)):
            if not (1 <= j and h < headers[q][j - 1] <= 132):
                raise ArithmeticError('1 <= j and h < headers[q][j-1] <= 132')
# The partially covered masks can use the full header. Verify the
# largest possible high count on those branches directly from the radii.
extra_limit = {54: 13, 58: 12, 64: 11, 70: 10, 81: 9}
for d, h, K, t, s, _, *weights in rows[121:]:
    for q, w in enumerate(weights):
        if w and q:
            if not (q - radii(h)[q] - 1 <= extra_limit[h]):
                raise ArithmeticError('q-radii(h)[q]-1 <= extra_limit[h]')
levels = {54: 88, 58: 88, 64: 88, 70: 88, 81: 110, 100: 125, 132: 155}
if not ({row[1] for row in rows} <= levels.keys()):
    raise ArithmeticError('{row[1] for row in rows} <= levels.keys()')
for h, b in levels.items():
    D = 1
    for q, widths in headers.items():
        for s, w in enumerate(widths, 1):
            if w > 132:
                continue
            num = (F(3, 2) ** s - 1) * F(2) ** (w - max(h, w)) + F(3**q, 2**h)
            D = max(D, ceil((2 + F(2 * 3**q, 2 ** (h + 1)) + num) / 3))
    if h <= 81:
        s = max(profiles.LAST[h], extra_limit[h])
        num = (F(3, 2) ** s - 1) + F(3**22, 2**h)
        D = max(D, ceil((2 + F(2 * 3**22, 2 ** (h + 1)) + num) / 3))
    jump = (D + 1) * F(2) ** (h - b)
    err = inv * (jump / (1 - F(1, 2**20)) + F(1, 2**15))
    if not (err < F(15 if h == 70 else 4, U)):
        raise ArithmeticError('err < F(15 if h==70 else 4,U)')
    print('h', h, 'displacement constant', D, 'error units at most', ceil(err * U))

# Result of opening.cpp. The smallest and largest numbers of odd inversions
# are used in different directions in the count.
n, C, units = 6860, 103757, 43387383
rMin, rMax = n - 2400, n - 2230
e = F(11, 200)
deficit = F(units, U)
if not (7200 < 4 + L * n < 5 + R * n < 12000):
    raise ArithmeticError('7200 < 4+L*n < 5+R*n < 12000')
if not (deficit - e * R * n == F('64.0184251708984375') > 64):
    raise ArithmeticError("deficit-e*R*n == F('64.0184251708984375') > 64")
if not (F('.16') - F('.873') / 12 > F(1, 12)):
    raise ArithmeticError("F('.16')-F('.873')/12 > F(1,12)")
if not (1536**11 * 2**200 < 3**200):
    raise ArithmeticError('1536**11 * 2**200 < 3**200')
if not (18**100 < 2**417):
    raise ArithmeticError('18**100 < 2**417')
if not (1536 * 3**2400 < 2**3815):
    raise ArithmeticError('1536 * 3**2400 < 2**3815')
height = 5 + R * n
r = rMax + 6001 + height * 8 / 3
if not (70500 + F('.416') * r < F('.861') * (C - 2 * rMax + 4 + L * n)):
    raise ArithmeticError("70500+F('.416')*r < F('.861')*(C-2*rMax+4+L*n)")
if not (C + 3815 + 399922 < 769037):
    raise ArithmeticError('C+3815+399922 < 769037')
cost = C - rMin * L + e * R * n + 62 + F('4.17') + 266
if not (cost == F('97618.2689')):
    raise ArithmeticError("cost == F('97618.2689')")
if not (ceil(cost) == 97619 and ceil(cost - 194) == 97425):
    raise ArithmeticError('ceil(cost) == 97619 and ceil(cost-194) == 97425')
print('n=%d clock=%d units=%d' % (n, C, units))

print('Exponent cost <', float(cost))
print('Timed exponent', ceil(cost), 'limiting exponent', ceil(cost - 194))


if not (C + 3815 + 399922 == 507494):
    raise ArithmeticError('C+3815+399922==507494')
if not (10876 < 4 + L * n and height < 10879):
    raise ArithmeticError('10876<4+L*n and height<10879')
if not (C - 2 * rMax + 4 + L * n > 105373 and r < 39700):
    raise ArithmeticError('C-2*rMax+4+L*n>105373 and r<39700')
