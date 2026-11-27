"""Complete residual chart, using the joint-boundary unit-pivot traversal.

The residual HNF is unimodular; LLL is applied before the complete lift.
"""

from __future__ import annotations

import json
import heapq
import math
import time

from coefficients import system
from core import evaluate, phi_bits, poly_kernel_ok, require
from flint import ctx, fmpz_mat, fmpz_poly as P, nmod_mat

ctx.threads = 1


def eliminate(n, bits, t, *, integral_basis=True):
    """Retain all equations, then return integral representatives.

    The default HNF completion gives the full integral kernel. Setting
    integral_basis=False uses primitive integer representatives of a rational
    nullspace; it gives no saturation or height claim. That mode constructs
    existence witnesses only, which are checked separately in full.
    """
    ph = phi_bits(n, bits)
    coords, eq = system(n, ph, t)
    rows = []
    for v in eq.values():
        rr = {}
        while v:
            b = v & -v
            rr[b.bit_length() - 1] = 1
            v -= b
        rows.append(rr)
    N = len(coords)
    cols = [set() for _ in coords]
    for i, row in enumerate(rows):
        for v in row:
            cols[v].add(i)
    hist = []
    maxentry = 1
    maxwidth = 0
    start = time.time()
    queue = [(len(row), i) for i, row in enumerate(rows)]
    heapq.heapify(queue)
    while True:
        if integral_basis:
            best = None
            for i, row in enumerate(rows):
                for v, c in row.items():
                    if abs(c) == 1:
                        score = (len(row) - 1) * (len(cols[v]) - 1)
                        candidate = (score, len(row), len(cols[v]), i, v)
                        if best is None or candidate < best:
                            best = candidate
        else:
            best = None
            while queue:
                size, i = heapq.heappop(queue)
                row = rows[i]
                if size != len(row) or not row:
                    continue
                units = [v for v, c in row.items() if abs(c) == 1]
                if units:
                    v = min(units, key=lambda v: (len(cols[v]), v))
                    best = (0, 0, 0, i, v)
                    break
        if best is None:
            break
        _, _, _, i, v = best
        pivot = rows[i]
        c = pivot[v]
        rest = {w: -a * c for w, a in pivot.items() if w != v}
        maxwidth = max(maxwidth, len(rest))
        hist.append((v, rest))
        affected = list(cols[v])
        for j in affected:
            if j == i:
                continue
            row = rows[j]
            q = row.pop(v)
            for w, a in rest.items():
                old = row.get(w, 0)
                new = old + q * a
                if new:
                    row[w] = new
                    cols[w].add(j)
                    maxentry = max(maxentry, abs(new))
                elif old:
                    del row[w]
                    cols[w].discard(j)
            if not integral_basis:
                heapq.heappush(queue, (len(row), j))
        for w in pivot:
            cols[w].discard(i)
        cols[v].clear()
        rows[i] = {}
    pivots = {v for v, _ in hist}
    free = [v for v in range(N) if v not in pivots]
    rem = [row for row in rows if row]
    info = dict(
        n=n,
        t=t,
        variables=N,
        equations=len(eq),
        pivots=len(hist),
        free=len(free),
        residual_rows=len(rem),
        maxentry=maxentry,
        maxwidth=maxwidth,
        seconds=round(time.time() - start, 2),
    )
    print(json.dumps(dict(stage="elimination", **info)), flush=True)
    if rem:
        ar = fmpz_mat([[row.get(f, 0) for f in free] for row in rem])
        if integral_basis:
            H, U = ar.transpose().hnf(transform=True)
            require(
                U * ar.transpose() == H and abs(U.det()) == 1, "Complete residual HNF"
            )
            base = [
                [int(U[i, j]) for j in range(len(free))]
                for i in range(H.nrows())
                if all(H[i, j] == 0 for j in range(H.ncols()))
            ]
            require(
                len(base) == len(free) - ar.rank(),
                "Exact check: len(base) == len(free) - ar.rank()",
            )
        else:
            kernel, nullity = ar.nullspace()
            require(
                ar * kernel == fmpz_mat(ar.nrows(), kernel.ncols()),
                "Exact residual rational kernel",
            )
            base = []
            for j in range(nullity):
                row = [int(kernel[i, j]) for i in range(len(free))]
                content = math.gcd(*row)
                require(content > 0, "Nonzero residual direction")
                base.append([x // content for x in row])
    else:
        base = [[int(i == j) for j in range(len(free))] for i in range(len(free))]
    print(
        json.dumps(
            dict(
                stage="kernel",
                n=n,
                t=t,
                dim=len(base),
                seconds=round(time.time() - start, 2),
            )
        ),
        flush=True,
    )

    info["residual_raw_bits"] = max(
        (abs(a).bit_length() for row in base for a in row), default=0
    )
    if base:
        BF = fmpz_mat(base)
        BL, BT = BF.lll(transform=True)
        require(BT * BF == BL, "Residual LLL exact transform")
        require(abs(BT.det()) == 1, "Residual LLL unimodular")
        base = [[int(BL[i, j]) for j in range(BL.ncols())] for i in range(BL.nrows())]
        if rem:
            require(
                ar * BL.transpose() == fmpz_mat(ar.nrows(), BL.nrows()),
                "Reduced residual kernel",
            )
    path_count = [1] * N
    depth = [0] * N
    for v, rest in reversed(hist):
        path_count[v] = sum(abs(a) * path_count[w] for w, a in rest.items())
        depth[v] = 1 + max((depth[w] for w in rest), default=0)
    maxpath = max(
        sum(path_count[j] for j, (kk, e) in enumerate(coords) if kk == k)
        for k in range(2 * n + 1)
    )
    info["dependency_depth"] = max(depth)
    info["path_factor"] = maxpath
    info["path_factor_bits"] = maxpath.bit_length()
    info["residual_reduced_bits"] = max(
        (abs(a).bit_length() for row in base for a in row), default=0
    )
    info["lift_bounds"] = [
        max((abs(a) for a in row), default=0) * maxpath for row in base
    ]
    info["free_heights"] = [max((abs(a) for a in row), default=0) for row in base]

    global captured
    captured = dict(
        coords=coords, free=free, hist=hist, base=base, maxpath=maxpath, eq=eq
    )

    lift = []
    for vfree in base:
        vec = [0] * N
        for f, c in zip(free, vfree):
            vec[f] = c
        for v, rest in reversed(hist):
            vec[v] = sum((a * vec[w] for w, a in rest.items()))
        require(
            all(
                sum(vec[j] for j in range(N) if row >> j & 1) == 0
                for row in eq.values()
            ),
            "Exact check: all((sum((vec[j] for j in range(N) if row >> j & 1)) == 0 for row in eq.values()))",
        )
        lift.append(vec)
    if not lift:
        return (info, [])
    info["raw_maxbits"] = max(abs(x).bit_length() for v in lift for x in v)
    print(
        json.dumps(
            dict(
                stage="lifted",
                n=n,
                t=t,
                dim=len(lift),
                bits=info["raw_maxbits"],
                seconds=round(time.time() - start, 2),
            )
        ),
        flush=True,
    )
    LL = fmpz_mat(lift)
    out = []
    for i in range(LL.nrows()):
        pol = [[] for _ in range(2 * n + 1)]
        for j, (k, e) in enumerate(coords):
            if len(pol[k]) <= e:
                pol[k] += [0] * (e + 1 - len(pol[k]))
            pol[k][e] = int(LL[i, j])
        R = list(map(P, pol))
        require(poly_kernel_ok(n, ph, R), "Exact check: poly_kernel_ok(n, ph, R)")
        out.append(R)
    info["lll_maxl1bits"] = round(
        math.log2(max(sum(abs(int(a)) for a in p.coeffs()) for R in out for p in R)), 3
    )
    jets = [
        [int(R[k][(4 * n * n - k * k + 3) // 4]) for k in range(2 * n + 1)] for R in out
    ]
    info["jet_rank2"] = nmod_mat(jets, 2).rank()
    info["point_rank"] = fmpz_mat([evaluate(R) for R in out]).rank()
    info["total_seconds"] = round(time.time() - start, 2)
    return (info, out)
