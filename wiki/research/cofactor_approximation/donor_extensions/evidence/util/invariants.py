"""Independent exact replays of the arithmetic repairs and their controls."""

from common import require, OUTPUT
from fractions import Fraction as F
from math import factorial
import json
from windows import shifted
from common import forward


def v2(n):
    require(n, 'n')
    return (n & -n).bit_length() - 1


def v3(n):
    require(n, 'n')
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


def step(x):
    ch = 'o' if x & 1 else 'p' if x & 2 else 'u'
    return forward(x, ch, literal=True)


for line in (OUTPUT / 'offsets.jsonl').read_text().splitlines():
    row = json.loads(line)
    H = row['H']
    for e, delta, R, J in row['hits']:
        require(
            F(3, 2) ** (H - 3 * e - 2) <= abs(delta),
            'F(3, 2) ** (H - 3 * e - 2) <= abs(delta)',
        )
print('translated-head lower bound holds for every exact first-test head')
checked = 0
for s in range(11):
    for w in range(1, 100, 2):
        z = 3**s * w - 1
        if z == 0:
            continue
        eps = int(z % 4 == 0)
        if s + eps < 2:
            continue
        y = step(z)
        t = 0
        while y & 1:
            y = step(y)
            t += 1
        wn = (y + 1) // 3**t
        require(
            2 ** (t + 2) * wn == 3 ** (s + eps) * w + 1,
            '2 ** (t + 2) * wn == 3 ** (s + eps) * w + 1',
        )
        require(v3(1 + 2 ** (t + 3) * wn) == 1, 'v3(1 + 2 ** (t + 3) * wn) == 1')
        checked += 1
print('successor family exclusion, literal boundary transitions:', checked)
donors = 0
for h in range(2, 11, 2):
    H = h + 2
    row = shifted(H)
    e, delta, J, R = (row['e'], row['delta'], row['J'], row['R'])
    for unit in [1, 3, 5]:
        r = (1 << h) * unit - 1
        A = 9 ** (r + 1) - 1 >> h + 3
        n = 12 * 8**r - 3
        m = R * (n + 3) - 3
        require(m.denominator == 1 and 0 <= m < n, 'm.denominator == 1 and 0 <= m < n')
        q = 12 * R
        y = q * 9**r - 3
        for ch in reversed(J):
            y = forward(y, {'V': 'o', 'U': 'u', 'P': 'p'}[ch], literal=True)
        require(y == 3 ** (H - e) * A - 1 + delta, 'y == 3 ** (H - e) * A - 1 + delta')
        donors += 1
print('translated ordinary-donor prefixes, including odd units 3 and 5:', donors)
N = 512
mod = 1 << N
L = 1
for h in range(N - 2):
    L = (L + (L * L << h + 2)) % mod
jets = 0
for h in range(2, 21, 2):
    A = pow(9, 1 << h, mod << h + 3) - 1 >> h + 3
    jet = 0
    for J in range(1, 9):
        fac = factorial(J)
        vf = v2(fac)
        term = (
            pow(L, J, mod) * pow(fac >> vf, -1, mod) << (J - 1) * (h + 3) - vf
        ) % mod
        jet = (jet + term) % mod
        expected = J * (h + 3) - v2(factorial(J + 1))
        require(v2((A - jet) % mod) == expected, 'v2((A - jet) % mod) == expected')
        jets += 1
print('exact cofactor-jet valuations checked:', jets)


def odd_step(x, multiplier, sign):
    y = multiplier * x + sign
    return y >> v2(y)


for cycle, multiplier, sign in [
    ([1], 3, -1),
    ([5, 7], 3, -1),
    ([13, 33, 83], 5, 1),
    ([17, 43, 27], 5, 1),
]:
    require(
        [odd_step(x, multiplier, sign) for x in cycle] == cycle[1:] + cycle[:1],
        '[odd_step(x, multiplier, sign) for x in cycle] == cycle[1:] + cycle[:1]',
    )
print('native 3x-1 and 5x+1 positive cycles replayed')
records = json.loads((OUTPUT / 'windows_400_4.json').read_text())
summary = {}
for label in ['first8', 'pure', 'translated']:
    hits = [r for r in records if r[label] is not None]
    summary[label] = dict(captured=len(hits), uncaptured=len(records) - len(hits))
    for J in range(1, 5):
        summary[label][f'jet{J}_misses'] = sum(
            (
                r[label] is None
                or r[label][0] > J * (r['h'] + 3) - v2(factorial(J + 1))
                for r in records
            )
        )
summary['translated_rescues_pure'] = [
    r['h'] for r in records if r['pure'] is None and r['translated'] is not None
]
summary['expanded_pure_rescues_first8'] = [
    r['h'] for r in records if r['first8'] is None and r['pure'] is not None
]
print('literal-window first tests:', json.dumps(summary))

require(checked == 475 and donors == 15 and jets == 80, 'domain counts')
require(summary['first8']['captured'] == 142, 'eight-donor window census')
require(summary['pure']['captured'] == 149, 'expanded window census')
require(summary['translated']['captured'] == 1, 'translated window census')
require(
    summary['expanded_pure_rescues_first8'] == [76, 100, 104, 132, 172, 264, 296],
    'rescued parameters',
)
require(summary['translated_rescues_pure'] == [], 'no translated rescue')
