import json, sys, collections
from fractions import Fraction as F
from pathlib import Path
ROOT = Path(__file__).resolve().parents[7]
P = Path(__file__).resolve().parents[1] / 'output'
E = Path(__file__).resolve().parents[3] / 'native_traces/evidence'
sys.path.insert(0, str(E / 'util'))
from arithmetic import step, literal, oddpart, conductor

def complete(n, d, cap=50000):
    seen = {}
    xs = []
    w = []
    x = n
    for _ in range(cap):
        if x in seen:
            i = seen[x]
            return {'status': 'closed', 'transient': i, 'word': w[i:], 'K': len(xs) - i, 'M': max(xs[i:]), 'minimum': min(xs[i:]), 'pathmax': max(xs), 'anchor': x}
        if x.bit_length() > 256:
            return {'status': 'unresolved', 'why': 'height', 'steps': len(xs)}
        seen[x] = len(xs)
        xs.append(x)
        x, e = step(x, d)
        w.append(e)
    return {'status': 'unresolved', 'why': 'time', 'steps': cap}
rows = []
for name in ['height164', 'height5313']:
    a = json.loads((P / (name + '.json')).read_text())
    for source in a['rows']:
        if 'witness' in source:
            continue
        d, w, M = (source['d'], source['word'], source['M'])
        K = len(w)
        outcomes = []
        cycles = {}
        bym = None
        byrank = None
        for rec in source['outcomes']:
            z = complete(rec['seed'], d)
            v = {'seed': rec['seed'], 'pair': rec['pair'], **z}
            outcomes.append(v)
            if z['status'] != 'closed':
                continue
            cycles[z['K'], z['M']] = cycles.get((z['K'], z['M']), 0) + 1
            if z['K'] == 1 and z['anchor'] == d:
                continue
            if z['M'] < M and (bym is None or z['pathmax'] < bym['pathmax']):
                bym = v
            if (z['K'], z['M']) < (K, M) and (byrank is None or z['pathmax'] < byrank['pathmax']):
                byrank = v
        row = {k: v for k, v in source.items() if k != 'outcomes'}
        row.update(family=name, unresolved=sum((z['status'] == 'unresolved' for z in outcomes)), cycles=[{'K': k, 'M': m, 'n': n} for (k, m), n in sorted(cycles.items())], maximum_descent=bym, original_rank_descent=byrank, outcomes=outcomes)
        rows.append(row)
        print(name, d, K, 'unresolved', row['unresolved'], 'max_descent', None if bym is None else (bym['K'], bym['M']), 'best_peak_ratio', None if byrank is None else str(F(byrank['pathmax'], M)), flush=True)
(P / 'excursions.json').write_text(json.dumps(rows, indent=2) + '\n')
print('DONE', len(rows), 'no_max_descent', sum((r['maximum_descent'] is None for r in rows)), flush=True)
