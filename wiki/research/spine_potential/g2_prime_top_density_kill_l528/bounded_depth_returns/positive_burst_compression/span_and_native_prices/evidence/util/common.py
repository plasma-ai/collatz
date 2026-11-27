"""Exact polynomial and integral lattice helpers."""
import math
import sys
import flint

flint.ctx.threads = 1
sys.set_int_max_str_digits(0)
P = flint.fmpz_poly
Y = P([0, 1])

def require(ok, message):
    if not ok:
        raise ValueError(message)

def det(A):
    A = [row[:] for row in A]
    n = len(A)
    old = P(1)
    sign = 1
    for k in range(n - 1):
        if not A[k][k]:
            j = next((j for j in range(k + 1, n) if A[j][k]), None)
            if j is None:
                return P()
            A[k], A[j] = A[j], A[k]
            sign = -sign
        pivot = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j], rem = divmod(pivot * A[i][j] - A[i][k] * A[k][j], old)
                require(not rem, 'Nonexact Bareiss division')
            A[i][k] = P()
        old = pivot
    return sign * A[-1][-1]


def non23(x):
    x = abs(int(x))
    require(x != 0, 'zero non23 input')
    for p in (2, 3):
        while x % p == 0:
            x //= p
    return x


def evaluate(p, degree, s=9):
    require(p.degree() <= degree, 'Degree not paid')
    if not p:
        return 0
    coefficients=[int(a) for a in p.coeffs()]
    d=len(coefficients)-1
    value=coefficients[-1]
    spower=s
    for a in reversed(coefficients[:-1]):
        value=8*value+a*spower
        spower*=s
    return value*s**(degree-d)


def egcd(a, b):
    x, y, xx, yy = 1, 0, 0, 1
    aa, bb = a, b
    while bb:
        q, rem = divmod(aa, bb)
        aa, bb = bb, rem
        x, xx, y, yy = xx, x-q*xx, yy, y-q*yy
    if aa < 0:
        aa, x, y = -aa, -x, -y
    require(x*a+y*b == aa, 'Bezout failure')
    return aa, x, y


def kernel_hnf(rows, method='lll'):
    A = flint.fmpz_mat(rows)
    H, U = (A.transpose().hnf(transform=True) if method == 'hnf'
            else A.transpose().lll(transform=True))
    if H != U * A.transpose():
        raise ValueError('HNF identity failed')
    if abs(U.det()) != 1:
        raise ValueError('Kernel transform is not unimodular')
    K = [[int(U[i, j]) for j in range(U.ncols())]
         for i in range(H.nrows()) if all(H[i, j] == 0 for j in range(H.ncols()))]
    if len(K) != A.ncols() - A.rank():
        raise ValueError('Kernel dimension failed')
    if flint.fmpz_mat(K) * A.transpose() != flint.fmpz_mat(len(K), A.nrows()):
        raise ValueError('Kernel relation failed')
    return flint.fmpz_mat(K)


def order(q,p):
    a=q; t=1
    while a!=1:
        a=a*q%p; t+=1
    return t


def rank(A,p):
    A=[r[:] for r in A]; j=0
    for k in range(len(A[0])):
        t=next((t for t in range(j,len(A)) if A[t][k]),None)
        if t is None: continue
        A[j],A[t]=A[t],A[j]
        inv=pow(A[j][k],-1,p)
        for i in range(j+1,len(A)):
            m=A[i][k]*inv%p
            if m:
                A[i]=[(v-m*w)%p for v,w in zip(A[i],A[j])]
        j+=1
        if j==len(A): break
    return j


def data(bits,n):
    lo=1-2*n; hi=n-2
    eps=dict(zip(range(lo,hi),bits))
    if eps[-1]<eps[-2]: return None
    C={lo:0}
    for h in range(lo,hi): C[h+1]=C[h]+eps[h]
    us={h:h*(h-1)//2+C[h]-C[0] for h in range(lo,hi+1)}
    return [[us[i-k] for k in range(2,2*n+1)] for i in range(1,n+1)]



def integral_rows(U, s=9):
    return [[8**(e-min(row))*s**(max(row)-e) for e in row] for row in U]

def allowance(n):
    return 9**(n*n+1)*2**(16*n*n)
