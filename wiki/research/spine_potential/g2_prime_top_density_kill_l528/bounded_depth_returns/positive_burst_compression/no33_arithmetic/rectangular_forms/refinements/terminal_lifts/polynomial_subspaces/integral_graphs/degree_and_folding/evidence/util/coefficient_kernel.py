"""Exact coefficient-lattice reconstruction by unit pivots and transformation HNF."""
import heapq
import flint
from .polynomials import P, Y, exponents, require

def sat_kernel(core):
    a = flint.fmpz_mat(core)
    h, t = a.transpose().hnf(transform=True)
    require(h == t*a.transpose() and abs(int(t.det())) == 1,
            "unimodular HNF transformation")
    inds = [i for i in range(h.nrows()) if all(h[i,j] == 0 for j in range(h.ncols()))]
    z = flint.fmpz_mat([[t[i,j] for j in range(t.ncols())] for i in inds])
    require(z*a.transpose() == flint.fmpz_mat(z.nrows(),a.nrows()), "saturated core kernel")
    return [[int(z[i,j]) for j in range(z.ncols())] for i in range(z.nrows())]


def coefficient_basis(d):
    n, L, cols = (d['n'], d['L'], d['columns'])
    ee = exponents(d['bits'], n)
    m = len(cols)
    nv = m * (L + 1)
    rows = []
    for i in range(1, n + 1):
        U = [ee[i - k + 2 * n - 1] for k in cols]
        for e in range(min(U), max(U) + L + 1):
            row = {k * (L + 1) + e - u: 1 for k, u in enumerate(U) if 0 <= e - u <= L}
            if row:
                rows.append(row)
    incidence = [set() for _ in range(nv)]
    heap = []
    version = [0] * len(rows)
    for i, row in enumerate(rows):
        for k in row:
            incidence[k].add(i)
        heapq.heappush(heap, (len(row), i, 0))
    record = []
    while heap:
        _, i, v = heapq.heappop(heap)
        if v != version[i] or not rows[i]:
            continue
        row = rows[i]
        units = [k for k, a in row.items() if abs(a) == 1]
        if not units:
            continue
        k = min(units, key=lambda j: (len(incidence[j]), j))
        other = {j: a * row[k] for j, a in row.items() if j != k}
        record.append((k, other))
        for j in row:
            incidence[j].remove(i)
        rows[i] = {}
        version[i] += 1
        for a in list(incidence[k]):
            rr = rows[a]
            mult = rr.pop(k)
            incidence[k].remove(a)
            for j, b in other.items():
                old = rr.get(j, 0)
                new = old - mult * b
                if new:
                    rr[j] = new
                    if not old:
                        incidence[j].add(a)
                elif old:
                    del rr[j]
                    incidence[j].remove(a)
            version[a] += 1
            if rr and any((abs(b) == 1 for b in rr.values())):
                heapq.heappush(heap, (len(rr), a, version[a]))
    pivoted = {k for k, _ in record}
    free = [k for k in range(nv) if k not in pivoted]
    core = [[row.get(k, 0) for k in free] for row in rows if row]
    require(core == d['core'] and free == d['free'], 'retained core from exact unit elimination')
    if core:
        B = sat_kernel(core)
    else:
        B = [[int(i == j) for j in range(len(free))] for i in range(len(free))]
    F = []
    mod2_basis = []
    for b in B:
        v = [0] * nv
        for k, a in zip(free, b):
            v[k] = a
        for k, other in reversed(record):
            v[k] = -sum((a * v[j] for j, a in other.items()))
        P = flint.fmpz_poly
        Y = P([0, 1])
        polys = [P(v[k * (L + 1):(k + 1) * (L + 1)]) for k in range(m)]
        for i in range(1, n + 1):
            require(not sum((p * Y ** ee[i - k + 2 * n - 1] for k, p in zip(cols, polys)), P()), 'exact construction obligation')
        F.append(v[n * (L + 1):])
        mod2_basis.append([sum((int(a) % 2 << j for j, a in enumerate(p))) for p in polys])
    return mod2_basis
