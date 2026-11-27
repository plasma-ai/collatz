"""Exact finite test: augment the retained sparse model by guarded reset paths.

The old three-state matrices are retained. One or two permanent zero-cost
reference states may start a new old-state path at a digit. In the two-state
version their guard is the parity of the actual ternary prefix. An isolated
cost-five fallback supplies totality. Infinite final costs remain infinite.
"""
from pathlib import Path
import argparse
import json
import time
import z3
ROOT = next((p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()))
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(parents=True, exist_ok=True)
ASSETS = ROOT / 'wiki/research/models_computation/automatic_order_compatibility/minplus_construction/evidence/assets'
MODEL = next((x for x in json.loads((ASSETS / 'models.json').read_text()) if x['name'] == 'sparse'))['parameters']


def require(ok, message):
    if not ok:
        raise ValueError(message)


def trits(n):
    out = []
    while n:
        n, d = divmod(n, 3)
        out.append(d)
    return tuple(out[::-1])

def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2

def evaluate(resets, n, phases):
    if n == 1:
        return (0, 0)
    ds, result, inf = (trits(n), [], 10 ** 9)
    for c, (seed, mats, final) in enumerate(MODEL):
        v = [x if x >= 0 else inf for x in seed[ds[0] - 1]]
        phase = ds[0] % phases
        for d in ds[1:]:
            v = [min([resets[c][phase][d][i] if resets[c][phase][d][i] >= 0 else inf] + [v[j] + w for j, w in enumerate(row) if w >= 0]) for i, row in enumerate(mats[d])]
            phase = (3 * phase + d) % phases
        result.append(min([5 * len(ds)] + [v[i] + x for i, x in enumerate(final) if x >= 0]))
    return tuple(result)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--phases', type=int, choices=(1, 2), default=1)
    ap.add_argument('--cap', type=int, default=2)
    ap.add_argument('--timeout', type=int, default=30000)
    ap.add_argument('--packet', action='store_true')
    ap.add_argument('--sources', type=Path)
    args = ap.parse_args()
    sources = json.loads((ASSETS / 'literal_packet_sources.json').read_text()) if args.packet else sorted({n for n in range(2, 65) if n % 3} | {41, 55, 80})
    if args.sources:
        sources = json.loads(args.sources.read_text())
    solver = z3.SolverFor('QF_BV')
    solver.set(timeout=args.timeout, random_seed=0)
    max_len = max((len(trits(n)) for n in set(sources) | {T(n) for n in sources}))
    bits = (4 * (max(args.cap, 5) * (max_len + 2) + 1)).bit_length()
    pb, absent = ((args.cap + 1).bit_length(), args.cap + 1)
    inf = z3.BitVecVal(2 ** bits - 1, bits)
    zero = z3.BitVecVal(0, bits)
    resets = [[[[z3.BitVec(f'r_{c}_{q}_{d}_{i}', pb) for i in range(3)] for d in range(3)] for q in range(args.phases)] for c in range(2)]
    for a in resets:
        for b in a:
            for row in b:
                for x in row:
                    solver.add(z3.ULE(x, args.cap + 1))

    def minimum(ts):
        x = ts[0]
        for y in ts[1:]:
            x = z3.If(z3.ULE(x, y), x, y)
        return x

    def add(x, w):
        return z3.If(x == inf, inf, x + w)
    caches = [{(d + 1,): [inf if x < 0 else z3.BitVecVal(x, bits) for x in par[0][d]] for d in range(2)} for par in MODEL]
    phases = {(1,): 1 % args.phases, (2,): 2 % args.phases}

    def prefix(c, ds):
        if ds not in caches[c]:
            old = prefix(c, ds[:-1])
            q, d = (phases[ds[:-1]], ds[-1])
            vs = []
            for i, row in enumerate(MODEL[c][1][d]):
                r = resets[c][q][d][i]
                reset_value = z3.If(r == absent, inf, z3.ZeroExt(bits - pb, r))
                vs.append(minimum([reset_value] + [add(old[j], w) for j, w in enumerate(row) if w >= 0]))
            caches[c][ds] = vs
            phases[ds] = (3 * q + d) % args.phases
        return caches[c][ds]

    def score(n):
        if n == 1:
            return (zero, zero)
        ds = trits(n)
        return [minimum([z3.BitVecVal(5 * len(ds), bits)] + [add(v, w) for v, w in zip(prefix(c, ds), MODEL[c][2]) if w >= 0]) for c in range(2)]
    scores = {n: score(n) for n in set(sources) | {T(n) for n in sources}}
    for n in sources:
        a, b = (scores[n], scores[T(n)])
        solver.assert_and_track(z3.Or(z3.UGT(a[0], b[0]), z3.And(a[0] == b[0], z3.UGT(a[1], b[1]))), z3.Bool(f'edge_{n}'))
    start = time.monotonic()
    status = solver.check()
    result = {'phases': args.phases, 'cap': args.cap, 'sources': sources, 'verdict': str(status), 'seconds': round(time.monotonic() - start, 3), 'states_per_coordinate': args.phases + 4, 'guard': 'exact current-prefix residue modulo phases', 'totality': 'permanent isolated cost-five fallback', 'value_bits': bits, 'parameter_bits': pb}
    if status == z3.sat:
        model = solver.model()

        def values(x):
            if isinstance(x, list):
                return [values(v) for v in x]
            v = model.eval(x).as_long()
            return -1 if v == absent else v
        rs = values(resets)
        require(all((evaluate(rs, n, args.phases) > evaluate(rs, T(n), args.phases) for n in sources)), 'all((evaluate(rs, n, args.phases) > evaluate(rs, T(n), args.phases) for n in sources))')
        failures = []
        for n in range(2, 65537):
            if n % 3 and evaluate(rs, n, args.phases) <= evaluate(rs, T(n), args.phases):
                failures.append([n, T(n), evaluate(rs, n, args.phases), evaluate(rs, T(n), args.phases)])
                if len(failures) == 8:
                    break
        result.update(resets=rs, first_failures=failures)
    elif status == z3.unsat:
        result['unsat_core_sources'] = sorted((int(str(x).removeprefix('edge_')) for x in solver.unsat_core()))
        result['proof_status'] = 'exact finite encoding; no independent proof object'
    else:
        result['reason'] = solver.reason_unknown()
    label = 'packet' if args.packet else 'small'
    path = OUT / f'guarded_resets_{args.phases}_{args.cap}_{label}.json'
    path.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k not in ('sources', 'resets')}), flush=True)
if __name__ == '__main__':
    main()
