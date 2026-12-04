"""Solver-free integer replay of the attack's finite certificates.

Run from the repository root. This is an author replay, not independent review.
It reconstructs scalar features and every actual row, without discovery imports.
"""
from pathlib import Path
from functools import lru_cache
from fractions import Fraction
from collections import Counter
import json, math
D = Path(__file__).resolve().parents[1] / 'assets'
ROOT = Path(__file__).resolve().parents[6]

def S(n):
    a = 3 * n + 1
    return a // (a & -a)

def v(n, p):
    if n == 0:
        return 0
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k

def digits(n, b):
    out = []
    while n:
        n, r = divmod(n, b)
        out.append(str(r))
    return ''.join(out)

def tuple_tree(x):
    return tuple((tuple_tree(z) for z in x)) if isinstance(x, list) else x

@lru_cache(None)
def small(n, nm):
    if n == 1:
        return 0
    kind = nm[0]
    if kind == 'constant':
        return 1
    if kind == 'length':
        return n.bit_length() + 1
    if kind == 'complement':
        return n.bit_length() + 1 - small(n, nm[1:])
    if kind == 'length3':
        return len(digits(n, 3))
    if kind == 'val':
        return v(nm[2] * n + nm[3], nm[1])
    if kind == 'count':
        word = digits(n, nm[1])
        p = nm[2]
        return sum((word[i:i + len(p)] == p for i in range(len(word) - len(p) + 1)))
    raise ValueError(nm)

@lru_cache(None)
def raw(n, nm):
    if n == 1:
        return 0
    if nm[0] in ('LM', 'MM'):
        return raw(n, ('M' if nm[0] == 'MM' else 'L', nm[1])) * raw(n, ('M', nm[2]))
    if nm[0] == 'F1':
        channel, k = divmod(nm[1], 8196)
        if not channel == 0:
            raise ValueError('Exact obligation failed: channel == 0')
        if k == 0:
            return n.bit_length()
        if k >= 8193:
            return 1
        pair, out = divmod(k - 1, 2)
        c0, c1 = divmod(pair, 64)
        radix = 2
        msb = False
    else:
        channel, k = divmod(nm[1], 2 * 729 * 729)
        if not channel == 0:
            raise ValueError('Exact obligation failed: channel == 0')
        out, pair = divmod(k, 729 * 729)
        c0, c1 = divmod(pair, 729)
        radix = 3
        msb = nm[0] == 'M'
    maps = [tuple((code // radix ** i % radix for i in range(6))) for code in (c0, c1)]
    word = digits(n, 2)
    if msb:
        word = word[::-1]
    x, y = (1, 0)
    for b in word:
        a, bb, c, d, e, f = maps[int(b)]
        x, y = (a * x + bb * y + e, c * x + d * y + f)
    return (x, y)[out]

def literal_rows(rows):
    original = json.loads((ROOT / 'wiki/theory/models_computation/L9501_gated_reader_cone_obstructions/evidence/assets/branching_cores.json').read_text())[0]
    removed = {int(i) for st in original['stages'] for i in st}
    ge = []
    units = []
    for r in rows:
        n, y, k = (r['source'], r['target'], r['margin'])
        if not (n > 1 and n % 2 and n % 3 and (y >= 1) and (k > 0)):
            raise ValueError('Exact obligation failed: n > 1 and n % 2 and n % 3 and (y >= 1) and (k > 0)')
        x = n
        for _ in range(k):
            if not (x > 1 and x % 2 and x % 3):
                raise ValueError('Exact obligation failed: x > 1 and x % 2 and x % 3')
            x = S(x)
        if not x == y:
            raise ValueError('Exact obligation failed: x == y')
        if r['kind'] == 'GE331':
            i = r['index']
            ge.append(i)
            nu = original['sources'][i]
            if not (i not in removed and 18 * nu - 269 == 115 * n):
                raise ValueError('Exact obligation failed: i not in removed and 18 * nu - 269 == 115 * n')
            if not (nu >= 98 and nu % 115 == 98 and (nu % 128 in (1, 127))):
                raise ValueError('Exact obligation failed: nu >= 98 and nu % 115 == 98 and (nu % 128 in (1, 127))')
            z = n
            tape = ''
            for _ in range(7):
                if not z > 1:
                    raise ValueError('Exact obligation failed: z > 1')
                tape += str(z % 2)
                z = (3 * z + 1) // 2 if z % 2 else z // 2
            if not (tape in ('1101110', '1110110') and z == y and (k == 5)):
                raise ValueError("Exact obligation failed: tape in ('1101110', '1110110') and z == y and (k == 5)")
        if r['kind'] == 'unit65':
            units.append(n)
        if r['kind'] == 'swap':
            j, R = (r['j'], r['r'])
            q = 3 ** j
            psi = pow(2, -R - 1, q)
            if psi % 2 == 0:
                psi += q
            theta = (2 ** (R + 1) * psi - 1) // q
            a = 2 ** j * theta - 1
            b = 2 ** R * psi - 1
            steps = j
            if a % 3 == 0:
                a = S(a)
                steps -= 1
            if not (a, b, steps) == (n, y, k):
                raise ValueError('Exact obligation failed: (a, b, steps) == (n, y, k)')
    if not (set(ge) == set(range(339)) - removed and len(ge) == 331):
        raise ValueError('Exact obligation failed: set(ge) == set(range(339)) - removed and len(ge) == 331')
    expected = [e['source'] for e in json.loads((ROOT / 'wiki/theory/models_computation/L9496_reset_and_binary_affine_duals/evidence/assets/binary_dual.json').read_text())['edges']]
    if not (units == expected and len(units) == 65):
        raise ValueError('Exact obligation failed: units == expected and len(units) == 65')

def check_small(path):
    data = json.loads(path.read_text())
    rows = data['rows']
    names = [tuple_tree(nm) for nm in data['features']]
    literal_rows(rows)

    def value(n, nm):
        if nm[0] == 'base':
            return small(n, nm[1])
        if nm[0] == 'pair':
            return small(n, nm[1]) * small(S(n), nm[2])
        return small(n, nm)
    for label in ('swap', 'GE_units', 'joint'):
        if label not in data:
            continue
        entry = data[label]
        ids = entry['row_indices']
        if entry.get('dual'):
            dual = entry['dual']
            ep = Counter()
            mass = 0
            for local, w in zip(dual['support'], map(int, dual['weights'])):
                if not w >= 0:
                    raise ValueError('Exact obligation failed: w >= 0')
                r = rows[ids[local]]
                ep[r['source']] += w
                ep[r['target']] -= w
                mass += w * r['margin']
            if not mass > 0:
                raise ValueError('Exact obligation failed: mass > 0')
            prices = [sum((w * value(n, nm) for n, w in ep.items() if w)) for nm in names]
            if not (max(prices) <= 0 and str(max(prices)) == dual['maximum_price']):
                raise ValueError("Exact obligation failed: max(prices) <= 0 and str(max(prices)) == dual['maximum_price']")
            if not sum((p == 0 for p in prices)) == dual['zero_prices']:
                raise ValueError("Exact obligation failed: sum((p == 0 for p in prices)) == dual['zero_prices']")
            print(path.name, label, 'EXACT DUAL', len(names), 'columns', flush=True)
        if entry.get('primal'):
            primal = entry['primal']
            pairs = list(zip(primal['support'], map(int, primal['weights'])))
            if not all((w >= 0 for _, w in pairs)):
                raise ValueError('Exact obligation failed: all((w >= 0 for _, w in pairs))')
            drops = [sum((w * (value(rows[i]['source'], names[j]) - value(rows[i]['target'], names[j])) for j, w in pairs)) for i in ids]
            if not min(drops) > 0:
                raise ValueError('Exact obligation failed: min(drops) > 0')
            ratio = min((Fraction(drop, rows[i]['margin']) for i, drop in zip(ids, drops)))
            if not str(ratio) == primal['minimum_margin_ratio']:
                raise ValueError("Exact obligation failed: str(ratio) == primal['minimum_margin_ratio']")
            print(path.name, label, 'EXACT PRIMAL', len(pairs), 'terms', flush=True)

def check_branching(path):
    data = json.loads(path.read_text())
    if 'primal' not in data:
        return
    literal_rows(data['rows'])
    pool = [tuple(nm) for nm in data['pool']]
    primal = data['primal']
    pairs = list(zip(primal['features'], map(int, primal['weights'])))

    @lru_cache(None)
    def value(n):
        return sum((w * raw(n, pool[nm[0]]) * (1 if len(nm) == 1 else raw(S(n), pool[nm[1]])) for nm, w in pairs))
    if not all((w >= 0 for _, w in pairs)):
        raise ValueError('Exact obligation failed: all((w >= 0 for _, w in pairs))')
    drops = [value(r['source']) - value(r['target']) for r in data['rows']]
    if not min(drops) > 0:
        raise ValueError('Exact obligation failed: min(drops) > 0')
    ratio = min((Fraction(d, r['margin']) for d, r in zip(drops, data['rows'])))
    if not str(ratio) == primal['minimum_margin_ratio']:
        raise ValueError("Exact obligation failed: str(ratio) == primal['minimum_margin_ratio']")
    print(path.name, 'EXACT PRIMAL', len(pairs), 'terms', len(drops), 'literal rows', flush=True)

def main():
    for name in ('two_radix.json', 'coupled_binary.json', 'coupled_two_radix.json'):
        check_small(D / name)
    small.cache_clear()
    for name in ('branching_GE_units.json',):
        if (D / name).exists():
            check_branching(D / name)
if __name__ == '__main__':
    main()
