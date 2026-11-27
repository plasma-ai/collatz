"""Synthesize a finite all-input min-plus source/quotient simulation.

This is a sufficient, deliberately restricted certificate. For each leading
digit and residue modulo 2b, maintain u <= C (min-plus) v, where v and u are
the source and canonical quotient vectors. A digit transition must satisfy
M_e C <= C' M_d entrywise. Boundary payment is uniform on the whole cone.
Missing entries are +infinity, never ordinary large costs. Extracted models
must be checked with the independent arithmetic verifier before use.
"""
import argparse
import json
import time
from pathlib import Path
import z3
p = argparse.ArgumentParser()
p.add_argument('--base', type=int, default=3)
p.add_argument('--offset', type=int, default=1)
p.add_argument('--halving', action='store_true')
p.add_argument('--states', type=int, default=2)
p.add_argument('--coordinates', type=int, default=2)
p.add_argument('--weight', type=int, default=4)
p.add_argument('--bound', type=int, default=8)
p.add_argument('--timeout', type=int, default=45000)
p.add_argument('--seed', type=int, default=0)
p.add_argument('--support', choices=['self-loops', 'total'], default='self-loops')
p.add_argument('--out', required=True)
a = p.parse_args()
b, K, W, B = (a.base, a.states, a.weight, a.bound)
INF = 10 * (B + W + 1)
s = z3.SolverFor('QF_LIA')
s.set(timeout=a.timeout, random_seed=a.seed)
start = time.monotonic()

def plus(x, y):
    return z3.If(z3.Or(x == INF, y == INF), INF, x + y)

def minimum(values):
    ans = values[0]
    for v in values[1:]:
        ans = z3.If(v < ans, v, ans)
    return ans

def mm(A, D):
    return [[minimum([plus(A[i][j], D[j][k]) for j in range(K)]) for k in range(K)] for i in range(K)]

def mv(A, v):
    return [minimum([plus(A[i][j], v[j]) for j in range(K)]) for i in range(K)]

def entry(name, lower, upper, optional):
    v = z3.Int(name)
    finite = z3.And(v >= lower, v <= upper)
    s.add(z3.Or(v == INF, finite) if optional else finite)
    return v
params, cones, outputs = ([], [], [])
qs = [(lead, r) for lead in range(1, b) for r in range(2 * b)]
for h in range(a.coordinates):
    seed = [[entry(f's{h}_{d}_{i}', 0, W, a.support == 'total') for i in range(K)] for d in range(1, b)]
    mat = [[[entry(f'm{h}_{d}_{i}_{j}', 0, W, a.support == 'total' or i != j) for j in range(K)] for i in range(K)] for d in range(b)]
    for row in seed:
        s.add(z3.Or(*[x != INF for x in row]))
    for A in mat:
        for j in range(K):
            s.add(z3.Or(*[A[i][j] != INF for i in range(K)]))
    C = {q: [[entry(f'c{h}_{q[0]}_{q[1]}_{i}_{j}', -B, B, True) for j in range(K)] for i in range(K)] for q in qs}
    s.add(*[seed[0][i] <= seed[0][i + 1] for i in range(K - 1)])
    params.append((seed, mat))
    cones.append(C)
    final = {}
    for q in qs:
        lead, r = q
        for d in range(b):
            e = (b * (r % 2) + d) // 2
            qnext = (lead, (b * r + d) % (2 * b))
            lhs, rhs = (mm(mat[e], C[q]), mm(C[qnext], mat[d]))
            s.add(*[lhs[i][j] <= rhs[i][j] for i in range(K) for j in range(K)])
        terminal = C[q] if a.halving or r % 2 == 0 else mm(mat[(b + a.offset) // 2], C[q])
        final[q] = [minimum([terminal[i][j] for i in range(K)]) for j in range(K)]
    outputs.append(final)

    def value(n):
        ds = []
        while n:
            n, d = divmod(n, b)
            ds.append(d)
        ds.reverse()
        v = seed[ds[0] - 1]
        for d in ds[1:]:
            v = mv(mat[d], v)
        return v
    for n in range(b, b * b):
        q = (n // b, n % (2 * b))
        v, u = (value(n), value(n // 2))
        bound = mv(C[q], v)
        s.add(*[u[i] <= bound[i] for i in range(K)])
for q in qs:
    if a.halving or q[1] % b:
        s.add(z3.Or(*[z3.And(*[x <= 0 for h in range(k) for x in outputs[h][q]], *[x <= -1 for x in outputs[k][q]]) for k in range(a.coordinates)]))

def scalar(h, n):
    if n == 1:
        return z3.IntVal(0)
    ds = []
    while n:
        n, d = divmod(n, b)
        ds.append(d)
    ds.reverse()
    seed, mat = params[h]
    v = seed[ds[0] - 1]
    for d in ds[1:]:
        v = mv(mat[d], v)
    return minimum(v)
for n in range(2, b):
    m = n // 2 if a.halving or n % 2 == 0 else (b * n + a.offset) // 2
    dx = [scalar(h, n) - scalar(h, m) for h in range(a.coordinates)]
    s.add(z3.Or(*[z3.And(*[dx[j] == 0 for j in range(k)], dx[k] >= 1) for k in range(a.coordinates)]))
verdict = s.check()
record = dict(config=vars(a), verdict=str(verdict), seconds=time.monotonic() - start, constraints=len(s.assertions()), infinity=INF)
if verdict == z3.sat:
    model = s.model()

    def extract(x):
        if isinstance(x, (list, tuple)):
            return [extract(t) for t in x]
        v = model.eval(x, model_completion=True).as_long()
        return None if v == INF else v
    record['parameters'] = extract(params)
    record['cones'] = [{f'{q[0]},{q[1]}': extract(C[q]) for q in qs} for C in cones]
elif verdict == z3.unknown:
    record['reason'] = s.reason_unknown()
Path(a.out).write_text(json.dumps(record, indent=2) + '\n')
print({k: v for k, v in record.items() if k not in ('parameters', 'cones')}, flush=True)
