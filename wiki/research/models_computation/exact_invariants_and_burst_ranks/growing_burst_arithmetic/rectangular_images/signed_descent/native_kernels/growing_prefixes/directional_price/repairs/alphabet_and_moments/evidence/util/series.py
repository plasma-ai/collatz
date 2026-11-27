"""Exact rational linear complexity of finite coefficient sequences."""

from fractions import Fraction


def bm_profile(seq):
    """Exact Berlekamp-Massey over Q: returns ell[k] = linear complexity of seq[:k]."""
    s = [Fraction(x) for x in seq]
    C, B = ([Fraction(1)], [Fraction(1)])
    ell, m, b = (0, 1, Fraction(1))
    prof = [0]
    for n in range(len(s)):
        dlt = s[n]
        for i in range(1, ell + 1):
            if i < len(C):
                dlt += C[i] * s[n - i]
        if dlt == 0:
            m += 1
        elif 2 * ell <= n:
            Tm = C[:]
            coef = dlt / b
            C = C + [Fraction(0)] * max(0, len(B) + m - len(C))
            for i, x in enumerate(B):
                C[i + m] -= coef * x
            ell, B, b, m = (n + 1 - ell, Tm, dlt, 1)
        else:
            coef = dlt / b
            C = C + [Fraction(0)] * max(0, len(B) + m - len(C))
            for i, x in enumerate(B):
                C[i + m] -= coef * x
            m += 1
        prof.append(ell)
    return prof
