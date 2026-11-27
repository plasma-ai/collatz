"""Exact rational recurrence replay used by native controls."""
from fractions import Fraction as F
from .checks import require

def bm(s):
    C, B = ([F(1)], [F(1)])
    L, m, b = (0, 1, F(1))
    for n in range(len(s)):
        d = F(s[n]) + sum((C[i] * s[n - i] for i in range(1, L + 1)))
        if not d:
            m += 1
            continue
        T = C[:]
        coef = d / b
        C += [F(0)] * max(0, m + len(B) - len(C))
        for j, x in enumerate(B):
            C[j + m] -= coef * x
        if 2 * L <= n:
            L = n + 1 - L
            B = T
            b = d
            m = 1
        else:
            m += 1
    require(len(C) <= L + 1, 'recurrences: len(C) <= L + 1')
    C += [F(0)] * (L + 1 - len(C))
    require(all((sum((C[i] * s[n - i] for i in range(L + 1))) == 0 for n in range(L, len(s)))), 'recurrences: all((sum((C[i] * s[n - i] for i in range(L + 1))) == 0 for n in range(L, len(s))))')
    return (L, C)
