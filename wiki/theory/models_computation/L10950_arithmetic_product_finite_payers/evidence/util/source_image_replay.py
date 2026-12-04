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
from fractions import Fraction as Q
from functools import lru_cache
import json, sys
import guarded as base
data = json.load(open(D / 'source_image_data.json'))
cert = json.load(open(D / 'source_image_exact_primal.json'))
w = list(map(int, cert['weights']))
names = cert['features']
if not (min(w) >= 0 and len(w) == len(names)):
    raise ValueError('evidence obligation failed')

@lru_cache(None)
def reader(u, s, nm):
    if not u > 0:
        raise ValueError('evidence obligation failed')
    kind = nm[0]
    channel = int(s < 0)
    if kind in ('LM', 'MM'):
        return reader(u, s, ('M' if kind == 'MM' else 'L', nm[1])) * reader(u, s, ('M', nm[2]))
    if kind == 'F1':
        ch, k = divmod(nm[1], 8196)
        if ch != channel:
            return 0
        if k == 0:
            return u.bit_length()
        if k >= 8193:
            return 1
        pair, out = divmod(k - 1, 2)
        a, b = divmod(pair, 64)
        radix = 2
        msb = False
    else:
        if not kind in ('L', 'M'):
            raise ValueError('evidence obligation failed')
        ch, k = divmod(nm[1], 2 * 729 * 729)
        out, k = divmod(k, 729 * 729)
        if ch != channel:
            return 0
        a, b = divmod(k, 729)
        radix = 3
        msb = kind == 'M'
    mm = []
    for code in (a, b):
        c = [code // radix ** k % radix for k in range(6)]
        mm.append(((c[0], c[1], c[4]), (c[2], c[3], c[5]), (0, 0, 1)))
    digits = list(map(int, bin(u)[2:]))
    if not msb:
        digits = digits[::-1]
    state = (1, 0, 1)
    for bit in digits:
        state = tuple((sum((a * b for a, b in zip(row, state))) for row in mm[bit]))
    return state[out]

@lru_cache(None)
def g(s, mu):
    if not (mu > 0 and mu % 2):
        raise ValueError('evidence obligation failed')
    z = 243 * mu + s
    h = (z & -z).bit_length() - 1
    z >>= h
    value = 0
    for nm, ww in zip(names, w):
        if nm[0] == 'base':
            v = reader(mu, s, tuple(nm[1]))
        else:
            if not nm[0] == 'pair':
                raise ValueError('evidence obligation failed')
            v = reader(mu, s, tuple(nm[1])) * reader(z, -s, tuple(nm[2]))
        value += ww * v
    return value

def event(n):
    if not (n >= 98 and n % 115 == 98 and (n % 128 in (1, 127))):
        raise ValueError('evidence obligation failed')
    s = 1 if n % 128 == 1 else -1
    m = (n - s) // 128
    a = (m & -m).bit_length() - 1
    j, r = divmod(a, 7)
    u = m >> a
    flag = int(r == 1 and (pow(243, j + 1, 64) * (u % 64) + s) % 64 == 0)
    return (s, j, r, u, flag)
drops = []
for s, t, path in zip(data['sources'], data['targets'], data['paths']):
    n = s
    for _ in range(path['return_length']):
        n = base.literal(n)
    if not (n == t and s == path['source'] and (t == path['target'])):
        raise ValueError('evidence obligation failed')
    es = event(s)
    et = event(t)
    if not (es[1] == et[1] == 0 and es[4] == et[4] == 1):
        raise ValueError('evidence obligation failed')
    drops.append(g(es[0], es[3]) - g(et[0], et[3]))
if not (min(drops) >= 1 and min(drops) == int(cert['minimum_drop'])):
    raise ValueError('evidence obligation failed')
core = json.load(open(BANK / 'product_data.json'))
rec = json.load(open(base.INPUT))[0]
ss, tt, live, _, _ = base.input_check(rec)
if not live == core['rows']:
    raise ValueError('evidence obligation failed')
base.product_check()

def rank(n):
    s, j, r, u, flag = event(n)
    return (1, g(s, 243 ** j * u), j) if flag else (0, 0, j + 1)
if not all((rank(s) > rank(t) for s, t in zip(core['sources'], core['targets']))):
    raise ValueError('evidence obligation failed')
lower = (Q(0), None)
impossible = None
for s, t in zip(core['sources'], core['targets']):
    es = event(s)
    et = event(t)
    if es[4] != 1 or et[4] != 1 or es[0] != et[0]:
        continue
    gs = g(es[0], es[3])
    gt = g(et[0], et[3])
    if gs == 0:
        if gt > 0:
            impossible = {'kind': 'zero source', 'source': s, 'target': t}
            break
    else:
        q = Q(gt, gs)
        if q > lower[0]:
            lower = (q, {'source': s, 'target': t, 'lower_bound': str(q)})
if impossible is None:
    for s, t in zip(core['sources'], core['targets']):
        es = event(s)
        et = event(t)
        if es[4] != 1 or et[4] != 1 or es[0] == et[0] or (et[1] == 0):
            continue
        gs = g(es[0], es[3])
        gt = g(et[0], et[3])
        power = et[1]
        if gt > 0 and lower[0] ** power >= Q(gs, gt):
            impossible = {'kind': 'incompatible scalar clock bounds', 'lower_edge': lower[1], 'upper_edge': {'source': s, 'target': t, 'power': power, 'upper_bound_on_power': str(Q(gs, gt))}}
            break
fresh = []
for s in (-1, 1):
    for j in range(13):
        h = 7 * (j + 1)
        mod = 2 ** (h + 6)
        r2 = s * (2 ** h - 243 ** (j + 1)) * pow(243 ** (j + 2), -1, mod) % mod
        r115 = (98 - s) * pow(256, -1, 115) % 115
        mu0 = r2 + mod * ((r115 - r2) * pow(mod, -1, 115) % 115)
        for k in range(6):
            mu = mu0 + 115 * mod * k
            mu2 = 243 ** j * ((243 * mu + s) // 2 ** h)
            a = 256 * mu + s
            b = 256 * mu2 - s
            n = a
            for _ in range(j + 1):
                n = base.literal(n)
            if not (n == b and event(a)[1] == event(b)[1] == 0 and (event(a)[4] == event(b)[4] == 1)):
                raise ValueError('evidence obligation failed')
            d = g(s, mu) - g(-s, mu2)
            fresh.append({'sign': s, 'j': j, 'progression_index': k, 'source': str(a), 'target': str(b), 'original_source_n': str((18 * a - 269) // 115), 'drop': str(d)})
bad = [p for p in fresh if int(p['drop']) <= 0]
record = {'standing': 'exact finite payer only; universal and finite-pullback tests are separate', 'terms': len(names), 'return_paths_paid': len(drops), 'minimum_integer_drop': str(min(drops)), 'max_coefficient_digits': max((len(str(ww)) for ww in w)), 'core_compressed_rank_paid': len(core['sources']), 'compressed_rank_scope': 'natural arithmetic function on these rows; no finite binary representation for g(243**j*u) is asserted', 'scalar_clock_obstruction': impossible, 'fresh_paths': len(fresh), 'fresh_positive': len(fresh) - len(bad), 'first_fresh_failure': bad[0] if bad else None}
json.dump(record, open(O / 'source_image_replay.json', 'w'), indent=2)
json.dump({'paths': fresh}, open(O / 'source_image_fresh.json', 'w'), indent=2)
print('PASS exact payer:', len(names), 'terms,', len(drops), 'return paths,', len(core['sources']), 'compressed core ranks', flush=True)
print('scalar clock obstruction', None if impossible is None else impossible['kind'], flush=True)
print('fresh paths paid', len(fresh) - len(bad), '/', len(fresh), 'first failure', None if not bad else {k: v for k, v in bad[0].items() if k != 'drop'}, flush=True)

reference=json.loads((BANK/'return_data.json').read_text())
base.require(all(data[k]==reference[k] for k in ('sources','targets','paths')),'exact complete return input')
base.require(len(names)==69 and sum(nm[0]=='pair' for nm in names)==22,'finite return witness terms')
base.require(len(drops)==117 and len(fresh)==156 and len(bad)==81,'return payer finite coverage')
base.require(int(bad[0]['source'])==541833983 and int(bad[0]['target'])==1028637953,'fresh ordinary return counterexample')
base.require(impossible is not None and impossible['kind']=='incompatible scalar clock bounds','scalar clock failure')
