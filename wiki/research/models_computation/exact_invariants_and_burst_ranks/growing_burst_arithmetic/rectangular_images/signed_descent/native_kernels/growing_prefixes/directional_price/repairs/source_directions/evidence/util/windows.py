"""Exact finite arithmetic; every obligation remains active under python -O."""
from checks import require
from fractions import Fraction
from math import log
from flint import fmpz_mat, fmpq_mat

def window(e, N, L):
    return [[e[N + 1 + k - i] for i in range(N + 1)] for k in range(L)]

def kernel_basis(e, N, L):
    T = fmpz_mat(window(e, N, L))
    h, u = T.transpose().hnf(transform=True)
    rows = [[int(u[j, i]) for i in range(u.ncols())] for j in range(h.nrows()) if all((h[j, k] == 0 for k in range(h.ncols())))]
    require(len(rows) == N + 1 - T.rank(), 'len(rows) == N + 1 - T.rank()')
    return fmpz_mat(rows).lll()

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

def weak_pade_slack(e, L):
    """min over delta<=L+2 of ell(e[1:delta+L+4]) - delta; <=0 means a weak Pade jump."""
    prof = bm_profile(e[1:2 * L + 6])
    return min((prof[delta + L + 3] - delta for delta in range(0, L + 3)))
