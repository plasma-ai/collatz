"""Small exact certificates consumed by attack.md (no approximate signs)."""
from math import gcd
from fractions import Fraction as Q
H, t, a = (35, 14271, 22619)
B = 1 << H
C = B * B - 1
D, M = ((1 << a) - 3 ** t, (1 << a) + 3 ** t)
G = gcd(C, D * M)
F = C // G
if not (G == 1333 and F == 885665131821013731):
    raise RuntimeError('Failed obligation: G == 1333 and F == 885665131821013731')
if not F > 1 << 59:
    raise RuntimeError('Failed obligation: F > 1 << 59')
if not (B + 1) * t * (1 << a) < 3 * B * D * (1 << 26):
    raise RuntimeError('Failed obligation: (B + 1) * t * (1 << a) < 3 * B * D * (1 << 26)')
if not 1 < Q(a, t) < 2:
    raise RuntimeError('Failed obligation: 1 < Q(a, t) < 2')
if not (gcd(B + 1, D) == 43 and gcd(B - 1, M) == 31):
    raise RuntimeError('Failed obligation: gcd(B + 1, D) == 43 and gcd(B - 1, M) == 31')
print('exact rejection (14271,22619,35): F > 2^59; Omega < 26')
H, t, a = (38, 15601, 24727)
B = 1 << H
if not gcd(B - 1, pow(2, a, B - 1) + pow(3, t, B - 1)) == 1:
    raise RuntimeError('Failed obligation: gcd(B - 1, pow(2, a, B - 1) + pow(3, t, B - 1)) == 1')
print('exact rejection (15601,24727,38): difference gcd equals 1')
if not Q(2, 3) + Q(2, 81) > Q(69, 100):
    raise RuntimeError('Failed obligation: Q(2, 3) + Q(2, 81) > Q(69, 100)')
if not Q(2, 7) > Q(1, 4):
    raise RuntimeError('Failed obligation: Q(2, 7) > Q(1, 4)')
t = 286
if not 4 ** (10 * t) * 69 ** 10 > 3 ** (10 * t) * 72000 ** 10 * t ** 133:
    raise RuntimeError('Failed obligation: 4 ** (10 * t) * 69 ** 10 > 3 ** (10 * t) * 72000 ** 10 * t ** 133')
if not Q(1, 4) > Q(133, 10 * t):
    raise RuntimeError('Failed obligation: Q(1, 4) > Q(133, 10 * t)')
survivors = []
for t in range(1, 286):
    a0 = (3 ** t).bit_length()
    for a in range(a0, a0 + 3):
        for H in range(1, a - t + 1):
            if 2 * 3 ** t <= 1 << H + t:
                continue
            if (1 << t) * ((1 << a) - 3 ** t) < (1 << H) * 3 ** t:
                survivors.append((t, a, H))
if not survivors == [(1, 2, 1), (2, 4, 2), (3, 5, 1), (3, 5, 2), (5, 8, 1), (5, 8, 2), (5, 8, 3)]:
    raise RuntimeError('Failed obligation: survivors == [(1, 2, 1), (2, 4, 2), (3, 5, 1), (3, 5, 2), (5, 8, 1), (5, 8, 2), (5, 8, 3)]')
print('single-reversal exact cutoff and seven parameter survivors certified')

def odd_cycle(start, m, c):
    x, seen, exponents = (start, [], [])
    while x not in seen:
        seen.append(x)
        y = m * x + c
        v = (abs(y) & -abs(y)).bit_length() - 1
        exponents.append(v)
        x = y // (1 << v)
    if not x == start:
        raise RuntimeError('Failed obligation: x == start')
    return (seen, exponents)
for m, c, start in [(3, -1, 5), (3, -1, 17), (3, 1, -1), (3, 1, -5), (3, 1, -17), (5, 1, 13), (5, 1, 17)]:
    orbit, e = odd_cycle(start, m, c)
    K, A = (len(e), sum(e))
    if not (K % 2 or A % 2):
        raise RuntimeError('Failed obligation: K % 2 or A % 2')
    w = e * 4
    t = len(w) // 2
    a = sum(w) // 2
    if not all((sum((w + w)[i:i + t]) - a == 0 for i in range(len(w)))):
        raise RuntimeError('Failed obligation: all((sum((w + w)[i:i + t]) - a == 0 for i in range(len(w))))')
    print('control', m, c, start, 'K,A', (K, A), 'repeated half-height=0')
x, y, H = (213, 35, 3)
B = 1 << H
C = B * B - 1
if not ((3 * x + 1) // 128 == 5 and (3 * y + 1) // 2 == 53):
    raise RuntimeError('Failed obligation: (3 * x + 1) // 128 == 5 and (3 * y + 1) // 2 == 53')
if not (x - B * y == -67 and -(3 * -67 - (B - 1)) // 16 == 13):
    raise RuntimeError('Failed obligation: x - B * y == -67 and -(3 * -67 - (B - 1)) // 16 == 13')
if not ((x - y) % 9 != 0 and (53 - 5) % 9 != 0):
    raise RuntimeError('Failed obligation: (x - y) % 9 != 0 and (53 - 5) % 9 != 0')
print('local pair: large output 13; global difference divisibility by 9 fails')
xs, e = odd_cycle(133, 3, 59)
if not e == [1, 1, 1, 1, 1, 5]:
    raise RuntimeError('Failed obligation: e == [1, 1, 1, 1, 1, 5]')
if not xs == [133, 229, 373, 589, 913, 1399]:
    raise RuntimeError('Failed obligation: xs == [133, 229, 373, 589, 913, 1399]')
if not all((abs(sum((e + e)[i:i + 3]) - 5) == 2 for i in range(6))):
    raise RuntimeError('Failed obligation: all((abs(sum((e + e)[i:i + 3]) - 5) == 2 for i in range(6)))')
if not all(((xs[i] - xs[(i + 3) % 6]) % 3 == 0 for i in range(6))):
    raise RuntimeError('Failed obligation: all(((xs[i] - xs[(i + 3) % 6]) % 3 == 0 for i in range(6)))')
print('forcing-59: exact structured cycle retained; F=3')
