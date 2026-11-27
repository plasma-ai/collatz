"""State-dependent positive substitution costs extending the exact seven-state invariant.

Zero set is exactly that invariant on canonical words. Weak all-edge descent
would make this a candidate leading coordinate, not a complete strict rank.
Unbounded integer synthesis uses a finite input packet, followed by replay.
"""
import json
import argparse
import time
from pathlib import Path
import z3
from invariant import digits
root = Path(__file__).resolve().parent.parent / 'assets'
repo = next((p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()))
p = argparse.ArgumentParser()
p.add_argument('--sources', type=Path)
p.add_argument('--output', type=Path, required=True)
p.add_argument('--zero-costs', action='store_true')
p.add_argument('--anchor', type=int, default=7)
p.add_argument('--pay-anchor', action='store_true')
args = p.parse_args()
model = json.loads((root / 'invariant_7_7.json').read_text())
table, acc = (model['transitions'], model['accepting'])
k = len(table)
packet_path = repo / Path('wiki/research/models_computation/automatic_order_compatibility/minplus_construction/evidence/assets/literal_packet_sources.json')
packet = json.loads(packet_path.read_text())
sources = sorted(set(range(2, 129)) | set(packet))
if args.sources:
    sources = json.loads(args.sources.read_text())

def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2

def evaluate(costs, n):
    scores = {0: 0}
    for bit in digits(n)[:-1]:
        nxt = {}
        for q, cost in scores.items():
            for out in (0, 1):
                r = table[q][out]
                val = cost + (0 if out == bit else costs[q][bit])
                nxt[r] = min(nxt.get(r, val), val)
        scores = nxt
    return min((val for q, val in scores.items() if acc[table[q][1]]))
records = []
for iteration in range(3):
    s = z3.SolverFor('QF_LIA')
    s.set(timeout=20000, random_seed=0)
    costs = [[z3.Int(f'c{q}_{d}') for d in range(2)] for q in range(k)]
    for row in costs:
        for v in row:
            s.add(v >= (0 if args.zero_costs else 1))
    cache = {(): {0: z3.IntVal(0)}}
    count = 0

    def minimum(terms):
        global count
        if len(terms) == 1:
            return terms[0]
        count += 1
        v = z3.Int(f'm{count}')
        s.add(v >= 0, *[v <= t for t in terms], z3.Or(*[v == t for t in terms]))
        return v

    def prefix(ds):
        if ds not in cache:
            prev = prefix(ds[:-1])
            bit = ds[-1]
            nxt = {}
            for q, val in prev.items():
                for out in (0, 1):
                    r = table[q][out]
                    nxt.setdefault(r, []).append(val + (0 if out == bit else costs[q][bit]))
            cache[ds] = {q: minimum(ts) for q, ts in nxt.items()}
        return cache[ds]
    scores = {}
    for n in sorted(set(sources) | {T(n) for n in sources} | {args.anchor, T(args.anchor)}):
        vs = prefix(tuple(digits(n)[:-1]))
        scores[n] = minimum([val for q, val in vs.items() if acc[table[q][1]]])
    for n in sources:
        s.assert_and_track(scores[n] >= scores[T(n)], z3.Bool(f'edge_{n}'))
    if args.zero_costs:
        s.add(scores[args.anchor] >= 1 + (scores[T(args.anchor)] if args.pay_anchor else 0))
    start = time.monotonic()
    result = s.check()
    row = dict(iteration=iteration, inputs=len(sources), verdict=str(result), seconds=round(time.monotonic() - start, 3), sources=sources, zero_costs=args.zero_costs, positive_anchor=args.anchor if args.zero_costs else None, strict_anchor_payment=args.pay_anchor)
    if result == z3.sat:
        m = s.model()
        cs = [[m.eval(v).as_long() for v in c] for c in costs]
        if not all((evaluate(cs, n) >= evaluate(cs, T(n)) for n in sources)):
            raise ValueError('Exact evidence obligation failed')
        failures = []
        for n in range(2, 65537):
            a, b = (evaluate(cs, n), evaluate(cs, T(n)))
            if a < b:
                failures.append([n, T(n), a, b])
                if len(failures) == 8:
                    break
        row.update(costs=cs, failures=failures)
        sources = sorted(set(sources) | {n for n, *_ in failures})
    elif result == z3.unsat:
        row['unsat_core_sources'] = sorted((int(str(x).removeprefix('edge_')) for x in s.unsat_core()))
    elif result == z3.unknown:
        row['reason'] = s.reason_unknown()
    records.append(row)
    args.output.write_text(json.dumps(records, indent=2))
    print(json.dumps({key: val for key, val in row.items() if key != 'sources'}), flush=True)
    if result != z3.sat or not failures:
        break
