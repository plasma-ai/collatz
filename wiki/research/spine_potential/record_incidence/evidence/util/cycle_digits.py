from support import require
"""Exact periodic p-adic block means at affine cycle centers.

The centers themselves are negative rationals.  Their finite congruence
shadows have positive integer realizations.  These data test numeral ranks,
not the existence of an infinite positive path.
"""
from fractions import Fraction
import itertools

def affine(w):
    a, b, d = (1, 0, 1)
    for ch in w:
        if ch == 'A':
            a, b, d = (3 * a, 3 * b, 2 * d)
        else:
            a, b, d = (9 * a, 9 * b + d, 8 * d)
    return (a, b, d)

def periodic_digits(x, p):
    a, q = (x.numerator, x.denominator)
    inv = pow(q, -1, p)
    seen, ds = ({}, [])
    while a not in seen:
        seen[a] = len(ds)
        digit = a * inv % p
        ds.append(str(digit))
        a = (a - q * digit) // p
    return ''.join(ds[seen[a]:])

def means(x, p, b):
    w = periodic_digits(x, p)
    wrapped = (w * ((b + len(w) - 1) // len(w) + 1))[:len(w) + b - 1]
    out = {}
    for ell in range(1, b + 1):
        counts = {''.join(v): 0 for v in itertools.product(map(str, range(p)), repeat=ell)}
        for i in range(len(w)):
            counts[wrapped[i:i + ell][::-1]] += 1
        out.update({v: Fraction(n, len(w)) for v, n in counts.items()})
    return (out, len(w))

def cycles(b, mmax):
    out = []
    cache = {}
    for m in range(1, mmax + 1):
        for letters in itertools.product('AB', repeat=m):
            w = ''.join(letters)
            a, bb, d = affine(w)
            center = Fraction(-bb, a - d)
            row = {'word': w, 'm': m, 'L': m + 2 * w.count('B'), 'r': m + w.count('B'), 'center': str(center), 'sigma': {}, 'period_lengths': {}}
            for e in (0, 1):
                for p in (2, 3):
                    key = (center + e, p)
                    if key not in cache:
                        cache[key] = means(center + e, p, b)
                    mm, length = cache[key]
                    row['sigma'][e, p] = mm
                    row['period_lengths'][e, p] = length
            out.append(row)
    return out
