"""Direct fixed-support formulas, with explicit one-map cycle policies."""
import argparse
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import time
import z3

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
DATA = ROOT / 'wiki/theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/evidence/assets/necessary_formula.json'


def fold(values, minimum):
    result = values[0]
    for x in values[1:]:
        result = z3.If(result <= x if minimum else result >= x, result, x)
    return z3.If(result >= 0, result, 0)


def policy_cycles(support):
    result = []
    for a, b in product(support[1], support[2]):
        edges = [support[0], [a], [b]]
        reachable = {0}
        while True:
            nxt = reachable | {j for i in reachable for j in edges[i]}
            if nxt == reachable:
                break
            reachable = nxt
        cycles = set()
        def visit(start, path):
            for j in edges[path[-1]]:
                if j == start:
                    cyc = tuple(path)
                    cycles.add(min(cyc[k:] + cyc[:k] for k in range(len(cyc))))
                elif j not in path:
                    visit(start, path + [j])
        for start in reachable:
            visit(start, [start])
        result.append((a, b, sorted(cycles)))
    return result


def build(profile, comparisons, mode='actual', policy=None, box=None):
    support = [[[j for j in range(3) if profile[b][i] >> j & 1] for i in range(3)] for b in (0,1)]
    s = z3.SolverFor('QF_LRA')
    weights = [[[z3.Real(f'w_{b}_{i}_{j}') for j in range(3)] for i in range(3)] for b in (0,1)]
    initial = [z3.Real(f'initial_{i}') for i in range(3)]
    s.add(*[p >= 0 for p in initial], weights[0][0][0] >= -1)
    if mode == 'reset':
        potential = [z3.Real(f'zero_potential_{i}') for i in range(3)]
        for i in range(3):
            s.add(*[weights[0][i][j] + potential[j] < potential[i] for j in support[0][i]])
            s.add(initial[i] == fold([initial[j] + weights[0][i][j] for j in support[0][i]], False))
        cache = {0: initial}
    else:
        cache = {1: initial}
    if box is not None:
        s.add(*[p <= box * 5 for p in initial])
        s.add(*[z3.And(-box <= weights[b][i][j], weights[b][i][j] <= box)
                for b in (0,1) for i in range(3) for j in support[b][i]])

    def state(n):
        if n not in cache:
            previous, b = state(n//2), n%2
            nxt = [z3.Real(f's_{n}_{i}') for i in range(3)]
            for i in range(3):
                s.add(nxt[i] == fold([previous[j] + weights[b][i][j] for j in support[b][i]], (b,i)==(1,0)))
            cache[n] = nxt
        return cache[n]

    for x, y in comparisons:
        if mode == 'reset':
            s.add(state(x)[0] >= state(y)[0] + 1)
        else:
            s.add(x.bit_length() + state(x)[0] >= y.bit_length() + state(y)[0])
    if mode != 'reset':
        s.add(z3.Or(*[state(2)[i] < initial[i] for i in range(3)]))
        if support[0][0] == [0] and 0 in support[1][0]:
            s.add(weights[0][0][0] + weights[1][0][0] >= z3.RealVal('4/9'))
    rate = z3.RealVal(1 if mode == 'reset' else '7/12')
    policies = policy_cycles(support[1])
    if policy is not None:
        policies = [policies[policy]]
    good_policies = []
    for a, b, cycles in policies:
        good_policies.append(z3.And(*[
            sum(weights[1][cyc[k]][cyc[(k+1)%len(cyc)]] for k in range(len(cyc))) >= rate*len(cyc)
            for cyc in cycles]))
    s.add(z3.Or(*good_policies))
    return s, weights, initial, support


def verify(row, comparisons):
    weights = [[[Fraction(x) for x in r] for r in a] for a in row['weights']]
    initial = list(map(Fraction, row['initial']))
    support = row['supports']
    cache = {0 if row['mode'] == 'reset' else 1: initial}
    def state(n):
        if n not in cache:
            prior, b = state(n//2), n%2
            cache[n] = [max(Fraction(0), (min if (b,i)==(1,0) else max)(prior[j]+weights[b][i][j] for j in support[b][i])) for i in range(3)]
        return cache[n]
    for x, y in comparisons:
        gap = 1 if row['mode'] == 'reset' else y.bit_length()-x.bit_length()
        if state(x)[0] < state(y)[0] + gap:
            raise AssertionError((x,y))
    # First actual failure beyond the fit, independently in rational arithmetic.
    for x in range(1 if row['mode']=='reset' else 3, 16384, 2):
        y = (3*x+1)//2
        gap = 1 if row['mode']=='reset' else y.bit_length()-x.bit_length()
        if state(x)[0] < state(y)[0] + gap:
            return dict(x=x,y=y,left=str(state(x)[0]),right=str(state(y)[0]),gap=gap)
    return None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--mode', choices=['actual','reset'], required=True)
    parser.add_argument('--indices', default='0,4,73,128,200,256,300,384')
    parser.add_argument('--timeout', type=int, default=5000)
    parser.add_argument('--policy', type=int)
    parser.add_argument('--box', type=int)
    parser.add_argument('--tag', default='default')
    parser.add_argument('--outdir', type=Path, default=HERE / 'output')
    args = parser.parse_args()
    args.outdir.mkdir(parents=True, exist_ok=True)
    if args.timeout <= 0:
        parser.error('--timeout must be positive')
    data = json.loads(DATA.read_text())
    comparisons = [[x, (3*x+1)//2] for x in range(1,64,2)] if args.mode=='reset' else data['config']['comparisons']
    rows = []
    for idx in map(int,args.indices.split(',')):
        profile = data['profiles'][idx]
        s, w, initial, support = build(profile, comparisons, args.mode, args.policy, args.box)
        s.set(timeout=args.timeout, random_seed=9053)
        start = time.monotonic()
        status = s.check()
        row = dict(index=idx,profile=profile,mode=args.mode,policy=args.policy,box=args.box,status=str(status),seconds=round(time.monotonic()-start,3))
        if status == z3.sat:
            model = s.model()
            row.update(initial=[str(model.eval(p,model_completion=True)) for p in initial], weights=[[[str(model.eval(x,model_completion=True)) for x in r] for r in a] for a in w], supports=support)
            row['first_failure'] = verify(row, comparisons)
        elif status == z3.unknown:
            row['reason'] = s.reason_unknown()
        rows.append(row)
        print(json.dumps({k:v for k,v in row.items() if k not in ('weights','supports','initial')}),flush=True)
        (args.outdir / f'construction_{args.mode}_{args.tag}.json').write_text(json.dumps(rows,indent=2)+'\n')


if __name__ == '__main__':
    main()
