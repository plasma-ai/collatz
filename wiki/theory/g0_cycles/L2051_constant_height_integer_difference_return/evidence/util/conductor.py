"""Check the strengthened normalization and compare the joint conductor divisor."""
from math import gcd
from fractions import Fraction as F
import random
from words import rho, build_word, coords, random_ch_word
rng = random.Random(2055)
count = 0
for _ in range(200):
    H = rng.randint(1, 16)
    k = rng.choice([1, 3, 5, 7])
    t = rng.randint(k, 40)
    al, J, _ = random_ch_word(t, H, k, rng)
    if 2 ** sum(al) <= 3 ** t:
        continue
    w, _ = build_word(al, J, H, 1)
    C, P = coords(w, H)
    B = 2 ** H
    g = gcd(P['D'], B + 1)
    p = gcd(P['M'], B - 1)
    Lold = P['b'] * (B + 1) // g
    Lstar = (B * B - 1) // (g * p)
    joint = (B * B - 1) // gcd(B * B - 1, P['D'] * P['M'])
    if not (Lstar % Lold == 0 and Lstar % joint == 0):
        raise ValueError('Required exact check failed: Lstar % Lold == 0 and Lstar % joint == 0')
    forcing = P['xs'][0].denominator
    if not all(((forcing * x).denominator == 1 for x in P['xs'])):
        raise ValueError("Required exact check failed: all(((forcing * x).denominator == 1 for x in P['xs']))")
    outs = sorted(((j + 1) % t for j in J))
    ns = []
    As = []
    Rs = []
    zs = []
    Ys = []
    for i, q in enumerate(outs):
        n = (outs[(i + 1) % k] - q) % t or t
        seg = [al[(q + j) % t] for j in range(n)]
        A = sum(seg)
        oddpart = forcing * (C[q]['X'] - C[q]['Y']) / 2 ** (A - H)
        zz = oddpart / Lstar
        if not (zz > 0 and zz.denominator == 1 and (gcd(zz.numerator, 6) == 1)):
            raise ValueError('Required exact check failed: zz > 0 and zz.denominator == 1 and (gcd(zz.numerator, 6) == 1)')
        ns.append(n)
        As.append(A)
        Rs.append(rho(seg))
        zs.append(zz)
        Ys.append(forcing * C[q]['Y'])
    for i in range(k):
        pr = (i - 1) % k
        nx = (i + 1) % k
        if not 2 ** (As[i] + As[nx]) * zs[nx] == 3 ** (ns[pr] + ns[i]) * zs[pr] + g * p * forcing * Rs[i]:
            raise ValueError('Required exact check failed: 2 ** (As[i] + As[nx]) * zs[nx] == 3 ** (ns[pr] + ns[i]) * zs[pr] + g * p * forcing * Rs[i]')
        if not Ys[i] == F(3 ** ns[pr] * zs[pr] + 2 ** (As[i] - H) * zs[i], g * p):
            raise ValueError('Required exact check failed: Ys[i] == F(3 ** ns[pr] * zs[pr] + 2 ** (As[i] - H) * zs[i], g * p)')
    count += 1
print('joint-normalization exact scaled-rational controls', count)
H = 31
B = 2 ** H
t = 11545611
a = 23091106
p = gcd(pow(2, a, B - 1) + pow(3, t, B - 1), B - 1)
g = gcd(pow(2, a, B + 1) - pow(3, t, B + 1), B + 1)
if not (p == B - 1 and g == 1):
    raise ValueError('Required exact check failed: p == B - 1 and g == 1')
print('H31 gcd factors', g, p, 'Lstar', B + 1)

if count != 197:
    raise ValueError("Incomplete conductor test domain")
