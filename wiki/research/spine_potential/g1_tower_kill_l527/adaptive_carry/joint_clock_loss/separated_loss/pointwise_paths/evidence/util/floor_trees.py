from paths import HERE, ASSETS
from checks import require as need
import sys, math, json
from pathlib import Path
from weighted_trees import optimize
seq = json.loads((ASSETS / 'slow_clock_path.json').read_text())['sequence']
records = []
for t in (2, 4, 8, 16, 32):
    edges = seq[:t]
    D = sum((e['D'] for e in edges))
    xs = [3 ** D]
    N = 0
    m = 1
    for e in edges:
        d, k, c = (e['D'], e['K'], int(e['C']))
        D -= d
        xs.append(3 ** D * c << N)
        m, rem = divmod(3 ** d * m + c, 1 << k)
        need(rem == 0 and math.gcd(m, 6) == 1, 'rem == 0 and math.gcd(m, 6) == 1')
        N += k
    need(sum(xs) == m << N, 'sum(xs) == m << N')
    r = optimize(xs, 'all' if t <= 8 else 'interval')
    row = {k: r[k] for k in ('mode', 'N', 'J', 'S', 'L', 'Phi', 'weighted', 'weighted_over_N', 'G', 'tree')}
    row.update(edges=t, source=1, raw_margin=r['Phi'] - 0.01 * r['logH'])
    records.append(row)
    print(json.dumps(row), flush=True)
(HERE / 'floor_trees.json').write_text(json.dumps(records, indent=2) + '\n')
