"""Complete saturated residual lattice and full integral lifts.

All original coefficient equations are kept. Only unit pivots are eliminated;
HNF completes the residual integral kernel. Optional reduction occurs before
lifting, with its unimodular transformation checked. No numerical minimum is
asserted. The implementation follows the literal coefficient specification.
"""

from __future__ import annotations

from arithmetic import P, fmpz_mat, phi_bits, poly_kernel_ok, require, window_ok
from coefficients import system


def construct(n, bits, t, *, reduce=False):
    coords, equations = system(n, phi_bits(n, bits), t)
    rows = []
    for encoded in equations.values():
        row = {}
        while encoded:
            bit = encoded & -encoded
            row[bit.bit_length() - 1] = 1
            encoded -= bit
        rows.append(row)
    columns = [set() for _ in coords]
    for i, row in enumerate(rows):
        for v in row:
            columns[v].add(i)
    history = []
    while True:
        best = None
        for i, row in enumerate(rows):
            for v, c in row.items():
                if abs(c) == 1:
                    score = (
                        (len(row) - 1) * (len(columns[v]) - 1),
                        len(row),
                        len(columns[v]),
                        i,
                        v,
                    )
                    if best is None or score < best:
                        best = score
        if best is None:
            break
        _, _, _, i, v = best
        pivot = rows[i]
        rest = {w: -a * pivot[v] for w, a in pivot.items() if w != v}
        history.append((v, rest))
        for j in list(columns[v]):
            if j == i:
                continue
            row = rows[j]
            factor = row.pop(v)
            for w, a in rest.items():
                old = row.get(w, 0)
                new = old + factor * a
                if new:
                    row[w] = new
                    columns[w].add(j)
                elif old:
                    del row[w]
                    columns[w].discard(j)
        for w in pivot:
            columns[w].discard(i)
        columns[v].clear()
        rows[i] = {}
    pivots = {v for v, _ in history}
    free = [v for v in range(len(coords)) if v not in pivots]
    remaining = [row for row in rows if row]
    if remaining:
        matrix = fmpz_mat([[row.get(f, 0) for f in free] for row in remaining])
        H, U = matrix.transpose().hnf(transform=True)
        require(
            U * matrix.transpose() == H and abs(int(U.det())) == 1,
            'unimodular residual HNF',
        )
        zero = [
            i for i in range(H.nrows()) if all(H[i, j] == 0 for j in range(H.ncols()))
        ]
        basis = (
            fmpz_mat([[int(U[i, j]) for j in range(len(free))] for i in zero])
            if zero
            else fmpz_mat(0, len(free))
        )
        require(len(zero) == len(free) - matrix.rank(), 'full residual nullity')
    else:
        matrix = fmpz_mat(0, len(free))
        basis = (
            fmpz_mat(
                [[int(i == j) for j in range(len(free))] for i in range(len(free))]
            )
            if free
            else fmpz_mat(0, 0)
        )
    if reduce and basis.nrows():
        reduced, transform = basis.lll(transform=True)
        require(
            transform * basis == reduced and abs(int(transform.det())) == 1,
            'unimodular reduction before lifting',
        )
        basis = reduced
    require(
        matrix * basis.transpose() == fmpz_mat(matrix.nrows(), basis.nrows()),
        'every residual equation',
    )
    paths = [1] * len(coords)
    for v, rest in reversed(history):
        paths[v] = sum(abs(a) * paths[w] for w, a in rest.items())
    path_factor = max(
        sum(paths[j] for j, (kk, _) in enumerate(coords) if kk == k)
        for k in range(2 * n + 1)
    )
    out = []
    for i in range(basis.nrows()):
        full = [0] * len(coords)
        for j, f in enumerate(free):
            full[f] = int(basis[i, j])
        for v, rest in reversed(history):
            full[v] = sum(a * full[w] for w, a in rest.items())
        row = [P([]) for _ in range(2 * n + 1)]
        for j, (k, e) in enumerate(coords):
            row[k][e] = full[j]
        require(
            window_ok(n, t, row) and poly_kernel_ok(n, phi_bits(n, bits), row),
            'all original equations and both boundaries',
        )
        out.append(row)
    return out, dict(
        coords=coords, free=free, history=history, basis=basis, path_factor=path_factor
    )
