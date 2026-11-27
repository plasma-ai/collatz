"""Exact finite checks; infinite scope is supplied by the owning proof."""

from itertools import combinations
from .common import require


def data(w):
    a, c, d = (1, 0, 1)
    for s in w:
        if s == 'O':
            a, c = (3 * a, 3 * c + d)
        d *= 2
    return (a, c, d)


def run():
    out = []
    for a, c, b0 in [(159, 19, 278), (239, 35, 40), (103, 59, 466)]:
        for I in range(11):
            L, j = (I + 9, I + 6)
            mod = 3**j
            y = pow(2, b0 + 1, mod)
            x = (pow(2, -I, mod) * 3**I * y - 1) % mod
            rows = []
            for es in combinations(range(L), 3):
                w = ''.join(('E' if t in es else 'O' for t in range(L)))
                A, C, D = data(w)
                require(A == mod, 'A == mod')
                if (D * x - C) % A == 0:
                    num = D + C - 3**I * (1024 + 3 * c)
                    require(num % A == 0, 'num % A == 0')
                    rows.append({'word': w, 'n_minus_p': num // A})
            out.append({'a': a, 'I': I, 'integral': rows})
    return out
