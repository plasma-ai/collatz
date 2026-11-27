"""Full integral normal quadratic contact lattices, exact prices, LLL upper prices.

Exact normal-order contact lattice utilities.
Exact: lattice bases (HNF kernels), contact, source integers, head images.
Upper bounds only: LLL/Babai prices (never asserted minimal).
"""
from __future__ import annotations
from .common import need
import math
from fractions import Fraction as Q
from flint import fmpz_mat
RHO = Q(2, 3)

def conv(a, b, n):
    out = [0] * n
    for i, x in enumerate(a[:n]):
        if x:
            for j, y in enumerate(b[:n - i]):
                if y:
                    out[i + j] += x * y
    return out

def integer_source(start, n):
    need(type(start) is int and start>0 and n>=1,'positive ordinary source and finite odd-prefix length')
    x, odd, even, c = (start, 0, 0, [0] * n)
    word = []
    while odd < n:
        if x % 2:
            x = (3 * x + 1) // 2
            odd += 1
            word.append(1)
        else:
            c[odd] += 2 ** even
            even += 1
            x //= 2
            word.append(0)
    return (c, start + 1, word)

def integer_kernel(rows, ncols):
    if not rows:
        return [[int(i == j) for j in range(ncols)] for i in range(ncols)]
    mt = fmpz_mat([[row[j] for row in rows] for j in range(ncols)])
    h, u = mt.hnf(transform=True)
    need(u*mt==h and abs(int(u.det()))==1,'exact unimodular integer-kernel transformation')
    zero = [i for i in range(ncols) if not any((h[i, j] for j in range(h.ncols())))]
    need(len(zero) + h.rank() == ncols, 'len(zero) + h.rank() == ncols')
    return [[int(u[i, j]) for j in range(ncols)] for i in zero]

class Source:

    def __init__(self, c, C, name=''):
        self.c, self.C, self.name = (c, C, name)
        self.s = conv(c, c, len(c))

    def series(self, P, n):
        need(n<=len(self.c),'all source coefficients needed by contact are present')
        out = list(P[0][:n]) + [0] * max(0, n - len(P[0]))
        for j, f in ((1, self.c), (2, self.s)):
            for k, x in enumerate(conv(P[j], f, n)):
                out[k] += x
        return out

def wnorm(P):
    return sum((abs(x) * RHO ** a for p in P for a, x in enumerate(p)))

def lg(x):
    x = Q(x)
    return math.log2(x.numerator) - math.log2(x.denominator) if x else -math.inf

def I_value(P, C, m):
    need(m>=1 and all(not any(p[m:]) for p in P),'source clearing covers every polynomial degree')
    return sum(x*(-C)**j*2**a*3**(m-1-a)
               for j,p in enumerate(P) for a,x in enumerate(p[:m]))

def v2(n):
    return (n & -n).bit_length() - 1 if n else math.inf

def normal_basis(src, m, extra=0):
    """Entire integral lattice: deg P0<=m-1, deg P1,P2<=m-2, contact 2m-2+extra."""
    N = 2 * m - 2 + extra
    c, s = (src.c, src.s)
    need(len(c) >= N, 'len(c) >= N')
    cols = [(j, a) for j in (1, 2) for a in range(m - 1)]
    rows = [[(c if j == 1 else s)[ell - a] if ell - a >= 0 else 0 for j, a in cols] for ell in range(m, N)]
    ker = integer_kernel(rows, len(cols))
    basis = []
    for v in ker:
        P1 = [0] * m
        P2 = [0] * m
        for (j, a), x in zip(cols, v):
            (P1 if j == 1 else P2)[a] = x
        lin = src.series([[0] * m, P1, P2], m)
        P0 = [-x for x in lin]
        basis.append([P0, P1, P2])
    return basis

def flat(P, m):
    return [x * 2 ** a * 3 ** (m - 1 - a) for p in P for a, x in enumerate(p[:m])]

def unflat(v, m):
    out = []
    for j in range(3):
        p = []
        for a in range(m):
            x = v[j * m + a]
            w = 2 ** a * 3 ** (m - 1 - a)
            need(x % w == 0, 'x % w == 0')
            p.append(x // w)
        out.append(p)
    return out

def lll(basis, m):
    if not basis:
        return []
    M = fmpz_mat([flat(P, m) for P in basis]).lll()
    return [unflat([int(M[i, j]) for j in range(M.ncols())], m) for i in range(M.nrows())]

def combo(basis, coeffs):
    m = len(basis[0][0])
    out = [[0] * m for _ in range(3)]
    for k, B in zip(coeffs, basis):
        if k:
            for j in range(3):
                for a in range(m):
                    out[j][a] += k * B[j][a]
    return out

def sublattice(basis, functionals):
    """Integer kernel of the given integer functionals on the lattice spanned by basis."""
    rows = [[f(B) for B in basis] for f in functionals]
    rows = [r for r in rows if any(r)]
    ker = integer_kernel(rows, len(basis))
    return [combo(basis, k) for k in ker]

def best_escaping(basis, src, m, extra_filter=None):
    best = None
    for P in basis:
        if extra_filter and (not extra_filter(P)):
            continue
        I = I_value(P, src.C, m)
        if I:
            n = wnorm(P)
            if best is None or n < best[0]:
                best = (n, P, I)
    return best

def escaping_search(red, src, m, filt=None, pairs=True):
    """Upper price: min over reduced vectors and +-pair sums with I!=0."""
    cand = list(red)
    if pairs:
        k = min(len(red), 40)
        for i in range(k):
            for j in range(i + 1, k):
                for sg in (1, -1):
                    cand.append(combo([red[i], red[j]], [1, sg]))
    return best_escaping(cand, src, m, filt)
