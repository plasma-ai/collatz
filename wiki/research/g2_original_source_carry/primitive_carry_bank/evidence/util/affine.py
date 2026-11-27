"""Exact affine word maps and endpoint identities; integer and rational arithmetic only."""
from .core import require
from fractions import Fraction as F

def dep(w):
    e = 0
    for i, bit in enumerate(w):
        e = 3 * e if bit == '1' else e + (1 << i)
    return e

def decode(e, length, ones):
    if e < 0 or not 0 <= ones <= length:
        return None
    out = []
    left = ones
    for i in range(length):
        if e >> i & 1:
            e -= (1 << i) * 3 ** left
            out.append('0')
        else:
            if left == 0:
                return None
            left -= 1
            out.append('1')
        if e < 0:
            return None
    if e or left:
        return None
    w = ''.join(out)
    require(dep(w) >= 0, 'affine: dep(w) >= 0')
    return w

def apply(w, z):
    for b in w:
        z = 3 * z / 2 if b == '1' else (z + 1) / 2
    return z

def verify_transition(a, b, c, d, u, v):
    """phi_start(z)=a*z+b, phi_end(z)=c*z+d."""
    li, oi, lo, oo = (len(u), u.count('1'), len(v), v.count('1'))
    require(c * F(3 ** oi, 2 ** li) == a * F(3 ** oo, 2 ** lo), 'affine: c * F(3 ** oi, 2 ** li) == a * F(3 ** oo, 2 ** lo)')
    require(c * F(dep(u), 2 ** li) + d == F(3 ** oo, 2 ** lo) * b + F(dep(v), 2 ** lo), 'affine: c * F(dep(u), 2 ** li) + d == F(3 ** oo, 2 ** lo) * b + F(dep(v), 2 ** lo)')
