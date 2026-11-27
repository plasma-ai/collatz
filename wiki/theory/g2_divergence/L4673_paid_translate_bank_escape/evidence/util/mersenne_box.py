"""Exact finite-box payment obstruction at Mersenne originals.

For |Delta|<=3, |b|<=16, and <=11 forward output steps, d>=35
is a sufficient all-state nonpayment threshold. The proof is in attack.md.
"""

from support import require, OUTPUT, ASSETS
from fractions import Fraction as F
from pathlib import Path
import math
import sys
from core import T, d, D, Jless

A = F(43, 64)
K, B, R = (3, 16, 11)
C = F(3, 2) ** R * (B + 1)
h = math.floor(C * 3**K).bit_length() - 1
amin = A / (3**K * 2**R)
d0 = 35
require(d0 >= 6 + R + h + 1, 'mersenne_box: check 19')
require(amin * 2**d0 >= 2 * C, 'mersenne_box: check 20')
require(amin**9 * 2 ** (8 * d0) >= 2 ** (9 + 8 * h), 'mersenne_box: check 21')
require(43**9 > 2 ** (6 + R), 'mersenne_box: check 22')
print('parameters', K, B, R, 'C', C, 'h', h, 'amin', amin, 'threshold', d0)
for dd in (3, 5, 6, 9, 12, 20, 34, 35, 46, 64, 128):
    n = 2**dd - 1
    half = (n - 1) // 2
    require(
        Jless(half, n) and D(n) == 3 * dd and (D(half) == 3 * (dd - 1)),
        'mersenne_box: check 28',
    )
    paid = []
    total = 0
    for delta in range(-K, K + 1):
        az = A * F(3) ** delta * (n + 1)
        for zy in range(max(2, math.ceil(az - B)), math.floor(az + B) + 1):
            b = zy - az
            require(abs(b) <= B, 'mersenne_box: check 35')
            y = zy - 1
            total += 1
            for k in range(R + 1):
                if Jless(y, n):
                    paid.append((delta, str(b), k, y, d(y)))
                    break
                y = T(y)
    if dd >= d0:
        require(not paid, 'mersenne_box: check 43')
    print(
        'depth',
        dd,
        'initial integer pairs',
        total,
        'paid',
        len(paid),
        'example',
        paid[:1],
        'full D(n),D(half)',
        D(n),
        D(half),
    )
n, m = (7, 3)
b = F(m + 1) - A * (n + 1)
require(b == F(-11, 8) and Jless(m, n), 'mersenne_box: check 50')
print('slope-only overstatement counterexample', n, m, 'a', A, 'b', b)
