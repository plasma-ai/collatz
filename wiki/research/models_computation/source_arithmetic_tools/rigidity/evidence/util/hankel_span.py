"""Hankel-window kernel spanning test (word lemmas W and W2) with exact checks.

For a word c of length D+L, T[k][i]=c[k+i] (0<=k<L, 0<=i<=D), Gamma=ker_Z T.
Weighted norm ||A||_lam = sum |a_i| lam^i, lam=p/q.
Phi_c(A) = (A(lam), B_c(A)), B_c(A)=sum a_i v_i, v_i=sum_{j<i} c_j lam^(i-1-j)/q.
R2 = smallest radius (from an LLL basis, an UPPER bound) at which Phi-images span R^2.
Rall = max norm of the LLL basis (UPPER bound on the last minimum).
Exact: kernel membership (integer), Phi ranks (Fractions), Berlekamp-Massey over Q.
Floating logs are diagnostics only.
"""

from .checks import require
import json
import math
import random
import sys
from fractions import Fraction
from flint import fmpz_mat

sys.set_int_max_str_digits(0)


def kernel_basis(c, L, D, lam_num, lam_den, scale_bits=40):
    n = D + 1
    w = [max(1, int(round(2**scale_bits * (lam_num / lam_den) ** i))) for i in range(n)]
    K = 2 ** (scale_bits + 4 * n + 64)
    rows = []
    for i in range(n):
        r = [0] * (n + L)
        r[i] = w[i]
        for k in range(L):
            r[n + k] = K * c[k + i]
        rows.append(r)
    M = fmpz_mat(rows).lll()
    basis = []
    for r in range(M.nrows()):
        row = [int(M[r, j]) for j in range(n + L)]
        if any(row[n:]):
            continue
        a = []
        for i in range(n):
            require(row[i] % w[i] == 0, 'row[i] % w[i] == 0')
            a.append(row[i] // w[i])
        for k in range(L):
            require(
                sum((a[i] * c[k + i] for i in range(n))) == 0,
                'sum((a[i] * c[k + i] for i in range(n))) == 0',
            )
        basis.append(a)
    return basis


def rank_rational(vectors):
    vs = [v for v in vectors if v[0] != 0 or v[1] != 0]
    if not vs:
        return 0
    x0, y0 = vs[0]
    for x, y in vs[1:]:
        if x0 * y - y0 * x != 0:
            return 2
    return 1


def berlekamp_massey_Q(s):
    """Linear complexity over Q of the sequence s (exact)."""
    s = [Fraction(x) for x in s]
    C = [Fraction(1)]
    B = [Fraction(1)]
    Lc, m, b = (0, 1, Fraction(1))
    for n in range(len(s)):
        d = s[n]
        for i in range(1, Lc + 1):
            d += C[i] * s[n - i]
        if d == 0:
            m += 1
            continue
        coef = d / b
        T = C[:]
        need = len(B) + m
        if len(C) < need:
            C = C + [Fraction(0)] * (need - len(C))
        for i in range(len(B)):
            C[i + m] -= coef * B[i]
        if 2 * Lc <= n:
            Lc, B, b, m = (n + 1 - Lc, T, d, 1)
        else:
            m += 1
    return Lc


def analyse(c, L, alpha, p, q, src=None):
    D = alpha * L
    lam = Fraction(p, q)
    basis = kernel_basis(c, L, D, p, q)
    n = D + 1
    lamf = p / q
    v = [Fraction(0)] * n
    for i in range(1, n):
        v[i] = v[i - 1] * lam + Fraction(c[i - 1], q)
    info = []
    for a in basis:
        nrm = sum((abs(a[i]) * lamf**i for i in range(n)))
        Al = sum((Fraction(a[i]) * lam**i for i in range(n)))
        Bc = sum((a[i] * v[i] for i in range(n)))
        info.append((nrm, Al, Bc, a))
    info.sort(key=lambda t: t[0])
    R2 = None
    for k in range(1, len(info) + 1):
        if rank_rational([(t[1], t[2]) for t in info[:k]]) == 2:
            R2 = info[k - 1][0]
            break
    Rall = info[-1][0] if info else 0.0
    lc = berlekamp_massey_Q(c[:D])
    out = {
        'L': L,
        'D': D,
        'dim': len(basis),
        'LC_prefix_D': lc,
        'log_R2_per_L': math.log(R2) / L if R2 else None,
        'log_Rall_per_L': math.log(Rall) / L if Rall else None,
        'log_q': math.log(q),
        'phi_rank_full': rank_rational([(t[1], t[2]) for t in info]),
    }
    if src is not None:
        u = src
        eta_up = Fraction(u[0]) + sum(
            (Fraction(c[j] * q**j, p ** (j + 1)) for j in range(len(c)))
        )
        forced_ok = True
        nonzero_min = None
        for nrm, Al, Bc, a in info:
            f = sum((a[i] * u[i] for i in range(n)))
            require(f == u[0] * Al + Bc, 'f == u[0] * Al + Bc')
            require(f % q**L == 0, 'f % q ** L == 0')
            if f != 0:
                nonzero_min = nrm if nonzero_min is None else min(nonzero_min, nrm)
            if float(eta_up) * nrm < q**L and f != 0:
                forced_ok = False
        out['forced_vanishing_consistent'] = forced_ok
        out['log_cheapest_nonzero_per_L'] = (
            math.log(nonzero_min) / L if nonzero_min else None
        )
        out['log_eta_per_L'] = math.log(float(eta_up)) / L
    return out


def orbit(u0, p, q, steps, allowed=None):
    """ceiling orbit; allowed carries set or None for full digits. Returns (u, c) or None."""
    u = [u0]
    c = []
    for _ in range(steps):
        x = u[-1]
        e = -p * x % q
        if allowed is not None and e not in allowed:
            return None
        c.append(e)
        u.append((p * x + e) // q)
    return (u, c)


def thue_morse(n):
    return [bin(i).count('1') % 2 for i in range(n)]


def fibonacci_word(n):
    a, b = ('0', '01')
    while len(b) < n:
        a, b = (b, b + a)
    return [int(ch) for ch in b[:n]]


def period_doubling(n):
    return [((i + 1 & -(i + 1)).bit_length() - 1) % 2 for i in range(n)]
