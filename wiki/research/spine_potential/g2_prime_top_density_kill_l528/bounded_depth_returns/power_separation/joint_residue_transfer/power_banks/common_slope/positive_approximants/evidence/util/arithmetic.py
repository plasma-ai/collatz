"""Exact cylinder and Gauss-reduction arithmetic.

boxed_height is a deliberately incomplete comparator, retained only to
reproduce its counterexamples. exact_min_height in height.py is the repair.
"""

from __future__ import annotations

import math

from .checking import require


def words_of_time(T):
    out = []

    def rec(w, t):
        if t == T:
            out.append(w)
            return
        for d in (2, 3):
            if t + d + 1 <= T:
                rec(w + str(d), t + d + 1)

    rec('', 0)
    return out


def data(w):
    T = O = E = 0
    for ch in w:
        d = int(ch)
        E = 3**d * E + 2 ** (d + T)
        T += d + 1
        O += d
    return T, O, E


def rho(w):
    T, O, E = data(w)
    m = 1 << T
    return (-E * pow(3**O, -1, m)) % m, T


def gauss(b1, b2):
    def n2(v):
        return v[0] * v[0] + v[1] * v[1]

    if n2(b1) > n2(b2):
        b1, b2 = b2, b1
    while True:
        num = b1[0] * b2[0] + b1[1] * b2[1]
        den = n2(b1)
        mu = (2 * num + den) // (2 * den)
        b2 = (b2[0] - mu * b1[0], b2[1] - mu * b1[1])
        if n2(b2) >= n2(b1):
            return b1, b2
        b1, b2 = b2, b1


def boxed_height(r, T):
    """Search a bounded coefficient box; not a minimum theorem."""
    m = 1 << T
    b1, b2 = gauss((m, 0), (r, 1))
    best = None
    for i in range(-3, 4):
        for j in range(-3, 4):
            p = i * b1[0] + j * b2[0]
            q = i * b1[1] + j * b2[1]
            if q % 2 == 0:
                continue
            require((p - r * q) % m == 0, 'boxed cylinder membership')
            g = math.gcd(p, q)
            h = max(abs(p), abs(q)) // g
            if best is None or h < best:
                best = h
    return best
