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
from event_model import value, event
meta = json.load(open(D / 'event_data.json'))
cert = json.load(open(D / 'event_simplex_result.json'))['dual']
if not cert is not None:
    raise ValueError('evidence obligation failed')
rec = json.load(open(base.INPUT))[0]
ss, tt, live, _, _ = base.input_check(rec)
if not meta['rows'] == live == cert['rows']:
    raise ValueError('evidence obligation failed')
src = [ss[i] for i in live]
tgt = [tt[i] for i in live]
if not (src == meta['sources'] and tgt == meta['targets']):
    raise ValueError('evidence obligation failed')
product = base.product_check()
w = [int(v) for v in cert['weights']]
if not (len(w) == len(src) and min(w) >= 0 and (max(w) > 0)):
    raise ValueError('evidence obligation failed')
prices = []
for nm in meta['features']:
    z = sum((ww * (value(s, nm) - value(t, nm)) for s, t, ww in zip(src, tgt, w)))
    if not z <= 0:
        raise ValueError(('positive separator price', nm, z))
    prices.append(z)

def dfa(m):
    """Canonical LSB pass: zero phase mod112, then six low odd-part bits."""
    a = 0
    j = 0
    low = 0
    place = 1
    body = False
    while m:
        bit = m & 1
        m //= 2
        if not body:
            if not bit:
                a = (a + 1) % 112
                if a % 7 == 0:
                    j += 1
                continue
            body = True
        if place < 64:
            low += place * bit
            place *= 2
    if not body:
        raise ValueError('evidence obligation failed')
    return (a // 7, a % 7, low, j)
tests = 0
for s in (-1, 1):
    for j in range(49):
        for r in range(7):
            a = 7 * j + r
            u0 = (98 - s) * pow(128 * pow(2, a, 115), -1, 115) % 115
            u = u0 if u0 % 2 else u0 + 115
            if u == 0:
                u += 230
            n = 128 * 2 ** a * u + s
            ee = event(n)
            jm, rr, lo, delay = dfa((n - s) // 128)
            flag = int(rr == 1 and (243 * pow(243, jm, 64) * lo + s) % 64 == 0)
            if not (ee[1], ee[2], ee[4]) == (delay, rr, flag):
                raise ValueError('evidence obligation failed')
            nn = n
            for _ in range(j):
                ns = 1 if nn % 128 == 1 else -1
                if not ns == s:
                    raise ValueError('evidence obligation failed')
                nn = (243 * nn - 115 * ns) // 128
                if not (nn % 115 == 98 and nn % 128 in (1, 127)):
                    raise ValueError('evidence obligation failed')
            image = (243 * nn - 115 * s) // 128
            if not (image % 128 in (1, 127)) == bool(flag):
                raise ValueError('evidence obligation failed')
            tests += 1
record = {'standing': 'exact finite-bank separator, author replay', 'rows': len(src), 'columns': len(prices), 'support': sum((v > 0 for v in w)), 'strict_columns': sum((v < 0 for v in prices)), 'zero_columns': sum((v == 0 for v in prices)), 'max_weight_digits': max((len(str(v)) for v in w)), 'complete_product': product, 'dfa_literal_event_tests': tests}
json.dump(record, open(O / 'event_replay.json', 'w'), indent=2)
print('PASS', {k: v for k, v in record.items() if k != 'complete_product'})

base.require(record['columns']==4084 and record['support']==141,'event scope and support')
base.require((record['strict_columns'],record['zero_columns'],tests)==(3986,98,686),'event exact coverage')
