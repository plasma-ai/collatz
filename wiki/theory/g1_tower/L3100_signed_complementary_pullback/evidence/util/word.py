"""Exact finite mathematical checks; see the owning evidence page."""

from __future__ import annotations
import math
import sys
from fractions import Fraction as F
from math import gcd

def step(x, a=3, eta=1):
    return (a * x + eta) // 2 if x % 2 else x // 2

def orbit_word(x, n, a=3, eta=1):
    w = []
    for _ in range(n):
        w.append(x % 2)
        x = step(x, a, eta)
    return w

def deposit(word, a=3):
    """(O, E) of a word with E(0)=1, E(1)=0 under the composition law."""
    O, E = (0, 0)
    for j, b in enumerate(word):
        if b:
            E = a * E
            O += 1
        else:
            E = E + 2 ** j
    return (O, E)

def prefix(word, a=3):
    """lists o_t, E_t for t=0..len(word)."""
    os_, Es = ([0], [0])
    O, E = (0, 0)
    for j, b in enumerate(word):
        if b:
            E = a * E
            O += 1
        else:
            E = E + 2 ** j
        os_.append(O)
        Es.append(E)
    return (os_, Es)

def period_form(word, t, l, a=3, eta=1, pre=None):
    """Return (U, V) of Phi(M) = U M + V before primitive reduction."""
    os_, Es = pre if pre else prefix(word, a)
    O, E = deposit(word[t:t + l], a)
    N = a ** O - 2 ** l
    U = N * a ** os_[t] * (a - 2)
    V = N * (a ** os_[t] * eta + eta * Es[t]) + 2 ** t * eta * E
    return (U, V, N, E)

def primitive(U, V):
    g = gcd(U, V)
    return (U // g, V // g, g)

def log2(x):
    x = abs(x)
    if x == 0:
        return float('-inf')
    return math.log2(x) if x.bit_length() < 1000 else x.bit_length() - 1 + math.log2(x >> x.bit_length() - 53) - 52

def surplus(U, V, K):
    return K - log2(abs(U) + abs(V))

def realizes(M, word, a=3, eta=1):
    x = M
    for b in word:
        if x % 2 != b:
            return False
        x = step(x, a, eta)
    return True

def is_periodic_at(M, t, l, a=3, eta=1):
    x = M
    for _ in range(t):
        x = step(x, a, eta)
    y = x
    for _ in range(l):
        y = step(y, a, eta)
    return x == y

def least_realizer(word, a=3, eta=1):
    """Least nonnegative M realizing the word (2-adic lifting)."""
    n = 0
    for t in range(len(word)):
        x = n
        ok = True
        for s in range(t + 1):
            if s == t:
                ok = x % 2 == word[t]
            else:
                x = step(x, a, eta)
        if not ok:
            n += 2 ** t
    return n
