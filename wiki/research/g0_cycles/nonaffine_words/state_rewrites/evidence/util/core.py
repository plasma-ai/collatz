from fractions import Fraction
from itertools import combinations
from math import gcd

def carry(w, m=3):
    c, b = (0, 1)
    for e in w:
        c = m * c + b
        b <<= e
    return c

def det(w, m=3):
    return (1 << sum(w)) - m ** len(w)

def words(k, a):
    for cuts in combinations(range(1, a), k - 1):
        s = (0,) + cuts + (a,)
        yield tuple((s[i + 1] - s[i] for i in range(k)))

def decode(c, k, a, m=3):
    s = []
    for i in range(k):
        if c <= 0:
            return None
        z = (c & -c).bit_length() - 1
        if z >= a or (i == 0 and z != 0) or (i > 0 and z <= s[-1]):
            return None
        s.append(z)
        c -= m ** (k - 1 - i) << z
    if c:
        return None
    return tuple((s[i + 1] - s[i] for i in range(k - 1))) + (a - s[-1],)

def period(w):
    return next((i for i in range(1, len(w) + 1) if len(w) % i == 0 and w == w[:i] * (len(w) // i)))

def phases(w, d=1, m=3):
    x = Fraction(d * carry(w, m), det(w, m))
    xs = []
    for e in w:
        if not (x.numerator % 2 and x.denominator % 2):
            raise ValueError('x.numerator % 2 and x.denominator % 2')
        xs.append(x)
        x = (m * x + d) / (1 << e)
    if not x == xs[0]:
        raise ValueError('x == xs[0]')
    return xs

def native(w, m=3):
    return abs(det(w, m)) // gcd(det(w, m), carry(w, m))

def odd_step(x, d=1, m=3):
    y = m * x + d
    if not y:
        raise ValueError('y')
    n = y.numerator
    e = (abs(n) & -abs(n)).bit_length() - 1
    return (y / (1 << e), e)

def iterate(x, n, d=1, m=3):
    w = []
    for _ in range(n):
        x, e = odd_step(x, d, m)
        w.append(e)
    return (x, tuple(w))
