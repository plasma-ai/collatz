"""Z-lattice targets z=(H*Z+Y)/251, Z=(251N-16)/3^21.  Deterministic block map f_l(Y)
from the identity 251*rho(w)=H(16*3^l-81*2^l)+2^(36+l)Y'-3^(21+l)Y, decoding the forced
word from its residue modulo 2^(36+l).  Also the 2-adic orbit of delta_Y."""
from fractions import Fraction as Fr
from support import need
GS = 1004872583

def decode(r, n, B):
    """unique positive word (length n, clock B) with rho == r mod 2^B, or None"""
    word = []
    for k in range(n, 1, -1):
        x = (r - 3**(k-1)) % (1 << B)
        if x == 0: return None
        e = (x & -x).bit_length() - 1
        if e < 1 or e >= B - (k-1) + 1: return None      # leave >= 1 per remaining letter
        word.append(e); r = x >> e; B -= e
        if B < k - 1: return None
    if r % (1 << B) != 1 % (1 << B) or B < 1: return None
    word.append(B)
    return word

def rho(w):
    n = len(w); E = 0; s = 0
    for i, e in enumerate(w): s += 3**(n-1-i) << E; E += e
    return s

def f(H, Y, l):
    n, B = 21+l, 36+l
    num = H*(16*3**l - 81*2**l) - 3**n*Y          # 251 rho - 2^B Y'
    inv251 = pow(251, -1, 1 << B)
    r = (num * inv251) % (1 << B)
    w = decode(r, n, B)
    if w is None: return None
    R = rho(w)
    Yp, rem = divmod(251*R - num, 1 << B)
    need(rem == 0 and sum(w) == B and len(w) == n, 'Forced word totals and divisibility')
    if Yp % 2 == 0: return None          # z_(j+1) must be odd (H even)
    need((184*H + Yp) % 251 == 0, 'Forced successor inverse residue')
    return Yp, w

def delta(H, Y):
    return Fr(3**21*Y - 16*H, 251*3**21)
