"""Shadow of a family certificate at the packet's 3-adic limit -3.
Forward letters as affine maps: o z->(3z+1)/2, u z->3z/4, p z->(z-2)/4.
Inverse letters: P z->4z+2, U z->4z/3 (z=0 mod 3), V z->(2z-1)/3 (z=2 mod 3),
guards read 3-adically on dyadic rationals.  T(-1) = formal forward images of -1.
member(z): inverse search on dyadic z; depth bounded by the 2-exponent of the
denominator; an integer is in T(-1) iff it equals -1 (S^k(-1)=-1)."""
import sys, json
from fractions import Fraction as F
from functools import lru_cache
def S(n):
    if n & 1: return (3*n+1)//2
    if n % 4 == 0: return 3*n//4
    return (n-2)//4
def letter(n): return 'o' if n & 1 else ('u' if n % 4 == 0 else 'p')
FWD = {'o': lambda z: (3*z+1)/2, 'u': lambda z: 3*z/4, 'p': lambda z: (z-2)/4}
def mod3(z):  # z dyadic rational, 3-adic residue
    return (z.numerator * pow(z.denominator, -1, 3)) % 3
def v2(d):
    return d.bit_length() - 1
def member(z, budget=[0]):
    """Return an inverse word (applied left to right) taking z to -1, or None.
    Exact pruning: T(-1) lies in [-1, oo); P and U do not lower z>=0 and V maps
    z+1 to (2/3)(z+1) at a cost of one denominator bit, so z with
    (z+1)*2^d > 3^d * (huge slack 4) cannot reach -3/4 then -1."""
    if z < -1: return None
    if z.denominator == 1:
        return '' if z == -1 else None
    d = v2(z.denominator)
    if (z+1) * 2**d > 4 * 3**d: return None
    r = mod3(z)
    opts = [('P', 4*z+2)]
    if r == 0: opts.append(('U', 4*z/3))
    if r == 2: opts.append(('V', (2*z-1)/3))
    for a, z2 in opts:
        w = member(z2)
        if w is not None: return a + w
    return None
