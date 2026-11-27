"""Compute the exact offset transition on a locally admitted ordinary block.

The local class has n=X/848, v2(n)=l, and 16|n_next. Changes to its
representative alter the target start by a multiple of 2**(b+1), so whether
the prescribed number of odd steps consumes exactly b divisions is fixed.
"""
from support import need
from fractions import Fraction as F
from arithmetic import GSTAR, rho

def transfer(l, k, delta):
    a, b = (21 + l, 36 + l)
    m = 2 ** (b + 4)
    n = -2 ** l * GSTAR * pow(3 ** a, -1, m) % m
    need(n > 0, 'n > 0')
    nn = (3 ** a * n + 2 ** l * GSTAR) // 2 ** b
    need(3 ** a * n + 2 ** l * GSTAR == 2 ** b * nn and nn % 16 == 0, '3 ** a * n + 2 ** l * GSTAR == 2 ** b * nn and nn % 16 == 0')
    slope = F(171 + 251 * k, 16)
    cur = slope * n + delta - 1
    need(cur.denominator == 1 and cur.numerator % 2 == 1, 'cur.denominator == 1 and cur.numerator % 2 == 1')
    cur = int(cur)
    need(cur > 0, 'cur > 0')
    word = []
    for i in range(a):
        v = 3 * cur + 1
        e = (v & -v).bit_length() - 1
        word.append(e)
        cur = v >> e
        if sum(word) > b:
            return None
    if sum(word) != b:
        return None
    dn = cur + 1 - slope * nn
    need(dn.denominator == 1 and dn.numerator % 2 == 0, 'dn.denominator == 1 and dn.numerator % 2 == 0')
    need(rho(word) == slope * 2 ** l * GSTAR + 2 ** b * (dn - 1) - 3 ** a * (delta - 1), 'rho(word) == slope * 2 ** l * GSTAR + 2 ** b * (dn - 1) - 3 ** a * (delta - 1)')
    return (int(dn), word)
