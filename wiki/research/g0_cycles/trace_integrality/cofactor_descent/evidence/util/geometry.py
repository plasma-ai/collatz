"""Exact tests for positive-word boundaries. Finite geometry and arithmetic checks.

Reads the already retained cycle inputs and checks the proposed mechanisms.
Run from the repository root, under the memory wrapper.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
ROOT = next(p for p in HERE.parents if (p/"pyproject.toml").is_file())
OUT = HERE/"output"


def check(test, message):
    if not test:
        raise ArithmeticError(message)


def cycle(start, a, b):
    xs, es = [], []
    x = start
    while x not in xs:
        xs.append(x)
        n = a * x + b
        e = (n & -n).bit_length() - 1
        es.append(e)
        x = n >> e
        check(len(xs) < 10000, "cycle input did not return promptly")
    check(x == start, "input was not a cycle start")
    return xs, es


def eset(es):
    k, a = len(es), sum(es)
    s, ee = 0, []
    for i, e in enumerate(es):
        ee.append(k * s - a * i)
        s += e
    return ee


def nruns(ee):
    ss = sorted(set(ee))
    return 1 + sum(y != x + 1 for x, y in zip(ss, ss[1:]))


def decode(ee, k, a):
    ai = pow(a, -1, k)
    idx = {(-n * ai) % k: n for n in ee}
    check(len(idx) == k, "not a transversal")
    return [(idx[(i + 1) % k] - idx[i] + a) // k for i in range(k)]


def carry(es, a=3):
    s, c, k = 0, 0, len(es)
    for i, e in enumerate(es):
        c += a ** (k - 1 - i) * 2**s
        s += e
    return c


def balanced(k, a):
    return [((i + 1) * a) // k - (i * a) // k for i in range(k)]


def parents(k, a):
    return [(kk, (a * kk - sign) // k)
            for kk in range(1, k) for sign in (-1, 1)
            if (a * kk - sign) % k == 0]


out = {}

# every normalized two-run set has an invalid positive-word seam.
tested = 0
for k in range(2, 81):
    for a in range(k + 1, 2 * k):
        if gcd(k, a) != 1:
            continue
        t = a - k
        for p in range(1, k):
            r = max(p, t)
            check(r < k and r < p + t, "bad seam witness")
            for c in (1, 2, 3):
                ee = list(range(p)) + list(range(p + c * k, k + c * k))
                es = decode(ee, k, a)
                check(min(es) == 1 - c, "two-run seam formula failed")
                tested += 1
out['two_run_validity'] = {'tested': tested, 'valid': 0,
                          'small_witness': {'K': 3, 'A': 5, 'p': 1, 'c': 1,
                                            'E': [0, 4, 5], 'e': decode([0, 4, 5], 3, 5)}}

# The formal two-run modular test at every K <= 10000.
# Exact 3**K.bit_length is ceil(K log_2 3), with no floating cutoff.
pow3, cells, pairs, hits = 1, 0, 0, []
for k in range(1, 10001):
    pow3 *= 3
    a = pow3.bit_length()
    if not k < a < 2 * k or gcd(k, a) != 1:
        continue
    d = 2**a - pow3
    cells += 1
    for p in range(1, min(40, k - 1) + 1):
        pairs += 1
        n = a - p
        value = 2**n - 1
        if value >= d and value % d == 0:
            hits.append({'K': k, 'A': a, 'p': p, 'D': d,
                         'both': pow(3, n, d) == 1,
                         'valid_word': min(decode(list(range(p)) + list(range(p+k,2*k)), k, a)) >= 1})
out['two_run_order_first_test'] = {'cells': cells, 'pairs': pairs, 'hits': hits}

# actual first returns to every contiguous rank interval of parent size.
inputs = []
for label, x, a, b in [('minus5', 5, 3, -1), ('minus17', 17, 3, -1),
                     ('five13', 13, 5, 1), ('five17', 17, 5, 1),
                     ('ordinary1', 1, 3, 1)]:
    xs, es = cycle(x, a, b)
    inputs.append({'label': label, 'a': a, 'b': b, 'xs': xs, 'es': es})
for row in json.loads((ROOT / 'wiki/research/g0_cycles/trace_integrality/ordinary_cofactor/evidence/assets/least_sources.json').read_text()):
    inputs.append({'label': f"changed{row['b']}", 'a': 3, 'b': row['b'],
                   'xs': row['xs'], 'es': row['word']})
inductions = []
for row in inputs:
    xs, es, a, b = row['xs'], row['es'], row['a'], row['b']
    k, aa = len(es), sum(es)
    heights = [(max(xs) // x).bit_length() - 1 for x in xs]
    lifts = [x << h for x, h in zip(xs, heights)]
    order = sorted(range(k), key=lambda i: lifts[i])
    rank = {i: r for r, i in enumerate(order)}
    vv = [es[i] + heights[i] - heights[(i + 1) % k] for i in range(k)]
    result = {'label': row['label'], 'K': k, 'A': aa, 'a': a, 'b': b,
              'E': sorted(eset(es)), 'R': nruns(eset(es)),
              'canonical_v': vv, 'parents': []}
    if gcd(k, aa) == 1 and k > 1:
        for kk, ap in parents(k, aa):
            d, dp = 2**aa - a**k, 2**ap - a**kk
            check(gcd(d, dp) == 1, 'Farey-parent determinants not coprime')
            trials = []
            for shift in range(k):
                selected = sorted(order[(shift+j) % k] for j in range(kk))
                blocks = []
                for j, start in enumerate(selected):
                    end = selected[(j + 1) % kk]
                    length = (end - start) % k or k
                    word = [es[(start + j) % k] for j in range(length)]
                    rho = carry(word, a)
                    check(a**length * xs[start] + b*rho == 2**sum(word) * xs[end], 'induced row')
                    blocks.append({'start': start, 'end': end, 'length': length,
                                   'sum': sum(word), 'rho': rho,
                                   'literal_same_row': (a * xs[start] + b) % xs[end] == 0
                                   and ((a * xs[start] + b) // xs[end]).bit_count() == 1})
                check(sum(z['length'] for z in blocks) == k, 'induction loses phase')
                check(any(z['length'] > 1 for z in blocks), 'proper induction did not skip')
                check(not all(z['literal_same_row'] for z in blocks), 'short boundary cycle unexpectedly literal')
                trials.append({'shift': shift, 'blocks': blocks})
            result['parents'].append({'K': kk, 'A': ap, 'D': dp, 'gcd_source_D': gcd(d, dp),
                                      'trial_count': len(trials), 'first_trial': trials[0],
                                      'literal_returns': 0})
    inductions.append(result)
out['farey_first_returns'] = inductions

# reconstruct, rather than trust, the existing far control inputs.
library = json.loads((HERE / 'assets/far_sources.json').read_text())['rows']
far = []
for r in library:
    xs, es = cycle(r['m'], 3, r['b'])
    k, a, b = len(es), sum(es), r['b']
    check(max(xs) == r['M'] and k == r['K'], 'retained input mismatch')
    check(r['q'] == sum(2*x < max(xs) for x in xs), 'low-state count mismatch')
    if max(xs) < 8 * min(xs):
        continue
    hcanon = [(max(xs) // x).bit_length() - 1 for x in xs]
    zcanon = [x << h for x, h in zip(xs, hcanon)]
    order = sorted(range(k), key=lambda i: zcanon[i])
    ranks = {i: j for j, i in enumerate(order)}
    mech = all(ranks[(i + 1) % k] == (ranks[i] + a - k) % k for i in range(k))
    widths = []
    for shift in range(k):
        w = es[shift:] + es[:shift]
        pref, hh = 0, []
        for i, e in enumerate(w):
            hh.append(pref - (i*a)//k)
            pref += e
        widths.append(max(hh) - min(hh))
    s, hh, v = 0, [], balanced(k, a)
    for i, e in enumerate(es):
        hh.append(s - (i*a)//k)
        s += e
    hh = [h-min(hh) for h in hh]
    zz = [x << h for x, h in zip(xs, hh)]
    for i in range(k):
        check(3*zz[i]+b*2**hh[i] == 2**v[i]*zz[(i+1)%k], 'general band row')
    d = 2**a - 3**k
    weight_carry = sum(3**(k-1-i)*2**((i*a)//k+hh[i]) for i in range(k))
    check(b*weight_carry == d*zz[0], 'full band determinant')
    ee = eset(es)
    far.append({'b': b, 'K': k, 'A': a, 'q': r['q'], 'gcd': gcd(k,a), 'R': nruns(ee),
                'distinct_E': len(set(ee)), 'canonical_H': max(hcanon),
                'prefix_H_min_rotation': min(widths), 'prefix_H_max_rotation': max(widths),
                'mechanical': mech, 'xs': xs, 'e': es})
focus = [r for r in far if r['q'] >= 5]
out['far_first_test'] = {'count': len(far), 'noncoprime': sum(r['gcd']>1 for r in far),
                         'not_mechanical': sum(not r['mechanical'] for r in far),
                         'width_counterexamples': [r for r in far if r['prefix_H_min_rotation']>r['canonical_H']],
                         'run_range': [min(r['R'] for r in far), max(r['R'] for r in far)],
                         'run_histogram': sorted(Counter(r['R'] for r in far).items()),
                         'named_262': {'count': len(focus),
                                       'noncoprime': sum(r['gcd']>1 for r in focus),
                                       'not_mechanical': sum(not r['mechanical'] for r in focus),
                                       'width_failures': sum(r['prefix_H_min_rotation']>r['canonical_H'] for r in focus),
                                       'run_range': [min(r['R'] for r in focus), max(r['R'] for r in focus)]},
                         'rows': far}

# Test the corrected positive-word / (K,t)-semimodule correspondence.
semimodule_count = 0
for k in range(2, 10):
    for a in range(k+1, 2*k):
        if gcd(k,a) != 1:
            continue
        t = a-k
        for cuts in combinations(range(1,a), k-1):
            endpoints = (0,) + cuts + (a,)
            es = [y-x for x,y in zip(endpoints,endpoints[1:])]
            ee = eset(es)
            ee = [n-min(ee) for n in ee]
            reps = {n%k: n for n in ee}
            check(all(reps[(n+t)%k] <= n+t for n in ee), 'semimodule +t closure')
            check(max(ee) <= (k-1)*t, 'Frobenius height bound')
            check(nruns(ee) != 2, 'valid two-run word')
            semimodule_count += 1
out['semimodule_first_test'] = {'positive_words': semimodule_count, 'failure': None}

(OUT/'geometry.json').write_text(json.dumps(out, indent=2)+'\n')
print(json.dumps({key: ({k:v for k,v in value.items() if k not in ('rows','width_counterexamples')}
                             if isinstance(value,dict) else [{'label':r['label'],'K':r['K'],'A':r['A'],'R':r['R'],'parents':[(p['K'],p['A'],p['literal_returns']) for p in r['parents']]} for r in value])
                  for key,value in out.items()}, indent=2))
