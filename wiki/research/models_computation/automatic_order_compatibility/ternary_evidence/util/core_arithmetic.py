"""Exact literal-block cores and finite synthesis with their carry features.

The finite checks use exact Python integers; no solver is imported.
"""
from fractions import Fraction
from itertools import product
from math import gcd
import json
import sys
import time

def block(word, q=3, offset=1):
    a, b, c = (1, 1, 0)
    for bit in word:
        if bit:
            a, c = (q * a, q * c + offset * b)
        b *= 2
    return (a, b, c)

def iterate(n, word, q=3, offset=1):
    for bit in word:
        if n <= 1 or n % 2 != bit:
            return None
        n = (q * n + offset) // 2 if bit else n // 2
    return n

def valuation_core(x, q=3):
    if not x > 0:
        raise ValueError('Failed exact obligation: x > 0')
    b = 0
    while x % q == 0:
        x //= q
        b += 1
    return (b, x)

def features(n, centres):
    if n == 1:
        return [0] * (1 + 5 * len(centres))
    ans = [n]
    for a, c in centres:
        x = a * n + c
        b, u = valuation_core(x)
        r = 2 ** b * u
        ans.extend((u, x - u, r, x - r, b))
    return ans

def get_centres(depth):
    centres = {(1, 1), (1, 10), (11, 29), (11, 38)}
    for length in range(1, depth + 1):
        for word in product((0, 1), repeat=length):
            a, b, c = block(word)
            if a > b:
                g = gcd(a - b, c)
                centres.add(((a - b) // g, c // g))
    return sorted(centres)

def check_identities():
    count = 0
    for length in range(1, 9):
        for word in product((0, 1), repeat=length):
            a, b, c = block(word)
            r = -c * pow(a, -1, b) % b
            for t in (1, 2, 7):
                n = r + b * t
                y = iterate(n, word)
                if not y == (a * n + c) // b:
                    raise ValueError('Failed exact obligation: y == (a * n + c) // b')
                dx, dy = ((a - b) * n + c, (a - b) * y + c)
                if not b * dy == a * dx:
                    raise ValueError('Failed exact obligation: b * dy == a * dx')
                if dx:
                    _, u = valuation_core(abs(dx))
                    _, v = valuation_core(abs(dy))
                    if not u == b * v:
                        raise ValueError('Failed exact obligation: u == b * v')
                count += 1
    recharge = []
    for n in range(2, 10000):
        v, u = valuation_core(n + 1)
        r = 2 ** v * u
        y = (3 * n + 1) // 2 if n % 2 else n // 2
        vy, uy = valuation_core(y + 1)
        ry = 2 ** vy * uy
        if n % 2:
            if not r == ry:
                raise ValueError('Failed exact obligation: r == ry')
        else:
            if not (ry > r) == (v >= 2):
                raise ValueError('Failed exact obligation: (ry > r) == (v >= 2)')
            if not (ry == r) == (n == 2):
                raise ValueError('Failed exact obligation: (ry == r) == (n == 2)')
            if ry > r and len(recharge) < 8:
                recharge.append([n, y, r, ry, v])
    return {'block_checks': count, 'rho_edge_checks': 9998, 'first_recharges': recharge}
