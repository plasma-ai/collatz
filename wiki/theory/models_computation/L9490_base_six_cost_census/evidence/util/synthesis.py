from .support import require
'Symbolic unrestricted radix readout synthesis over the complete product.\n\nSAT is accepted only after a separate exact fixed-table replay. An SMT\ntimeout stays UNKNOWN. SMT UNSAT is labeled as a solver result, not an\nindependently replayed finite census.\n'
import argparse
import json
from pathlib import Path
from time import monotonic
import z3
from .radix import product, problem, solve

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--states', type=int, default=3)
    parser.add_argument('--timeout', type=int, default=180)
    parser.add_argument('--outdir', type=Path, default=Path(__file__).resolve().parents[1] / 'output')
    args = parser.parse_args()
    args.outdir.mkdir(parents=True, exist_ok=True)
    k = args.states
    states, edges, terminals, good = product([[0] * 6], units=True)
    gids = {i: j for j, i in enumerate(sorted(good))}
    ss = z3.Solver()
    ss.set(timeout=1000 * args.timeout, random_seed=0, threads=1)
    D = [z3.Array('d%d' % b, z3.IntSort(), z3.IntSort()) for b in range(6)]
    W = [z3.Array('w%d' % b, z3.IntSort(), z3.RealSort()) for b in range(6)]
    F = z3.Array('f', z3.IntSort(), z3.RealSort())
    R = z3.Array('reachable', z3.IntSort(), z3.BoolSort())
    P = z3.Array('potential', z3.IntSort(), z3.RealSort())

    def idx(i, q, t):
        return gids[i] * k * k + k * q + t
    for q in range(k):
        for b in range(6):
            ss.add(D[b][q] >= 0, D[b][q] < k, W[b][q] >= 0)
        ss.add(F[q] >= 0)
    for b in range(6):
        ss.add(D[b][0] <= b + 1)
    start = idx(0, 0, 0)
    ss.add(R[start], P[start] == 0)
    for i, j, terms, b, d in edges:
        for q in range(k):
            for t in range(k):
                source_cost = W[b][q] if b < 6 else 0 if states[i][4] else F[q]
                target_cost = W[d][t] if d < 6 else 0 if states[i][5] else F[t]
                nq = D[b][q] if b < 6 else z3.IntVal(q)
                nt = D[d][t] if d < 6 else z3.IntVal(t)
                old, new = (idx(i, q, t), idx(j, nq, nt))
                ss.add(z3.Implies(R[old], z3.And(R[new], P[new] <= P[old] + source_cost - target_cost)))
    for i, terms, strict in terminals:
        for q in range(k):
            for t in range(k):
                diff = (0 if states[i][4] else F[q]) - (0 if states[i][5] else F[t])
                old = idx(i, q, t)
                ss.add(z3.Implies(R[old], P[old] + diff >= strict))
    print(json.dumps(dict(states=k, base_states=len(good), clauses=len(ss.assertions()), timeout=args.timeout)), flush=True)
    started = monotonic()
    status = ss.check()
    out = dict(states=k, result=str(status), seconds=monotonic() - started, scope='all canonical positive unit sources n>1; complete carry product')
    if status == z3.sat:
        model = ss.model()
        dt = [[model.eval(D[b][q], model_completion=True).as_long() for b in range(6)] for q in range(k)]
        out['table'] = dt
        ps, pe, pt, pg = product(dt, units=True)
        rows, rhs, nv = problem(k, 6, pe, pt, pg)
        out['exact_replay'] = solve(rows, rhs, nv, 60)
        out['weights'] = [[str(model.eval(W[b][q], model_completion=True)) for b in range(6)] for q in range(k)]
        out['finals'] = [str(model.eval(F[q], model_completion=True)) for q in range(k)]
    elif status == z3.unknown:
        out['reason'] = ss.reason_unknown()
    (args.outdir / ('full_product_%d.json' % k)).write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out), flush=True)
if __name__ == '__main__':
    main()
