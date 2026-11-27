"""First test of the distinct-small-norm sufficient selector.

Either a single ordinary pair/canonical circuit certifies, or two distinct
norms with sum below six give a raw unit-scaled strict combination.  A finite
pass is not a uniform selector theorem.  The larger held words use a subset.
"""

from fractions import Fraction as F
from itertools import combinations
from .annular_content import compositions, inspect
from .formal_quotient import data, canonical, need, strip
from .cross_block import value, controls
from .module_normal_form import pack


def test(d, ns, ls, un, triples=None):
    pool = {}
    candidates = []
    for i, j in combinations(range(len(ns)), 2):
        candidates.append(
            (ns[j] - ns[i], {'kind': 'odd_pair', 'indices': [i, j]}, {i: -1, j: 1})
        )
    for ids in combinations(range(len(ns)), 3) if triples is None else triples:
        circuit = canonical(ids, ls, un)
        candidates.append(
            (
                value(circuit, un),
                {'kind': 'canonical', 'indices': list(ids)},
                {i: c * ls[i] for i, c in circuit.items() if c},
            )
        )
    for z, label, coeff in candidates:
        if not z:
            continue
        n = strip(z)
        if n < d:
            return {'single_strict': label | {'norm': str(F(n, d))}}
        pool.setdefault(n, (z, label, coeff))
    ordered = sorted(pool)
    if len(ordered) < 2:
        return {'selector_pass': False, 'distinct_norms': len(ordered)}
    a, b = ordered[:2]
    if a + b >= 6 * d:
        return {'selector_pass': False, 'two_smallest': [str(F(a, d)), str(F(b, d))]}
    sign = -1 if a % 3 == b % 3 else 1
    need(
        a + sign * b and (a + sign * b) % 6 == 0,
        'distinct values give a nonzero multiple of six',
    )
    need(strip(a + sign * b) < d, 'raw unit combination is strict')
    za, _, ca = pool[a]
    zb, _, cb = pool[b]
    ua, ub = (abs(za) // a, abs(zb) // b)
    p = (1 if za > 0 else -1) * ub
    q = sign * (1 if zb > 0 else -1) * ua
    raw = {i: p * ca.get(i, 0) + q * cb.get(i, 0) for i in ca.keys() | cb.keys()}
    need(
        sum(raw.values()) == 0 and value(raw, ns),
        'actual integer zero-sum output is nonzero',
    )
    need(
        strip(value(raw, ns)) == strip(a + sign * b),
        'raw output realizes the claimed strict norm',
    )
    return {
        'two_values': [pool[n][1] | {'norm': str(F(n, d))} for n in (a, b)],
        'sum_of_norms': str(F(a + b, d)),
        'unit_multipliers': [str(p), str(q)],
        'integer_odd_coefficients': {str(i): str(c) for i, c in raw.items() if c},
        'raw_combination_norm': str(F(strip(a + sign * b), d)),
    }


def run():
    out = {
        'small_cycles': 0,
        'small_single_strict': 0,
        'small_two_value': 0,
        'failures': [],
    }
    for K in range(2, 10):
        for E in range(K + 1, 2 * K):
            if 2**E <= 3**K:
                continue
            for w in compositions(E, K):
                if w != min((w[i:] + w[:i] for i in range(K))):
                    continue
                rec = inspect(w)
                if rec is None:
                    continue
                ns, ls, d = (rec['numerators'], rec['heights'], rec['denominator'])
                result = test(d, ns, ls, [n * l for n, l in zip(ns, ls)])
                out['small_cycles'] += 1
                if 'single_strict' in result:
                    out['small_single_strict'] += 1
                elif 'two_values' in result:
                    out['small_two_value'] += 1
                else:
                    out['failures'].append(rec | result)
    out['held_words'] = []
    for name in ('W1', 'W2'):
        w, d, ns, ts, ls, un = data(name)
        p, q = (ls.index(1), ls.index(2))
        triples = set(combinations(range(12), 3))
        triples.update(
            (tuple(sorted((p, q, k))) for k in range(len(w)) if k not in (p, q))
        )
        result = test(d, ns, ls, un, sorted(triples))
        need(
            'two_values' in result,
            'both retained original-family refuters pass the new sufficient test',
        )
        out['held_words'].append(
            {'word': name, 'canonical_triples_tested': len(triples), 'result': result}
        )
    out['controls'] = []
    for row in controls():
        w, d, ns, ts, ls, un = pack(row['word'], row['q'], row['c'])
        result = test(d, ns, ls, un)
        need(
            result.get('selector_pass') is False,
            'integer controls fail the strict sufficient condition',
        )
        out['controls'].append(
            {'q': row['q'], 'c': row['c'], 'seed': row['seed'], 'result': result}
        )
    return out
