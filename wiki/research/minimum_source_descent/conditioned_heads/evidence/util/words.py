"""Exact parity words and affine carries."""
from fractions import Fraction as Fr
from itertools import product
from functools import lru_cache
A, B = ('110', '101')

def info(w):
    """(N, O, C): T^N(x) = (3^O x + C)/2^N along word w (letters '1' odd)."""
    c = o = 0
    for j, b in enumerate(w):
        if b == '1':
            c = 3 * c + 2 ** j
            o += 1
    return (len(w), o, c)

def E(w):
    """z = x+5 deposit: z -> (3^O z + E)/2^N."""
    N, O, C = info(w)
    return C + 5 * (2 ** N - 3 ** O)

def D1(w):
    """y = x+1 deposit: y -> (3^O y + D)/2^N."""
    N, O, C = info(w)
    return C - 3 ** O + 2 ** N

def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2

def word_of(x, n):
    s = []
    for _ in range(n):
        s.append('1' if x % 2 else '0')
        x = T(x)
    return ''.join(s)

def follow(x, w):
    """Apply T along w, asserting literal parities."""
    for b in w:
        if not x % 2 == int(b):
            raise ValueError((x, w))
        x = T(x)
    return x

def source(w):
    """Least positive integer whose T-itinerary starts with w."""
    N, O, C = info(w)
    r = -C * pow(3, -O, 2 ** N) % 2 ** N
    return r or 2 ** N

def sources(w, count, start=0):
    N = len(w)
    r = source(w)
    return [r + (start + i) * 2 ** N for i in range(count)]

@lru_cache(None)
def carries(N, O):
    """dict carry -> word for all words of length N with O odd letters."""
    out = {}
    for pos in __import__('itertools').combinations(range(N), O):
        w = ['0'] * N
        for p in pos:
            w[p] = '1'
        w = ''.join(w)
        out[info(w)[2]] = w
    return out

def is_carry(c, N, O):
    if isinstance(c, Fr):
        if c.denominator != 1:
            return None
        c = c.numerator
    return carries(N, O).get(c)
import gmpy2
from gmpy2 import mpz

def cylinder_residue(bits):
    """n mod 2^s whose first s shortcut steps have parity word bits."""
    s = len(bits)
    o = 0
    c = mpz(0)
    for i, b in enumerate(bits):
        if b == '1':
            c = 3 * c + (mpz(1) << i)
            o += 1
    mod = mpz(1) << s
    return -c * gmpy2.invert(mpz(3) ** o, mod) % mod
