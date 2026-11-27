"""Exact compact affine companion states and finite native words."""
from fractions import Fraction as F

def p3(e):
    return F(3) ** e

def compact(e, d):
    z = d * 3 ** max(-e, 0)
    if not z.denominator == 1:
        raise ArithmeticError('z.denominator == 1')
    return (e, int(z))

def expand(s):
    e, a = s
    return (e, F(a, 3 ** max(-e, 0)))

def step(s, p):
    e, a = s
    if not a & 1:
        if not p:
            return (e, a // 2)
        if e >= 0:
            return (e, (3 * a + 1 - 3 ** e) // 2)
        return (e, (3 * a + 3 ** (-e) - 1) // 2)
    if p:
        if e >= 1:
            return (e - 1, (a - 3 ** (e - 1)) // 2)
        return (e - 1, (3 * a - 1) // 2)
    if e >= 0:
        return (e + 1, (3 * a + 1) // 2)
    return (e + 1, (a + 3 ** (-e - 1)) // 2)

def profile_step(prof, p):
    return tuple((step(s, p) for s in prof))

def T(x):
    return (3 * x + 1) / 2 if x.numerator & 1 else x / 2

def ti(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2

def word_map(word):
    a, c, h = (1, 0, 1)
    for p in word:
        if p:
            a, c = (3 * a, 3 * c + h)
        h *= 2
    return (a, c, h)

def residue(word):
    r, a, c, h = (0, 1, 0, 1)
    for p in word:
        if not (a * r + c) % h == 0:
            raise ArithmeticError('(a * r + c) % h == 0')
        if (a * r + c) // h & 1 != p:
            r += h
        if p:
            a, c = (3 * a, 3 * c + h)
        h *= 2
    return (r, h)
ZERO = (0, 0)
RETURN_WORD = ('11110000' * 41)[:326] + '101' * 100 + '0000100000000'

def retained_profile(radius=639):
    out = {}
    for d in range(-radius, radius + 1):
        s = (d, 10 * 3 ** d - 1) if d >= 0 else (d, 10 - 3 ** (-d))
        for ch in RETURN_WORD:
            s = step(s, int(ch))
            if not s != ZERO:
                raise ArithmeticError('s != ZERO')
        out[d] = s
    return out

def rank(x):
    if x <= 0:
        raise ValueError('positive original required')
    while not x & 1:
        x //= 2
    z, s = (x + 1, 0)
    while not z % 3:
        z //= 3
        s += 1
    return z * 2 ** s

def v3(x):
    if x == 0:
        raise ValueError('nonzero valuation argument required')
    s = 0
    while x % 3 == 0:
        x //= 3
        s += 1
    return s
SW = '010110000010001'
CW = '010010111100100'
rho = rank
