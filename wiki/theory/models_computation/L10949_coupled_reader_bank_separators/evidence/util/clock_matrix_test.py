"""Exact author evidence; failures raise under optimized Python too."""

from pathlib import Path
import sys
REPO = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
BANK = REPO / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence' / 'assets'
sys.path.insert(0, str(REPO / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence' / 'util'))
D = Path(__file__).resolve().parents[1] / 'assets'
O = Path(__file__).resolve().parents[1] / 'output'
O.mkdir(exist_ok=True)

from pathlib import Path
import json, time, math
from collections import defaultdict
from event_model import event
t0 = time.monotonic()
meta = json.load(open(D / 'event_data.json'))
cert = json.load(open(D / 'event_simplex_result.json'))['dual']
if not cert:
    raise ValueError('evidence obligation failed')
w = [int(v) for v in cert['weights']]
pool = []
for nm in meta['pool']:
    if nm[0] in ('F1', 'L', 'M'):
        pool.append(tuple(nm))
    else:
        pool.extend([('M' if nm[0] == 'MM' else 'L', nm[1]), ('M', nm[2])])
pool = list(dict.fromkeys(pool))
src = meta['sources']
tgt = meta['targets']
ends = sorted(set(src + tgt))
charge = defaultdict(int)
for s, t, ww in zip(src, tgt, w):
    charge[s] += ww
    charge[t] -= ww
maxj = max((event(n)[1] for n in ends))

def maps(nm):
    if nm[0] == 'F1':
        ch, k = divmod(nm[1], 8196)
        if k == 0 or k >= 8193:
            return None
        pair, out = divmod(k - 1, 2)
        c0, c1 = divmod(pair, 64)
        return (ch, out, [[z // 2 ** h % 2 for h in range(6)] for z in (c0, c1)], False)
    ch, z = divmod(nm[1], 2 * 729 * 729)
    out, z = divmod(z, 729 * 729)
    c0, c1 = divmod(z, 729)
    return (ch, out, [[z // 3 ** h % 3 for h in range(6)] for z in (c0, c1)], nm[0] == 'M')

def coeff(n, spec):
    ch, out, mm, msb = spec
    s, j, r, u, flag = event(n)
    if not flag or ch != int(s == -1):
        return (0, 0, 0)
    x = (1, 0, 0)
    y = (0, 1, 0)
    bits = [int(b) for b in bin(u)[2:]]
    if not msb:
        bits.reverse()
    for b in bits:
        a, bb, c, d, e, f = mm[b]
        x, y = (tuple((a * v + bb * z + e * int(i == 2) for i, (v, z) in enumerate(zip(x, y)))), tuple((c * v + d * z + f * int(i == 2) for i, (v, z) in enumerate(zip(x, y)))))
    return (x, y)[out]
clocks = []
for code in range(81):
    a, b, c, d = [code // 3 ** h % 3 for h in range(4)]
    x, y = (1, 0)
    seq = []
    for j in range(maxj + 1):
        seq.append((x, y))
        x, y = (a * x + b * y, c * x + d * y)
    clocks.append(seq)
positives = []
total = 0
best = None
for nm in pool:
    spec = maps(nm)
    if spec is None:
        continue
    cv = {n: coeff(n, spec) for n in ends}
    moments = [[0, 0, 0] for j in range(maxj + 1)]
    for n, ww in charge.items():
        jj = event(n)[1]
        for k in range(3):
            moments[jj][k] += ww * cv[n][k]
    for code, seq in enumerate(clocks):
        price = sum((aa * x + bb * y + cc for (aa, bb, cc), (x, y) in zip(moments, seq)))
        total += 1
        if price <= 0:
            continue
        vals = {n: cv[n][0] * seq[event(n)[1]][0] + cv[n][1] * seq[event(n)[1]][1] + cv[n][2] for n in ends}
        drops = [vals[s] - vals[t] for s, t in zip(src, tgt)]
        if not sum((ww * z for ww, z in zip(w, drops))) == price:
            raise ValueError('evidence obligation failed')
        record = {'body': list(nm), 'clock_code': code, 'clock_entries': [code // 3 ** h % 3 for h in range(4)], 'pairing': str(price), 'positive_rows': sum((z > 0 for z in drops)), 'negative_rows': sum((z < 0 for z in drops)), 'zero_rows': sum((z == 0 for z in drops)), 'minimum_drop': str(min(drops))}
        positives.append(record)
        key = (max((abs(z) for z in drops)), sum(record['clock_entries']), list(nm), code)
        if best is None or key < best[0]:
            best = (key, record)
print('priced', total, 'coupled clock/body features;', len(positives), 'exact escapes;', time.monotonic() - t0, 'seconds', flush=True)
record = {'standing': 'exact pricing test, not a payer', 'tested': total, 'positive': len(positives), 'representative': None if best is None else best[1], 'positive_features': positives, 'definition': 'event_flag * output(body(oddpart(m)), seed=C**j*(1,0)); C entries (a,b,c,d)'}
json.dump(record, open(O / 'clock_matrix_test.json', 'w'), indent=2)
print('representative', record['representative'], flush=True)

if (total,len(positives))!=(29484,1016):raise ValueError('clock pricing coverage')
if sum(r['clock_entries'][1]>0 and r['clock_entries'][2]>0 and r['clock_entries'][0]*r['clock_entries'][3]!=r['clock_entries'][1]*r['clock_entries'][2] for r in positives)!=347:raise ValueError('coupled nondegenerate escapes')
