"""First construction test of a sparse reset/counter min-plus tuple.

Each coordinate has a zero reference state, two guarded counters, and an
isolated linear fallback. The zero reference has infinite final cost. Thus
unbounded relative costs and support loss survive; no all-finite boundary
or positive-product assumption is imposed. Finite fits are never certificates.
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


def require(ok, message):
    if not ok:
        raise ValueError(message)


def trits(n):
    ds = []
    while n:
        n, d = divmod(n, 3)
        ds.append(d)
    return tuple(reversed(ds))

def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2

def evaluate(params, n, fallback):
    if n == 1:
        return 0
    ds = trits(n)
    seed, mats, final = params
    inf = 10 ** 9
    v = [inf if x < 0 else x for x in seed[ds[0] - 1]]
    for d in ds[1:]:
        v = [min([row[0] if row[0] >= 0 else inf] + [v[j] + row[j + 1] for j in range(2) if row[j + 1] >= 0]) for row in mats[d]]
    return min([fallback * len(ds)] + [v[i] + x for i, x in enumerate(final) if x >= 0])

def synthesize(sources, cap, milliseconds):
    solver = z3.SolverFor('QF_LIA')
    solver.set(timeout=milliseconds, random_seed=0)
    fallback = 2 * cap + 1
    inf = fallback * max((len(trits(n)) for n in set(sources) | {T(n) for n in sources})) + 2 * cap + 1
    params, caches, count = ([], [], [0])

    def var(name):
        v = z3.Int(name)
        solver.add(v >= -1, v <= cap)
        return v

    def finite(v):
        return z3.If(v < 0, inf, v)

    def minimum(terms):
        count[0] += 1
        x = z3.Int('value_' + str(count[0]))
        solver.add(x >= 0, *[x <= t for t in terms], z3.Or(*[x == t for t in terms]))
        return x
    for c in range(2):
        seed = [[var(f's_{c}_{d}_{q}') for q in range(2)] for d in range(2)]
        mats = [[[var(f'm_{c}_{d}_{q}_{r}') for r in range(3)] for q in range(2)] for d in range(3)]
        final = [var(f'f_{c}_{q}') for q in range(2)]
        solver.add(z3.Or(*[x >= 0 for x in final]))
        params.append((seed, mats, final))
        caches.append({(d + 1,): [finite(v) for v in seed[d]] for d in range(2)})

    def prefix(c, ds):
        if ds not in caches[c]:
            old = prefix(c, ds[:-1])
            caches[c][ds] = [minimum([finite(row[0])] + [old[j] + finite(row[j + 1]) for j in range(2)] + [z3.IntVal(inf)]) for row in params[c][1][ds[-1]]]
        return caches[c][ds]
    scores = {}
    for n in sorted(set(sources) | {T(n) for n in sources}):
        if n == 1:
            scores[n] = [z3.IntVal(0), z3.IntVal(0)]
            continue
        ds = trits(n)
        scores[n] = [minimum([z3.IntVal(fallback * len(ds))] + [v + finite(e) for v, e in zip(prefix(c, ds), params[c][2])]) for c in range(2)]
    for n in sources:
        a, b = (scores[n], scores[T(n)])
        solver.assert_and_track(z3.Or(a[0] > b[0], z3.And(a[0] == b[0], a[1] > b[1])), z3.Bool(f'edge_{n}'))
    started = time.monotonic()
    verdict = solver.check()
    result = {'sources': sources, 'cap': cap, 'fallback': fallback, 'verdict': str(verdict), 'seconds': round(time.monotonic() - started, 3), 'natural_totality': 'isolated fallback, cost (2 cap+1) times canonical length', 'state_count_each_coordinate': 4}
    if verdict == z3.sat:
        model = solver.model()

        def values(obj):
            return [values(v) for v in obj] if isinstance(obj, (list, tuple)) else model.eval(obj).as_long()
        ps = values(params)
        score = lambda n: tuple((evaluate(p, n, fallback) for p in ps))
        require(all((score(n) > score(T(n)) for n in sources)), 'all((score(n) > score(T(n)) for n in sources))')
        failures = []
        for n in range(2, 32769):
            if n % 3 and score(n) <= score(T(n)):
                failures.append([n, T(n), score(n), score(T(n))])
                if len(failures) == 8:
                    break
        result.update(parameters=ps, first_failures=failures)
    elif verdict == z3.unsat:
        result['unsat_core_sources'] = sorted((int(str(x).removeprefix('edge_')) for x in solver.unsat_core()))
        result['proof_status'] = 'exact SMT encoding; no independent proof-object replay'
    else:
        result['reason'] = solver.reason_unknown()
    return result

def synthesize_bv(sources, cap, milliseconds):
    """Same finite template, exact unsigned arithmetic with a spare infinity.

    Every active finite path costs at most cap times length+1. The fallback
    costs (2 cap+1) times length. The width is chosen above twice both bounds;
    saturating additions never
    wrap. This is an alternate encoding, not a relaxed search.
    """
    solver = z3.SolverFor('QF_BV')
    solver.set(timeout=milliseconds, random_seed=0)
    fallback = 2 * cap + 1
    length = max((len(trits(n)) for n in set(sources) | {T(n) for n in sources}))
    bits = (4 * (fallback * (length + 2) + cap + 1)).bit_length()
    infinity = 2 ** bits - 1
    pb = (cap + 1).bit_length()
    absent = cap + 1
    I = z3.BitVecVal(infinity, bits)

    def var(name):
        v = z3.BitVec(name, pb)
        solver.add(z3.ULE(v, absent))
        return v

    def add(x, w):
        return z3.If(z3.Or(x == I, w == absent), I, x + z3.ZeroExt(bits - pb, w))

    def minimum(terms):
        x = terms[0]
        for y in terms[1:]:
            x = z3.If(z3.ULE(x, y), x, y)
        return x
    params, caches = ([], [])
    for c in range(2):
        seed = [[var(f'bs_{c}_{d}_{q}') for q in range(2)] for d in range(2)]
        mats = [[[var(f'bm_{c}_{d}_{q}_{r}') for r in range(3)] for q in range(2)] for d in range(3)]
        final = [var(f'bf_{c}_{q}') for q in range(2)]
        solver.add(z3.Or(*[x != absent for x in final]))
        params.append((seed, mats, final))
        caches.append({(d + 1,): [add(z3.BitVecVal(0, bits), v) for v in seed[d]] for d in range(2)})

    def prefix(c, ds):
        if ds not in caches[c]:
            old = prefix(c, ds[:-1])
            caches[c][ds] = [minimum([add(z3.BitVecVal(0, bits), row[0])] + [add(old[j], row[j + 1]) for j in range(2)]) for row in params[c][1][ds[-1]]]
        return caches[c][ds]
    scores = {}
    for n in sorted(set(sources) | {T(n) for n in sources}):
        if n == 1:
            scores[n] = [z3.BitVecVal(0, bits)] * 2
            continue
        ds = trits(n)
        scores[n] = [minimum([z3.BitVecVal(fallback * len(ds), bits)] + [add(v, e) for v, e in zip(prefix(c, ds), params[c][2])]) for c in range(2)]
    for n in sources:
        a, b = (scores[n], scores[T(n)])
        solver.assert_and_track(z3.Or(z3.UGT(a[0], b[0]), z3.And(a[0] == b[0], z3.UGT(a[1], b[1]))), z3.Bool(f'edge_{n}'))
    started = time.monotonic()
    verdict = solver.check()
    result = {'sources': sources, 'cap': cap, 'fallback': fallback, 'encoding': 'unsigned bit-vector', 'value_bits': bits, 'parameter_bits': pb, 'verdict': str(verdict), 'seconds': round(time.monotonic() - started, 3), 'natural_totality': 'isolated fallback, cost (2 cap+1) times canonical length', 'state_count_each_coordinate': 4}
    if verdict == z3.sat:
        model = solver.model()

        def values(obj):
            if isinstance(obj, (list, tuple)):
                return [values(v) for v in obj]
            v = model.eval(obj).as_long()
            return -1 if v == absent else v
        ps = values(params)
        score = lambda n: tuple((evaluate(p, n, fallback) for p in ps))
        require(all((score(n) > score(T(n)) for n in sources)), 'all((score(n) > score(T(n)) for n in sources))')
        failures = []
        for n in range(2, 32769):
            if n % 3 and score(n) <= score(T(n)):
                failures.append([n, T(n), score(n), score(T(n))])
                if len(failures) == 8:
                    break
        result.update(parameters=ps, first_failures=failures)
    elif verdict == z3.unsat:
        result['unsat_core_sources'] = sorted((int(str(x).removeprefix('edge_')) for x in solver.unsat_core()))
        result['proof_status'] = 'exact SMT encoding; no independent proof-object replay'
    else:
        result['reason'] = solver.reason_unknown()
    return result

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--cap', type=int, default=4)
    p.add_argument('--timeout', type=int, default=30000)
    p.add_argument('--packet', action='store_true')
    p.add_argument('--bv', action='store_true')
    p.add_argument('--sources', type=Path)
    args = p.parse_args()
    sources = json.loads((ASSETS / 'literal_packet_sources.json').read_text()) if args.packet else sorted(set((n for n in range(2, 65) if n % 3)) | {41, 55, 80})
    if args.sources:
        sources = json.loads(args.sources.read_text())
    result = (synthesize_bv if args.bv else synthesize)(sources, args.cap, args.timeout)
    label = 'packet' if args.packet else 'small'
    path = OUT / f"reset_{label}_{args.cap}{('_bv' if args.bv else '')}.json"
    path.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k not in ('sources', 'parameters')}), flush=True)
if __name__ == '__main__':
    main()
