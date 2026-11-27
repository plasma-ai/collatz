"""Exact checks of the twisted sign-parity argument.
W = B(Y+d) - (X+d) at block starts (forcing d), c'=2^H-1.
Claims: v2(W_phase) = m+1 (m = leading normal ones from that phase),
W_{i+1} = d c' kappa_i - r_i W_i, kappa_i = 1 + (3^n_i - R_i)/2^A_i, r_i = 3^n_i/2^A_i.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm
import random, json, sys

def v2(n):
    n = abs(n)
    c = 0
    if n == 0:
        raise ValueError('v2 requires a nonzero argument')
    while n % 2 == 0:
        n //= 2
        c += 1
    return c

def v2q(q):
    return v2(q.numerator) - v2(q.denominator)

def rho(w):
    r = 0
    E = 0
    K = len(w)
    for j in range(K):
        r += 3 ** (K - 1 - j) * 2 ** E
        E += w[j]
    return r

def build(alpha, J, H):
    t = len(alpha)
    s = [1]
    for i in range(2 * t):
        s.append(-s[-1] if i % t in J else s[-1])
    if not (s[t] == -s[0] and s[2 * t] == s[0]):
        raise AssertionError('s[t] == -s[0] and s[2 * t] == s[0]')
    e = [0] * (2 * t)
    for i in range(t):
        if i in J:
            e[i], e[i + t] = (alpha[i] + H, alpha[i] - H) if s[i] == 1 else (alpha[i] - H, alpha[i] + H)
        else:
            e[i] = e[i + t] = alpha[i]
    if min(e) < 1:
        return (None, None)
    return (e, s)

def source(alpha, J, H):
    e, s = build(alpha, J, H)
    if e is None:
        return None
    K = len(e)
    t = K // 2
    A = sum(e)
    Dl = 2 ** A - 3 ** K
    if Dl <= 0:
        return None
    xs = [F(rho(e[i:] + e[:i]), Dl) for i in range(K)]
    XY = []
    for i in range(t):
        XY.append((xs[i], xs[i + t]) if s[i] == 1 else (xs[i + t], xs[i]))
    return (xs, XY, e)

def blocks_of(alpha, J):
    t = len(alpha)
    starts = sorted(((j + 1) % t for j in J))
    k = len(starts)
    out = []
    for l, p in enumerate(starts):
        n = (starts[(l + 1) % k] - p) % t or t
        letters = [alpha[(p + u) % t] for u in range(n)]
        out.append((p, n, sum(letters), rho(letters), letters))
    return out

def check_word(alpha, J, H, d):
    """Verify identities for forcing d (source scaled by d). Return per-block data."""
    src = source(alpha, J, H)
    if src is None:
        return None
    xs, XY, e = src
    t = len(alpha)
    B = 2 ** H
    cp = B - 1
    for i in range(t):
        X, Y = XY[i]
        X *= d
        Y *= d
        W = B * (Y + d) - (X + d)
        m = 0
        while m < t and (i + m) % t not in J and (alpha[(i + m) % t] == 1):
            m += 1
        if not m < t:
            raise AssertionError('m < t')
        if not v2q(W) == m + 1:
            raise AssertionError((alpha, J, H, i, v2q(W), m))
    bl = blocks_of(alpha, J)
    k = len(bl)
    Ws = []
    for p, n, A, R, letters in bl:
        X, Y = XY[p]
        Ws.append(B * (d * Y + d) - (d * X + d))
    for l, (p, n, A, R, letters) in enumerate(bl):
        kap = 1 + F(3 ** n - R, 2 ** A)
        r = F(3 ** n, 2 ** A)
        if not Ws[(l + 1) % k] == d * cp * kap - r * Ws[l]:
            raise AssertionError('Ws[(l + 1) % k] == d * cp * kap - r * Ws[l]')
    return (bl, Ws)

def dmin(alpha, J, H):
    src = source(alpha, J, H)
    if src is None:
        return None
    xs, XY, e = src
    return lcm(*[x.denominator for x in xs])
