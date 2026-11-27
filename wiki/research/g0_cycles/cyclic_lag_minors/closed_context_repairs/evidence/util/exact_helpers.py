"""Ordered affine rows, exact valuations and canonical cuts."""

from fractions import Fraction as F
from arithmetic import v


def cut_coords(word, k, mu):
    """(E_{k,r}, C_{k,r}) for r = 0..K at cut k, unit forcing."""
    K = len(word)
    E, C = 0, 0
    out = [(0, 0)]
    for r in range(K):
        C = mu * C + (1 << E)
        E += word[(k + r) % K]
        out.append((E, C))
    return out


def linear_cut(word, coef, k, mu, c):
    K = len(word)
    co = cut_coords(word, k, mu)
    al = F(0)
    be = F(0)
    for i, a in coef.items():
        r = (i - k) % K
        E, C = co[r]
        al += F(a * mu**r, 1 << E)
        be += F(a * c * C, 1 << E)
    return al, be


def translation(word, mu):
    S, E = 0, 0
    for a in word:
        S = mu * S + (1 << E)
        E += a
    return S, E


def follows(u, word, mu, c):
    y = u
    for a in word:
        t = mu * y + c
        if t == 0 or v(t, 2) != a:
            return None
        y = t >> a if t > 0 else -((-t) >> a)
    return y


def affine_window(word, designated):
    """Labels of the window as alpha*m + beta in the designated label m."""
    n = len(word)
    ab = {designated: (F(1), F(0))}
    a, b = F(1), F(0)
    for j in range(designated, n):
        a, b = 3 * a / (1 << word[j]), (3 * b + 1) / (1 << word[j])
        ab[j + 1] = (a, b)
    a, b = F(1), F(0)
    for j in range(designated - 1, -1, -1):
        a, b = (1 << word[j]) * a / 3, ((1 << word[j]) * b - 1) / 3
        ab[j] = (a, b)
    return ab
