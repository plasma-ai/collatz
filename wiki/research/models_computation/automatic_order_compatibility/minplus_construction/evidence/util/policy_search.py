"""Exact rational repair with the anchor's optimal path choices fixed.

This removes min-choice disjunctions, retaining their full linear guards.
Only the final lexicographic payment choice remains disjunctive. A failure
is confined to these optimal paths; a candidate is rescaled and replayed.
"""
import argparse
import json
import math
import time
from fractions import Fraction as Q
from pathlib import Path
import z3
p = argparse.ArgumentParser()
p.add_argument('--anchor', required=True)
p.add_argument('--sources', required=True)
p.add_argument('--out', required=True)
p.add_argument('--timeout', type=int, default=45000)
a = p.parse_args()
data = json.loads(Path(a.anchor).read_text())
if isinstance(data, list):
    data = dict(parameters=data)
anchor = [r for r in data['records'] if r['verdict'] == 'sat'][-1]['parameters'] if 'records' in data else data['parameters']
sources = json.loads(Path(a.sources).read_text())
K = len(anchor[0][2])
s = z3.Optimize()
s.set(timeout=a.timeout)
bound = z3.Real('bound')
s.add(bound >= 0)
began = time.monotonic()

def T(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2

def parameter(name):
    x = z3.Real(name)
    s.add(x >= 0, x <= bound)
    return x
params, scores = ([], [])
choices = []
for h, (oldseed, oldmat, oldout) in enumerate(anchor):
    seed = [[parameter(f's{h}_{d}_{i}') for i in range(K)] for d in (1, 2)]
    mat = [[[parameter(f'm{h}_{d}_{i}_{j}') for j in range(K)] for i in range(K)] for d in range(3)]
    out = [parameter(f'o{h}_{i}') for i in range(K)]
    params.append((seed, mat, out))
    vectors, oldvectors, fs = ({}, {}, {1: z3.RealVal(0)})

    def vec(n):
        if n not in vectors:
            if n < 3:
                vectors[n], oldvectors[n] = (seed[n - 1], oldseed[n - 1])
            else:
                u, d = divmod(n, 3)
                prev = vec(u)
                old = oldvectors[u]
                vs, ov = ([], [])
                for i in range(K):
                    j = min(range(K), key=lambda j: old[j] + oldmat[d][i][j])
                    v = z3.Real(f'v{h}_{n}_{i}')
                    s.add(v == prev[j] + mat[d][i][j], *[v <= prev[k] + mat[d][i][k] for k in range(K)])
                    vs.append(v)
                    ov.append(old[j] + oldmat[d][i][j])
                    choices.append([h, n, i, j])
                vectors[n], oldvectors[n] = (vs, ov)
        return vectors[n]
    for n in sorted(set(sources + [T(n) for n in sources])):
        if n == 1:
            continue
        v = vec(n)
        j = min(range(K), key=lambda j: oldvectors[n][j] + oldout[j])
        f = z3.Real(f'f{h}_{n}')
        s.add(f == v[j] + out[j], *[f <= v[k] + out[k] for k in range(K)])
        fs[n] = f
        choices.append([h, n, 'final', j])
    scores.append(fs)
for n in sources:
    dx = [f[n] - f[T(n)] for f in scores]
    s.add(z3.Or(*[z3.And(*[dx[j] == 0 for j in range(k)], dx[k] >= 1) for k in range(len(scores))]))
s.minimize(bound)
verdict = s.check()
report = dict(verdict=str(verdict), seconds=time.monotonic() - began, sources=sources, path_choices=choices)
if verdict == z3.sat:
    model = s.model()

    def rational(x):
        if isinstance(x, (list, tuple)):
            return [rational(v) for v in x]
        v = model.eval(x, model_completion=True)
        return Q(v.numerator_as_long(), v.denominator_as_long())
    rational_parameters = rational(params)

    def flatten(x):
        if isinstance(x, list):
            return [y for v in x for y in flatten(v)]
        return [x]
    scale = math.lcm(*(x.denominator for x in flatten(rational_parameters)))

    def integer(x):
        return [integer(v) for v in x] if isinstance(x, list) else int(x * scale)
    ps = integer(rational_parameters)

    def evaluate(n):
        if n == 1:
            return (0,) * len(ps)
        ds = []
        while n:
            n, d = divmod(n, 3)
            ds.append(d)
        ds.reverse()
        values = []
        for seed, mat, out in ps:
            v = seed[ds[0] - 1]
            for d in ds[1:]:
                v = [min((x + w for x, w in zip(v, row))) for row in mat[d]]
            values.append(min((x + w for x, w in zip(v, out))))
        return tuple(values)
    if not all((evaluate(n) > evaluate(T(n)) for n in sources)):
        raise ValueError('Exact synthesis or replay obligation failed')
    failures = []
    for n in range(2, 100001):
        if n % 3 and evaluate(n) <= evaluate(T(n)):
            failures.append([n, T(n), evaluate(n), evaluate(T(n))])
            if len(failures) == 8:
                break
    report.update(parameters=ps, rational_bound=str(rational(bound)), scale=scale, largest_integer_cost=max(flatten(ps)), failures=failures)
elif verdict == z3.unknown:
    report['reason'] = s.reason_unknown()
Path(a.out).write_text(json.dumps(report, indent=2) + '\n')
print({k: v for k, v in report.items() if k not in ('parameters', 'sources', 'path_choices')}, flush=True)
