"""Finite native affine traces for heads (n-c)/2, odd c<512."""
from fractions import Fraction as F
from .bank import need
from .halved import CYCLES, native, factors, N0

def scan(c, cap=2000):
    a = F(2 ** 35, 3 ** 23)
    b = (F(17 * 2 ** 30, 3 ** 23) - 5 - c) / 2
    word = ''
    while b not in sum(CYCLES, []):
        if len(word) == cap:
            return dict(c=c, open_germ=True, steps=cap)
        need('b.denominator % 2', b.denominator % 2)
        bit = b.numerator % 2
        word += str(bit)
        a = a * F(3 if bit else 1, 2)
        b = native(b)
    cyc = next((cyc for cyc in CYCLES if b in cyc))
    delta, h = factors(a)
    M = N0 + delta
    phase = cyc.index(b)
    rotated = cyc[phase:] + cyc[:phase]
    full, rem = divmod(M, len(cyc))
    B = h + full * sum((x % 2 for x in rotated)) + sum((x % 2 for x in rotated[:rem]))
    row = dict(c=c, steps=len(word), germ=int(b), a=str(a), cycle=cyc, terminal_c=-rotated[rem], B0=B, clock_minus_N=len(word) + delta, prefix=word)
    need("row['clock_minus_N'] == 35", row['clock_minus_N'] == 35)
    if len(cyc) == 3:
        row['d'] = B - (2 * N0 // 3 + 2)
    return row
