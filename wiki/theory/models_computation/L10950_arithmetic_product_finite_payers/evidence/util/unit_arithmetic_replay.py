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
from functools import lru_cache
import json
from body_readout import raw
cert = json.load(open(D / 'unit_arithmetic_primal.json'))
names = cert['features']
weights = list(map(int, cert['weights']))
if not (len(names) == len(weights) and min(weights) >= 0):
    raise ValueError('evidence obligation failed')

def odd(n):
    if not n > 0:
        raise ValueError('evidence obligation failed')
    return n // (n & -n)

def S(n, a=3, b=1):
    return odd(a * n + b)

@lru_cache(None)
def payer(n, a=3, b=1):
    if not (n % 2 and n > 0):
        raise ValueError('evidence obligation failed')
    if n == 1:
        return 0
    v = 1
    t = S(n, a, b)
    for nm, w in zip(names, weights):
        q = raw(n, 1, tuple(nm[1]))
        if nm[0] == 'pair':
            q *= raw(t, 1, tuple(nm[2]))
        elif not nm[0] == 'base':
            raise ValueError('evidence obligation failed')
        v += w * q
    return v
src = cert['sources']
tgt = cert['targets']
if not len(src) == len(set(src)) == 65:
    raise ValueError('evidence obligation failed')
if not all((n > 1 and n % 2 and n % 3 and (t == S(n)) for n, t in zip(src, tgt))):
    raise ValueError('evidence obligation failed')
drops = [payer(n) - payer(t) for n, t in zip(src, tgt)]
if not min(drops) >= 1:
    raise ValueError('evidence obligation failed')
fresh = [n for n in range(3, 4096, 2) if n % 3 and n not in src]
bad = [{'source': n, 'target': S(n), 'drop': str(payer(n) - payer(S(n)))} for n in fresh if payer(n) <= payer(S(n))]
native = [(3, -1, [5, 7, 10]), (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]), (5, 1, [13, 33, 83, 208, 104, 52, 26]), (5, 1, [17, 43, 108, 54, 27, 68, 34])]
controls = []
for a, b, cycle in native:
    balance = 0
    failed = []
    rank_failed = []
    for n, t in zip(cycle, cycle[1:] + cycle[:1]):
        if not ((a * n + b) // 2 if n % 2 else n // 2) == t:
            raise ValueError('evidence obligation failed')
        hn = payer(odd(n), a, b)
        ht = payer(odd(t), a, b)
        balance += hn - ht
        if hn - ht < n % 2:
            failed.append([n, t])
        rn = (int(n % 3 == 0), 0 if n % 3 == 0 else hn, n)
        rt = (int(t % 3 == 0), 0 if t % 3 == 0 else ht, t)
        if rn <= rt:
            rank_failed.append([n, t])
    if not (balance == 0 and failed and rank_failed):
        raise ValueError('evidence obligation failed')
    controls.append({'a': a, 'b': b, 'cycle': cycle, 'odd_margin': sum((n % 2 for n in cycle)), 'balance': 0, 'failed_odd_payment_edges': failed, 'failed_full_tuple_edges': rank_failed})
special = []
for n in (5, 7, 41, 51978239):
    special.append({'source': n, 'target': S(n), 'positive': payer(n) > payer(S(n)), 'drop': str(payer(n) - payer(S(n)))})
n = 51978239
chain = [n]
for _ in range(8):
    if not (n % 2 and (3 * n + 1) // 2 % 2):
        raise ValueError('evidence obligation failed')
    n = (3 * n + 1) // 2
    chain.append(n)
if not n == 1332145439:
    raise ValueError('evidence obligation failed')
record = {'standing': 'exact finite payer after halt gate; universal payment is false for this fit', 'definition': 'f(1)=0; f(n)=1+sum(weights*features(n)) for odd n>1', 'terms': len(names), 'pair_terms': sum((nm[0] == 'pair' for nm in names)), 'core_rows': 65, 'minimum_integer_drop': str(min(drops)), 'fresh_rows': len(fresh), 'fresh_failures': len(bad), 'first_fresh_failure': bad[0] if bad else None, 'special_edges': special, 'eight_odd_chain': chain, 'eight_odd_chain_failed_edges': [[a, b] for a, b in zip(chain, chain[1:]) if payer(a) <= payer(b)], 'native_complete_controls': controls}
block = json.load(open(BANK / 'product_data.json'))
block_bad = []
for nu, y in zip(block['sources'], block['targets']):
    n = (18 * nu - 269) // 115
    t = (18 * y - 269) // 115
    if not (115 * n == 18 * nu - 269 and 115 * t == 18 * y - 269 and (n > 1) and n % 2 and n % 3):
        raise ValueError('evidence obligation failed')
    z = n
    for _ in range(5):
        z = S(z)
    if not z == t:
        raise ValueError('evidence obligation failed')
    drop = payer(n) - payer(t)
    if drop < 5:
        block_bad.append({'source_n': str(n), 'target_n': str(t), 'source_nu': str(nu), 'drop': str(drop)})
record['original_GE_core_rows'] = len(block['sources'])
record['original_GE_core_failed_rows'] = len(block_bad)
record['first_GE_core_failure'] = block_bad[0] if block_bad else None
json.dump(record, open(O / 'unit_arithmetic_replay.json', 'w'), indent=2)
print('PASS exact', len(names), 'term halt-gated payer on 65 original odd-unit edges')
print('fresh failed', len(bad), '/', len(fresh), 'first', None if not bad else {k: v for k, v in bad[0].items() if k != 'drop'})
print('PASS all four complete native cycle obstructions; eight-odd failed edges', len(record['eight_odd_chain_failed_edges']))
print('original GE core failed', len(block_bad), '/', len(block['sources']))

reference=json.loads((REPO/'wiki/theory/models_computation/L9496_reset_and_binary_affine_duals/evidence/assets/binary_dual.json').read_text())
if src!=[r['source'] for r in reference['edges']]:raise ValueError('same 65 unit sources')
if (len(names),sum(nm[0]=='pair' for nm in names))!=(41,13):raise ValueError('unit witness term scope')
if (len(fresh),len(bad),bad[0]['source'],bad[0]['target'])!=(1299,544,17,13):raise ValueError('fresh ordinary unit counterexample')
if len(block_bad)!=193 or block_bad[0]['source_n']!='53851':raise ValueError('original GE necessary test')
if len(record['eight_odd_chain_failed_edges'])!=4:raise ValueError('eight-odd chain failure coverage')
