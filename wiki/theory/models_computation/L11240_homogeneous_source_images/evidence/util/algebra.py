"""Exact finite contact, source substitution and saturated lattice operations."""
import itertools
import math
from fractions import Fraction
import flint
from flint import fmpz_mat

def convolution(a, b, K):
    return [sum(a[j] * b[k-j] for j in range(k+1)) for k in range(K)]


def contact(e, D, d, K):
    monos = list(itertools.combinations_with_replacement(range(D+1), d))
    columns = []
    for indices in monos:
        f = [1] + [0] * (K-1)
        for i in indices:
            f = convolution(f, e[i:i+K], K)
        columns.append(f)
    A = flint.fmpz_mat([[col[k] for col in columns] for k in range(K)])
    return A, monos


def native(e, p=243, q=128, R=115, residue=106):
    L = len(e)
    mod = q**L
    y = (-R * sum(e[k]*q**k*pow(p, -k-1, mod) for k in range(L))) % mod
    y += mod * ((residue-y)*pow(mod, -1, R) % R)
    if y == 0:
        y += mod*R
    ys = [y]
    for bit in e:
        num = p*ys[-1]+R*bit
        if num % q:
            raise RuntimeError("native fixture failed its integer guard")
        ys.append(num//q)
    return ys


def line_coeffs(e, D, d, monos, p=243, q=128, R=115):
    # 36 q^D y_i = a_i n + b_i, n=36t-5, y_0=115t-9.
    linear=[]
    for i in range(D+1):
        toll=R*sum(e[k]*q**k*p**(i-1-k) for k in range(i))
        linear.append([q**(D-i)*(251*p**i+36*toll),
                       q**(D-i)*115*p**i])
    columns=[]
    for inds in monos:
        f=[1]
        for i in inds:
            a,b=linear[i]
            g=[0]*(len(f)+1)
            for j,v in enumerate(f):g[j]+=a*v;g[j+1]+=b*v
            f=g
        columns.append(f)
    return [[c[j] for c in columns] for j in range(d+1)]


def valuation(x):
    x=abs(x)
    return (x & -x).bit_length()-1 if x else None


def kernel(A):
    H, T = A.transpose().hnf(transform=True)
    zero = [i for i in range(H.nrows()) if not any(H[i, j] for j in range(H.ncols()))]
    if not zero:
        return fmpz_mat(0, A.ncols())
    B = fmpz_mat([[T[i, j] for j in range(T.ncols())] for i in zero]).lll()
    if A * B.transpose() != fmpz_mat(A.nrows(), B.nrows()):
        raise RuntimeError('kernel')
    return B


def image_basis(B, S):
    H = (B * S.transpose()).hnf()
    rows = [list(map(int, row)) for row in H.tolist() if any(row)]
    return fmpz_mat(rows)


def products(B, d=2):
    N = B.ncols()
    monos = list(itertools.combinations_with_replacement(range(N), d))
    lookup = {m: i for i, m in enumerate(monos)}
    rows = []
    for pair in itertools.combinations_with_replacement(range(B.nrows()), 2):
        row = [0] * len(monos)
        for i in range(N):
            for j in range(N):
                row[lookup[tuple(sorted((i, j)))]] += int(B[pair[0], i]) * int(B[pair[1], j])
        rows.append(row)
    return fmpz_mat(rows)
