"""Bounded exact bit-vector encoding of the guarded lexicographic first test.

The all-one value denotes minus infinity and never participates in ordinary
arithmetic. The width exceeds the largest possible finite run on this finite
input. Every extracted candidate is replayed with unbounded Python integers.
No bounded success is an all-input certificate.
"""
import argparse
import json
import time
from pathlib import Path

import z3

p = argparse.ArgumentParser()
p.add_argument('--coordinates', type=int, default=2)
p.add_argument('--states', type=int, default=2)
p.add_argument('--weight', type=int, default=4)
p.add_argument('--timeout', type=int, default=45000)
p.add_argument('--rounds', type=int, default=5)
p.add_argument('--limit', type=int, default=200000)
p.add_argument('--initial', type=int, default=40)
p.add_argument('--multiplier', type=int, default=3)
p.add_argument('--offset', type=int, default=1)
p.add_argument('--seed', type=int, default=0)
p.add_argument('--sources', help='JSON list of literal initial unit sources')
p.add_argument('--out', required=True)
a = p.parse_args()
b = a.multiplier


def digits(n):
    ds = []
    while n:
        n, d = divmod(n, b)
        ds.append(d)
    return ds[::-1]


def T(n):
    return (b*n+a.offset)//2 if n % 2 else n//2


def model_system(edges):
    maxlen = max(len(digits(n)) for n in edges + [T(n) for n in edges])
    width = ((maxlen+1)*a.weight+1).bit_length()
    absent = (1 << width)-1
    bot = z3.BitVecVal(absent, width)
    solver = z3.SolverFor('QF_BV')
    solver.set(timeout=a.timeout, random_seed=a.seed)
    K = a.states
    params, ranks = [], []

    def maximum(ts):
        q = ts[0]
        for t in ts[1:]:
            q = z3.If(q == bot, t, z3.If(t == bot, q, z3.If(z3.UGE(q, t), q, t)))
        return q

    def prod(x, y):
        return z3.If(z3.Or(x == bot, y == bot), bot, x+y)

    for h in range(a.coordinates):
        def ent(name):
            v = z3.BitVec(f'{h}_{name}', width)
            solver.add(z3.Or(v == bot, z3.ULE(v, a.weight)))
            return v

        seeds = [[ent(f's_{d}_{i}') for i in range(K)] for d in range(1, b)]
        mat = [[[ent(f'm_{d}_{i}_{j}') for j in range(K)] for i in range(K)] for d in range(b)]
        out = [ent(f'o_{i}') for i in range(K)]
        params.append((seeds, mat, out))
        values, scores = {}, {1: z3.BitVecVal(0, width)}

        def vec(n):
            if n not in values:
                if n < b:
                    values[n] = seeds[n-1]
                else:
                    u, d = divmod(n, b)
                    prev = vec(u)
                    vs = [z3.BitVec(f'{h}_v_{n}_{i}', width) for i in range(K)]
                    for i in range(K):
                        solver.add(vs[i] == maximum([prod(mat[d][i][j], prev[j]) for j in range(K)]))
                    values[n] = vs
            return values[n]

        def score(n):
            if n not in scores:
                v = vec(n)
                f = z3.BitVec(f'{h}_f_{n}', width)
                solver.add(f == maximum([prod(out[i], v[i]) for i in range(K)]), f != bot)
                scores[n] = f
            return scores[n]

        for n in edges:
            score(n)
            score(T(n))
        ranks.append(scores)

    for n in edges:
        x, y = [f[n] for f in ranks], [f[T(n)] for f in ranks]
        solver.add(z3.Or(*[z3.And(*([x[j] == y[j] for j in range(i)] +
                                  [z3.UGT(x[i], y[i])])) for i in range(a.coordinates)]))
    return solver, params, absent, width


def evaluate(params, n):
    if n == 1:
        return (0,)*len(params)
    ds, result = digits(n), []
    for seeds, mat, out in params:
        v = seeds[ds[0]-1]
        for d in ds[1:]:
            v = [max([mat[d][i][j]+v[j] for j in range(a.states)
                      if mat[d][i][j] >= 0 and v[j] >= 0], default=-1)
                 for i in range(a.states)]
        result.append(max([out[i]+v[i] for i in range(a.states)
                           if out[i] >= 0 and v[i] >= 0], default=-1))
    return tuple(result)


edges = [n for n in range(2, a.initial) if n % b]
if a.sources:
    edges = json.loads(Path(a.sources).read_text())
if not edges or not all(type(n) is int and n > 1 and n % b for n in edges):
    raise ValueError('Positive halted unit sources required')
if (b, a.offset) == (3, -1):
    edges = sorted(set(edges) | {5, 7, 10, 17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34})
elif (b, a.offset) == (5, 1):
    edges = sorted(set(edges) | {13, 33, 83, 208, 104, 52, 26, 17, 43, 108, 54, 27, 68, 34})
records = []
for iteration in range(a.rounds):
    start = time.monotonic()
    solver, params, absent, width = model_system(edges)
    verdict = solver.check()
    rec = {'iteration': iteration, 'edges': edges.copy(), 'width': width,
           'verdict': str(verdict), 'seconds': time.monotonic()-start}
    if verdict == z3.sat:
        m = solver.model()

        def extract(x):
            if isinstance(x, (list, tuple)):
                return [extract(t) for t in x]
            q = m.eval(x, model_completion=True).as_long()
            return -1 if q == absent else q

        ps = extract(params)
        for n in edges:
            fn, ft = evaluate(ps, n), evaluate(ps, T(n))
            if not (min(fn+ft) >= 0 and fn > ft):
                raise ValueError(('Failed exact model replay', n, fn, ft))
        failures = []
        for n in range(2, a.limit+1):
            if n % b == 0:
                continue
            fn, ft = evaluate(ps, n), evaluate(ps, T(n))
            if min(fn+ft) < 0 or fn <= ft:
                failures.append([n, T(n), fn, ft])
                if len(failures) >= 8:
                    break
        rec.update(parameters=ps, failures=failures)
    elif verdict == z3.unknown:
        rec['reason'] = solver.reason_unknown()
    records.append(rec)
    Path(a.out).write_text(json.dumps({'config': vars(a), 'records': records}, indent=2)+'\n')
    print({k: v for k, v in rec.items() if k not in ('parameters', 'edges')}, flush=True)
    if verdict != z3.sat or not failures:
        break
    edges = sorted(set(edges) | {f[0] for f in failures})
