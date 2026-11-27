"""Exact polynomial and coefficient-kernel operations for retained witnesses."""
import gzip
import json
import math

import flint

P = flint.fmpz_poly
Y = P([0, 1])


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load(path):
    raw = gzip.decompress(path.read_bytes()) if path.suffix == '.gz' else path.read_bytes()
    return json.loads(raw)


def exponents(bits, n):
    require(len(bits) == 3*n-1 and all(b in (0, 1) for b in bits), 'binary window domain')
    C = [0]
    for b in bits:
        C.append(C[-1]+b)
    return [h*(h-1)//2+C[h+2*n-1]-C[2*n-1] for h in range(1-2*n, n+1)]


def lead(row):
    d = max(int(p.degree()) for p in row)
    require(d >= 0, 'nonzero polynomial basis vector')
    return d, max(k for k, p in enumerate(row) if p.degree() == d)


def module_basis(n, ee, prime, count=None):
    """Unimodular xgcd row elimination, then weak Popov over a prime field."""
    F = flint.fmpq_poly if prime is None else lambda cs=(): flint.nmod_poly(list(cs), prime)
    x = F([0, 1])
    N = 2*n+1
    B = [[F([int(j == k)]) for k in range(N)] for j in range(N)]
    traces = []
    def monic(row):
        d, k = lead(row)
        return [p/row[k][d] for p in row]
    def reduce(rows):
        rows = [monic(r) for r in rows]
        while True:
            pivots = {}
            pair = None
            for j, row in enumerate(rows):
                d, k = lead(row)
                if k in pivots:
                    i = pivots[k]
                    if lead(rows[i])[0] > d:
                        i, j = j, i
                    pair = i, j, k
                    break
                pivots[k] = j
            if pair is None:
                return sorted(rows, key=lead)
            i, j, k = pair
            mult = x**(int(rows[j][k].degree())-int(rows[i][k].degree()))
            rows[j] = monic([b-mult*a for a, b in zip(rows[i], rows[j])])
    for i in range(1, (count or n)+1):
        aa = [x**ee[i-k+2*n-1] for k in range(N)]
        vals = [sum((a*b for a, b in zip(aa, row)), F()) for row in B]
        live = [j for j, v in enumerate(vals) if v]
        require(bool(live), 'full row rank in module elimination')
        pivot = min(live, key=lambda j: (int(vals[j].degree()), j))
        vals[0], vals[pivot] = vals[pivot], vals[0]
        B[0], B[pivot] = B[pivot], B[0]
        for j in range(1, len(B)):
            a, b = vals[0], vals[j]
            if not b:
                continue
            g, s, t = a.xgcd(b)
            ad, ar = divmod(a, g)
            bd, br = divmod(b, g)
            require(not ar and not br and s*a+t*b == g, 'exact Bezout update')
            U, V = B[0], B[j]
            B[0] = [s*u+t*v for u, v in zip(U, V)]
            B[j] = [-bd*u+ad*v for u, v in zip(U, V)]
            vals[0], vals[j] = g, F()
        B = reduce(B[1:])
        traces.append(sorted(lead(r)[0] for r in B))
    return B, traces


def relations(n, ee, rows, cols=None):
    cols = list(range(2*n+1)) if cols is None else cols
    require(len(ee) == 3*n and min(ee) >= 0, 'exponent domain')
    for row in rows:
        require(len(row) == len(cols), 'coordinate coverage')
        for i in range(1, n+1):
            require(not sum((p*Y**ee[i-k+2*n-1] for p, k in zip(row, cols)), P()),
                    'exact original polynomial equation')


def specialize(row, L, primitive=False):
    v = [sum(int(a)*8**j*9**(L-j) for j, a in enumerate(p)) for p in row]
    if primitive:
        g = math.gcd(*v)
        require(g > 0, 'nonzero specialization')
        v = [a//g for a in v]
    return v


def budget(n):
    return 9**(n*n+1)*2**(16*n*n)


def free_columns(n, ee):
    h = 1 if ee[2*n] == 0 else 0
    c = 1-h
    piv = list(range(c, c+n))
    return piv, [k for k in range(2*n+1) if k not in piv]


def certificate(d):
    n = d['n']
    ee = d.get('exponents') or exponents(d['bits'], n)
    rows = [[P(p) for p in row] for row in d['basis']]
    require(len(rows) == n+1, 'minimal-basis cardinality')
    relations(n, ee, rows)
    leading = [lead(r) for r in rows]
    require(len({k for _, k in leading}) == n+1, 'distinct leading positions')
    degs = sorted(a for a, _ in leading)
    modular, _ = module_basis(n, ee, d.get('good_prime', 1073741827))
    require(degs == sorted(lead(r)[0] for r in modular) == sorted(d['degrees']),
            'characteristic-zero indices: exact lifts and complete modular upper bound')
    specs = [specialize(r, lead(r)[0], True) for r in rows]
    require(flint.fmpz_mat(specs).rank() == n+1, 'independent specialization')
    return ee, rows, degs


def coefficient_rows(d):
    n, L = d['n'], d['L']
    require(all(len(r) == (2*n+1)*(L+1) for r in d['basis']), 'coefficient coverage')
    return [[P(r[k*(L+1):(k+1)*(L+1)]) for k in range(2*n+1)] for r in d['basis']]
