"""Whole-order first test for an eight-block followed by a finite four-run.

The endpoint V is odd: this retains the actual end of that run, instead of
using an indefinitely divisible two-adic endpoint. No cyclic source census.
"""
from support import need
from fractions import Fraction as F
from arithmetic import rho
K = 33143374183477518

def macro(k, Y):
    n, b = (29 + 25 * k, 44 + 40 * k)
    P, T = (3 ** n, 65 * 3 ** (25 * k))
    mod = 2 ** (b + 1)
    V = (2 ** b - T) * pow(P, -1, mod) % mod
    V += mod * ((231 - V) * pow(mod, -1, 251) % 251)
    VV = (P * V + T) // 2 ** b
    need(P * V + T == 2 ** b * VV and VV % 2 == 1 and (V % 251 == VV % 251 == 231), 'P * V + T == 2 ** b * VV and VV % 2 == 1 and (V % 251 == VV % 251 == 231)')
    z = (K * V + Y) // 251
    need((K * V + Y) % 251 == 0 and z % 2 == 1, '(K * V + Y) % 251 == 0 and z % 2 == 1')
    word = []
    clock = 0
    for i in range(n):
        value = 3 * z + 1
        e = (value & -value).bit_length() - 1
        clock += e
        z = value >> e
        word.append(e)
    KK = K * F(2 ** max(b - clock, 0), 2 ** max(clock - b, 0))
    YY = 251 * z - KK * VV
    need(251 * rho(word) == K * T + 2 ** clock * YY - P * Y, '251 * rho(word) == K * T + 2 ** clock * YY - P * Y')
    return (clock - b, str(KK / K), str(YY))
