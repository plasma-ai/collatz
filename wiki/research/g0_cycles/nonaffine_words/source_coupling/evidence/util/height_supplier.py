"""Test a stronger supplier permitting a change to original maximum-first rank."""
import json, sys, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parents[7]
P = Path(__file__).resolve().parents[1] / 'output'
E = Path(__file__).resolve().parents[3] / 'native_traces/evidence'
sys.path.insert(0, str(E))
sys.path.insert(0, str(E / 'util'))
from arithmetic import literal, oddpart, step
from trace_folds import collision_sources

def bounded(n, d, M, cap=20000):
    seen = {}
    xs = []
    w = []
    x = n
    for _ in range(cap):
        if x >= M:
            return {'status': 'exit', 'steps': len(xs), 'x': x}
        if x == d:
            return {'status': 'trivial', 'steps': len(xs)}
        if x in seen:
            i = seen[x]
            return {'status': 'success', 'transient': i, 'word': w[i:], 'K': len(xs) - i, 'M': max(xs[i:]), 'pathmax': max(xs), 'anchor': x}
        seen[x] = len(xs)
        xs.append(x)
        x, e = step(x, d)
        w.append(e)
    return {'status': 'unresolved', 'steps': cap, 'last': x}

def run(name, sources):
    rows = []
    counts = collections.Counter()
    for d, w, xs in sources:
        M = max(xs)
        pairs = {}
        for i in range(len(xs)):
            for j in range(i + 1, len(xs)):
                pairs.setdefault(oddpart(xs[i] + xs[j]), [i, j])
        outcomes = []
        witness = None
        for seed, pair in sorted(pairs.items()):
            v = bounded(seed, d, M)
            outcomes.append({'seed': seed, 'pair': pair, **v})
            if v['status'] == 'success':
                witness = outcomes[-1]
                break
        row = {'d': d, 'word': w, 'minimum': min(xs), 'M': M, 'tested': len(outcomes)}
        if witness:
            row['witness'] = witness
            counts['success'] += 1
        else:
            row['outcomes'] = outcomes
            counts['failure' if all((v['status'] != 'unresolved' for v in outcomes)) else 'unresolved'] += 1
        rows.append(row)
        if len(rows) % 500 == 0:
            print(name, len(rows), dict(counts), flush=True)
    (P / (name + '.json')).write_text(json.dumps({'n': len(rows), 'counts': dict(counts), 'rows': rows}, indent=2) + '\n')
    print(name, 'DONE', len(rows), dict(counts), flush=True)
if __name__ == '__main__':
    a = json.loads((E / 'assets/plus_sources.json').read_text())
    run('height164', ((r['d'], r['word'], literal(r['word'], r['d'])) for r in a))
    cells = [(8, 13), (9, 15), (10, 16), (10, 17), (11, 18), (12, 20), (13, 21), (13, 22), (14, 23), (15, 24)]
    run('height5313', (s for c in cells for s in collision_sources(*c)))
