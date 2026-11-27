"""Exact affine targets with a varying dyadic slope and unchanged odd count.

All source boundaries here have 16|N. A state c,d means z=c*N+d-1,
where c>0 has dyadic denominator at most eight and d is even. If the
target consumes s divisions on a block (n,b), its next slope is
c'=c*2**(b-s). Keeping the state lattice makes the transition valid for
every ordinary source boundary; a periodic slope pays the total clock.
"""
from support import need
from fractions import Fraction as F
from collections import deque
from functools import lru_cache
from arithmetic import GSTAR, rho

@lru_cache(None)
def source(l):
    n, b = (21 + l, 36 + l)
    mod = 2 ** (b + 32)
    N = -2 ** l * GSTAR * pow(3 ** n, -1, mod) % mod
    NN = (3 ** n * N + 2 ** l * GSTAR) // 2 ** b
    need((3 ** n * N + 2 ** l * GSTAR) % 2 ** b == 0 and NN % 2 ** 32 == 0, '(3 ** n * N + 2 ** l * GSTAR) % 2 ** b == 0 and NN % 2 ** 32 == 0')
    return (n, b, N, NN)

def transition(l, c, d, maxden=3):
    n, b, N, NN = source(l)
    need(c > 0 and 2 ** maxden % c.denominator == 0 and (d % 2 == 0), 'c > 0 and 2 ** maxden % c.denominator == 0 and (d % 2 == 0)')
    if (c * 2 ** l).denominator != 1 or int(c * 2 ** l) % 2:
        return None
    cur = c * N + d - 1
    need(cur.denominator == 1 and cur.numerator % 2 == 1 and (cur > 0), 'cur.denominator == 1 and cur.numerator % 2 == 1 and (cur > 0)')
    cur = int(cur)
    word = []
    clock = 0
    v = (c.numerator & -c.numerator).bit_length() - 1 - (c.denominator.bit_length() - 1)
    for i in range(n):
        val = 3 * cur + 1
        e = (val & -val).bit_length() - 1
        clock += e
        if clock > b + maxden + v:
            return None
        word.append(e)
        cur = val >> e
    cc = c * F(2 ** max(b - clock, 0), 2 ** max(clock - b, 0))
    dd = cur + 1 - cc * NN
    need(2 ** maxden % cc.denominator == 0 and dd.denominator == 1 and (dd.numerator % 2 == 0), '2 ** maxden % cc.denominator == 0 and dd.denominator == 1 and (dd.numerator % 2 == 0)')
    dd = int(dd)
    need(rho(word) == c * 2 ** l * GSTAR + 2 ** clock * (dd - 1) - 3 ** n * (d - 1), 'rho(word) == c * 2 ** l * GSTAR + 2 ** clock * (dd - 1) - 3 ** n * (d - 1)')
    return ((cc, dd), tuple(word))

def anchor(k):
    return (F(171 + 251 * k, 16), (111 - k, 117 - k))
