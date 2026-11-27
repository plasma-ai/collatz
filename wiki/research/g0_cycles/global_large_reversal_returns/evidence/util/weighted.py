"""Weighted cancellation and the denominator cost of unequal numerators."""
from fractions import Fraction as F
from math import gcd
from random import Random
import json
from pathlib import Path
import sys
from words import rho
from rotation import homogeneous

def weighted(ns, As, Rs, H):
    if not len(set(ns)) == 1:
        raise AssertionError('len(set(ns)) == 1')
    n = ns[0]
    k = len(As)
    m = min(As)
    N = 3 ** n
    q = 2 ** m
    bs = [a - m for a in As]
    ratios = [F(2 ** bs[i] * Rs[(i + 1) % k], Rs[i]) for i in range(k)]
    j = min(range(k), key=lambda i: ratios[i])
    u = ratios[j]
    s = u.numerator
    t = u.denominator
    bs = bs[j:] + bs[:j]
    Rs = Rs[j:] + Rs[:j]
    E = 0
    coeff = []
    for b, R in zip(bs, Rs):
        coeff.append(2 ** E * R)
        E += b
    Fc = [t * coeff[i] - s * coeff[i - 1] for i in range(1, k)]
    Fc.append(t * Rs[0] * 2 ** E - s * coeff[-1])
    if not (Fc[0] == 0 and all((c >= 0 for c in Fc))):
        raise AssertionError('Fc[0] == 0 and all((c >= 0 for c in Fc))')
    while len(Fc) > 1 and Fc[0] == 0:
        Fc.pop(0)
    D = q ** k * 2 ** E - N ** k
    if D <= 0 or not any(Fc):
        return None
    P = homogeneous(coeff, N, q)
    C = homogeneous(Fc, N, q)
    if not (t * N - s * q) * P == q ** (k - len(Fc) + 1) * C - t * Rs[0] * D:
        raise AssertionError('(t * N - s * q) * P == q ** (k - len(Fc) + 1) * C - t * Rs[0] * D')
    if not C % gcd(D, P) == 0:
        raise AssertionError('C % gcd(D, P) == 0')
    if F(N, q) <= u:
        if not C * q ** 2 <= t * Rs[0] * D:
            raise AssertionError('C * q ** 2 <= t * Rs[0] * D')
    return dict(H=H, n=n, k=k, m=m, u=str(u), x_le_u=F(N, q) <= u, weight_cost=t * Rs[0], size_test=q * q > (2 ** H + 1) * t * Rs[0], C_bits=C.bit_length(), gcd_DP=gcd(D, P), gcd_DC=gcd(D, C), exact_excluded=D // gcd(D, C) > 2 ** H + 1)

def main():
    rng = Random(2061)
    count = 0
    for H in [1, 2, 3, 5, 11]:
        for n in [3, 5, 8, 13]:
            for k in [3, 5, 7]:
                prefixes = [[rng.randrange(1, 4) for _ in range(n - 1)] for _ in range(k)]
                As = [sum(w) + H + 1 + rng.randrange(3) for w in prefixes]
                Rs = [rho(w + [H + 1]) for w in prefixes]
                row = weighted([n] * k, As, Rs, H)
                count += row is not None
    print(json.dumps(dict(weighted_identity_checks=count)))
    rows = []
    for H in [3, 5, 11, 21, 37]:
        n = 4 * H
        m = (3 ** n).bit_length() + 1
        js = [n // 3, n // 3 + 1, n // 3 + 2]
        words = []
        for j in js:
            w = [1] * (n - 1)
            w[j] = 2
            words.append(w)
        Rs = [rho(w + [m - sum(w)]) for w in words]
        row = weighted([n] * 3, [m] * 3, Rs, H)
        if not (row is not None and row['x_le_u']):
            raise AssertionError("row is not None and row['x_le_u']")
        if not m >= n + H + 1:
            raise AssertionError('m >= n + H + 1')
        rows.append(row)
    print(json.dumps(dict(unequal_prefix_family=rows)))
if __name__ == '__main__':
    main()
