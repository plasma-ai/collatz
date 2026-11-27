"""Native canonical source/quotient graph compilation and rank synthesis.

Layered potentials are complete for a fixed tuple; maximal payment
handles all finite tuple lengths in the fixed nonnegative weight cone.
Uniform vector potentials are only sufficient. Optional LP discovery
requires exact rational primal/dual checks. Unknown stays unknown.
Every output path is explicit; no finite sample proves the target.
"""
import argparse
import collections
import json
import time
from pathlib import Path
import z3
import sys
ROOT = next((p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()))
sys.path.insert(0, str(ROOT / 'wiki/theory/models_computation/L7708_finite_lexicographic_path_synthesis/evidence/util'))
from path_potentials import constrain, replay
p = argparse.ArgumentParser()
p.add_argument('--states', type=int, default=3)
p.add_argument('--factor', type=int, default=1)
p.add_argument('--coordinates', type=int, default=2)
p.add_argument('--weight', type=int, default=8)
p.add_argument('--timeout', type=int, default=15000)
p.add_argument('--multiplier', type=int, default=3)
p.add_argument('--offset', type=int, default=1)
p.add_argument('--machine', action='append', default=[])
p.add_argument('--replay-report')
p.add_argument('--certificate', choices=('uniform', 'layered', 'greedy', 'greedy_lp'), default='layered')
p.add_argument('--out')
a = p.parse_args()
if not a.out and not a.replay_report:
    p.error('--out is required for discovery; exact replay may write only to stdout')
b, m, dim = (a.multiplier, a.states, a.coordinates)
if a.certificate in ('greedy', 'greedy_lp'):
    if not a.weight < 0:
        raise ValueError('The greedy cone must be homogeneous; use --weight -1.')
    dim = 1
suffix = (b + a.offset) // 2
if not (b % 2 == 1 and a.offset in (-1, 1)):
    raise ValueError('Exact certificate obligation failed')
machine_transitions = None
if a.machine:
    machines = [json.loads(Path(path).read_text()) for path in a.machine]
    if not all((machine['base'] == b for machine in machines)):
        raise ValueError('Exact certificate obligation failed')
    product_states = [(0,) * len(machines)]
    product_index = {product_states[0]: 0}
    machine_transitions = []
    q = 0
    while q < len(product_states):
        row = []
        for d in range(b):
            nxt = tuple((machine['transitions'][product_states[q][i]][d] for i, machine in enumerate(machines)))
            if nxt not in product_index:
                product_index[nxt] = len(product_states)
                product_states.append(nxt)
            row.append(product_index[nxt])
        machine_transitions.append(row)
        q += 1
    m = len(machine_transitions)

def step(q, d):
    if machine_transitions is not None:
        return machine_transitions[q][d]
    return (a.factor * q + d) % m
start = (0, 0, 0, False, 0, -1)
states, edges, finals = ([start], [], [])
index = {start: 0}
queue = collections.deque([start])
while queue:
    state = queue.popleft()
    s, t, c, started, length, last = state
    if length == 2 and last:
        finals.append(index[state])
    for d in range(1 if length == 0 else 0, b):
        e, cp = divmod(b * c + d, 2)
        emit = started or e != 0
        tp = step(t, e) if emit else t
        nxt = (step(s, d), tp, cp, bool(emit), min(length + 1, 2), d)
        if nxt not in index:
            index[nxt] = len(states)
            states.append(nxt)
            queue.append(nxt)
        edges.append((index[state], index[nxt], d, e if emit else None))
solver = z3.Solver()
solver.set(timeout=a.timeout)
weights = [[[z3.Int(f'w_{h}_{q}_{d}') for d in range(b)] for q in range(m)] for h in range(dim)]
ends = [[z3.Int(f'f_{h}_{q}') for q in range(m)] for h in range(dim)]
potentials = [[z3.Int(f'p_{h}_{q}') for q in range(len(states))] for h in range(dim)]
for h in range(dim):
    solver.add(potentials[h][0] == 0)
    for v in sum(weights[h], []) + ends[h]:
        solver.add(v >= 0)
        if a.weight >= 0:
            solver.add(v <= a.weight)

def lexpositive(values, weak=False):
    clauses = [z3.And(*[values[j] == 0 for j in range(i)] + [values[i] > 0]) for i in range(dim)]
    if weak:
        clauses.append(z3.And(*[v == 0 for v in values]))
    return z3.Or(*clauses)
cost_edges = []
finish = len(states)
for src, dst, d, e in edges:
    s, t, *_ = states[src]
    costs = [weights[h][s][d] - (weights[h][t][e] if e is not None else 0) for h in range(dim)]
    cost_edges.append((src, dst, costs))
    if a.certificate == 'uniform':
        solver.add(lexpositive([costs[h] + potentials[h][src] - potentials[h][dst] for h in range(dim)], weak=True))
for q in finals:
    s, t, c, *_ = states[q]
    costs = [ends[h][s] - ends[h][step(t, suffix)] - weights[h][t][suffix] if c else ends[h][s] - ends[h][t] for h in range(dim)]
    cost_edges.append((q, finish, costs))
    if a.certificate == 'uniform':
        solver.add(lexpositive([costs[h] + potentials[h][q] for h in range(dim)]))

def raw_word(h, n):
    ds = []
    while n:
        n, d = divmod(n, b)
        ds.append(d)
    q, total = (0, 0)
    for d in reversed(ds):
        total += weights[h][q][d]
        q = step(q, d)
    return total + ends[h][q]
for n in range(2, b):
    tn = (b * n + a.offset) // 2 if n % 2 else n // 2
    costs = [raw_word(h, n) - (raw_word(h, tn) if tn != 1 else 0) for h in range(dim)]
    cost_edges.append((0, finish, costs))
    if a.certificate == 'uniform':
        solver.add(lexpositive(costs))
if a.certificate == 'layered':
    layered = constrain(solver, len(states) + 1, cost_edges, 0, finish, dim)
if a.certificate in ('greedy', 'greedy_lp'):
    from greedy_paths import synthesize
    print(dict(word_states=m, product_states=len(states), edges=len(cost_edges)), flush=True)
    t0 = time.monotonic()
    ps = sum(weights[0], []) + ends[0]
    if a.replay_report:
        from path_replay import verify
        frozen = json.loads(Path(a.replay_report).read_text())
        result = verify(frozen, ps, len(states) + 1, [(u, v, costs[0]) for u, v, costs in cost_edges], 0, finish)
        if 'residual_path' in result:
            n = 0
            for i in result['residual_path']:
                if i < len(edges):
                    n = b * n + edges[i][2]
                elif i >= len(edges) + len(finals):
                    n = 2 + i - len(edges) - len(finals)
            if not (n > 1 and n % b):
                raise ValueError('Exact certificate obligation failed')
            result['literal_residual_edge'] = [n, (b * n + a.offset) // 2 if n % 2 else n // 2]
        if a.out:
            Path(a.out).write_text(json.dumps(result, indent=2) + '\n')
        print(result, flush=True)
        raise SystemExit(0)
    if a.certificate == 'greedy_lp':
        from path_lp import synthesize as synthesize_lp
        report = synthesize_lp(ps, len(states) + 1, [(u, v, costs[0]) for u, v, costs in cost_edges], 0, finish, a.timeout / 1000)
    else:
        report = synthesize(list(solver.assertions()), ps, len(states) + 1, [(u, v, costs[0]) for u, v, costs in cost_edges], 0, finish, a.timeout)
    report.update(config=vars(a), word_states=m, product_states=len(states), edges=len(cost_edges), seconds=time.monotonic() - t0)
    Path(a.out).write_text(json.dumps(report, indent=2) + '\n')
    print({k: v for k, v in report.items() if k != 'stages'}, flush=True)
    raise SystemExit(0)
t0 = time.monotonic()
verdict = solver.check()
result = {'config': vars(a), 'product_states': len(states), 'edges': len(edges), 'finals': len(finals), 'verdict': str(verdict), 'seconds': time.monotonic() - t0}
if verdict == z3.sat:
    model = solver.model()

    def extract(v):
        if isinstance(v, list):
            return [extract(x) for x in v]
        return model.eval(v, model_completion=True).as_long()
    ws, fs, ps = (extract(weights), extract(ends), extract(potentials))
    if a.certificate == 'uniform':
        for src, dst, d, e in edges:
            s, t, *_ = states[src]
            delta = tuple((ws[h][s][d] - (ws[h][t][e] if e is not None else 0) + ps[h][src] - ps[h][dst] for h in range(dim)))
            if not delta >= (0,) * dim:
                raise ValueError('Exact certificate obligation failed')
        for q in finals:
            s, t, c, *_ = states[q]
            delta = tuple(((fs[h][s] - fs[h][step(t, suffix)] - ws[h][t][suffix] if c else fs[h][s] - fs[h][t]) + ps[h][q] for h in range(dim)))
            if not delta > (0,) * dim:
                raise ValueError('Exact certificate obligation failed')
    else:
        exact_edges = [(u, v, extract(cost)) for u, v, cost in cost_edges]
        exact_potentials = [extract(r['potentials']) for r in layered]
        replay(exact_potentials, exact_edges, 0, finish)
        result.update(layered_potentials=exact_potentials)
    result.update(weights=ws, ends=fs, potentials=ps, states=states)
elif verdict == z3.unknown:
    result['reason'] = solver.reason_unknown()
Path(a.out).write_text(json.dumps(result, indent=2) + '\n')
print({k: v for k, v in result.items() if k not in ('weights', 'ends', 'potentials', 'states')}, flush=True)
