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
from event_model import event, body
import guarded as base
rec = json.load(open(base.INPUT))[0]
ss, tt, live, _, _ = base.input_check(rec)
base.product_check()
original = {ss[i] for i in live}
data = json.load(open(D / 'return_data.json'))
cert = json.load(open(D / 'return_simplex_result.json'))['dual']
if not cert:
    raise ValueError('evidence obligation failed')
if not data['rows'] == cert['rows'] == list(range(117)):
    raise ValueError('evidence obligation failed')
w = list(map(int, cert['weights']))
if not (min(w) >= 0 and max(w) > 0):
    raise ValueError('evidence obligation failed')
for i, p in enumerate(data['paths']):
    s = p['source']
    t = p['target']
    length = p['return_length']
    if not (s == data['sources'][i] and t == data['targets'][i] and (length >= 1)):
        raise ValueError('evidence obligation failed')
    if i < 99:
        if not s in original:
            raise ValueError('evidence obligation failed')
    if not (event(s)[1] == 0 and event(s)[4] == 1):
        raise ValueError('evidence obligation failed')
    n = s
    for k in range(length):
        if k:
            if not (event(n)[1] == length - k and event(n)[4] == 1):
                raise ValueError('evidence obligation failed')
        n = base.literal(n)
    if not (n == t and event(t)[1] == 0 and (event(t)[4] == 1)):
        raise ValueError('evidence obligation failed')
    if not s % 128 != t % 128:
        raise ValueError('evidence obligation failed')
prices = []
for nm in data['pool']:
    nm = tuple(nm)
    z = sum((ww * (body(s, nm) - body(t, nm)) for s, t, ww in zip(data['sources'], data['targets'], w)))
    if not z <= 0:
        raise ValueError(('positive price', nm, z))
    prices.append(z)
record = {'standing': 'exact finite boundary-bank separator; arbitrary clocks with these boundary bodies are excluded', 'paths': 117, 'original_core_paths': 99, 'additional_whole_paths': 18, 'support': sum((v > 0 for v in w)), 'support_from_original_core': sum((v > 0 for v in w[:99])), 'body_pool': len(prices), 'strict_body_prices': sum((z < 0 for z in prices)), 'zero_body_prices': sum((z == 0 for z in prices)), 'max_weight_digits': max((len(str(v)) for v in w))}
json.dump(record, open(O / 'return_replay.json', 'w'), indent=2)
print('PASS', record)

base.require((record['support'],record['support_from_original_core'],record['body_pool'])==(80,67,528),'boundary scope')
base.require((record['strict_body_prices'],record['zero_body_prices'])==(345,183),'boundary exact prices')
