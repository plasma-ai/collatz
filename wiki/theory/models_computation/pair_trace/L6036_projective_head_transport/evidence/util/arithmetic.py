"""Literal affine words and full guarded inverse paths, using exact arithmetic."""
from fractions import Fraction as F

def step(x, a=3, b=1):
    return (a * x + b) // 2 if x & 1 else x // 2

def trace(n, length, a=3, b=1):
    xs, clocks, w = ([n], [F(1)], '')
    for _ in range(length):
        bit = xs[-1] & 1
        w += str(bit)
        clocks.append(clocks[-1] * F(a if bit else 1, 2))
        xs.append(step(xs[-1], a, b))
    return (xs, clocks, w)

def affine(w, a=3, b=1):
    p, c, d = (1, 0, 1)
    for bit in w:
        if bit == '1':
            p, c = (a * p, a * c + b * d)
        d *= 2
    return (p, c, d)

def inverse_profile(x, w, Y0=F(1), a=3, b=1):
    z, k, Y = (x, F(1), F(Y0))
    rows = [(z, k, Y)]
    for bit in w[::-1]:
        if bit == '1':
            if not (2 * z - b) % a == 0:
                raise AssertionError('(2 * z - b) % a == 0')
            z, k, Y = ((2 * z - b) // a, k * F(a, 2), (2 * Y + b) / a)
        else:
            z, k, Y = (2 * z, k / 2, 2 * Y)
        if not z > 0:
            raise AssertionError('z > 0')
        if not k * (z + Y) == x + Y0:
            raise AssertionError('k * (z + Y) == x + Y0')
        rows.append((z, k, Y))
    p, c, d = affine(w, a, b)
    if not d * x - c == p * z:
        raise AssertionError('d * x - c == p * z')
    if not trace(z, len(w), a, b)[2] == w:
        raise AssertionError('trace(z, len(w), a, b)[2] == w')
    return rows
