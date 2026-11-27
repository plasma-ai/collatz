"""Integral unit substitutions and exact residual kernel constructions.

The HNF mode saturates before lifting and reduction. The rational free-column
mode spans without claiming saturation. Every lifted relation is checked.
"""

import heapq
import json
import time
from flint import fmpz_mat, ctx
from checks import require
from rectangular import cumulative, word, primitive, matrix, kernel_basis

ctx.threads = 1


def system(n, name, degree_scale=2, degree_override=None, anchor_scale=8):
    M, d, L = (anchor_scale * n, 2 * n, degree_scale * n * n)
    if degree_override is not None:
        L = degree_override
    if name.startswith('bits:'):
        local = [int(x) for x in name[5:]]
        require(len(local) == 3 * n, 'Exact obligation: len(local) == 3 * n')
        bits = [0] * (M + 4 * d + 100)
        bits[M - d : M + n] = local
    elif name == 'period10':
        bits = [int(x) for x in '1010010100'] * ((M + 4 * d + 200) // 10 + 1)
    else:
        bits = word(name, M + 4 * d + 100, M)
    C = cumulative(bits)
    rows = []
    for i in range(1, n + 1):
        e = [-k * i + k * (k + 1) // 2 + C[M + i - k] - C[M + i] for k in range(d + 1)]
        e = [v - min(e) for v in e]
        block = [{} for _ in range(L + max(e) + 1)]
        for k, ek in enumerate(e):
            for j in range(L + 1):
                block[ek + j][k * (L + 1) + j] = 1
        rows.extend(block)
    return (bits, rows, (d + 1) * (L + 1), L)


def run(
    n,
    name,
    complete=False,
    degree_scale=2,
    degree_override=None,
    anchor_scale=8,
    method='hnf',
):
    start = time.monotonic()
    bits, rows, N, L = system(n, name, degree_scale, degree_override, anchor_scale)
    M = anchor_scale * n
    original = [dict(r) for r in rows]
    cols = [set() for _ in range(N)]
    for i, row in enumerate(rows):
        for j in row:
            cols[j].add(i)
    heap = []

    def push(i):
        row = rows[i]
        choices = [(len(cols[j]), j) for j, a in row.items() if abs(a) == 1]
        if choices:
            clen, j = min(choices)
            heapq.heappush(heap, ((len(row) - 1) * (clen - 1), len(row), i, j))

    for i in range(len(rows)):
        push(i)
    recipes = []
    maxbits = 1
    while heap:
        cost, oldlen, i, j = heapq.heappop(heap)
        row = rows[i]
        if j not in row or abs(row[j]) != 1:
            continue
        actual = (len(row) - 1) * (len(cols[j]) - 1)
        if actual > cost or len(row) != oldlen:
            push(i)
            continue
        pivot = row[j]
        recipe = {k: -v * pivot for k, v in row.items() if k != j}
        recipes.append((j, recipe))
        targets = list(cols[j] - {i})
        affected = set()
        for ii in targets:
            rr = rows[ii]
            aa = rr.pop(j)
            cols[j].remove(ii)
            for k, v in recipe.items():
                new = rr.get(k, 0) + aa * v
                if new:
                    if k not in rr:
                        cols[k].add(ii)
                    rr[k] = new
                    maxbits = max(maxbits, abs(new).bit_length())
                elif k in rr:
                    del rr[k]
                    cols[k].remove(ii)
                affected.add(k)
            push(ii)
        for k in row:
            cols[k].remove(i)
        rows[i] = {}
        for k in affected:
            if len(cols[k]) <= 3:
                for ii in cols[k]:
                    push(ii)
        if len(recipes) % 500 == 0:
            print(
                'units',
                name,
                n,
                len(recipes),
                'maxbits',
                maxbits,
                'seconds',
                round(time.monotonic() - start, 2),
                flush=True,
            )
        if maxbits > 20000:
            raise RuntimeError('coefficient growth brake')
    remaining_rows = [r for r in rows if r]
    usedcols = sorted({j for r in remaining_rows for j in r})
    pivots = {j for j, _ in recipes}
    free = [j for j in range(N) if j not in pivots]
    red = fmpz_mat([[r.get(j, 0) for j in usedcols] for r in remaining_rows])
    out = dict(
        n=n,
        name=name,
        L=L,
        M=M,
        N=N,
        rows=len(rows),
        unit_pivots=len(recipes),
        residual_rows=len(remaining_rows),
        residual_columns=len(usedcols),
        residual_maxbits=max(
            (abs(v).bit_length() for r in remaining_rows for v in r.values()), default=0
        ),
        largest_intermediate_bits=maxbits,
        seconds=time.monotonic() - start,
    )
    print('residual', json.dumps(out), flush=True)
    if not complete:
        return out
    if remaining_rows:
        if method == 'rref':
            rr, den, rank = red.rref()
            pp = [
                next((j for j in range(red.ncols()) if rr[i, j])) for i in range(rank)
            ]
            pp_set = set(pp)
            kk = []
            for j in range(red.ncols()):
                if j in pp_set:
                    continue
                v = [0] * red.ncols()
                v[j] = int(den)
                for i, k in enumerate(pp):
                    v[k] = -int(rr[i, j])
                kk.append(primitive(v))
            KK = fmpz_mat(kk)
        else:
            KK, rank = kernel_basis(red)
        seed = [
            {j: int(KK[i, a]) for a, j in enumerate(usedcols) if KK[i, a]}
            for i in range(KK.nrows())
        ]
    else:
        rank = 0
        seed = []
    usedset = set(usedcols)
    seed.extend(({j: 1} for j in free if j not in usedset))
    lifted = []
    for rr in seed:
        rr = dict(rr)
        for j, recipe in reversed(recipes):
            v = sum((a * rr.get(k, 0) for k, a in recipe.items()))
            if v:
                rr[j] = v
        require(
            all(
                (
                    sum((a * rr.get(j, 0) for j, a in row.items())) == 0
                    for row in original
                )
            ),
            'Exact obligation: all((sum((a * rr.get(j, 0) for j, a in row.items())) == 0 for row in original))',
        )
        lifted.append([rr.get(j, 0) for j in range(N)])
    print('lifted', len(lifted), 'seconds', time.monotonic() - start, flush=True)
    K = fmpz_mat(lifted)
    if method != 'rref':
        K = K.lll()
    weights = [8**j * 9 ** (L - j) for j in range(L + 1)]
    vals = []
    original_local = matrix(bits, M, 2 * n, range(1, n + 1))
    maxpoly = 0
    for i in range(K.nrows()):
        coeff = [int(K[i, j]) for j in range(N)]
        ph = max(map(abs, coeff))
        maxpoly = max(maxpoly, ph)
        raw = [
            sum((coeff[k * (L + 1) + j] * weights[j] for j in range(L + 1)))
            for k in range(2 * n + 1)
        ]
        if not any(raw):
            continue
        rr = primitive(raw)
        require(
            original_local * fmpz_mat([rr]).transpose() == fmpz_mat(n, 1),
            'Exact obligation: original_local * fmpz_mat([rr]).transpose() == fmpz_mat(n, 1)',
        )
        vals.append((max(map(abs, rr)), rr, ph, coeff))
    vals.sort(key=lambda x: x[0])
    selected = []
    for height, rr, ph, coeff in vals:
        if fmpz_mat([v['r'] for v in selected] + [rr]).rank() == len(selected):
            continue
        E = M * M + 6 * M + 4 * n * n - 2 * n
        V = 3 * M * (M + 2 * n + 1) // 2 + 7 * (M + n + 1)
        selected.append(
            dict(
                r=rr,
                poly_height=ph,
                height_bits=height.bit_length(),
                coefficients=coeff,
                conservative_margin=V - (5 * height * 3**E).bit_length(),
            )
        )
        if len(selected) == n + 1:
            break
    out.update(
        rank=len(recipes) + rank,
        nullity=K.nrows(),
        max_poly_height=maxpoly,
        method=method,
        saturated=method != 'rref',
        selected=selected,
        selected_rank=len(selected),
        seconds=time.monotonic() - start,
    )
    print(
        'result',
        name,
        n,
        'poly height bits',
        maxpoly.bit_length(),
        'rank',
        len(selected),
        'last bits',
        max((x['height_bits'] for x in selected)),
        'min margin',
        min((x['conservative_margin'] for x in selected)),
        'seconds',
        out['seconds'],
        flush=True,
    )
    return out
