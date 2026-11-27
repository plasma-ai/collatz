"""Borrow clock across four-blocks using their additional ordinary 2-lattice."""
from support import need
from fractions import Fraction as F
from functools import lru_cache
from arithmetic import rho

def valuation(c):
    return (c.numerator & -c.numerator).bit_length() - 1 - (c.denominator.bit_length() - 1)

@lru_cache(None)
def local(l):
    r = l - 4
    n, b = (25 + r, 40 + r)
    a = 3 ** r - 2 ** r
    mod = 2 ** (b + 128)
    V = -a * pow(3 ** n, -1, mod) % mod
    V += mod * ((231 - V) * pow(mod, -1, 251) % 251)
    if V == 0:
        V = mod * 251
    VV = (3 ** n * V + a) // 2 ** b
    need(3 ** n * V + a == 2 ** b * VV and VV % 2 ** 128 == 0, '3 ** n * V + a == 2 ** b * VV and VV % 2 ** 128 == 0')
    need(V % 251 == VV % 251 == 231, 'V % 251 == VV % 251 == 231')
    return (n, b, a, V, VV)

def transfer(l, K, Y):
    v = valuation(K)
    if v + (40 if l == 4 else 0) < 1:
        return None
    n, b, a, V, VV = local(l)
    cur = (K * V + Y) / 251
    need(cur.denominator == 1 and cur > 0 and (cur.numerator % 2 == 1), 'cur.denominator == 1 and cur > 0 and (cur.numerator % 2 == 1)')
    cur = int(cur)
    word = []
    clock = 0
    for i in range(n):
        z = 3 * cur + 1
        e = (z & -z).bit_length() - 1
        clock += e
        if clock > b + v + 39:
            return None
        cur = z >> e
        word.append(e)
    KK = K * F(2 ** max(b - clock, 0), 2 ** max(clock - b, 0))
    YY = 251 * cur - KK * VV
    need(YY.denominator == 1 and YY.numerator % 2 == 1, 'YY.denominator == 1 and YY.numerator % 2 == 1')
    need(251 * rho(word) == K * a + 2 ** clock * YY - 3 ** n * Y, '251 * rho(word) == K * a + 2 ** clock * YY - 3 ** n * Y')
    return ((KK, int(YY)), tuple(word))
