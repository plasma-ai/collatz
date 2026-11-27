"""Exact rational kernels for finite binary-window affine profile rules.

All widths 1--4 and all current-letter positions are checked. The
arbitrary-width theorem requires its separate mathematical proof."""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from .core import require as need


def rref(matrix):
    rows = [list(map(Fraction, r)) for r in matrix]
    pivots = []
    ncols = len(rows[0])
    cur = 0
    for c in range(ncols):
        hit = next((r for r in range(cur, len(rows)) if rows[r][c]), None)
        if hit is None:
            continue
        rows[cur], rows[hit] = rows[hit], rows[cur]
        scale = rows[cur][c]
        rows[cur] = [v / scale for v in rows[cur]]
        for r in range(len(rows)):
            if r == cur or not rows[r][c]:
                continue
            scale = rows[r][c]
            rows[r] = [v - scale * w for v, w in zip(rows[r], rows[cur])]
        pivots.append(c)
        cur += 1
        if cur == len(rows):
            break
    return rows, pivots


def nullspace(matrix):
    rows, pivots = rref(matrix)
    ncols = len(matrix[0])
    out = []
    for c in range(ncols):
        if c in pivots:
            continue
        v = [Fraction(0)] * ncols
        v[c] = Fraction(1)
        for r, p in enumerate(pivots):
            v[p] = -rows[r][c]
        need(
            all(sum(a * b for a, b in zip(row, v)) == 0 for row in matrix),
            "exact kernel vector",
        )
        out.append(v)
    return out


def test(width, current):
    states = list(product((1, 2), repeat=width))
    ix = {s: i for i, s in enumerate(states)}
    n = len(states)
    edges = []
    for s in states:
        for nextbit in (1, 2):
            t = s[1:] + (nextbit,)
            edges.append((ix[s], ix[t], s[current]))
    # [u_0,...,u_(n-1),v_0,...,v_(n-1),lambda]
    matrix = []
    for s, t, e in edges:
        row = [0] * (2 * n + 1)
        row[s] += 1
        row[-1] -= 1
        row[n + t] -= 1 << e
        row[n + s] += 3
        matrix.append(row)
        if e == 1:
            row = [0] * (2 * n + 1)
            row[s] += 1
            row[t] -= 1
            matrix.append(row)
    basis = nullspace(matrix)
    projected = [v[:n] for v in basis]
    # The row span of projected vectors is exactly the space of u values.
    reduced, pivots = rref(projected)
    projected_basis = [row for row in reduced if any(row)]
    constants_only = all(len(set(v)) == 1 for v in projected_basis)
    need(
        all(len(set(v[:n])) == 1 for v in basis) == constants_only,
        "projected constant criterion",
    )
    # u=1, lambda=1, v=0 is always an exact identity solution.
    identity = [1] * n + [0] * n + [1]
    need(
        all(sum(a * b for a, b in zip(row, identity)) == 0 for row in matrix),
        "identity solution retained",
    )
    return dict(
        width=width,
        current=current,
        states=n,
        edges=len(edges),
        kernel_dimension=len(basis),
        u_dimension=len(pivots),
        constants_only=constants_only,
        projected_basis=[[str(x) for x in row] for row in projected_basis],
    )


def run():
    return dict(
        rows=[test(width, current) for width in range(1, 5) for current in range(width)]
    )
