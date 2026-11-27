"""Exact first tests of source-priced kernel completion. No asymptotic inference."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd, log2
import sys, json, random, time
from flint import fmpz_mat, fmpq_mat, nmod_mat, fmpz_poly
HERE = Path(__file__).resolve().parent
from util.helpers import saturated_kernel, source, path, R, need
PRIME = 1000003

def rank(rows):
    if not rows:
        return 0
    return int(nmod_mat(rows, PRIME).rank())

def shift_rows(cs, m):
    return [[0] * j + c + [0] * (m - j) for c in cs for j in range(m + 1)]

def scan(label, word, g, m, n, K=1, keep=False):
    e = word[:m + n]
    N = len(e)
    need(N == m + n, 'exact finite obligation')
    gs = path(g, e)
    f = [b - a for a, b in zip(gs, gs[1:])]
    need(all((x > 0 for x in f)), 'exact finite obligation')
    basis, qrank = saturated_kernel(e, m, n)
    heights = sorted(set((max(map(abs, c)) for c in basis)))
    den = (R ** n - 1) * (g + K) + 2 * K * n
    cap = (F(8 ** m) / den).__ceil__() - 1
    affordable = [c for c in basis if max(map(abs, c)) <= cap]
    ds = [sum((a * b for a, b in zip(c, f))) for c in basis]
    need(all((d % 8 ** m == 0 for d in ds)), 'exact finite obligation')
    need(all((not sum((a * b for a, b in zip(c, f))) for c in affordable)), 'exact finite obligation')
    allrows = shift_rows(basis, m)
    rr = rank(allrows)
    if rr < N:
        need(int(fmpz_mat(allrows).rank()) == rr, 'exact finite obligation')
    threshold = None
    if rr == N:
        lo, hi = (0, len(heights) - 1)
        while lo < hi:
            mid = (lo + hi) // 2
            cs = [c for c in basis if max(map(abs, c)) <= heights[mid]]
            if rank(shift_rows(cs, m)) == N:
                hi = mid
            else:
                lo = mid + 1
        threshold = heights[lo]
        need(threshold > cap, 'exact finite obligation')
    coeff_gcd = None
    if rr < N:
        for c in basis:
            p = fmpz_poly(c)
            coeff_gcd = p if coeff_gcd is None else coeff_gcd.gcd(p)
    dual = None
    if not any(ds):
        q = fmpz_mat([[e[i + j + 1] - e[i + j] for j in range(n)] for i in range(m)])
        need(int(fmpz_mat(q.tolist() + [f[:n]]).rank()) == qrank, 'exact finite obligation')
        qt, rrq = nmod_mat(q.transpose().tolist(), PRIME).rref()
        need(rrq == qrank, 'exact finite obligation')
        rowids = [next((j for j in range(m) if qt[i, j])) for i in range(qrank)]
        qr = fmpz_mat([[int(q[i, j]) for j in range(n)] for i in rowids])
        qmod, qrk = nmod_mat(qr.tolist(), PRIME).rref()
        need(qrk == qrank, 'exact finite obligation')
        cols = [next((j for j in range(n) if qmod[i, j])) for i in range(qrank)]
        mat = fmpq_mat([[int(q[i, j]) for i in rowids] for j in cols])
        ysmall = mat.solve(fmpq_mat([[f[j]] for j in cols]))
        y = [F(0)] * m
        for i, v in zip(rowids, ysmall.tolist()):
            y[i] = F(str(v[0]))
        need(all((sum((y[i] * int(q[i, j]) for i in range(m))) == f[j] for j in range(n))), 'exact finite obligation')
        z = [F(0)] * (m + 1)
        z[0] = -1
        for i, v in enumerate(y):
            z[i] -= 9 * v
            z[i + 1] += 8 * v
        need(sum((z[i] * R ** i for i in range(m + 1))) == -1, 'exact finite obligation')
        need(all((sum((z[i] * (e[i + j + 1] - e[i + j]) for i in range(m + 1))) == 0 for j in range(n - 1))), 'exact finite obligation')
        dual = dict(y=list(map(str, y)), norm=str(sum(map(abs, y))), zeta=list(map(str, z)))
    out = dict(label=label, m=m, n=n, K=K, source=g, source_bits=g.bit_length(), qrank=qrank, kernel_dim=len(basis), basis_height=max(heights), basis_completion_upper=threshold, exact_all_shift_rank=rr, N=N, affordable_cap=cap, affordable_basis_count=len(affordable), affordable_shift_rank=rank(shift_rows(affordable, m)), all_entrances_zero=not any(ds), common_polynomial=None if coeff_gcd is None else list(map(int, coeff_gcd.coeffs())), dual=dual)
    if keep:
        out.update(word=''.join(map(str, e)), basis=basis, entrance_differences=ds)
    return out

def native(g, K, cap):
    e = []
    for _ in range(cap):
        digit = -g % 8
        if digit > K:
            break
        e.append(digit)
        g = (9 * g + digit) // 8
    return e

def fixtures():
    rng = random.Random(11876)
    random_word = [rng.randrange(2) for _ in range(400)]
    U = [0, 0, 1, 1] * 3
    V = [0, 0, 1, 0, 1, 1] * 2
    uv = sum(([U, V][int(b)] for b in '01001110110001011010010110101100101010'), [])
    residues = {i * i % 263 for i in range(1, 263)}
    qr = [int(i % 263 in residues) for i in range(525)]
    inputs = [('binary', random_word, source(random_word), 1), ('UV', uv, source(uv), 1), ('QR263', qr, source(qr), 1), ('eight_1', native(1, 7, 250), 1, 7), ('eight_137', native(137, 7, 250), 137, 7)]
    rows = []
    for label, w, g, K in inputs:
        for A in [2, 3]:
            for m in range(6, 61, 6):
                n = A * m
                t = time.monotonic()
                row = scan(label, w, g, m, n, K, keep=m in [6, 60])
                rows.append(row)
                pass
    return rows
