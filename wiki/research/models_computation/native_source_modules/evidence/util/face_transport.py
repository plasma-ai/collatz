"""Reconstruct complete native head-face transport and its exact finite tests.

Rational primal, dual and Farkas vectors are inputs. No optimizer, numerical
locator, cached conclusion or private file enters this replay.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path

from .checks import require
from .exact_offset import native_data
from .first_odd import certificate, first_odd, system
from .full_conductor import poly_product
from .wide_contact import integer_bill

BASE = Path(__file__).resolve().parents[1] / 'assets'
SOURCE = 14038596381612258492094717403681371
DOMAIN = [(SOURCE, 98, 57), (SOURCE, 126, 71), (SOURCE, 126, 79),
          (63728127, 198, 107), (63728127, 254, 142)]
PAIRS = [(0, 1), (0, 2), (1, 2), (3, 4)]
FACES = [(0, 1), (0, 2), (3, 4)]


def ck(ok: bool, message: str) -> None:
    """Keep every predicate active under optimized Python."""
    require(message, ok)


def dot(a: list[F], b: list[F]) -> F:
    """A dimension-checked rational scalar product."""
    ck(len(a) == len(b), 'complete scalar-product coordinates')
    return sum((x * y for x, y in zip(a, b)), F(0))


def pay(row: dict, a: list[F]) -> dict:
    """Restore every low coefficient and the entire primitive source pair."""
    n, m, D = row['source'], row['M'], row['D']
    ck(len(a) == D + 1 and sum(a) == 1, 'full normalized chronological head')
    for i in range(row['b']):
        ck(dot(a, row['g'][i + 1:i + D + 2]) == 0, 'every native high coefficient')
    aa = a[::-1]
    A = [v / 2**j for j, v in enumerate(aa)]
    pp = [sum((aa[j] * row['g'][i-j] for j in range(i + 1)), F(0))
          for i in range(D + 1)]
    P = [v / 2**i for i, v in enumerate(pp)]
    whole = poly_product(A, row['data']['f'])
    ck(whole[:D + 1] == P and all(v == 0 for v in whole[D + 1:m]),
       'entire rational contact through the declared cut')
    value = n + sum(pp)
    weight = n * sum(map(abs, a)) + sum(map(abs, pp))
    ck(value > 0, 'useful value at the unchanged positive ordinary original')
    bill = integer_bill(n, A, P)
    ck(F(bill['paid_to_value']) == weight / value,
       'least clearing and complete original affine content')
    ck(F(bill['paid_to_divisor']) == weight / value * abs(int(bill['value_odd'])),
       'primitive odd endpoint is fully paid')
    fo = first_odd(row['data'], D)
    ck(fo is not None, 'all retained high windows contain an actual odd input')
    t = [2**i * y for i, y in enumerate(row['data']['y'])]
    ck(weight / value - 1 >= 2*n*fo['alpha'] / (t[m]*(t[m]-n)),
       'complete finite first-odd lower remains satisfied')
    return {'head_norm': str(sum(map(abs, a))), 'full_price': str(weight/value),
            'first_odd_height': fo['height'], 'primitive': bill}


def original_rows() -> list[dict]:
    """Recheck five complete optimality inputs in chronological coordinates."""
    records = json.loads((BASE / 'joint_contacts.json').read_text())
    for name in ('63728127_198_107', '63728127_254_142'):
        r = json.loads((BASE / 'first_odd_contacts' / (name + '.json')).read_text())
        records.append(dict(source=r['source'], M=r['m'], D=r['degree'], **r['head_only']))
    ck([(int(r['source']), r['M'], r['D']) for r in records] == DOMAIN,
       'complete five-source-cut certificate domain')
    for r in records:
        r['source'] = int(r['source'])
        r['b'] = r['M'] - r['D'] - 1
        r['data'] = native_data(r['source'], 3, 1, r['M'])
        ck(len(set(r['data']['x'])) == len(r['data']['x']),
           'every retained native prefix is nonrepeating')
        L, H = system(r['data'], r['D'])
        L = L[:r['D'] + 1]
        H[-1] = [F(1)] * (r['D'] + 1)
        a, sigma, mult = (list(map(F, r[k])) for k in ('weighted_head', 'dual', 'multipliers'))
        r['q'], _ = certificate(L, H, a, sigma, mult)
        r['a'], r['sigma'] = a[::-1], sigma[::-1]
        r['g'] = [2**i * v for i, v in enumerate(r['data']['f'])]
        r['mu'] = [v / max(r['g'][i + 1:i + r['D'] + 2])
                   for i, v in enumerate(mult[:-1])]
        for s in range(1, r['D'] + 2):
            ck(r['q'] + dot(r['mu'], r['g'][s:s + r['b']]) == r['sigma'][s-1],
               'complete chronological dual with actual row scales')
        r['paid'] = pay(r, r['a'])
    return records


def transport(old: dict, new: dict) -> dict:
    """Pay column rewards, old-face departure and every removed boundary row."""
    ck(old['source'] == new['source'] and old['D'] <= new['D'],
       'unchanged original and nested window-start sets')
    d, dn, b, bn = old['D'] + 1, new['D'] + 1, old['b'], new['b']
    common = min(b, bn)
    alpha, z = new['a'][:d], new['a'][d:]
    u = [x-y for x, y in zip(alpha, old['a'])]
    ck(sum(u) + sum(z) == 0, 'new head keeps the exact source normalization')
    eta = [old['q'] + dot(old['mu'][:common], new['g'][s:s + common])
           for s in range(d + 1, dn + 1)]
    psi = [abs(x)-abs(y)-sig*(x-y)
           for x, y, sig in zip(alpha, old['a'], old['sigma'])]
    ck(all(v >= 0 for v in psi), 'entire old-face departure is nonnegative')
    dropped = sum((old['mu'][i] * dot(alpha, old['g'][i + 1:i + d + 1])
                   for i in range(common, b)), F(0))
    fresh = sum((abs(x)-e*x for x, e in zip(z, eta)), F(0))
    ck(new['q'] - old['q'] == fresh + sum(psi) + dropped,
       'complete exact price-update identity')
    residual = [dot(old['a'], new['g'][i + 1:i + d + 1]) for i in range(b, bn)]
    for i, e in zip(range(b, bn), residual):
        ck(e + dot(u, new['g'][i + 1:i + d + 1])
           + dot(z, new['g'][i + d + 1:i + dn + 1]) == 0,
           'every newly imposed boundary row is satisfied')
    return {'source': old['source'], 'before': [old['M'], old['D']],
            'after': [new['M'], new['D']], 'difference': str(new['q']-old['q']),
            'new_columns': str(fresh), 'departure': str(sum(psi)),
            'removed_rows': str(dropped), 'boundary': list(map(str, residual))}


def columns(new: dict) -> list[list[F]]:
    """Regenerate the whole new contact matrix and its sum row."""
    b, d, g = new['b'], new['D'] + 1, new['g']
    scale = [max(g[i + 1:i + d + 1]) for i in range(b)]
    return [[g[i+s]/scale[i] for i in range(b)] + [F(1)] for s in range(1, d+1)]


def check_domain(rec: dict, old: dict, new: dict) -> None:
    """Bind a new vector to the exact old certificate and new source/cut."""
    ck(int(rec['source']) == old['source'] == new['source']
       and rec['before'] == [old['M'], old['D']]
       and rec['after'] == [new['M'], new['D']], 'exact retained transition domain')


def face_test(rec: dict, old: dict, new: dict) -> dict:
    """Check infeasibility or the full minimum in the specified old dual face."""
    check_domain(rec, old, new)
    d = old['D'] + 1
    cols = columns(new)
    rays = []
    for j, col in enumerate(cols):
        if j >= d:
            signs = [-1, 1]
        else:
            signs = [int(old['sigma'][j])] if abs(old['sigma'][j]) == 1 else []
        rays.extend([[s*v for v in col] for s in signs])
    if rec['status'] == 'infeasible':
        y = list(map(F, rec['farkas']))
        ck(y[-1] == -1 and all(dot(r, y) >= 0 for r in rays),
           'exact Farkas contradiction for every allowed face column')
        return {'status': 'infeasible'}
    ck(rec['status'] == 'feasible', 'declared face-witness kind')
    a, y = list(map(F, rec['head'])), list(map(F, rec['dual']))
    price = pay(new, a)
    ck(all(abs(v) == sig*v for v, sig in zip(a[:d], old['sigma'])),
       'entire old part remains in the specified dual face')
    q = sum(map(abs, a))
    ck(y[-1] == q and all(dot(r, y) <= 1 for r in rays),
       'exact dual proves the full restricted-face minimum')
    ck(q == F(731411224710212344472521, 712894608414184046453705),
       'declared wider-degree face repair minimum')
    ck(q > new['q'], 'face repair costs strictly more than the full optimum')
    return {'status': 'minimum', 'q': str(q), 'paid': price}


def departure_test(rec: dict, old: dict, new: dict) -> dict:
    """Certify the minimum of the entire old-face departure seminorm."""
    check_domain(rec, old, new)
    a, y = list(map(F, rec['head'])), list(map(F, rec['dual']))
    d, cols = old['D'] + 1, columns(new)
    price = pay(new, a)
    value = sum((abs(v)-sig*v for v, sig in zip(a[:d], old['sigma'])), F(0))
    for j, col in enumerate(cols):
        for sign in (-1, 1):
            cost = 1-sign*old['sigma'][j] if j < d else F(0)
            ck(sign*dot(col, y) <= cost, 'full departure dual inequality')
    ck(y[-1] == value, 'exact attained complete departure minimum')
    return {'minimum': str(value), 'norm': str(sum(map(abs, a))), 'paid': price}


def adaptive_test(rec: dict, old: dict, new: dict) -> dict:
    """Refute a common optimal old subgradient for the two retained heads."""
    check_domain(rec, old, new)
    d, b = old['D'] + 1, old['b']
    fixed = {}
    for j, v in enumerate(old['a']):
        if v:
            fixed[j] = F(1 if v > 0 else -1)
    if rec['status'] == 'opposite_support':
        j = rec['index']
        ck(0 <= j < d and old['a'][j]*new['a'][j] < 0,
           'opposite nonzero signs cannot share any old optimal subgradient')
        return {'status': 'opposite_support', 'index': j}
    ck(rec['status'] == 'farkas', 'exact adaptive dual witness kind')
    for j, v in enumerate(new['a'][:d]):
        if v:
            sig = F(1 if v > 0 else -1)
            ck(j not in fixed or fixed[j] == sig, 'adaptive prescribed signs agree')
            fixed[j] = sig
    cols = columns(old)
    equations = [([F(0)]*b + [F(1)], old['q'])]
    equations += [(cols[j], v) for j, v in fixed.items()]
    rays = []
    for col in cols:
        rays.extend([[*col, F(1)], [-v for v in col] + [F(1)]])
    for row, rhs in equations:
        rays.extend([[*row, rhs], [-v for v in row] + [-rhs]])
    total = [F(0)]*(b + 2)
    for i, text in rec['witness']:
        v = F(text)
        ck(0 <= i < len(rays) and v > 0, 'exact positive Farkas weight')
        total = [x + v*z for x, z in zip(total, rays[i])]
    ck(total == [F(0)]*(b + 1) + [F(-1)],
       'exact contradiction for every old optimal dual supporting the new head')
    return {'status': 'farkas', 'terms': len(rec['witness'])}


def run() -> dict:
    """Replay four updates, three face decisions and three departure minima."""
    rows = original_rows()
    changes = [transport(rows[i], rows[j]) for i, j in PAIRS]
    ck(F(changes[0]['new_columns']) == 1-rows[0]['q']
       and F(changes[0]['departure']) == rows[1]['q']-1,
       'first narrower update spends its whole surviving excess on departure')
    ck(F(57, 100) < F(changes[3]['difference']) < F(58, 100)
       and F(104, 100) < F(changes[3]['departure']) < F(105, 100),
       'source 63728127 increase includes its unavoidable face-change payment')
    assets = json.loads((BASE / 'face_transport.json').read_text())
    ck(len(assets['faces']) == len(assets['departures']) == len(assets['adaptive']) == len(FACES),
       'complete three-transition face and departure domains')
    faces = [face_test(rec, rows[i], rows[j])
             for rec, (i, j) in zip(assets['faces'], FACES)]
    departures = [departure_test(rec, rows[i], rows[j])
                  for rec, (i, j) in zip(assets['departures'], FACES)]
    adaptive = [adaptive_test(rec, rows[i], rows[j])
                for rec, (i, j) in zip(assets['adaptive'], FACES)]
    ck([r['status'] for r in faces] == ['infeasible', 'minimum', 'infeasible'],
       'both failures and the wider repaired face are retained')
    ck(F(departures[0]['minimum']) == rows[1]['q']-1
       and F(departures[1]['minimum']) == 0,
       'exact departure floor and its degree-sensitive disappearance')
    ck(F(455, 1000) < F(departures[2]['minimum']) < F(456, 1000)
       and F(409, 100) < F(departures[2]['norm']) < F(410, 100),
       'departure-only minimization retains its worse complete head norm')
    print('Face transport: five native optima, four updates, two Farkas failures, '
          'one wider repair, three departure minima and three adaptive tests.', flush=True)
    return {'changes': changes, 'faces': faces, 'departures': departures,
            'adaptive': adaptive, 'original_prices': [r['paid'] for r in rows]}
