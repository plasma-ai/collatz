"""Exact DVR invariant factors of the weighted four-mode matrix.

All arithmetic is modulo 3^P. Least-valuation pivots are integral row/column
operations, so every pivot below P is an exact Smith valuation. In particular
P=L+1 decides whether (3^-L B)^-1 is integral without rational inversion.
"""
import argparse
import json
import math
import time
from pathlib import Path
from flint import fmpz
HERE = Path(__file__).resolve().parent

def smith_values_unscaled(matrix, precision):
    modulus = fmpz(3) ** precision
    powers = [fmpz(1)]
    for _ in range(precision):
        powers.append(powers[-1] * 3)

    def val(x, floor):
        if not x:
            return precision
        if x % powers[floor + 1]:
            return floor
        lo, hi = (floor + 1, min(precision, floor + 2))
        while hi < precision and x % powers[hi] == 0:
            lo, hi = (hi, min(precision, floor + 2 * (hi - floor)))
        while hi - lo > 1:
            mid = (hi + lo) // 2
            if x % powers[mid]:
                hi = mid
            else:
                lo = mid
        return lo
    a = [[fmpz(x) % modulus for x in row] for row in matrix]
    n = len(a)
    pivots = []
    floor = 0
    for k in range(n):
        best = precision
        pi = pj = k
        for i in range(k, n):
            for j in range(k, n):
                v = val(a[i][j], floor)
                if v < best:
                    best, pi, pj = (v, i, j)
                if best == floor:
                    break
            if best == floor:
                break
        if best == precision:
            return (pivots, False)
        a[k], a[pi] = (a[pi], a[k])
        if pj != k:
            for row in a:
                row[k], row[pj] = (row[pj], row[k])
        unit = a[k][k] // powers[best]
        inverse = fmpz(pow(int(unit), -1, int(modulus)))
        for i in range(k + 1, n):
            c = a[i][k] // powers[best] * inverse % modulus
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] - c * a[k][j]) % modulus
        pivots.append(best)
        floor = best
    return (pivots, True)

def smith_values(matrix, precision):
    """Remove the common pivot power at each step to shrink exact arithmetic."""
    powers = [fmpz(1)]
    for _ in range(precision):
        powers.append(powers[-1] * 3)
    modulus = powers[precision]
    a = [[fmpz(x) % modulus for x in row] for row in matrix]
    pivots = []
    offset = 0
    n = len(a)

    def val(x):
        if not x:
            return precision - offset
        if x % 3:
            return 0
        lo, hi = (1, min(2, precision - offset))
        while hi < precision - offset and x % powers[hi] == 0:
            lo, hi = (hi, min(2 * hi, precision - offset))
        while hi - lo > 1:
            mid = (hi + lo) // 2
            if x % powers[mid]:
                hi = mid
            else:
                lo = mid
        return lo
    for k in range(n):
        best = precision - offset
        pi = pj = k
        for i in range(k, n):
            for j in range(k, n):
                v = val(a[i][j])
                if v < best:
                    best, pi, pj = (v, i, j)
                if not best:
                    break
            if not best:
                break
        if best == precision - offset:
            return (pivots, False)
        if best:
            for i in range(k, n):
                for j in range(k, n):
                    a[i][j] //= powers[best]
            offset += best
            modulus = powers[precision - offset]
        a[k], a[pi] = (a[pi], a[k])
        if pj != k:
            for row in a:
                row[k], row[pj] = (row[pj], row[k])
        inverse = fmpz(pow(int(a[k][k]), -1, int(modulus)))
        for i in range(k + 1, n):
            c = a[i][k] * inverse % modulus
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] - c * a[k][j]) % modulus
        pivots.append(offset)
    return (pivots, True)

def matrix(d, b, precision):
    q = fmpz(3) ** precision

    def fraction(num, den):
        return fmpz(num) * fmpz(pow(den, -1, int(q))) % q
    u = fraction(3 ** 6, 2 ** 10)
    v = fraction(3 ** 16, 2 ** 20)
    D = fraction(-17 * 3 ** 13, 7 * 2 ** 23)
    t = fraction(3 ** 14, 2 ** 24)
    theta = fraction(-17 * 3 ** 10, 7 * 2 ** 18)
    uk, vk = (pow(u, b, q), pow(v, b, q))
    h = []
    for k in range(b, b + 2 * d - 1):
        w = 3 - (k - 1).bit_count() % 2
        h.append((1 + D * uk + t * vk * w * (1 + theta * uk)) % q)
        uk, vk = (uk * u % q, vk * v % q)
    powers = [pow(fmpz(3), 22 * k, q) for k in range(2 * d - 1)]
    return [[h[i + j] * powers[2 * d - 2 - i - j] % q for j in range(d)] for i in range(d)]

def run(d, b, extra=1):
    L = 22 * b + 24 + 44 * (d - 1)
    p = L + extra
    pivots, complete = smith_values(matrix(d, b, p), p)
    return dict(d=d, b=b, L=L, precision=p, pivots=pivots, complete=complete, defect=pivots[-1] - L if complete else None, integral_inverse=complete and pivots[-1] <= L)
