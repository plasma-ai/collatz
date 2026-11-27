"""Exact unbounded nonnegative-cost repair on two fixed min-plus supports."""
import json
import time
import argparse
from pathlib import Path
import z3
here = Path(__file__).resolve().parent
p = argparse.ArgumentParser()
p.add_argument('--completion', type=int, choices=(-1, 0, 1, 2, 3), required=True)
p.add_argument('--sources', default=str(here.parent / 'assets/extended_sources.json'))
p.add_argument('--timeout', type=int, default=60000)
p.add_argument('--out', required=True)
a = p.parse_args()
sample = json.loads(Path(a.sources).read_text())
skeleton = next((row['parameters'] for row in json.loads((here.parent / 'assets/models.json').read_text()) if row['name'] == 'sparse'))
if not all((skeleton[1][1][1][i][2] < 0 for i in range(3))):
    raise ValueError('Exact synthesis or replay obligation failed')
for i in range(3) if a.completion == 3 else () if a.completion == -1 else (a.completion,):
    skeleton[1][1][1][i][2] = 0
for S, M, O in skeleton:
    if not all((any((x >= 0 for x in row)) for row in S)):
        raise ValueError('Exact synthesis or replay obligation failed')
    if not (a.completion == -1 or all((any((A[i][j] >= 0 for i in range(3))) for A in M for j in range(3)))):
        raise ValueError('Exact synthesis or replay obligation failed')
s = z3.SolverFor('QF_LIA')
s.set(timeout=a.timeout)
began = time.monotonic()

def T(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2

def evaluate(ps, n):
    if n == 1:
        return (0,) * len(ps)
    ds = []
    while n:
        n, d = divmod(n, 3)
        ds.append(d)
    ds.reverse()
    ans = []
    for seed, mat, out in ps:
        v = seed[ds[0] - 1]
        for d in ds[1:]:
            v = [min((x + w for x, w in zip(v, row) if x >= 0 and w >= 0), default=-1) for row in mat[d]]
        val = min((x + w for x, w in zip(v, out) if x >= 0 and w >= 0), default=-1)
        if not val >= 0:
            raise ValueError('Exact synthesis or replay obligation failed')
        ans.append(val)
    return tuple(ans)

def variable(name):
    x = z3.Int(name)
    s.add(x >= 0)
    return x

def minimum(name, ts):
    if not ts:
        return None
    y = variable(name)
    s.add(*[y <= t for t in ts], z3.Or(*[y == t for t in ts]))
    return y
params, scores = ([], [])
for h, (oldseed, oldmat, oldout) in enumerate(skeleton):
    seed = [[None if v < 0 else variable(f's{h}_{d}_{i}') for i, v in enumerate(row)] for d, row in enumerate(oldseed)]
    mat = [[[None if v < 0 else variable(f'm{h}_{d}_{i}_{j}') for j, v in enumerate(row)] for i, row in enumerate(A)] for d, A in enumerate(oldmat)]
    out = [variable(f'o{h}_{i}') for i in range(3)]
    params.append((seed, mat, out))
    vs, fs = ({}, {1: z3.IntVal(0)})

    def vec(n):
        if n not in vs:
            if n < 3:
                vs[n] = seed[n - 1]
            else:
                u, d = divmod(n, 3)
                prev = vec(u)
                vs[n] = [minimum(f'v{h}_{n}_{i}', [mat[d][i][j] + prev[j] for j in range(3) if mat[d][i][j] is not None and prev[j] is not None]) for i in range(3)]
        return vs[n]
    for n in sorted(set(sample + [T(n) for n in sample])):
        if n != 1:
            v = vec(n)
            fs[n] = minimum(f'f{h}_{n}', [out[i] + v[i] for i in range(3) if v[i] is not None])
            if not fs[n] is not None:
                raise ValueError('Exact synthesis or replay obligation failed')
    scores.append(fs)
for n in sample:
    dx = [f[n] - f[T(n)] for f in scores]
    s.add(z3.Or(dx[0] >= 1, z3.And(dx[0] == 0, dx[1] >= 1)))
verdict = s.check()
report = dict(verdict=str(verdict), seconds=time.monotonic() - began, edges=sample, costs='unbounded nonnegative integers', outputs='all finite', coordinates=2, states=3, completion=a.completion)
if verdict == z3.sat:
    model = s.model()

    def extract(x):
        if isinstance(x, (list, tuple)):
            return [extract(v) for v in x]
        return -1 if x is None else model.eval(x, model_completion=True).as_long()
    report['parameters'] = extract(params)
    ps = report['parameters']
    if not all((evaluate(ps, n) > evaluate(ps, T(n)) for n in sample)):
        raise ValueError('Exact synthesis or replay obligation failed')
    failures = []
    for n in range(2, 100001):
        if n % 3 and evaluate(ps, n) <= evaluate(ps, T(n)):
            failures.append([n, T(n), evaluate(ps, n), evaluate(ps, T(n))])
            if len(failures) >= 8:
                break
    report['failures'] = failures
elif verdict == z3.unknown:
    report['reason'] = s.reason_unknown()
Path(a.out).write_text(json.dumps(report, indent=2) + '\n')
print({k: v for k, v in report.items() if k not in ('parameters', 'edges')}, flush=True)
