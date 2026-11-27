"""Literal checks of the parabolic-packet counterexample to the rational packet-closure claim.

For s,t>=0, W=o^t p^s has inverse P^s V^t. The latter pays when
3^t>2^t 4^s. Its complete guard is kappa(n)=s mod3^t, where
4^(-kappa(n))=-(3n+2). Checks use modular arithmetic, not 3-adic floats.
"""
from fractions import Fraction as F
import json

def S(n):
    return (3 * n + 1) // 2 if n % 2 else 3 * n // 4 if n % 4 == 0 else (n - 2) // 4

def center(s, modulus):
    lift = 3 * modulus
    return -(2 + pow(pow(4, s, lift), -1, lift)) // 3 % modulus

def least_t(s):
    t = 1
    while 3 ** t <= 2 ** t * 4 ** s:
        t += 1
    return t
rows = []
for s in range(0, 15):
    t = least_t(s)
    mod = 3 ** t
    n = center(s, mod)
    if n == 0:
        n += mod
    x = n
    for _ in range(s):
        x = 4 * x + 2
    for _ in range(t):
        if not x % 3 == 2:
            raise RuntimeError('mathematical check failed')
        x = (2 * x - 1) // 3
    if not 0 < x < n:
        raise RuntimeError('mathematical check failed')
    y = x
    for _ in range(t):
        if not y % 2 == 1:
            raise RuntimeError('mathematical check failed')
        y = S(y)
    for _ in range(s):
        if not y % 4 == 2:
            raise RuntimeError('mathematical check failed')
        y = S(y)
    if not y == n:
        raise RuntimeError('mathematical check failed')
    A = F(2 ** t * 4 ** s, 3 ** t)
    B = 2 * A / 3 + F(2, 3) ** t / 3 - 1
    if not (A < 1 and B < 0 and (A * n + B == x)):
        raise RuntimeError('mathematical check failed')
    rows.append(dict(s=s, t=t, n=n, m=x, A=str(A), B=str(B)))
for s in range(15):
    t = 4 * s + 1
    mod = 3 ** t
    n = center(s, mod)
    if n == 0:
        n += mod
    x = n
    for _ in range(s):
        x = 4 * x + 2
    for _ in range(t):
        if not x % 3 == 2:
            raise RuntimeError('mathematical check failed')
        x = (2 * x - 1) // 3
    if not 0 < x < n:
        raise RuntimeError('mathematical check failed')
    if not F(2 ** t * 4 ** s, 3 ** t) == F(2, 3) * F(64, 81) ** s < 1:
        raise RuntimeError('mathematical check failed')

def v3(n):
    k = 0
    while n and n % 3 == 0:
        k += 1
        n //= 3
    return k
for modulus_exp in range(1, 8):
    mod = 3 ** modulus_exp
    values = [center(s, mod) for s in range(mod)]
    if not len(set(values)) == mod:
        raise RuntimeError('mathematical check failed')
    for s in range(min(mod, 60)):
        for r in range(s):
            if not v3((values[s] - values[r]) % mod) == v3(s - r):
                raise RuntimeError('mathematical check failed')
for t in range(1, 21):
    low = (3 ** t - 1) // 2
    if not low >= t:
        raise RuntimeError('mathematical check failed')
    if not F(3, 2) ** t < 4 ** t:
        raise RuntimeError('mathematical check failed')
print(json.dumps({'literal_supplier_rows': rows, 'synchronized_macro_s_checked': list(range(15)), 'phi_permutation_checked_through_modulus': 3 ** 7, 'cantor_digit_inequality_checked_t': 20}, indent=2))
