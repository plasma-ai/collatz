"""Exact path, source-cylinder and saturated-kernel operations."""
from fractions import Fraction as F
from math import gcd
from flint import fmpz_mat
R = F(9, 8)

def need(ok, message):
    if not ok:
        raise ValueError(message)

def path(g, word):
    states = [g]
    for e in word:
        need((9 * g + e) % 8 == 0, 'exact finite obligation')
        g = (9 * g + e) // 8
        states.append(g)
    return states

def source(word):
    p = sum((e * 8 ** i * 9 ** (len(word) - i - 1) for i, e in enumerate(word)))
    modulus = 8 ** len(word)
    c = -p * pow(9 ** len(word), -1, modulus) % modulus
    return c or modulus

def saturated_kernel(word, m, n):
    q = [[word[i + j + 1] - word[i + j] for j in range(n)] for i in range(m)]
    a = fmpz_mat(q).transpose()
    h, t = a.hnf(transform=True)
    need(h == t * a and abs(int(t.det())) == 1, 'exact finite obligation')
    zero = [i for i in range(n) if all((h[i, j] == 0 for j in range(m)))]
    rows = [[int(t[i, j]) for j in range(n)] for i in zero]
    need(len(rows) == n - int(a.rank()), 'exact finite obligation')
    reduced = fmpz_mat(rows).lll()
    out = [[int(reduced[i, j]) for j in range(n)] for i in range(len(rows))]
    for c in out:
        need(gcd(*c) == 1, 'exact finite obligation')
        need(all((sum((a * b for a, b in zip(c, row))) == 0 for row in q)), 'exact finite obligation')
    return (out, int(a.rank()))
