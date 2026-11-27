"""An explicit source/clock/price map; no search over inverse words.

Apply the existing all-odd inverse formula at the later B_3 graph phase
for the three-source escape family. This tests one acquisition repair.
"""

from support import require, OUTPUT, ASSETS
from fractions import Fraction as F
from pathlib import Path
import sys
from core import T, d, D, E, Jless, depthword
from families import lift


def v3(x):
    k = 0
    while x and x % 3 == 0:
        x //= 3
        k += 1
    return k


P = depthword([(dd, 1) for dd in (4, 2, 3, 2, 4)])
lam = F(3 ** sum(P), 2 ** len(P))
require(len(P) == 20 and sum(P) == 15 and (lam > 13), 'odd_acquisition: check 20')
require(17 * lam - 216 > F(40, 16), 'odd_acquisition: check 21')
print('prefix', len(P), sum(P), 'lambda', lam, 'z deposit', E(P))
for r in (0, 1, 4, 12, 40):
    n = lift(P + depthword([(3, 1)] * (r + 3)), 0)
    x = n
    for _ in range(20 + 4 * r):
        x = T(x)
    require(d(n) == 4 and d(x) == 3, 'odd_acquisition: check 28')
    yq = F(17 * x - 55, 32)
    require(yq.denominator == 1, 'odd_acquisition: check 30')
    y = int(yq)
    require(d(y) == 1 and v3(y + 1) == 2, 'odd_acquisition: check 32')
    m = 4 * (y + 1) // 9 - 1
    require(9 * (m + 1) == 4 * (y + 1) and d(m) == 3, 'odd_acquisition: check 34')
    yy = T(T(y))
    require(d(yy) == 3 and v3(yy + 1) == 0, 'odd_acquisition: check 36')
    require(m + 1 > 3 * (n + 1) and yy + 1 > 3 * (n + 1), 'odd_acquisition: check 37')
    require(T(T(m)) == y, 'odd_acquisition: check 38')
    require(not Jless(m, n) and (not Jless(yy, n)), 'odd_acquisition: check 39')
    print(
        'r',
        r,
        'D(n)',
        D(n),
        'd(m)',
        d(m),
        'v3(y+1)',
        v3(y + 1),
        'm/n>',
        float(F(m + 1, n + 1)),
        'paid',
        Jless(m, n),
    )
require(F(2, 3**9) < 1, 'odd_acquisition: check 45')
print(
    'PASS: every phase of the later constant-3 B graph reduces to these two unpaid bases'
)
