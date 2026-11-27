"""Exact paid renewal through consecutive equations, with graded full norms.

Run from the worktree root. Outputs are disposable reconstruction products, not acceptance records.
The source residue is computed to 2048 bits; every reported smaller exact
order is independently checked after truncating the original source there.
"""

from __future__ import annotations

import importlib
import json
import math
from fractions import Fraction as Q
from pathlib import Path
import sys
import types

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
OWNER = Path(__file__).resolve().parents[3]
pkg = types.ModuleType('prefix_profiles_full_norm')
pkg.__path__ = [str(OWNER / 'evidence/util')]
sys.modules[pkg.__name__] = pkg
a = importlib.import_module(pkg.__name__ + '.actual_numerator_norm')
n = importlib.import_module(pkg.__name__ + '.nonaffine_norms')
c, b, flint = n.c, n.b, n.flint
COUNT = 0


def check(ok, message):
    global COUNT
    COUNT += 1
    if not ok:
        raise AssertionError(message)


def graded_weights(s, L, D, p):
    w = [2**i * p ** (L - i) for i in range(L + 1)]
    return [sum(abs(v) * wi for v, wi in zip(s['B'], w))] + [
        sum(abs(s['lift'][(k - 1) * (L + 1) + i]) * w[i] for i in range(L + 1))
        for k in range(1, D + 1)
    ]


def bound(weights, bank):
    return sum(v * bank**k for k, v in enumerate(weights))


def exclusion(target, weights):
    if bound(weights, 1) >= target:
        return 0
    lo, hi = 1, 2
    while bound(weights, hi) < target:
        lo, hi = hi, 2 * hi
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if bound(weights, mid) < target:
            lo = mid
        else:
            hi = mid
    check(
        bound(weights, lo) < target <= bound(weights, lo + 1), 'exact integer exclusion'
    )
    return lo


def summarize(s, data):
    L, D, p = data['L'], data['D'], data['p']
    weights = graded_weights(s, L, D, p)
    check(sum(weights) == Q(s['W']), 'literal full norm')
    target = 2 ** s['order'] * s['content']
    check(s['order'] < 2048, 'finite exact order only')
    k = s['order'] + 1
    mod = 2**k
    alpha = (
        -data['e']
        * sum(
            v * pow(2 * pow(p, -1, mod), j, mod) for j, v in data['f'].items() if j < k
        )
        % mod
    )
    value = sum(v * pow(alpha, j, mod) for j, v in enumerate(s['primitive'])) % mod
    check(value and c.v2(value) == s['order'], 'source-limited valuation')
    out = {
        'primitive': s['primitive'],
        'order': s['order'],
        'content': s['content'],
        'weights': list(map(str, weights)),
        'rootfree': not s['positive_integer_roots'],
        'full_gain_bits_per_degree': s['gain_bits'] / D,
    }
    out['excluded'] = exclusion(target, weights) if out['rootfree'] else None
    out['lift'] = s['lift']
    out['B'] = s['B']
    return out


def stat_for(vector, data):
    den = math.lcm(*(x.denominator for x in vector))
    vi = [int(den * x) for x in vector]
    vv = flint.fmpz_mat([vi])
    check(
        not any(x for row in (vv * data['eq']).tolist() for x in row),
        'all source equations',
    )
    coeff = list(map(int, (vv * data['E']).tolist()[0]))
    if not any(coeff):
        return None
    W = sum(abs(int(x)) for x in (vv * data['extmap']).tolist()[0])
    s = n.primitive_stat(flint.fmpz_poly(coeff), Q(W), data['alpha'], 2048)
    s['lift'], s['B'] = vi, list(map(int, (vv * data['Bmap']).tolist()[0]))
    return summarize(s, data)


def choose(data):
    ss = [
        summarize(s, data)
        for s in data['certificates']
        if not s['positive_integer_roots']
    ]
    return max(ss, key=lambda s: s['excluded'], default=None)


def transport(vector, old, new):
    # old has the new L but only the preceding contact equations.
    L, D, M = new['L'], new['D'], new['M']
    fp = flint.fmpz_poly([new['f'].get(i, 0) for i in range(M + 1)])
    powers = [flint.fmpz_poly([1])]
    for _ in range(D):
        powers.append(powers[-1].mul_low(fp, M + 1))
    ell = [int(powers[k][M - i]) for k in range(1, D + 1) for i in range(L + 1)]
    residual = sum(x * y for x, y in zip(vector, ell))
    if not residual:
        return stat_for(vector, new), Q(0), Q(1)
    fiber = b.integer_kernel(old['K'] * old['E']) * old['K']
    if not fiber.nrows():
        return None, residual, None
    weighted = fiber * old['extmap']
    red, U = weighted.lll(transform=True)
    fiber = U * fiber
    vals = fiber * flint.fmpz_mat([[v] for v in ell])
    choices = [
        (Q(sum(abs(int(x)) for x in row), abs(int(vals[i, 0]))), i)
        for i, row in enumerate(red.tolist())
        if vals[i, 0]
    ]
    if not choices:
        return None, residual, None
    _, i = min(choices)
    h = [Q(int(x), int(vals[i, 0])) for x in fiber.tolist()[i]]
    check(sum(x * y for x, y in zip(h, ell)) == 1, 'unit residual')
    check(
        not any(x for x in (a.qrow(h) * flint.fmpq_mat(old['E'])).tolist()[0]),
        'zero entire image',
    )
    update = [x - residual * y for x, y in zip(vector, h)]
    after = stat_for(update, new)
    oldpoly = list((a.qrow(vector) * flint.fmpq_mat(old['E'])).tolist()[0])
    newpoly = list((a.qrow(update) * flint.fmpq_mat(new['E'])).tolist()[0])
    check(oldpoly == newpoly, 'entire evaluated polynomial preserved')
    before_W = sum(
        abs(Q(str(x)))
        for x in (a.qrow(vector) * flint.fmpq_mat(old['extmap'])).tolist()[0]
    )
    after_W = sum(
        abs(Q(str(x)))
        for x in (a.qrow(update) * flint.fmpq_mat(new['extmap'])).tolist()[0]
    )
    return after, residual, after_W / before_W


def walk(name, end=71):
    f = c.word(4096, name)
    D, M = 3, 27
    L = (M + 5) // 3
    old = a.setup(f, L, M, D)
    chosen = choose(old)
    check(chosen is not None, 'initial root-free lift')
    rows = [{'M': M, 'L': L, 'chosen': chosen, 'origin': 'initial'}]
    for M in range(28, end + 1):
        nextL = (M + 5) // 3
        vector = [Q(x) for x in chosen['lift']]
        if nextL > L:
            vector = [
                x
                for k in range(D)
                for x in vector[k * (L + 1) : (k + 1) * (L + 1)] + [Q(0)] * (nextL - L)
            ]
            old = a.setup(f, nextL, M - 1, D)
            L = nextL
        new = a.setup(f, L, M, D)
        transported, residual, cost = transport(vector, old, new)
        fresh = choose(new)
        eligible = [
            (x, source)
            for x, source in [(transported, 'transport'), (fresh, 'renewal')]
            if x is not None and x['rootfree']
        ]
        check(bool(eligible), 'root-separating candidate available')
        chosen, source = max(eligible, key=lambda pair: pair[0]['excluded'])
        row = {
            'M': M,
            'L': L,
            'origin': source,
            'residual': str(residual),
            'transport_cost': None if cost is None else str(cost),
            'transport_excluded': None
            if transported is None
            else transported['excluded'],
            'fresh_excluded': None if fresh is None else fresh['excluded'],
            'chosen': chosen,
        }
        rows.append(row)
        print(name, M, L, source, chosen['order'], chosen['excluded'], flush=True)
        old = new
    return {'family': name, 'rows': rows}


def main():
    results = []
    for name in ['tm', 'shallow']:
        results.append(walk(name))
        (HERE / 'renewal.json').write_text(
            json.dumps({'walks': results, 'checks': COUNT}, indent=1) + '\n'
        )
    print('PASS', COUNT, flush=True)


if __name__ == '__main__':
    main()
