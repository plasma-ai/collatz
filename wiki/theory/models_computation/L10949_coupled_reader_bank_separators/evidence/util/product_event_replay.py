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
import sys, json
import guarded as base
from event_model import value as event_value
data = json.load(open(D / 'product_data.json'))
cert = json.load(open(D / 'product_event_simplex_result.json'))['dual']
if not cert:
    raise ValueError('evidence obligation failed')
rec = json.load(open(base.INPUT))[0]
ss, tt, live, _, _ = base.input_check(rec)
if not live == data['rows']:
    raise ValueError('evidence obligation failed')
src = [ss[i] for i in live]
tgt = [tt[i] for i in live]
if not (src == data['sources'] and tgt == data['targets']):
    raise ValueError('evidence obligation failed')
base.product_check()
wm = dict(zip(cert['rows'], map(int, cert['weights'])))
if not (set(wm) <= set(live) and min(wm.values()) >= 0 and (max(wm.values()) > 0)):
    raise ValueError('evidence obligation failed')
charge = {}
for i, s, t in zip(live, src, tgt):
    w = wm.get(i, 0)
    charge[s] = charge.get(s, 0) + w
    charge[t] = charge.get(t, 0) - w
charge = {n: w for n, w in charge.items() if w}
local = {n: base.local_bank(n) for n in charge}
cache = {}

def single(n, j, msb):
    key = (n, j, msb)
    if key in cache:
        return cache[key]
    ch, z = divmod(j, 2 * 729 * 729)
    out, z = divmod(z, 729 * 729)
    c0, c1 = divmod(z, 729)
    if ch != int(n % 128 == 127):
        return 0
    maps = [[c // 3 ** h % 3 for h in range(6)] for c in (c0, c1)]
    bits = [int(b) for b in bin(n // 128)[2:]]
    if not msb:
        bits.reverse()
    x, y = (1, 0)
    for b in bits:
        a, bb, c, d, e, f = maps[b]
        x, y = (a * x + bb * y + e, c * x + d * y + f)
    v = (x, y)[out]
    cache[key] = v
    return v

def value(n, nm):
    if nm[0] == 'F1':
        ch, j = divmod(nm[1], 8196)
        return local[n][j] if ch == int(n % 128 == 127) else 0
    if nm[0] in ('L', 'M'):
        return single(n, nm[1], nm[0] == 'M')
    if not nm[0] in ('LM', 'MM'):
        raise ValueError('evidence obligation failed')
    return single(n, nm[1], nm[0] == 'MM') * single(n, nm[2], True)
counts = {'negative': 0, 'zero': 0}
family = {}
for nm in data['names']:
    z = sum((w * value(n, nm) for n, w in charge.items()))
    if not z <= 0:
        raise ValueError((nm, z))
    label = 'negative' if z < 0 else 'zero'
    counts[label] += 1
    family.setdefault(nm[0], {'negative': 0, 'zero': 0})[label] += 1
for nm in (['event_flag'], ['exit_delay']):
    if not sum((w * event_value(n, nm) for n, w in charge.items())) <= 0:
        raise ValueError('evidence obligation failed')
record = {'standing': 'exact finite-bank separator, author replay', 'rows': len(live), 'columns': len(data['names']), 'extra_columns': 2, 'support': sum((w > 0 for w in wm.values())), 'max_weight_digits': max((len(str(w)) for w in wm.values())), 'endpoint_support': len(charge), 'prices': counts, 'families': family}
json.dump(record, open(O / 'product_event_replay.json', 'w'), indent=2)
print('PASS', record)

base.require(len({tuple(nm) for nm in data['names']})==29338,'unique full product names')
base.require(record['rows']==331 and record['support']==137,'product scope and support')
base.require(record['prices']=={'negative':22228,'zero':7110},'product exact prices')
