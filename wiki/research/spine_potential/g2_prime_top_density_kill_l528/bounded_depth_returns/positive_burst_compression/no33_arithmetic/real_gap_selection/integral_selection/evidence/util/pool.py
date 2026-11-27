"""Exact reconstruction helpers. Outputs are disposable; main.py checks assets."""
import json
import math
import sys
import time
from pathlib import Path
from flint import ctx, fmpz_mat, fmpz_poly, fmpq_poly, nmod_mat
from algebra import coefficient_matrix, homogeneous_evaluate, integer_matrix, phi_table, require, residuals
from polynomial_basis import word, row_reduce
from coefficient_kernel import reduced_kernel
ctx.threads = 1
OUTPUT = Path(__file__).resolve().parents[1] / 'output'
def progress(**kwargs):
    print(json.dumps(kwargs), file=sys.stderr, flush=True)
from common import determinant
def primitive(row):
    g = fmpz_poly(0)
    for f in row:
        if f:
            g = f.gcd(g)
            if g.degree() == 0 and abs(int(g[0])) == 1:
                return row
    return [f // g for f in row] if g else row

def cramer_pool(w, n, cols):
    """All circuits adjoining one free column to the same invertible block."""
    phi = phi_table(w, n)
    T = [[fmpz_poly([0] * phi[i - k] + [1]) for k in range(2 * n + 1)] for i in range(1, n + 1)]
    free = [k for k in range(2 * n + 1) if k not in cols]
    A = [[row[k] for k in cols + free] for row in T]
    prev = fmpz_poly(1)
    sign = 1
    for k in range(n - 1):
        if not A[k][k]:
            j = next((j for j in range(k + 1, n) if A[j][k]))
            A[k], A[j] = (A[j], A[k])
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, 2 * n + 1):
                value, rem = divmod(A[i][j] * A[k][k] - A[i][k] * A[k][j], prev)
                require(not rem, 'Exact reconstruction: not rem')
                A[i][j] = value
            A[i][k] = fmpz_poly(0)
        prev = A[k][k]
    delta = sign * A[-1][n - 1]
    require(delta == determinant([[row[k] for k in cols] for row in T]), 'Exact reconstruction: delta == determinant([[row[k] for k in cols] for row in T])')
    rows = []
    for t, kfree in enumerate(free):
        x = [fmpz_poly(0) for _ in cols]
        for i in range(n - 1, -1, -1):
            numerator = delta * A[i][n + t] - sum((A[i][j] * x[j] for j in range(i + 1, n)), fmpz_poly(0))
            x[i], rem = divmod(numerator, A[i][i])
            require(not rem, 'Exact reconstruction: not rem')
        row = [fmpz_poly(0) for _ in range(2 * n + 1)]
        for k, v in zip(cols, x):
            row[k] = -v
        row[kfree] = delta
        row = primitive(row)
        require(not any(residuals(row, w, n)), 'Exact reconstruction: not any(residuals(row, w, n))')
        rows.append(row)
    return rows

def hbits(row):
    return max((abs(int(c)).bit_length() for f in row for c in f), default=0)

def leading(row):
    d = max((f.degree() for f in row))
    if d < 0:
        return (-1, -1, 0)
    j = max((j for j, f in enumerate(row) if f.degree() == d))
    return (d, j, int(row[j][d]))

def v3(x):
    v = 0
    while x and x % 3 == 0:
        v += 1
        x //= 3
    return v

def run(n, name, local, bitcap=4096, stepcap=10000):
    start = time.monotonic()
    w = word(name, n)
    phi = phi_table(w, n)
    b = max((h for h, e in phi.items() if e == 0))
    cols = list(range(1 - b, n - b + 1))
    rows = cramer_pool(w, n, cols)
    cols2 = list(range(n, 2 * n))
    rows += cramer_pool(w, n, cols2)
    before = sorted((max((f.degree() for f in row)) for row in rows))
    progress(stage='pool_constructed', n=n, name=name, local=local, degrees=before, maxbits=max(map(hbits, rows)), seconds=time.monotonic() - start)
    best = []
    seen = set()

    def retain(row):
        if not any(row):
            return
        degree = max((f.degree() for f in row))
        bits = hbits(row)
        if 3 * degree + bits > 14 * n * n + 6 * n:
            return
        key = tuple((tuple((int(c) for c in f)) for f in row))
        if key not in seen:
            seen.add(key)
            best.append((bits, degree, row[:]))
    for row in rows:
        retain(row)
    ops = 0
    divisors = 0
    status = 'reduced'
    maxbits = max(map(hbits, rows))
    while True:
        data = [leading(row) for row in rows]
        pairs = []
        for i, (di, pi, ci) in enumerate(data):
            if di < 0:
                continue
            for j, (dj, pj, cj) in enumerate(data):
                if i == j or pi != pj or di < dj or (di == dj and i < j):
                    continue
                if local and v3(ci) < v3(cj):
                    continue
                g = math.gcd(ci, cj)
                num, den = (ci // g, cj // g)
                score = (di, max(hbits(rows[i]) + abs(den).bit_length(), hbits(rows[j]) + abs(num).bit_length()), i, j)
                pairs.append((score, i, j, di - dj, num, den))
        if not pairs:
            break
        _, i, j, shift, num, den = min(pairs)
        factor = fmpz_poly([0] * shift + [num])
        raw = [den * a - factor * b for a, b in zip(rows[i], rows[j])]
        row = primitive(raw)
        if any(raw) and max((f.degree() for f in row)) < max((f.degree() for f in raw)):
            divisors += 1
        rows[i] = row
        retain(row)
        ops += 1
        maxbits = max(maxbits, hbits(row))
        if ops % 100 == 0:
            progress(stage='reduce', n=n, name=name, ops=ops, divisions=divisors, live=sum((any(r) for r in rows)), maxbits=maxbits, degree=max((max((f.degree() for f in r)) for r in rows)), seconds=time.monotonic() - start)
        if maxbits > bitcap or ops >= stepcap:
            status = 'height_brake' if maxbits > bitcap else 'operation_brake'
            break
    rows = [r for r in rows if any(r)]
    for row in rows:
        require(not any(residuals(row, w, n)), 'Exact reconstruction: not any(residuals(row, w, n))')
    priced = []
    for bits, d, row in best:
        ev = homogeneous_evaluate(row)
        norm = max((abs(a) for a in ev))
        priced.append((norm, bits, d, row, ev))
    priced.sort(key=lambda x: (x[0], x[1], x[2]))
    families = {}
    for place, p in [('origin', 2), ('infinity', 3), ('evaluation', 2305843009213693951)]:
        chosen = []
        values = []
        for norm, bits, d, row, ev in priced:
            if place == 'origin':
                v = [int(f[0]) % p for f in row]
            elif place == 'infinity':
                v = [int(f[d]) % p for f in row]
            else:
                v = [a % p for a in ev]
            if nmod_mat(values + [v], p).rank() > len(values):
                values.append(v)
                chosen.append((norm, bits, d, row, ev))
            if len(chosen) == n + 1:
                break
        norm = max((x[0] for x in chosen), default=1)
        margin = 120 * n * n + 75 * n + 7 - (5 * norm * 3 ** (68 * n * n + 46 * n)).bit_length()
        for x in chosen:
            require(not any(residuals(x[3], w, n)), 'Exact reconstruction: not any(residuals(x[3], w, n))')
        require(fmpz_mat([x[4] for x in chosen]).rank() == len(chosen), 'Exact reconstruction: fmpz_mat([x[4] for x in chosen]).rank() == len(chosen)')
        families[place] = dict(rank=len(chosen), margin=margin, maxdegree=max((x[2] for x in chosen), default=-1), maxbits=max((x[1] for x in chosen), default=0), polynomials=[[[int(c) for c in f] for f in x[3]] for x in chosen])
    summary = dict(n=n, name=name, word=w, local=local, status=status, ops=ops, polynomial_divisions=divisors, before=before, after=sorted((max((f.degree() for f in row)) for row in rows)), maxbits=maxbits, candidates=len(best), seconds=time.monotonic() - start, families={p: {k: v for k, v in f.items() if k != 'polynomials'} for p, f in families.items()})
    path = OUTPUT / f'pool_{n}_{name}_{local}.json'
    path.write_text(json.dumps(dict(summary=summary, families=families)))
    return summary
