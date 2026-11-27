from proof_checks import require
"""Original literal-head ternary minors and critical residual first tests.
All source arithmetic is modular exact arithmetic; no finite realizer is chosen.
"""
import argparse, itertools, json, math, time
from pathlib import Path
from flint import fmpz_mat

def vp(n, p):
    if not n:
        return math.inf
    n = abs(int(n))
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k

def detval(A, p, P):
    q = p ** P
    A = [[int(x) % q for x in row] for row in A]
    n = len(A)
    total = 0
    for k in range(n):
        v, i, j = min(((vp(A[i][j], p), i, j) for i in range(k, n) for j in range(k, n)))
        if v >= P:
            return None
        A[k], A[i] = (A[i], A[k])
        if j != k:
            for row in A:
                row[k], row[j] = (row[j], row[k])
        pp = p ** v
        inv = pow(A[k][k] // pp, -1, q)
        for i in range(k + 1, n):
            c = A[i][k] // pp * inv % q
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] - c * A[k][j]) % q
        total += v
    return total

def heads(K, P):
    q = 3 ** P
    C = 19
    t = 4
    twot = 16
    O = 3
    ans = [(C + twot) % q]
    inv5 = pow(5, -1, q)
    for n in range(2 * K):
        d = 7 + 5 * n + n.bit_count() % 2
        g = 5 + n
        p3 = pow(3, d, q)
        p2 = pow(2, d, q)
        C = (p3 * C + twot * (p3 - p2)) % q
        twot = twot * p2 % q
        t += d
        O += d
        twot = 2 * twot % q
        t += 1
        p27 = pow(27, g, q)
        p32 = pow(32, g, q)
        C = (p27 * C + 23 * twot * (p32 - p27) * inv5) % q
        twot = twot * p32 % q
        t += 5 * g
        O += 3 * g
        if n % 2:
            k = (n + 1) // 2
            require(t == 20 * k * k + 57 * k + 4 and O == 16 * k * k + 37 * k + 3, 't == 20 * k * k + 57 * k + 4 and O == 16 * k * k + 37 * k + 3')
            ans.append((C + twot) * pow(pow(2, 40 * math.comb(k, 2), q), -1, q) % q)
    return ans

def W(a, n):
    return int(fmpz_mat(n, n, [3 - (a + i + j).bit_count() % 2 for i in range(n) for j in range(n)]).det()) if n else 1

def eta0(d, b):
    if d == 1:
        return 0
    return 16 * d * d + (16 * b - 54) * d + 57 - 26 * b

def headlower(a, I, J):
    d = len(I)
    if d == 1:
        return 0
    return 13 + 6 * a + 6 * (I[-2] + J[-2]) + (d - 2) * (14 + 16 * a) + 16 * (sum(I[:-2]) + sum(J[:-2]))

def scan(Ns, P, out):
    h = heads(2 * max(Ns), P)
    rows = []
    for N in Ns:
        for r in range(N):
            d = N - r
            b = 1 + 2 * r
            actual = detval([[h[b + i + j] for j in range(d)] for i in range(d)], 3, P)
            res = W(b - 1, d - 2) if d >= 2 else 1
            row = dict(N=N, r=r, d=d, b=b, eta=actual, baseline=eta0(d, b), omega=vp(res, 3), extra=None if actual is None else actual - eta0(d, b))
            rows.append(row)
            print(json.dumps(row), flush=True)
    out.write_text(json.dumps(rows, indent=2) + '\n')

def minorcheck(P, out):
    h = heads(24, P)
    rows = []
    for a in [1, 2, 5]:
        for d in range(2, 6):
            subsets = list(itertools.combinations(range(d + 2), d))
            for I in subsets:
                for J in subsets:
                    val = detval([[h[a + i + j] for j in J] for i in I], 3, P)
                    lower = headlower(a, I, J)
                    require(val is None or val >= lower, 'val is None or val >= lower')
                    rows.append(dict(a=a, I=I, J=J, valuation=val, lower=lower))
    out.write_text(json.dumps(rows, indent=2) + '\n')
    print('minor lower bound checked', len(rows))
