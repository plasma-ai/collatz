"""Unbounded-cost dense min-plus synthesis, equivalent on a finite sample
to allowing arbitrary sparse supports of the same dimensions and finite
scores. Any absent cost can be replaced by a constant greater than every
old finite score on that sample. Natural costs make all new paths costly.
"""
import argparse
import json
import time
from pathlib import Path
import z3
p = argparse.ArgumentParser()
p.add_argument('--states', type=int, default=3)
p.add_argument('--coordinates', type=int, default=2)
p.add_argument('--sources', required=True)
p.add_argument('--timeout', type=int, default=180000)
p.add_argument('--rounds', type=int, default=2)
p.add_argument('--out', required=True)
a = p.parse_args()
K = a.states
sample = json.loads(Path(a.sources).read_text())

def T(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2

def digits(n):
    ds = []
    while n:
        n, d = divmod(n, 3)
        ds.append(d)
    return ds[::-1]

def evaluate(ps, n):
    if n == 1:
        return (0,) * len(ps)
    ds = digits(n)
    ans = []
    for seed, mat, out in ps:
        v = seed[ds[0] - 1]
        for d in ds[1:]:
            v = [min((x + w for x, w in zip(v, row))) for row in mat[d]]
        ans.append(min((x + w for x, w in zip(v, out))))
    return tuple(ans)
records = []
for iteration in range(a.rounds):
    s = z3.SolverFor('QF_LIA')
    s.set(timeout=a.timeout)
    start = time.monotonic()

    def variable(name):
        x = z3.Int(name)
        s.add(x >= 0)
        return x

    def minimum(name, ts):
        y = variable(name)
        s.add(*[y <= t for t in ts], z3.Or(*[y == t for t in ts]))
        return y
    params, scores = ([], [])
    for h in range(a.coordinates):
        seed = [[variable(f's{h}_{d}_{i}') for i in range(K)] for d in (1, 2)]
        mat = [[[variable(f'm{h}_{d}_{i}_{j}') for j in range(K)] for i in range(K)] for d in range(3)]
        out = [variable(f'o{h}_{i}') for i in range(K)]
        s.add(*[seed[0][i] <= seed[0][i + 1] for i in range(K - 1)])
        params.append((seed, mat, out))
        vs, fs = ({}, {1: z3.IntVal(0)})

        def vec(n):
            if n not in vs:
                if n < 3:
                    vs[n] = seed[n - 1]
                else:
                    u, d = divmod(n, 3)
                    prev = vec(u)
                    vs[n] = [minimum(f'v{h}_{n}_{i}', [mat[d][i][j] + prev[j] for j in range(K)]) for i in range(K)]
            return vs[n]
        for n in sorted(set(sample + [T(n) for n in sample])):
            if n != 1:
                v = vec(n)
                fs[n] = minimum(f'f{h}_{n}', [out[i] + v[i] for i in range(K)])
        scores.append(fs)
    for n in sample:
        dx = [f[n] - f[T(n)] for f in scores]
        s.add(z3.Or(*[z3.And(*[dx[j] == 0 for j in range(i)], dx[i] >= 1) for i in range(a.coordinates)]))
    verdict = s.check()
    record = dict(iteration=iteration, verdict=str(verdict), seconds=time.monotonic() - start, edges=sample.copy())
    if verdict == z3.sat:
        model = s.model()

        def extract(x):
            if isinstance(x, (list, tuple)):
                return [extract(y) for y in x]
            return model.eval(x, model_completion=True).as_long()
        ps = extract(params)
        if not all((evaluate(ps, n) > evaluate(ps, T(n)) for n in sample)):
            raise ValueError('Exact synthesis or replay obligation failed')
        failures = []
        for n in range(2, 100001):
            if n % 3 and evaluate(ps, n) <= evaluate(ps, T(n)):
                failures.append([n, T(n), evaluate(ps, n), evaluate(ps, T(n))])
                if len(failures) >= 8:
                    break
        record.update(parameters=ps, failures=failures)
    elif verdict == z3.unknown:
        record['reason'] = s.reason_unknown()
    records.append(record)
    Path(a.out).write_text(json.dumps(dict(config=vars(a), records=records), indent=2) + '\n')
    print({k: v for k, v in record.items() if k not in ('edges', 'parameters')}, flush=True)
    if verdict != z3.sat or not failures:
        break
    sample = sorted(set(sample) | {x[0] for x in failures})
