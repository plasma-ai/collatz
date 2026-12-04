"""Exact checks for an all-height native first-clock carry strip payment."""
from util.require import require
from fractions import Fraction as F
from pathlib import Path
from random import Random
import json
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
EPS = 1 << 44

def B(x, clock=None):
    n = x
    h = x.bit_length() - 1 if clock is None else clock
    t = A = C = 0
    while A <= h:
        z = 3 * n + 1
        a = (z & -z).bit_length() - 1
        C = 3 * C + (1 << A)
        A += a
        t += 1
        n = z >> a
        require((1 << A) * n == 3 ** t * x + C, 'clock_payment.py:17 (1 << A) * n == 3 ** t * x + C')
    return (n, t, A, C)

def H0(x, t, A):
    return (3 ** t * x).bit_length() - 1 - A

def gamma(h, t):
    return F(3 ** (t - 1) + (1 << h - t + 2) * (3 ** (t - 1) - 2 ** (t - 1)), 3 ** t)
require(3 ** 200 < 2 ** 317, 'clock_payment.py:25 3 ** 200 < 2 ** 317')
require(F(317, 200) ** 2 / 2 < F(201, 160), 'clock_payment.py:26 F(317, 200) ** 2 / 2 < F(201, 160)')
require(19 ** 160 < 2 ** 681, 'clock_payment.py:27 19 ** 160 < 2 ** 681')
require(2 ** 41 * 5 ** 160 < 6 ** 160, 'clock_payment.py:28 2 ** 41 * 5 ** 160 < 6 ** 160')
require(F(1064, 165) + F(304, 45) < F(40, 3), 'clock_payment.py:29 F(1064, 165) + F(304, 45) < F(40, 3)')
require(15 * (EPS + 1) ** 2 < 16 * EPS ** 2, 'clock_payment.py:30 15 * (EPS + 1) ** 2 < 16 * EPS ** 2')
require(61440 ** 160 * 30 ** (320 * 71) < 49 ** 160 * 2 ** (39 * 71) * 29 ** (320 * 71), 'clock_payment.py:31 61440 ** 160 * 30 ** (320 * 71) < 49 ** 160 * 2 ** (39 * 71) * 29 ** (320 * 71)')
require(2 ** 39 * 29 ** 320 > 30 ** 320, 'clock_payment.py:32 2 ** 39 * 29 ** 320 > 30 ** 320')
require(F(27, 10) * (1 + F(1, EPS)) + F(49, 2304) < F(49, 18), 'clock_payment.py:33 F(27, 10) * (1 + F(1, EPS)) + F(49, 2304) < F(49, 18)')
rng = Random(937731)
for _ in range(2000):
    h = rng.randrange(1, 9)
    L = 1 << h
    a = F(L) + F(rng.randrange(0, 10000), 10000) * L
    g = F(rng.randrange(1, 10000), 10000) * L
    xs = [x for x in range(L + 1, 2 * L, 2) if a - g <= x < a or 2 * a - g <= x < 2 * a]
    require(len(xs) <= g / 2 + 1, 'clock_payment.py:42 len(xs) <= g / 2 + 1')
rows = []
witnesses = []
for h in range(2, 19):
    n1 = n2 = 0
    bad = []
    for x in range((1 << h) + 1, 1 << h + 1, 2):
        y, t, A, C = B(x)
        if y < x:
            continue
        n1 += 1
        z, u, D, E = B(y)
        if z < x:
            continue
        n2 += 1
        H = y.bit_length() - 1
        HH = H0(x, t, A)
        if H == HH:
            continue
        bound = gamma(h, t)
        q = F(1 << A + HH + 1, 3 ** t)
        require(q - bound <= x < q, 'clock_payment.py:58 q - bound <= x < q')
        require(bound < 1 << h, 'clock_payment.py:59 bound < 1 << h')
        require(bound <= F(1 + (1 << h - t + 2), 3), 'clock_payment.py:60 bound <= F(1 + (1 << h - t + 2), 3)')
        item = {'h': h, 'x': x, 'y': y, 'z': z, 't': t, 'A': A, 'C': C, 'H': H, 'H0': HH, 'center': [q.numerator, q.denominator], 'gamma': [bound.numerator, bound.denominator]}
        bad.append(item)
    rows.append({'h': h, 'E1': n1, 'E2': n2, 'clock_mismatches': len(bad)})
    if bad:
        witnesses.append(bad[0])
    print(rows[-1], flush=True)
(OUT / 'clock_payment.json').write_text(json.dumps({'rows': rows, 'witnesses': witnesses, 'unbounded_budget_check': 'W_clock < (1/128)*(W0*c_h^2/2), h>=71'}, indent=2) + '\n')
