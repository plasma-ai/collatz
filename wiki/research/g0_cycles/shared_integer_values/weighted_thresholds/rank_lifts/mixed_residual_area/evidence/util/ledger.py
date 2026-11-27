"""Exact first tests for the full rank-prefix forcing descent.

Reconstructs all sources from literal rows; no cached results are read.
"""

from fractions import Fraction as F
import importlib.util
from pathlib import Path

ROW_PATH = Path(__file__).resolve().parents[3] / 'evidence/util/arithmetic.py'
SPEC = importlib.util.spec_from_file_location('rows', ROW_PATH)
ROWS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ROWS)


def need(test, message):
    if not test:
        raise ValueError(message)


def rho(x, d):
    x = F(x)
    return x.numerator * pow(x.denominator, -1, d) % d if d > 1 else 0


def prefix(v, order):
    result = [0] * len(v)
    total = 0
    for i, x in zip(order, v):
        total += x
        result[i] = total
    return result


def source(name, word, m=3, c=1, lower=3):
    num, q = ROWS.reduced(*ROWS.cycle(word, m, c))
    need(min(num) > 0 and len(set(num)) == len(num), 'positive distinct source')
    order = sorted(range(len(num)), key=num.__getitem__)
    y = [F(x, q) for x in num]
    need(ROWS.apply_A(word, y, m) == [c] * len(y), 'literal source rows')
    h0 = [0] * len(y)
    for j, i in enumerate(order):
        h0[i] = lower + 2*j
    a = [(y[order[0]]-lower)/2]
    a += [(y[j]-y[i])/2-1 for i, j in zip(order, order[1:])]
    B = lambda v: ROWS.apply_A(word, prefix(v, order), m)
    u = [F(c-x, 2) for x in ROWS.apply_A(word, h0, m)]
    need(B(a) == u and all(x.denominator == 1 for x in u), 'full incidence')
    ledgers = []
    d = 1
    while d <= max(1, max(a)):
        r = [rho(x, d) for x in a]
        b = [(x-t)/d for x, t in zip(a, r)]
        s = prefix(b, order)
        f = B(b)
        h = [x+2*t for x, t in zip(h0, prefix(r, order))]
        need(h == ROWS.direct_lift(num, q, order, 2*d, lower), 'same minimal profile')
        need(f == [(x-t)/d for x, t in zip(u, B(r))], 'forcing identity')
        need(all(x.denominator == 1 for x in f), 'integral forcing even at q>1')
        k = [(x-c)/(2*d) for x in ROWS.apply_A(word, h, m)]
        need(f == [-x for x in k], 'forcing ledger equals negative prior residual')
        passes = ROWS.certificate(num, q, 2*d, lower) is None
        need(passes == all(x >= 0 for x in b), 'exact rank cone')
        paths = []
        # Source-selected residues make both orders meaningful even when A5 is
        # singular modulo 3; no uniqueness is claimed in that case.
        for primes in ((2, 3), (3, 2)):
            bp, fp, digits, forces = b, f, [], []
            for p in primes:
                t = [rho(x, p) for x in bp]
                bp = [(x-z)/p for x, z in zip(bp, t)]
                fp = [(x-z)/p for x, z in zip(fp, B(t))]
                need(fp == B(bp), 'full vector carry update')
                need(all(x.denominator == 1 for x in fp), 'integer next forcing')
                digits.append(t)
                forces.append(fp)
            paths.append({'primes': primes, 'digits': digits, 'forces': forces,
                          'remaining': bp})
        need(paths[0]['remaining'] == paths[1]['remaining'], 'both orders commute')
        need(paths[0]['forces'][-1] == paths[1]['forces'][-1], 'full forcing commutes')
        ledgers.append({'d': d, 'r': r, 'b': b, 's': s, 'f': f,
                        'survives': passes, 'signs': sorted(set((x>0)-(x<0) for x in f)),
                        'max_forcing': max(abs(x) for x in f), 'paths': paths})
        d *= 2
    last = ledgers[-1]
    terminal = None
    if q == 1 and min(a) >= 0:
        need(all(x in (0, 1) for x in last['b']), 'terminal binary threshold coefficients')
        terminal = {'d': last['d'], 'support': sum(last['b']), 'n': last['b'],
                    's': last['s'], 'f': last['f'], 'max_forcing': last['max_forcing']}
    return {'name': name, 'word': word, 'm': m, 'c': c, 'q': q, 'order': order,
            'y': y, 'a': a, 'u': u, 'ledger': ledgers, 'terminal': terminal}


def main():
    controls = [('trivial',3,1,1,1,1), ('minus5',3,-1,5,2,3),
                ('minus17',3,-1,17,7,3), ('five13',5,1,13,3,3),
                ('five17',5,1,17,3,3), ('offset5_19',3,5,19,3,3),
                ('offset5_187',3,5,187,17,3), ('offset59',3,59,217,6,3)]
    results = []
    for name, m, c, seed, K, lower in controls:
        word, values = ROWS.ordinary(seed, K, m, c)
        need(values[-1] == seed, 'control closure')
        results.append(source(name, word, m, c, lower))
        if c > 1:
            results.append(source('unit_'+name, word))
    for seed, K in ((573,29), (903,29), (3073,29), (2043,46), (899,29)):
        word, _ = ROWS.ordinary(seed, K)
        results.append(source(f'unit_prefix_{seed}', word))
    results.append(source('unit_11114', [1,1,1,1,4]))
    need(len(results) == 17, 'seventeen reconstructed sources')
    need(sum(len(r['ledger']) for r in results) == 94, 'ninety-four dyadic states')
    return results
