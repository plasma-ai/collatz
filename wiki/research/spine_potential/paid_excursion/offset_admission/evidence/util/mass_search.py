"""Decide the stated EM bound on increasing positive sources; stop per B on failure."""

from fractions import Fraction as F


def one(m, B, cap=3000):
    x = m
    p = 1
    bn = B
    bd = 1
    bound = 1 << (4 * B)
    for n in range(cap):
        if p < (1 << n):
            return None
        y = x + 1
        if p * bn > bound * y * (y * bd + bn):
            return dict(
                m=m,
                B=B,
                n=n,
                x=x,
                p=p,
                beta=str(F(bn, bd)),
                mass=str(F(p * bn, y * (y * bd + bn))),
                source_bits=m.bit_length(),
            )
        if x % 2:
            x = (3 * x + 1) // 2
            p *= 3
            bn *= 3
            bd *= 2
            if bn >= B * bd:
                bn, bd = B, 1
        else:
            if bn <= bd:
                return None
            x //= 2
            bn -= bd
            bd *= 2
    raise RuntimeError('continuation cap hit')
