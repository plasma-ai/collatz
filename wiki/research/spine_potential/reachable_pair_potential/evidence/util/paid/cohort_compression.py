"""Test and use exact aggregation by the last active own record.

The normalized payment column of q_(y,r) is independent of y after
division by its actual h_r(y)^2.  This is checked exactly, not assumed
from a residue or real interval average.  Two source classes can then
be allocated at each record, with an exact original-source expansion.
"""
import json, sys
from pathlib import Path
from collections import defaultdict
from fractions import Fraction as F
from .allocation_lp import build as basic_build
from .full_slack import build as full_build
from util.clipped_records import forest
ROOT = Path(__file__).resolve().parents[2] / 'assets' / 'paid'
sys.set_int_max_str_digits(100000)

def geometry(N, full):
    variables, rows, records = (full_build if full else basic_build)(N)
    incoming = dict(records)
    active = sorted(incoming)
    col = defaultdict(dict)
    for j, (coeff, k, z) in enumerate(rows):
        for i, a in coeff.items():
            if a:
                col[i][j] = a
    universal = {}
    counts = defaultdict(int)
    for i, (y, r, p) in enumerate(variables):
        h2 = incoming[r][y][0]
        normalized = {j: a / h2 for j, a in col[i].items()}
        if r in universal:
            if not normalized == universal[r]:
                raise ValueError(('source-dependent column', y, r))
        else:
            universal[r] = normalized
        counts[r] += 1
    aggregate = [({}, k, z) for c, k, z in rows]
    for r, column in universal.items():
        for j, a in column.items():
            aggregate[j][0][r] = a
    edges = forest(N)
    parents = defaultdict(list)
    for n in range(1, N + 1):
        if edges[n] and edges[n][0] <= N:
            z, o, m, b = edges[n]
            parents[z].append((n, F(3 ** (2 * o), 1 << 2 * m)))
    return (variables, rows, incoming, active, aggregate, edges, parents, counts)

def stocks(N, active, parents, U):
    W = [F(1)] * (N + 1)
    A = [F(0)] * (N + 1)
    active = set(active)
    for z in range(1, N + 1):
        A[z] = sum((k * W[n] for n, k in parents[z]), F(0))
        if z in active:
            if not 0 <= U[z] <= A[z]:
                raise ValueError(('aggregate retention', z))
            W[z] = 1 + U[z]
        else:
            W[z] = 1 + A[z]
    return (W, A)

def priority(Y, N, g, U):
    variables, rows, incoming, active, aggregate, edges, parents, counts = g
    W, A = stocks(N, active, parents, U)
    O = [F(0)] * (N + 1)
    T = [F(0)] * (N + 1)
    for z in range(1, N + 1):
        birth = F(int(z > Y))
        arrivals = sum((k * O[n] for n, k in parents[z]), F(0))
        O[z] = birth + min(arrivals, W[z] - 1)
        T[z] = W[z] - O[z]
        if not T[z] >= int(z <= Y):
            raise ValueError('exact mathematical obligation failed')
    qnew = [F(0)] * len(variables)
    for z in active:
        arrivals = [F(0), F(0)]
        for y, (h2, p, i) in incoming[z].items():
            arrivals[int(y > Y)] += h2 * (qnew[p] if p is not None else 1)
        retained = [T[z] - int(z <= Y), O[z] - int(z > Y)]
        ratios = [retained[c] / arrivals[c] if arrivals[c] else F(0) for c in (0, 1)]
        if not all((0 <= x <= 1 for x in ratios)):
            raise ValueError('exact mathematical obligation failed')
        if not sum(arrivals, F(0)) == A[z]:
            raise ValueError('exact mathematical obligation failed')
        for y, (h2, p, i) in incoming[z].items():
            qnew[i] = (qnew[p] if p is not None else 1) * ratios[int(y > Y)]
        if not sum((h2 * qnew[i] for h2, p, i in incoming[z].values()), F(0)) == U[z]:
            raise ValueError('exact mathematical obligation failed')
    for coeff, k, z in rows:
        if not k + sum((a * qnew[i] for i, a in coeff.items()), F(0)) <= 0:
            raise ValueError('exact mathematical obligation failed')
    if not all((p is None or qnew[i] <= qnew[p] for i, (y, z, p) in enumerate(variables))):
        raise ValueError('exact mathematical obligation failed')
    C = sum((T[r] / F(r * r) for r in range(1, N + 1) if edges[r] and edges[r][0] > N), F(0))
    return (C, W, O, qnew)
