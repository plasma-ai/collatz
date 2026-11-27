import collections
import json
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[7]
OUT = Path(__file__).resolve().parents[1] / 'output'
E = Path(__file__).resolve().parents[3] / 'native_traces/evidence'
sys.path.insert(0, str(E))
sys.path.insert(0, str(E / 'util'))
from arithmetic import literal, oddpart, follow, halves, conductor
from trace_folds import collision_sources
cache = {}

def trace(d, z):
    key = (d, z)
    if key not in cache:
        try:
            cache[key] = follow(z, d)
        except ValueError as e:
            cache[key] = {'unresolved': str(e)}
    return cache[key]

def classify(d, w, xs):
    k = len(w)
    t = k // 2
    R = sum(w) // 2
    M = max(xs)
    groups = {x: [] for x in ('equal_antipodal', 'skew_antipodal', 'nonantipodal')}
    for i in range(k):
        for j in range(i + 1, k):
            if j - i == t:
                key = 'equal_antipodal' if sum((w + w)[i:i + t]) == R else 'skew_antipodal'
            else:
                key = 'nonantipodal'
            groups[key].append((oddpart(xs[i] + xs[j]), i, j))
    result = {}
    unresolved = collections.Counter()
    for key, pairs in groups.items():
        for z, i, j in sorted(pairs):
            v = trace(d, z)
            if 'unresolved' in v:
                unresolved[key] += 1
                continue
            if (v['K'], v['M']) < (k, M) and (not (v['K'] == 1 and v['anchor'] == d)):
                result[key] = {'seed': z, 'pair': [i, j], **v}
                break
    if not result:
        raise ValueError((d, w, 'no lower-rank witness'))
    return {'d': d, 'word': w, 'minimum': min(xs), 'M': M, 'witnesses': result, 'unresolved': dict(unresolved)}

def run(name, records):
    rows = []
    counts = collections.Counter()
    for d, w, xs in records:
        r = classify(d, w, xs)
        rows.append(r)
        counts[','.join(r['witnesses'])] += 1
        if len(rows) % 500 == 0:
            print(name, len(rows), dict(counts), flush=True)
    report = {'name': name, 'n': len(rows), 'counts': dict(counts), 'rows': rows}
    (OUT / (name + '.json')).write_text(json.dumps(report, indent=2) + '\n')
    print(name, 'DONE', len(rows), dict(counts), flush=True)
if __name__ == '__main__':
    assets = json.loads((E / 'assets/plus_sources.json').read_text())
    run('retained164', ((r['d'], r['word'], literal(r['word'], r['d'])) for r in assets))
    cells = [(8, 13), (9, 15), (10, 16), (10, 17), (11, 18), (12, 20), (13, 21), (13, 22), (14, 23), (15, 24)]
    run('generated5313', (source for cell in cells for source in collision_sources(*cell)))
