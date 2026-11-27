"""Exact native-period clock ranges and ordinary minimum bounds.

These helpers check the three specified witnesses. They do not certify a
search census or any unspecified native word.
"""
from pathlib import Path
HERE = Path(__file__).resolve().parents[1] / 'assets'
import sys
import json
from pathlib import Path
from math import gcd, isqrt, prod
from fractions import Fraction

def carry(w):
    c, b = (0, 1)
    for e in w:
        c = 3 * c + b
        b <<= e
    return c

def bound(K):
    result, active = (2, None)
    for k in range(2, K):
        amin = (3 ** k).bit_length()

        def good(B):
            return (3 * B + 1) ** k < B ** k << amin
        if not good(result):
            lo, hi = (result, 2 * result)
            while not good(hi):
                hi *= 2
            while lo + 1 < hi:
                mid = (lo + hi) // 2
                if good(mid):
                    hi = mid
                else:
                    lo = mid
            result, active = (hi, (k, amin))
    for n in range(1, result, 2):
        x = n
        for j in range(100000):
            if x == 1:
                break
            z = 3 * x + 1
            x = z // (z & -z)
        else:
            raise ValueError(('unclosed ordinary orbit', n))
    return (result, active)

def no_short_shared_factor(q, K):
    checks = 0
    for k in range(2, K):
        amin = (3 ** k).bit_length()
        amax = k * (q + 3).bit_length() - 1
        v = pow(2, amin, q)
        target = pow(3, k, q)
        product = 1
        for a in range(amin, amax + 1):
            product = product * (v - target) % q
            v = v * 2 % q
            checks += 1
            if a % 512 == 0:
                if not gcd(product, q) == 1:
                    raise ValueError(('shared factor', k, a))
                product = 1
        if not gcd(product, q) == 1:
            raise ValueError(('shared factor', k, amax))
    return checks
