"""Generic block run-swap: j copies of p1 then R copies of p2, literal T-orbit of one positive integer."""
from fractions import Fraction as Fr

def T(n):
    if n <= 1:
        raise ValueError('halt guard')
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2

def affine(p):
    a, c = (Fr(1), Fr(0))
    for b in p:
        if b == '1':
            a, c = (a * 3 / 2, (3 * c + 1) / 2)
        else:
            a, c = (a / 2, c / 2)
    return (a, c)

def fixed(p):
    a, c = affine(p)
    return c / (1 - a)

def mod2(q, N):
    M = 2 ** N
    return q.numerator * pow(q.denominator, -1, M) % M

def member(p1, p2, j, R, t=1):
    L, k = (len(p1), p1.count('1'))
    if not (len(p2) == L and p2.count('1') == k):
        raise ValueError("Exact obligation failed: len(p2) == L and p2.count('1') == k")
    x1, x2 = (fixed(p1), fixed(p2))
    N = L * (j + R)
    q = x1 + Fr(2 ** (L * j), 3 ** (k * j)) * (x2 - x1)
    return mod2(q, N) + 2 ** N * t

def check(p1, p2, j, R):
    x = member(p1, p2, j, R)
    L = len(p1)
    for blk in [p1] * j + [p2] * R:
        w = ''
        for _ in range(L):
            w += str(x % 2)
            x = T(x)
        if w != blk:
            return False
    return True
cases = {'A3': ('110', '101'), 'A11': ('11110111000', '11110110100'), 'GE': ('1101110', '1110110')}
for name, (p1, p2) in cases.items():
    ok = all((check(a, b, j, R) for a, b in [(p1, p2), (p2, p1)] for j in range(0, 13) for R in range(0, 13)))
    if not ok:
        raise ValueError('literal block word failed')
    L, k = (len(p1), p1.count('1'))
    import math
    print(name, 'fixed points', fixed(p1), fixed(p2), 'swap factor %.4f' % (k * math.log2(3) / L), 'verified' if ok else 'FAILED')
