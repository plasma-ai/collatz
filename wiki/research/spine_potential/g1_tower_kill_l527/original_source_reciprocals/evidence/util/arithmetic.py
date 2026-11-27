"""Shared exact integer and rational arithmetic."""

from fractions import Fraction as F
from .checking import require

def val(n, p):
    n = abs(n)
    require(n, 'arithmetic.val: n')
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def outside(n, multiplier=3):
    n = abs(n)
    for p in (2, multiplier):
        while n % p == 0:
            n //= p
    return n


def egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def toll(word, multiplier=3):
    a, o = 0, 0
    for j, ch in enumerate(word):
        if ch == "E":
            a += 2**j
        else:
            require(ch == 'O', "arithmetic.toll: ch == 'O'")
            a *= multiplier
            o += 1
    return a, o


def minimize_one_parameter(base, step, weights):
    # Exact minimization of max_i |weights_i*(base_i+s*step_i)| over integers s.
    lines = [(sign * w * b, sign * w * z)
             for b, z, w in zip(base, step, weights) for sign in (-1, 1)]
    candidates = {0}
    for a, b in lines:
        for c, d in lines:
            if b != d:
                crossing = F(c - a, b - d)
                floor = crossing.numerator // crossing.denominator
                candidates.update((floor - 1, floor, floor + 1, floor + 2))
    def key(s):
        values = [b + s * z for b, z in zip(base, step)]
        return max(abs(w * v) for w, v in zip(weights, values)), sum(abs(v) for v in values), abs(s)
    chosen = min(candidates, key=key)
    return [b + chosen * z for b, z in zip(base, step)]
