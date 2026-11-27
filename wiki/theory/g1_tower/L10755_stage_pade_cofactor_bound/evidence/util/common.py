"""Exact complete block sources and chart trajectories."""
from fractions import Fraction as F
from .guard import require
def vp(n, p):
    n = abs(n)
    if not n:
        return None
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v

def valuation(x, p=2):
    x = F(x)
    return None if not x else vp(x.numerator, p) - vp(x.denominator, p)

def tm_word(k):
    return [i.bit_count() % 2 for i in range(4 ** k)]

def pword(w, z, a):
    p, pi = (F(0), F(1))
    for t in w:
        p += pi * (16 * 2 ** t + a - 4)
        pi *= z * 2 ** t
    return (p, pi)

def blocks(kmax, star):
    ans = [(8, 3), (8, 3), (8, 2)]
    for k in range(1, kmax + 1):
        w = tm_word(k)
        bar = [1 - t for t in w]
        alt = bar[:]
        if star:
            alt[0], alt[1] = (alt[1], alt[0])
        ans += [(k + 8, 2 + t) for t in alt + alt + w]
    return ans

def prefix_bank(bs, a, eta):
    pi, bank = (F(1), F(0))
    for d, g in bs:
        bank -= eta * pi * F(2 ** d * (a + 4 * (2 ** g - 1)), a ** (d + 1))
        pi *= F(2 ** (d + g + 2), a ** (d + 1))
    return (bank, pi)

def orbit(y, a, eta, n):
    ys, word = ([y], [])
    for _ in range(n):
        odd = y.numerator % 2 == 0
        word.append(int(odd))
        y = a * y / 2 if odd else (y + eta) / 2
        ys.append(y)
    return (ys, word)

def affine(word, a, eta):
    m, A = (0, 0)
    for t, bit in enumerate(word):
        if bit:
            m += 1
            A *= a
        else:
            A += eta * 2 ** t
    return (m, A)
