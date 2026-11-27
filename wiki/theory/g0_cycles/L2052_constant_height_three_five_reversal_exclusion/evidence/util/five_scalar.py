"""Finite scalar closure for the exactly certified five-reversal envelope."""
from math import gcd
from fractions import Fraction as F
from words import v3
surv = []
for t in range(106, 5000):
    a = max((3 ** t).bit_length(), t + 105)
    q = 6 * t // 125
    while a < 2 * t:
        if (2 ** (2 * a) - 3 ** (2 * t)) * 2 ** q >= 5 * 2 ** (2 * a):
            break
        surv.append((t, a, (a - t) // 5))
        a += 1
print('k5 coarse scalar survivors', surv)
for t, a, maxH in surv:
    q = 6 * t // 125
    for H in range(21, maxH + 1):
        B = 2 ** H
        b = 3 ** v3(B - 1)
        c = (B - 1) // b
        g = gcd(2 ** a - 3 ** t, B + 1)
        lhs = (2 ** (2 * a) - 3 ** (2 * t)) * 2 ** q * B * B
        rhs = 5 * g * c * 2 ** (2 * a)
        if not lhs >= rhs:
            raise ValueError((t, a, H))
        print('k5 residual excluded', t, a, H, 'g', g, 'margin', float(F(lhs, rhs)))
t = 5000
if not 2 ** (60 * t) * 69 ** 1250 > 360000 ** 1250 * t ** 16625:
    raise ValueError('Required exact check failed: 2 ** (60 * t) * 69 ** 1250 > 360000 ** 1250 * t ** 16625')
print('k5 exact tail t>=5000 passes')

if surv:
    raise ValueError("Unexpected five-reversal scalar survivor")
