from .support import require
'Finite-sample synthesis refined by literal complete-product witnesses.\n\nThe readout table and all nonnegative rational costs are unknown. No cost\nbound is imposed. A SAT answer must survive a complete rational carry-product\ncheck. Unfinished synthesis is UNKNOWN, with its exact finite obligations.\n'
import argparse
from collections import deque
from fractions import Fraction
import json
from pathlib import Path
from time import monotonic
import z3
from .radix import digits, coefficients, product

def evaluate(terms, weights):
    return sum((c * weights[q] for q, c in terms), Fraction(0))

def separate(dt, weights):
    states, edges, terminals, good = product(dt, units=True)
    costs = [evaluate(e[2], weights) for e in edges]
    terminal = {q: (evaluate(terms, weights), strict) for q, terms, strict in terminals}
    best = {0: (Fraction(0), [])}
    last = None
    for depth in range(len(good) + 1):
        for q, (cost, path) in best.items():
            if q in terminal and cost + terminal[q][0] < terminal[q][1]:
                return decode(path, edges, dt, weights, 'shortest_path')
        nxt = dict(best)
        last = None
        for index, (i, j, *_rest) in enumerate(edges):
            if i not in best:
                continue
            cost = best[i][0] + costs[index]
            if j not in nxt or cost < nxt[j][0]:
                nxt[j] = (cost, best[i][1] + [index])
                last = j
        if last is None:
            return dict(verdict='SAT_CERTIFIED', potentials={str(q): str(v[0]) for q, v in best.items()}, states=len(good), edges=len(edges))
        best = nxt
    path = best[last][1]
    vertices, sums = ([0], [Fraction(0)])
    for index in path:
        vertices.append(edges[index][1])
        sums.append(sums[-1] + costs[index])
    cycle = None
    seen = {}
    for j, q in enumerate(vertices):
        for i in seen.get(q, []):
            if sums[j] < sums[i]:
                cycle = (i, j, q)
                break
        if cycle:
            break
        seen.setdefault(q, []).append(j)
    require(cycle is not None, 'Failed obligation: cycle is not None')
    i, j, q = cycle
    forward = {}
    for index, (a, b, *_rest) in enumerate(edges):
        forward.setdefault(a, []).append((b, index))
    todo = deque([(q, [])])
    used = {q}
    while todo:
        v, suffix = todo.popleft()
        if v in terminal:
            break
        for w, index in forward.get(v, []):
            if w not in used:
                used.add(w)
                todo.append((w, suffix + [index]))
    else:
        raise AssertionError('Productive cycle has no terminal suffix')
    constant = sums[i] + sum((costs[e] for e in suffix), Fraction(0)) + terminal[v][0]
    drop = sums[i] - sums[j]
    repeats = max(1, int((constant - terminal[v][1]) // drop) + 1)
    size = i + repeats * (j - i) + len(suffix)
    if size > 4096:
        return dict(verdict='UNKNOWN', reason='Literal witness exceeds 4096 radix columns', prefix=path[:i], cycle=path[i:j], repeats=repeats, suffix=suffix)
    walk = path[:i] + path[i:j] * repeats + suffix
    return decode(walk, edges, dt, weights, 'negative_cycle')

def decode(path, edges, dt, weights, method):
    x, y, power = (0, 0, 1)
    for index in path:
        b, d = edges[index][3:]
        if b < 6:
            x += power * b
        if d < 6:
            y += power * d
        power *= 6
    require(x > 1 and x % 3 and (y == ((3 * x + 1) // 2 if x & 1 else x // 2)), 'Failed obligation: x > 1 and x % 3 and (y == ((3 * x + 1) // 2 if x & 1 else x // 2))')
    cx, cy = (coefficients(dt, x, 6), coefficients(dt, y, 6))
    delta = sum((weights[i] * (cx[i] - cy[i]) for i in set(cx) | set(cy)), Fraction(0))
    require(delta < int(x & 1), 'Failed obligation: delta < int(x & 1)')
    return dict(verdict='COUNTEREXAMPLE', source=x, target=y, delta=str(delta), strict=int(x & 1), columns=len(path), method=method)

def constrain_halving(ss, D, W, F, k):
    """All positive even-unit inputs, with the same unknown readout table."""
    states, edges, terminals, good = product([[0] * 6], units=True)
    edges = [e for e in edges if states[e[1]][3] == 1]
    terminals = [t for t in terminals if states[t[0]][3] == 1]
    good = {0} | {i for e in edges for i in e[:2]}
    gids = {q: i for i, q in enumerate(sorted(good))}
    R = z3.Array('half_reachable', z3.IntSort(), z3.BoolSort())
    P = z3.Array('half_potential', z3.IntSort(), z3.RealSort())

    def idx(i, q, t):
        return gids[i] * k * k + k * q + t
    ss.add(R[idx(0, 0, 0)], P[idx(0, 0, 0)] == 0)
    for i, j, terms, b, d in edges:
        for q in range(k):
            for t in range(k):
                wc = W[b][q] if b < 6 else 0 if states[i][4] else F[q]
                vc = W[d][t] if d < 6 else 0 if states[i][5] else F[t]
                nq = D[b][q] if b < 6 else z3.IntVal(q)
                nt = D[d][t] if d < 6 else z3.IntVal(t)
                old, new = (idx(i, q, t), idx(j, nq, nt))
                ss.add(z3.Implies(R[old], z3.And(R[new], P[new] <= P[old] + wc - vc)))
    for i, terms, strict in terminals:
        require(strict == 0, 'Failed obligation: strict == 0')
        for q in range(k):
            for t in range(k):
                diff = (0 if states[i][4] else F[q]) - (0 if states[i][5] else F[t])
                ss.add(z3.Implies(R[idx(i, q, t)], P[idx(i, q, t)] + diff >= 0))
    return dict(base_states=len(good), base_edges=len(edges), terminals=len(terminals))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--states', type=int, default=3)
    parser.add_argument('--timeout', type=int, default=60)
    parser.add_argument('--rounds', type=int, default=20)
    parser.add_argument('--seed-limit', type=int, default=80)
    parser.add_argument('--max-weight', type=int, default=0)
    parser.add_argument('--tag', default='')
    parser.add_argument('--halving', action='store_true')
    parser.add_argument('--outdir', type=Path, default=Path(__file__).resolve().parents[1] / 'output')
    args = parser.parse_args()
    k = args.states
    ss = z3.Solver()
    ss.set(timeout=args.timeout * 1000, random_seed=0, threads=1)
    D = [z3.Array('d%d' % b, z3.IntSort(), z3.IntSort()) for b in range(6)]
    W = [z3.Array('w%d' % b, z3.IntSort(), z3.RealSort()) for b in range(6)]
    F = z3.Array('f', z3.IntSort(), z3.RealSort())
    for q in range(k):
        for b in range(6):
            ss.add(D[b][q] >= 0, D[b][q] < k, W[b][q] >= 0)
            if args.max_weight:
                ss.add(W[b][q] <= args.max_weight)
        ss.add(F[q] >= 0)
        if args.max_weight:
            ss.add(F[q] <= args.max_weight)
    for b in range(6):
        ss.add(D[b][0] <= b + 1)
    if args.halving:
        print(json.dumps(dict(halving_product=constrain_halving(ss, D, W, F, k), states=k)), flush=True)
    cache = {(): (z3.IntVal(0), z3.RealVal(0))}

    def cost(n):
        word = tuple(digits(n, 6))
        for i, b in enumerate(word):
            prefix = word[:i + 1]
            if prefix not in cache:
                q, w = cache[word[:i]]
                cache[prefix] = (D[b][q], w + W[b][q])
        q, w = cache[word]
        return w + F[q]
    sources = set()

    def constrain(n):
        if n in sources:
            return
        require(n > 1 and n % 3, 'Failed obligation: n > 1 and n % 3')
        sources.add(n)
        m = (3 * n + 1) // 2 if n & 1 else n // 2
        ss.add(cost(n) - cost(m) >= int(n & 1))
    for n in range(2, args.seed_limit):
        if n % 3:
            constrain(n)
    n = 51978239
    for _ in range(8):
        constrain(n)
        n = (3 * n + 1) // 2
    records = []
    args.outdir.mkdir(parents=True, exist_ok=True)
    outpath = args.outdir / ('cegis_%d%s.json' % (k, '_' + args.tag if args.tag else ''))
    for it in range(args.rounds):
        started = monotonic()
        status = ss.check()
        row = dict(iteration=it, status=str(status), seconds=monotonic() - started, obligations=len(sources))
        if status == z3.sat:
            model = ss.model()
            dt = [[model.eval(D[b][q], model_completion=True).as_long() for b in range(6)] for q in range(k)]

            def rational(expr):
                v = model.eval(expr, model_completion=True)
                return Fraction(v.numerator_as_long(), v.denominator_as_long())
            weights = [rational(W[b][q]) for q in range(k) for b in range(6)] + [rational(F[q]) for q in range(k)]
            witness = separate(dt, weights)
            row.update(table=dt, weights=list(map(str, weights)), full_product=witness)
            if witness['verdict'] == 'COUNTEREXAMPLE':
                require(witness['source'] not in sources, "Failed obligation: witness['source'] not in sources")
                constrain(witness['source'])
        elif status == z3.unknown:
            row['reason'] = ss.reason_unknown()
        records.append(row)
        outpath.write_text(json.dumps(dict(states=k, parameters={key: str(value) if isinstance(value, Path) else value for key, value in vars(args).items()}, sources=sorted(sources), records=records), indent=2) + '\n')
        print(json.dumps({key: val for key, val in row.items() if key not in ('weights', 'table')}), flush=True)
        if status != z3.sat or witness['verdict'] != 'COUNTEREXAMPLE':
            break
if __name__ == '__main__':
    main()
