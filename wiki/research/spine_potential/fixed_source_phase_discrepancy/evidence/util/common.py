"""Exact orbit and fair-reference helpers for the fixed-source checks."""
from fractions import Fraction as F
from .checks import need
from functools import lru_cache


def orbit(m, H, a=3, c=1):
    xs, os, Bs = [m], [0], [0]
    for u in range(H):
        bit = xs[-1] & 1
        xs.append((a * xs[-1] + c) // 2 if bit else xs[-1] // 2)
        os.append(os[-1] + bit)
        Bs.append(a * Bs[-1] + c * 2**u if bit else Bs[-1])
        need(2**(u + 1) * xs[-1] == a**os[-1] * m + Bs[-1],
             (m, u, "affine orbit identity"))
    tau = next((u for u in range(1, H + 1) if xs[u] < m), None)
    sigma = next((u for u in range(1, H + 1) if a**os[u] < 2**u), None)
    return xs, os, Bs, tau, sigma


def sigma_only(m, cap, a=3, c=1):
    """First coefficient dip, by integer comparison 3^o<2^u; None if > cap."""
    x, o, P, Q = m, 0, 1, 1
    for u in range(1, cap + 1):
        if x & 1:
            x = (a * x + c) // 2
            P *= a
        else:
            x //= 2
        Q *= 2
        if P < Q:
            return u
    return None


def cut(xs, t, H):
    J = (H - t) // 4
    return t + next((j for j in range(1, J + 1) if xs[t + j] <= xs[t]), J)


@lru_cache(None)
def count0(o, u, length, a=3):
    if a**o < 2**u:
        return 0
    if not length:
        return 1
    return count0(o, u + 1, length - 1, a) + count0(o + 1, u + 1, length - 1, a)


def p0(o, u, length, a=3):
    return F(count0(o, u, length, a), 2**length)


def backward_table(H, omax, a=3):
    """W[u][o] = number of fair continuations from (o,u) alive through H.

    Alive at (o,u) means a**o >= 2**u. P0_{H-u}(o,u) = W[u][o]/2**(H-u).
    """
    W = [None] * (H + 1)
    W[H] = [1 if a**o >= 2**H else 0 for o in range(omax + 2)]
    for u in range(H - 1, -1, -1):
        nxt = W[u + 1]
        row = [0] * (omax + 2)
        for o in range(omax + 1):
            if a**o >= 2**u:
                row[o] = nxt[o] + nxt[o + 1]
        W[u] = row
    return W


def ratio_float(num, den_pow2):
    if num == 0:
        return 0.0
    return float(F(num, 2**den_pow2))
