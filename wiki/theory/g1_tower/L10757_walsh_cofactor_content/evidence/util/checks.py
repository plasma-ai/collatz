"""Exact field, Smith, pivot-cofactor and one-symbol checks."""
from math import comb,gcd
from fractions import Fraction as F
from flint import fmpz_mat,fmpq_mat
import time
from .guard import require
def mul(a, b, mod, r):
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a >> r:
            a ^= mod
    return out

def trace(a, mod, r):
    out = 0
    for _ in range(r):
        out ^= a
        a = mul(a, a, mod, r)
    require(out in (0, 1), 'out in (0, 1)')
    return out

def word(r, mod):
    N = 2 ** r - 1
    x = 1
    powers = []
    for _ in range(N):
        powers.append(x)
        x = mul(x, 2, mod, r)
    require(x == 1 and set(powers) == set(range(1, N + 1)), 'x == 1 and set(powers) == set(range(1, N + 1))')
    return [1 - 2 * trace(x, mod, r) for x in powers]

def exponents(r):
    return [j for j in range(r) for _ in range(comb(r, j))]

def v2(x):
    x = abs(x)
    return (x & -x).bit_length() - 1 if x else None

def pivots(M):
    A, rank = fmpq_mat(M).rref()
    out = []
    for i in range(rank):
        out.append(next((j for j in range(A.ncols()) if A[i, j])))
    return out

def cofactors(g, n):
    T = len(g)
    M = fmpz_mat([[g[i - j] if 0 <= i - j < T else 0 for j in range(n + 1)] for i in range(n, T)])
    cols = pivots(M)
    rows = pivots(M.transpose())
    rank = len(cols)
    require(len(rows) == rank, 'len(rows) == rank')
    free = [j for j in range(n + 1) if j not in cols]
    if not free:
        return (rank, [])
    P = fmpz_mat([[M[i, j] for j in cols] for i in rows])
    det = int(P.det())
    rhs = fmpq_mat([[M[i, j] for j in free] for i in rows])
    sol = fmpq_mat(P).solve(rhs, algorithm='dixon')
    out = []
    for l, j in enumerate(free):
        Q = [0] * (n + 1)
        Q[j] = det
        for a, c in enumerate(cols):
            val = -det * F(str(sol[a, l]))
            require(val.denominator == 1, 'val.denominator == 1')
            Q[c] = int(val)
        R = [sum((Q[j] * g[i - j] for j in range(min(i, n) + 1))) for i in range(n)]
        require(all((sum((Q[j] * g[i - j] for j in range(n + 1))) == 0 for i in range(n, T))), 'all((sum((Q[j] * g[i - j] for j in range(n + 1))) == 0 for i in range(n, T)))')
        content = gcd(*Q, *R)
        out.append(dict(raw_Q=Q, content=content, Q=[v // content for v in Q], R=[v // content for v in R]))
    return (rank, out)

def test(r, mod):
    start = time.monotonic()
    g = word(r, mod)
    N = len(g)
    n = (N + 1) // 2
    es = exponents(r)
    running = 0
    for size in range(N + 1):
        twice_deficit = r * size - 2 * running
        require(twice_deficit >= 0 and 4 * twice_deficit ** 2 <= 2 ** (2 * r) * r, 'twice_deficit >= 0 and 4 * twice_deficit ** 2 <= 2 ** (2 * r) * r')
        if size < N:
            running += es[size]
    C = fmpz_mat([[g[(i - j) % N] for j in range(N)] for i in range(N)])
    if r <= 6:
        smith = C.snf()
        diagonal = [int(smith[i, i]) for i in range(N)]
        require(diagonal == [2 ** e for e in es], 'diagonal == [2 ** e for e in es]')
        J = fmpz_mat([[1] * N for _ in range(N)])
        require(C * (C.transpose() - J) == 2 ** r * fmpz_mat([[int(i == j) for j in range(N)] for i in range(N)]), 'C * (C.transpose() - J) == 2 ** r * fmpz_mat([[int(i == j) for j in range(N)] for i in range(N)])')
        binary = fmpz_mat([[(1-int(C[i,j]))//2 for j in range(N)] for i in range(N)])
        difference = binary*binary-binary
        require(all(int(difference[i,j])%2==0 for i in range(N) for j in range(N)), 'trace circulant is idempotent modulo two')
        for index in (0,1,N//2,N-1):
            signs=g[:]
            signs[index]*=-1
            changed=fmpz_mat([[signs[(i-j)%N] for j in range(N)] for i in range(N)])
            diagonal=changed.snf()
            valuations=[v2(int(diagonal[i,i])) for i in range(N)]
            if index:
                require(valuations==[0]+[1]*(N-1), 'complete two-primary Smith form at a nonzero flipped index')
            else:
                require(valuations[0]==0 and valuations[1:N-r-1]==[1]*(N-r-2), 'retained range at the zero flipped index')
    rank, vs = cofactors(g, n)
    deltaexp = sum(es[:rank])
    spectral_exp = (r * rank + 1) // 2
    deficit = spectral_exp - deltaexp
    require(deficit >= 0, 'deficit >= 0')
    rows = []
    for v in vs:
        require(all((x % 2 ** deltaexp == 0 for x in v['raw_Q'])), "all((x % 2 ** deltaexp == 0 for x in v['raw_Q']))")
        require(max((abs(x) for x in v['raw_Q'])) ** 2 <= 2 ** (r * rank), "max((abs(x) for x in v['raw_Q'])) ** 2 <= 2 ** (r * rank)")
        norm = sum((abs(x) for x in v['Q'] + v['R']))
        require(norm ** 2 * 2 ** (2 * deltaexp) <= (n + 1) ** 4 * 2 ** (r * rank), 'norm ** 2 * 2 ** (2 * deltaexp) <= (n + 1) ** 4 * 2 ** (r * rank)')
        rows.append(dict(content_v2=v2(v['content']), raw_bits=sum((abs(x) for x in v['raw_Q'])).bit_length(), primitive_bits=norm.bit_length()))
    altered = g[:]
    altered[N // 2] *= -1
    if r <= 6:
        Cstar = fmpz_mat([[altered[(i - j) % N] for j in range(N)] for i in range(N)])
        smith_star = Cstar.snf()
        vals = [v2(int(smith_star[i, i])) for i in range(N)]
        require(vals[0] == 0, 'vals[0] == 0')
        require(vals[1:N - r - 1] == [1] * (N - r - 2), 'vals[1:N - r - 1] == [1] * (N - r - 2)')
    rank2, ws = cofactors(altered, n)
