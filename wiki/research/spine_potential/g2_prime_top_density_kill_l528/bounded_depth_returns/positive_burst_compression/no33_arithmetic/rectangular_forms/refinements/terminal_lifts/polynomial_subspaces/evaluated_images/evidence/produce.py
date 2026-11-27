"""Exact sparse unit elimination before integral polynomial-kernel saturation.

Only unimodular variable eliminations and division of homogeneous equations
by their contents occur. Every returned vector is replayed in the original
polynomial equations. This is a native experiment, not a uniform bound.
"""

from __future__ import annotations

import heapq
import json
import math
import os
import time
from pathlib import Path

import flint
from util.algebra import log2int, require, setup, word


def eliminate(rows, N):
    cols = [set() for _ in range(N)]
    for i, row in enumerate(rows):
        for j in row:
            cols[j].add(i)
    version = [0] * len(rows)
    heap = []

    def enqueue(i):
        version[i] += 1
        row = rows[i]
        if not row:
            return
        g = math.gcd(*row.values())
        if g > 1:
            for j in row:
                row[j] //= g
        if any((abs(v) == 1 for v in row.values())):
            heapq.heappush(heap, (len(row), i, version[i]))

    for i in range(len(rows)):
        enqueue(i)
    eliminated = []
    while heap:
        _, i, vi = heapq.heappop(heap)
        if vi != version[i] or not rows[i]:
            continue
        row = rows[i]
        candidates = [j for j, v in row.items() if abs(v) == 1]
        if not candidates:
            continue
        p = min(candidates, key=lambda j: (len(cols[j]), j))
        sign = row[p]
        expr = {j: -sign * v for j, v in row.items() if j != p}
        eliminated.append((p, expr))
        for j in row:
            cols[j].remove(i)
        rows[i] = {}
        for k in list(cols[p]):
            other = rows[k]
            a = other.pop(p)
            cols[p].remove(k)
            for j, x in expr.items():
                old = other.get(j, 0)
                new = old + a * x
                if new:
                    other[j] = new
                    if not old:
                        cols[j].add(k)
                elif old:
                    del other[j]
                    cols[j].remove(k)
            enqueue(k)
    pivotset = {p for p, expr in eliminated}
    free = [j for j in range(N) if j not in pivotset]
    return (eliminated, free, [row for row in rows if row])


def run(name, n, L, output, wide=False, Mnew=None):
    started = time.monotonic()
    M, eps, u, c = setup(name, n)
    if Mnew is not None:
        M = Mnew
        eps = word(name, M + 2 * n + 2)
        C = [0]
        for digit in eps:
            C.append(C[-1] + digit)

        def u(h):
            return h * (h - 1) // 2 + C[M + h] - C[M]

        c0 = n // 2 + 1
        c = c0 + int((eps[M - c0], eps[M + 1 - c0]) == (1, 0))
    if wide:
        c = 2 + int((eps[M - 2], eps[M - 1]) == (1, 0))
    labels = list(range(c, 2 * n + 1))
    m = len(labels)
    N = m * (L + 1)
    equations = {}
    for i in range(1, n + 1):
        for a, k in enumerate(labels):
            for j in range(L + 1):
                equations.setdefault((i, u(i - k) + j), {})[a * (L + 1) + j] = 1
    elim, free, sparse = eliminate(list(equations.values()), N)
    print(
        json.dumps(
            dict(
                stage='units',
                n=n,
                L=L,
                c=c,
                original_variables=N,
                eliminated=len(elim),
                rows=len(sparse),
                cols=len(free),
                max_entry_bits=max(
                    (abs(x).bit_length() for r in sparse for x in r.values()), default=0
                ),
                seconds=time.monotonic() - started,
            )
        ),
        flush=True,
    )
    ind = {j: a for a, j in enumerate(free)}
    core = []
    for row in sparse:
        dense = [0] * len(free)
        for j, x in row.items():
            dense[ind[j]] = x
        core.append(dense)
    if core:
        if os.environ.get('USE_HNF') == '1':
            red, T = flint.fmpz_mat(core).transpose().hnf(transform=True)
        else:
            red, T = flint.fmpz_mat(core).transpose().lll(transform=True)
        require(abs(int(T.det())) == 1, 'exact construction identity')
        require(
            T * flint.fmpz_mat(core).transpose() == red, 'exact construction identity'
        )
        K = [
            list(map(int, T.tolist()[i]))
            for i, row in enumerate(red.tolist())
            if not any(row)
        ]
        require(red.rank() == len(free) - len(K), 'complete residual saturation rank')
    else:
        K = [[int(i == j) for j in range(len(free))] for i in range(len(free))]
    print(
        json.dumps(
            dict(stage='saturated', rank=len(K), seconds=time.monotonic() - started)
        ),
        flush=True,
    )
    full = []
    for f in K:
        v = [0] * N
        for j, x in zip(free, f):
            v[j] = x
        for p, expr in reversed(elim):
            v[p] = sum((x * v[j] for j, x in expr.items()))
        full.append(v)
    print(
        json.dumps(
            dict(
                stage='lifted',
                max_height_bits=max(
                    (abs(x).bit_length() for r in full for x in r), default=0
                ),
                seconds=time.monotonic() - started,
            )
        ),
        flush=True,
    )
    B, Tb = flint.fmpz_mat(full).lll(transform=True)
    require(abs(int(Tb.det())) == 1, 'exact construction identity')
    require(Tb * flint.fmpz_mat(full) == B, 'exact construction identity')
    best = None
    coeffheights = []
    oddcount = 0
    images = []
    for vr in B.tolist():
        v = list(map(int, vr))
        for i in range(1, n + 1):
            row = {}
            for a, k in enumerate(labels):
                for j, x in enumerate(v[a * (L + 1) : (a + 1) * (L + 1)]):
                    if x:
                        e = u(i - k) + j
                        row[e] = row.get(e, 0) + x
            require(not any(row.values()), 'exact construction identity')
        coeffheights.append(max(map(abs, v)))
        spec = [
            sum((v[a * (L + 1) + j] * 8**j * 9 ** (L - j) for j in range(L + 1)))
            for a in range(m)
        ]
        images.append(spec)
        if v[n * (L + 1)] % 2:
            oddcount += 1
            norm = max(map(abs, spec))
            if best is None or norm < best[0]:
                best = (norm, v, spec)
    Ji, Ui = flint.fmpz_mat(images).lll(transform=True)
    require(abs(int(Ui.det())) == 1, 'exact construction identity')
    require(Ui * flint.fmpz_mat(images) == Ji, 'exact construction identity')
    J = [list(map(int, r)) for r in Ji.tolist() if any(r)]
    preimages = []
    brows = B.tolist()
    for j, vr in enumerate(Ji.tolist()):
        if not any(vr):
            continue
        weights = list(map(int, Ui.tolist()[j]))
        preimages.append(
            [
                sum((a * int(brows[k][t]) for k, a in enumerate(weights) if a))
                for t in range(N)
            ]
        )
    image_odd = [r for r in J if r[n] % 2]
    best_image = min(image_odd, key=lambda r: max(map(abs, r))) if image_odd else None
    sr = []
    for i in range(1, n + 1):
        us = [u(i - k) for k in labels]
        sr.append([8 ** (a - min(us)) * 9 ** (max(us) - a) for a in us])
    red, Ts = flint.fmpz_mat(sr).transpose().lll(transform=True)
    require(abs(int(Ts.det())) == 1, 'exact construction identity')
    require(
        Ts * flint.fmpz_mat(sr).transpose() == red,
        'specialized transformation identity',
    )
    KK = [
        list(map(int, Ts.tolist()[i]))
        for i, row in enumerate(red.tolist())
        if not any(row)
    ]
    KK = flint.fmpz_mat(KK).lll()
    image_index = None
    if len(J) == KK.nrows():
        JM = flint.fmpz_mat(J)
        detJ = int((JM * JM.transpose()).det())
        detK = int((KK * KK.transpose()).det())
        require(detJ % detK == 0, 'exact construction identity')
        image_index = math.isqrt(detJ // detK)
        require(
            image_index * image_index == detJ // detK, 'exact construction identity'
        )
    result = dict(
        stage='result',
        name=name,
        n=n,
        M=M,
        c=c,
        L=L,
        rank=len(full),
        height_min=min(coeffheights, default=0),
        height_max=max(coeffheights, default=0),
        odd_count=oddcount,
        best_odd_bits=log2int(best[0]) if best else None,
        image_rank=len(J),
        image_index=str(image_index),
        image_best_odd_bits=log2int(max(map(abs, best_image))) if best_image else None,
        log2_Rn=log2int(9 ** (n * n + 1) * 2 ** (16 * n * n)),
        seconds=time.monotonic() - started,
    )
    suffix = '' if Mnew is None else f'_M{M}'
    output.mkdir(parents=True, exist_ok=True)
    path = output / f'unit_{name}_{n}_{L}_{c}{suffix}_witness.json'
    path.write_text(
        json.dumps(
            dict(
                result=result,
                odd_witness=None
                if best is None
                else dict(coefficients=best[1], specialization=list(map(str, best[2]))),
                image_basis=[[str(x) for x in r] for r in J],
                image_preimages=preimages,
                image_odd_witness=None
                if best_image is None
                else list(map(str, best_image)),
            )
        )
    )
    print(json.dumps(result), flush=True)


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('word', choices=['tm', 'p10'])
    parser.add_argument('n', type=int)
    parser.add_argument('degree', type=int)
    parser.add_argument('--anchor', type=int)
    parser.add_argument('--wide', action='store_true')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    run(args.word, args.n, args.degree, args.output, args.wide, args.anchor)
