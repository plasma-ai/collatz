"""Exact finite obligations; called by the adjacent evidence entry point."""

from bank_paths import ROOT
from phase_guard import require
from collections import Counter
from pathlib import Path
import json
import sys
from flint import ctx, fmpq, fmpq_mat
from phase_orbits import complete, orbit, full_pd
from phase_windows import basis, optimize
from phase_filters import autocor

ctx.threads = 1


def test(n, a, c, A, B, r):
    tail, K, p = complete(n, a, c)
    xs = orbit(n, max(B + 3, len(tail)), a, c)
    V = 3 if c == -1 else 2
    starts = full_pd(xs, K, p, V)
    sa, sb = (basis(xs[:A], starts, r), basis(xs[:B], starts, r))
    born = [v for v in sb if v not in sa]
    if not born:
        return dict(n=n, a=a, c=c, A=A, B=B, r=r, no_new_columns=True)
    lam = fmpq(1, 4**r)
    Go, qo, bo = optimize(xs[:B], sa, lam)
    G, q, b = optimize(xs[:B], sb, lam)
    labels = ["ee", "eo", "oe", "oo", "source", "minus_terminal"]
    parts = {key: Counter() for key in labels}
    for i in range(B):
        for j in range(B):
            label = ("o" if xs[i] % 2 else "e") + ("o" if xs[j] % 2 else "e")
            parts[label][j - i, xs[j + 1] - xs[i + 1]] += 1
    for h in range(B):
        parts["source"][h, xs[h] - xs[0]] += 1
        parts["minus_terminal"][h, xs[B] - xs[B - h]] -= 1
        if h:
            parts["source"][-h, xs[0] - xs[h]] += 1
            parts["minus_terminal"][-h, xs[B - h] - xs[B]] -= 1
    original = autocor(xs[:B])
    allkeys = set(original) | {v for part in parts.values() for v in part}
    require(
        all(
            (original[v] == sum((part[v] for part in parts.values())) for v in allkeys)
        ),
        "all((original[v] == sum((part[v] for part in parts.values())) for v in allkeys))",
    )
    cross_parts = [
        fmpq_mat(
            [[lam * parts[key][u[0] - v[0], u[1] - v[1]] for v in born] for u in sa]
        )
        for key in labels
    ]
    cross = sum(cross_parts, fmpq_mat(len(sa), len(born)))
    direct = fmpq_mat([[G[sb.index(u), sb.index(v)] for v in born] for u in sa])
    require(cross == direct, "cross == direct")
    D = fmpq_mat([[G[sb.index(u), sb.index(v)] for v in born] for u in born])
    Sigma = D - cross.transpose() * Go.solve(cross)
    Z = fmpq_mat(
        [
            [
                sum((cross_parts[j][i, k] * qo[i, 0] for i in range(len(sa))))
                for j in range(len(labels))
            ]
            for k in range(len(born))
        ]
    )
    terms = Z.transpose() * Sigma.solve(Z)
    total = sum((terms[i, j] for i in range(6) for j in range(6)))
    diag = sum((terms[i, i] for i in range(6)))
    require(total == bo - b and total >= 0, "total == bo - b and total >= 0")
    negative = [
        dict(
            first=labels[i],
            second=labels[j],
            value=str(2 * terms[i, j]),
            approx=float(2 * terms[i, j]),
        )
        for i in range(6)
        for j in range(i + 1, 6)
        if terms[i, j] < 0
    ]
    negative.sort(key=lambda v: v["approx"])
    return dict(
        n=n,
        a=a,
        c=c,
        A=A,
        B=B,
        r=r,
        A_pd=A in starts,
        B_pd=B in starts,
        gain=str(total),
        sum_separate_energies=str(diag),
        approx=dict(gain=float(total), separate=float(diag), cross=float(total - diag)),
        labels=labels,
        terms=[[str(terms[i, j]) for j in range(6)] for i in range(6)],
        negative_cross_terms=negative,
    )


def run():
    configs = [
        (1, 3, 1, 4, 8),
        (1, 3, 1, 8, 16),
        (16, 3, 1, 4, 8),
        (27, 3, 1, 64, 70),
        (27, 3, 1, 70, 128),
        (2**14, 3, 1, 4, 8),
        ((4**8 - 1) // 3, 3, 1, 4, 8),
        (5, 3, -1, 7, 16),
        (13, 5, 1, 16, 32),
    ]
    rows = []
    for cfg in configs:
        for r in [0, 2, 4]:
            result = test(*cfg, r)
            rows.append(result)
    return rows
