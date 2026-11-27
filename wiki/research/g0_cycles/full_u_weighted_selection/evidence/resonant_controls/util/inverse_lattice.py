"""Use the ordinary inverse 3-lattice in affine half targets.

V=(251*N-16)/(16*3**25) is an integer when every l>=4. For r=l-4:
2**(40+r)*V' = 3**(25+r)*V + 3**r-2**r.
Every V has residue -3**(-25) modulo 251. The target (K*V+Y)/251
is an odd integer for positive even K in one residue class and odd
Y=171 mod 251. Anchor Y's 27781,29287 retain the four-block swap.
"""
from support import need
from functools import lru_cache
from collections import deque
from arithmetic import rho, decode
V0 = -pow(3, -25, 251) % 251
K0 = next((k for k in range(2, 503, 2) if (k * V0 + 171) % 251 == 0))

@lru_cache(None)
def local(l):
    r = l - 4
    n, b = (25 + r, 40 + r)
    a = 3 ** r - 2 ** r
    mod = 2 ** b
    V = -a * pow(3 ** n, -1, mod) % mod
    V += mod * ((V0 - V) * pow(mod, -1, 251) % 251)
    if V == 0:
        V += mod * 251
    VV = (3 ** n * V + a) // mod
    need(3 ** n * V + a == mod * VV and V % 251 == VV % 251 == V0, '3 ** n * V + a == mod * VV and V % 251 == VV % 251 == V0')
    return (n, b, a, V, VV)

def transfer(l, K, Y):
    n, b, a, V, VV = local(l)
    need(K > 0 and K % 2 == 0 and ((K * V0 + Y) % 251 == 0) and (Y % 2 == 1), 'K > 0 and K % 2 == 0 and ((K * V0 + Y) % 251 == 0) and (Y % 2 == 1)')
    cur = (K * V + Y) // 251
    need((K * V + Y) % 251 == 0 and cur > 0 and (cur % 2 == 1), '(K * V + Y) % 251 == 0 and cur > 0 and (cur % 2 == 1)')
    word = []
    clock = 0
    for i in range(n):
        val = 3 * cur + 1
        e = (val & -val).bit_length() - 1
        clock += e
        if clock > b:
            return None
        cur = val >> e
        word.append(e)
    if clock != b:
        return None
    YY = 251 * cur - K * VV
    need(YY % 2 == 1 and YY % 251 == 171, 'YY % 2 == 1 and YY % 251 == 171')
    need(251 * rho(word) == K * a + 2 ** b * YY - 3 ** n * Y, '251 * rho(word) == K * a + 2 ** b * YY - 3 ** n * Y')
    return (YY, tuple(word))
