"""Exact burst data and nested-product identities for one positive odd source.

Shortcut map T(n)=(3n+1)/2 odd, n/2 even.  Burst i at odd endpoint n_i:
n_i+1 = 2^k_i v_i (v_i odd), e_i = v2(3^k_i v_i - 1), n_{i+1} = (3^k_i v_i - 1)/2^e_i.
"""
from math import log2

A3 = log2(3)

def v2(x):
    if x <= 0:
        raise ValueError("positive valuation input required")
    return (x & -x).bit_length() - 1

def v3(x):
    if x <= 0:
        raise ValueError("positive valuation input required")
    c = 0
    while x % 3 == 0:
        x //= 3; c += 1
    return c

def strip3(x):
    if x <= 0:
        raise ValueError("positive unit input required")
    while x % 3 == 0:
        x //= 3
    return x

def lg(x):
    """float log2 of a positive big int"""
    b = x.bit_length()
    if b <= 1000:
        return log2(x)
    s = b - 60
    return log2(x >> s) + s

def bursts(n0, r):
    """first r bursts from odd n0: list of (n_i, k_i, v_i, e_i)"""
    if n0 % 2 != 1 or n0 <= 0:
        raise ValueError("a positive odd source is required")
    out = []
    n = n0
    for _ in range(r):
        k = v2(n + 1); v = (n + 1) >> k
        w = 3**k * v - 1
        e = v2(w)
        out.append((n, k, v, e))
        n = w >> e
    return out, n

def window(B):
    """L5196 coordinates for the r=len(B) bursts B (needs r>=2)."""
    r = len(B)
    k = [b[1] for b in B]; e = [b[3] for b in B]; v = [b[2] for b in B]
    N = sum(k[:r-1])
    D = sum(k[1:r]) + sum(e[:r-1])
    A = [sum(k[1:j+1]) + sum(e[:j]) for j in range(r)]      # A_j, j=0..r-1
    Bx = [sum(k[j+1:r-1]) for j in range(r-1)]              # B_j, j=0..r-2
    X = 3**N * v[0]
    U = [(2**e[j] - 1) * 2**A[j] * 3**Bx[j] for j in range(r-1)]
    return dict(r=r, k=k, e=e, v=v, N=N, D=D, A=A, B=Bx, X=X, U=U)
