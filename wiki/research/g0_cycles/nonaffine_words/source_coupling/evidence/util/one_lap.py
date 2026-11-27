"""Test first actual lower-rank return within one primitive source period."""

def need(condition, message):
    if not condition:
        raise ValueError(message)
import json, sys, collections
from pathlib import Path
from repair_graph import P, literal, oddpart, step
E = Path(__file__).resolve().parents[3] / 'native_traces/evidence'
sys.path.insert(0, str(E))
from trace_folds import collision_sources

def bounded(n, d, K, M, cap):
    seen = {}
    xs = []
    w = []
    x = n
    for time in range(cap + 1):
        if x in seen:
            i = seen[x]
            k = len(xs) - i
            m = max(xs[i:])
            return {'first_return': time, 'transient': i, 'anchor': x, 'K': k, 'M': m, 'word': w[i:], 'good': (k, m) < (K, M) and (not (k == 1 and x == d))}
        if time == cap:
            return {'unfinished_at': cap, 'good': False}
        seen[x] = len(xs)
        xs.append(x)
        x, a = step(x, d)
        w.append(a)

def test(d, w, xs):
    K, M = (len(w), max(xs))
    pairs = {}
    for i in range(K):
        for j in range(i + 1, K):
            pairs.setdefault(oddpart(xs[i] + xs[j]), [i, j])
    outcomes = []
    for z, pair in sorted(pairs.items()):
        r = {'seed': z, 'pair': pair, **bounded(z, d, K, M, K)}
        outcomes.append(r)
        if r['good']:
            return {'d': d, 'word': w, 'minimum': min(xs), 'M': M, 'witness': r, 'tested': len(outcomes)}
    return {'d': d, 'word': w, 'minimum': min(xs), 'M': M, 'outcomes': outcomes}

def main():
    retained = json.loads((E / 'assets/plus_sources.json').read_text())
    families = [('retained164', ((r['d'], r['word'], literal(r['word'], r['d'])) for r in retained))]
    cells = [(8, 13), (9, 15), (10, 16), (10, 17), (11, 18), (12, 20), (13, 21), (13, 22), (14, 23), (15, 24)]
    families.append(('generated5313', (s for c in cells for s in collision_sources(*c))))
    report = []
    for name, ss in families:
        rows = []
        count = collections.Counter()
        for args in ss:
            r = test(*args)
            rows.append(r)
            count['success' if 'witness' in r else 'horizon_failure'] += 1
            if len(rows) % 500 == 0:
                print(name, len(rows), dict(count), flush=True)
        report.append({'name': name, 'rows': rows, 'counts': dict(count)})
        (P / 'one_lap.json').write_text(json.dumps(report, indent=2) + '\n')
        print(name, 'done', len(rows), dict(count), flush=True)
    repairs = []
    for family in report:
        for src in family['rows']:
            if 'witness' in src:
                continue
            K, M, d = (len(src['word']), src['M'], src['d'])
            best = None
            pending = []
            rows = []
            cap = 50000
            for rec in src['outcomes']:
                v = bounded(rec['seed'], d, K, M, cap)
                row = {'seed': rec['seed'], 'pair': rec['pair'], **v}
                rows.append(row)
                if v['good'] and (best is None or v['first_return'] < best['first_return']):
                    best = row
                    cap = v['first_return']
            if best is not None:
                need(literal(best['word'], d), 'exact representation or literal target reconstruction')
            r = {k: v for k, v in src.items() if k != 'outcomes'}
            r.update(family=family['name'], least_return=best, search=rows)
            repairs.append(r)
            print('repair', family['name'], 'd', d, 'K', K, 'min', r['minimum'], 'least_return', None if best is None else best['first_return'], flush=True)
    (P / 'one_lap_repairs.json').write_text(json.dumps(repairs, indent=2) + '\n')
    print('repairs', len(repairs), 'all_have_descent', all((r['least_return'] is not None for r in repairs)), flush=True)
if __name__ == '__main__':
    main()
