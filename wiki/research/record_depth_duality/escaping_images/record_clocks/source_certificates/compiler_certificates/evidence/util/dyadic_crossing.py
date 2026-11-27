"""Exact finite test for an endpoint certificate beating an integer G.

Native inverse steps strictly lower the denominator exponent of a nonintegral
dyadic rational. Once integral and positive they cannot fall below 1. Retain
the full-cylinder odd budget H <= ht, which is not implied by a single test
at g=G. A returned literal word gives the same-source floor witness.
"""

from fractions import Fraction as F
from functools import cache


@cache
def cross(N, k, H):
    if N < 2**k:
        return (F(N, 2**k), '')
    if k == 0 or H == 0:
        return None
    if N % 2 == 0:
        return cross(N // 2, k - 1, H)
    h = min(k, H)
    if F(N, 2**k) >= 2 * F(3, 2) ** h - 1:
        return None
    numerator = N - 2 ** (k - 1)
    if numerator % 3 == 0:
        odd = cross(numerator // 3, k - 1, H - 1)
        if odd is not None:
            return (odd[0], odd[1] + '1')
    even = cross(N, k - 1, H)
    if even is not None:
        return (even[0], even[1] + '0')
    return None


def check(bits, G=0, h=5, b=7, d=106, A=17, C=12):
    t = len(bits)
    p = 3**h
    q = 2**b
    carry = 0
    for i, e in enumerate(bits):
        carry = p * carry + (d + e) * q**i
    slope = F(A * p**t, q**t)
    intercept = F(A * carry, q**t) + C
    Y = slope * G + intercept
    if not Y > 0:
        raise ArithmeticError('Certificate obligation failed: Y > 0')
    out = cross(Y.numerator, Y.denominator.bit_length() - 1, h * t)
    if out is None:
        return None
    z, w = out
    n = len(w)
    H = w.count('1')
    if not (H <= h * t and z < 1):
        raise ArithmeticError('Certificate obligation failed: H <= h * t and z < 1')
    u = slope * F(2**n, 3**H)
    c = z - u * G
    residue = -carry * pow(p**t, -1, q**t) % q**t or q**t
    for lift in (0, 1):
        g = residue + lift * q**t
        x = u * g + c
        if not (x.denominator == 1 and x > 0):
            raise ArithmeticError(
                'Certificate obligation failed: x.denominator == 1 and x > 0'
            )
        for bit in w:
            if not x % 2 == int(bit):
                raise ArithmeticError(
                    'Certificate obligation failed: x % 2 == int(bit)'
                )
            x = (3 * x + 1) / 2 if bit == '1' else x / 2
        if not x == slope * g + intercept:
            raise ArithmeticError(
                'Certificate obligation failed: x == slope * g + intercept'
            )
    floor = (1 - c) / u
    if not floor > G:
        raise ArithmeticError('Certificate obligation failed: floor > G')
    return dict(
        bits=''.join(map(str, bits)),
        Y=str(Y),
        ancestor=str(z),
        word=w,
        u=str(u),
        c=str(c),
        floor=str(floor),
        H=H,
        n=n,
    )
