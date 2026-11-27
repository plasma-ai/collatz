"""Single-two cone gamma=1^j,2: exact (a),(b),(c) reduction and first test."""
import sys

def v2(x):
    if not x:
        raise ArithmeticError('zero valuation')
    return (abs(x) & -abs(x)).bit_length() - 1

def direct(J, k, H):
    m = J + k + 1
    c = (1 << H) - 1
    R = 3 ** (k + 1) * (3 ** J + 2 ** J) - 2 ** (m + 1)
    mod = 1 << m + H + 1
    v = c * R * pow(3 ** m, -1, mod) % mod
    if not 0 < 3 * v < c:
        return None
    num = c * R - 3 ** m * v
    A = v2(num)
    s = num >> A
    l = A - m
    if not l > H:
        raise ArithmeticError('Failed exact check: l > H')
    return (v, s, l)

def split(J, k, H, need_b=True):
    m = J + k + 1
    c = (1 << H) - 1
    p = 3 ** J + 2 ** J
    lo = c * (2 * 3 ** (J - 1) + 2 ** J)
    hi = c * p
    X0 = -pow(3 ** (k + 1), -1, 1 << H) % (1 << H)
    L = lo >> m + 1
    X = X0 + ((L - X0) // (1 << H) + 1) * (1 << H) if X0 <= L else X0
    while (X - (1 << H)) * 2 ** (m + 1) > lo:
        X -= 1 << H
    out = []
    while X * 2 ** (m + 1) < hi:
        if X * 2 ** (m + 1) > lo:
            okb = (2 ** (k + 2) * X - c) % 3 ** J == 0
            out.append((X, okb))
        X += 1 << H
    return out
