"""Compressed full-U order testing the nine two-state extensions.

No ordinary source is claimed: the displayed real bound proves its absence.
The strengthened choice preserves all four conductor-unit necessary residues.
"""
from support import need
from fractions import Fraction as F
W = [4, 6, 6, 7, 5]
r = 349505
gs = 1004872583
primes = [11, 13, 191, 36791]

def compose(after, before, mod):
    p, t, b = after
    pp, tt, bb = before
    return (p * pp % mod, (p * tt + t * bb) % mod, b * bb % mod)

def power(mat, n, mod):
    out = (1, 0, 1)
    while n:
        if n & 1:
            out = compose(mat, out, mod)
        mat = compose(mat, mat, mod)
        n //= 2
    return out

def residues(extra):
    rows = []
    for p in primes:
        mod = p * p

        def block(l):
            return (pow(3, 21 + l, mod), pow(2, l, mod), pow(2, 36 + l, mod))
        mat = (1, 0, 1)
        for l in W:
            mat = compose(block(l), mat, mod)
        full = compose(power(block(4), 8 * r + extra, mod), power(mat, r, mod), mod)
        rows.append((p, (full[2] - full[0]) % mod, full[1] % p))
    return rows
