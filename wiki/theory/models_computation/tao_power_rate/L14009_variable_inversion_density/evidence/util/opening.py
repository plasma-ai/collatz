"""Integer and rational checks outside the clock recurrence."""

from fractions import Fraction as F
from math import ceil
from pathlib import Path
from policies import read, radii, window_radii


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
gaps = {}
for line in (here / 'gaps.txt').read_text().splitlines():
    q, j, h, count = map(int, line.split())
    gaps[q, j, h] = count
if not (len(gaps) == 81):
    raise ArithmeticError('len(gaps)==81')
rows = list(read(here / 'opening.txt', gaps=gaps))
if not (len(rows) == 343 and len({r[:5] for r in rows}) == 112):
    raise ArithmeticError('len(rows)==343 and len({r[:5] for r in rows})==112')
print('Main policies', len(rows))
for d, h, K, t, s, _, *weights in rows:
    if not (100 * t <= 62 * s and 2 * t * (d - h) <= d * s):
        raise ArithmeticError('100*t <= 62*s and 2*t*(d-h) <= d*s')
    if not (1 << 56 <= sum(weights)):
        raise ArithmeticError('1 << 56 <= sum(weights)')
    if not (sum(ceil(F(w, 1 << 26)) for w in weights) <= 1 << 32):
        raise ArithmeticError('sum(ceil(F(w, 1 << 26)) for w in weights) <= 1 << 32')
    if not (119 <= d <= 800 and d - h >= 15 and 2 < K <= 1000):
        raise ArithmeticError('119 <= d <= 800 and d-h >= 15 and 2 < K <= 1000')
    if not (all(w <= 1 << 57 for w in weights)):
        raise ArithmeticError('all(w <= 1 << 57 for w in weights)')
if not ((7490 * 317 + 199) // 200 + 7 + 5 <= 193 * 62):
    raise ArithmeticError('(7490*317+199)//200+7+5 <= 193*62')
if not (7490 * R < 12000):
    raise ArithmeticError('7490*R < 12000')


def carry():
    # direct.cpp verifies these extra bounds for the indicated marks.
    best = {
        (5, 5): 17857,
        (5, 3): 9175616,
        (10, 5): 35184372114776,
        (12, 6): 1125901526913712,
    }
    headers = {}
    for row in (here / 'headers.txt').read_text().splitlines():
        q, *widths = map(int, row.split())
        headers[q] = widths
    if not (divmod(2**26, 243) == (276168, 40)):
        raise ArithmeticError('divmod(2**26, 243) == (276168, 40)')
    # The entropy change for the last 40 integer values is at most
    # h_2(e) + e log 40 <= e (26 + 1/ln 2), for e=40/2^26.
    inv = F(1000, 693)
    a = F(40, 2**26) * (26 + inv) + F(5953, 243 * 276168) * inv
    if not (a < F('.0003')):
        raise ArithmeticError("a < F('.0003')")
    for h, price in [(31, F('.0658')), (62, F('.00376'))]:
        span = 2  # q=0 and the two end positions of a digit difference
        for q, r in enumerate(window_radii(h)):
            if not r:
                continue
            for s in range(q - r, q + 1):
                w = headers[q][s - 1]
                if not (w <= h):
                    raise ArithmeticError('w <= h')
                high = best.get((q, s), (F(3, 2) ** s - 1) * 2**w)
                low = (3**q - 1) // 2
                # A common offset removes floor(2^d i/3) for every q.
                span = max(span, 2 + F(high + low + 2 * 3**q, 3))
        if not (inv * span / (1 << (h - 5)) <= price):
            raise ArithmeticError('inv*span / (1 << (h-5)) <= price')


carry()
windows = list(read(here / 'preliminary.txt', window=True))
if not (len(windows) == 58):
    raise ArithmeticError('len(windows)==58')
if not (
    {(r[1], r[0]) for r in windows}
    == {(31, 62), (62, 105), (62, 115), (62, 130), (62, 160)}
):
    raise ArithmeticError(
        '{(r[1],r[0]) for r in windows}=={(31,62),(62,105),(62,115),(62,130),(62,160)}'
    )
if not (all(sum(r[6:]) < 2**57 for r in windows)):
    raise ArithmeticError('all(sum(r[6:])<2**57 for r in windows)')
for raw in (here / 'preliminary.txt').read_text().splitlines():
    d, h, K, t, s, _, *weights = map(int, raw.split())
    if not (sum(weights) >= 1 << 56):
        raise ArithmeticError('sum(weights) >= 1 << 56')
    if not (sum(ceil(F(w, 1 << 26)) for w in weights) <= 1 << 32):
        raise ArithmeticError('sum(ceil(F(w, 1 << 26)) for w in weights) <= 1 << 32')
if not (F('4.124') <= F(270271, U) and F('.0018') <= F(118, U)):
    raise ArithmeticError("F('4.124') <= F(270271, U) and F('.0018') <= F(118, U)")
if not (F('.0658') <= F(4313, U) and F('.00376') <= F(247, U)):
    raise ArithmeticError("F('.0658') <= F(4313, U) and F('.00376') <= F(247, U)")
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


def bit(s):
    return (s + inv) / 2**s


if not (inv < F('1.444')):
    raise ArithmeticError("inv < F('1.444')")
headers = {}
for row in (here / 'headers.txt').read_text().splitlines():
    q, *widths = map(int, row.split())
    headers[q] = widths
if not (sorted(headers) == list(range(1, 23))):
    raise ArithmeticError('sorted(headers) == list(range(1, 23))')
if not (all(w[-1] <= 62 for w in headers.values())):
    raise ArithmeticError('all(w[-1] <= 62 for w in headers.values())')
if not (all(headers[22][-1] + headers[q][-1] <= 62 for q in range(1, 5))):
    raise ArithmeticError(
        'all(headers[22][-1]+headers[q][-1] <= 62 for q in range(1,5))'
    )

for d, h, K, t, s, _, *weights in rows:
    for q, w in enumerate(weights):
        j = q - radii(h)[q] - 1
        if w and gaps.get((q, j, h)):
            if not (1 <= j and h < headers[q][j - 1] <= 132):
                raise ArithmeticError('1 <= j and h < headers[q][j-1] <= 132')
levels = {
    54: (100, 24, 14),
    58: (100, 24, 14),
    64: (100, 24, 14),
    70: (100, 24, 14),
    81: (110, 24, 14),
    100: (125, 21, 92),
    132: (155, 19, 332),
}
if not ({row[1] for row in rows} <= levels.keys()):
    raise ArithmeticError('{row[1] for row in rows} <= levels.keys()')
for h, (b, p, budget) in levels.items():
    D = 1
    for q, widths in headers.items():
        for s, w in enumerate(widths, 1):
            if w > 132:
                continue
            num = (F(3, 2) ** s - 1) * F(2) ** (w - max(h, w)) + F(3**q, 2**h)
            D = max(D, ceil((2 + F(2 * 3**q, 2 ** (h + 1)) + num) / 3))
    jump = (D + 1) * F(2) ** (h - b)
    if not (jump / (1 - F(1, 2**20)) < F(1, 2**p)):
        raise ArithmeticError('jump/(1-F(1,2**20)) < F(1,2**p)')
    if not (2 * jump / (1 - F(1, 2**65)) < F(2, 2**p)):
        raise ArithmeticError('2*jump/(1-F(1,2**65)) < F(2,2**p)')
    err = 104 * F('.62') * 2 * (bit(p) + bit(65) + F(12000, 2**65)) + inv * (
        F(4, 2**p) + F(1, 2 * 65536)
    )
    if not (err < F(budget, U)):
        raise ArithmeticError('err < F(budget,U)')
    print('h', h, 'displacement constant', D, 'error units at most', ceil(err * U))

# The output of opening.cpp and the two final counts.
n, C, units = 7073, 147436, 45282304
Q, r = 3**n, n - 2400
e = F(11, 200)
deficit = F(units, U)
if not (7200 < 4 + L * n < 5 + R * n < 12000):
    raise ArithmeticError('7200 < 4+L*n < 5+R*n < 12000')
if not (deficit - e * R * n > F('74.36')):
    raise ArithmeticError("deficit-e*R*n > F('74.36')")
if not (2**59 > 5**25):
    raise ArithmeticError('2**59 > 5**25')
if not (F('.11') - F('.873') / 15 > F(1, 20)):
    raise ArithmeticError("F('.11')-F('.873')/15 > F(1,20)")
if not (1536**11 * 2**200 < 3**200):
    raise ArithmeticError('1536**11 * 2**200 < 3**200')
if not (30**1000 < 2**4907):
    raise ArithmeticError('30**1000 < 2**4907')
if not (1536 * 3**2400 < 2**3815):
    raise ArithmeticError('1536 * 3**2400 < 2**3815')
if not (2**149300 < 2 ** (C - 2 * r) * 24 * Q):
    raise ArithmeticError('2**149300 < 2**(C-2*r)*24*Q')
if not (70500 + F('.416') * (r + 120001) < F('.861') * 149300):
    raise ArithmeticError("70500+F('.416')*(r+120001) < F('.861')*149300")
if not (C + 3815 + 399922 == 551173 < 769037):
    raise ArithmeticError('C+3815+399922 == 551173 < 769037')
cost = C - r * L + e * R * n + 72 + F('4.907') + 266
if not (cost == F('140988.977695')):
    raise ArithmeticError("cost == F('140988.977695')")
if not (65536 < ceil(cost) == 140989 and ceil(cost - 194) == 140795):
    raise ArithmeticError('65536 < ceil(cost) == 140989 and ceil(cost-194) == 140795')
print('n=%d clock=%d units=%d' % (n, C, units))
print('Timed exponent', ceil(cost), 'limiting exponent', ceil(cost - 194))
