from . import mixed_insertions
'Full-divisor and cost replay for the signed J/K insertion first test.'
from pathlib import Path
from fractions import Fraction as F
from math import prod
import json
from .insertion_checks import general_certificate, core
from .insertion_arcs import data, phases, native

def main():
    rows = mixed_insertions.main()
    results = []
    for row in rows:
        v = row['witness']
        if v is None:
            continue
        w = list(map(int, row['source']))
        i = v['start'][0]
        w = w[i:] + w[:i]
        xs = phases(w, row['d'])
        n = v['source_letters'] // len(w)
        slots = [(c, list(map(int, u))) for c, u in v['insertions']]
        cert = general_certificate(w, row['d'], n, slots)
        if not (cert['word'] == v['word'] and cert['start'] == str(v['start'][1])):
            raise AssertionError("cert['word'] == v['word'] and cert['start'] == str(v['start'][1])")
        blocks = [data(u) for _, u in slots]
        source = w * n
        terms = []
        for j, (c, u) in enumerate(slots):
            a, s, q = blocks[j]
            H = (q - a) * xs[c % len(w)] - row['d'] * s
            kap = prod((t[2] for t in blocks[:j])) * prod((t[0] for t in blocks[j + 1:])) * 2 ** c * 3 ** sum(source[c:])
            terms.append(dict(c=c, word=''.join(map(str, u)), H=int(H), coefficient=kap, term=int(H) * kap))
        cyc = v['phases']
        cut = cyc.index(min(cyc))
        rotated = cyc[cut:] + cyc[:cut]
        display_word = ''.join((str(x % 2) for x in rotated))
        U = display_word[:-1]
        native_cost = core.symbolic_seed(U, row['d'])
        unit_cost = core.symbolic_seed(U, 1)
        M = max(map(int, xs))
        if not all((0 < z < M for z in cyc)):
            raise AssertionError('all((0 < z < M for z in cyc))')
        R = len(slots)
        K = sum((u == [1, 1] for _, u in slots))
        p, k = (len(w), sum(w))
        if not (v['p'], v['k']) == (n * p + 2 * R, n * k + R + K):
            raise AssertionError("(v['p'], v['k']) == (n * p + 2 * R, n * k + R + K)")
        if not 2 * v['k'] - v['p'] == n * (2 * k - p) + 2 * K:
            raise AssertionError("2 * v['k'] - v['p'] == n * (2 * k - p) + 2 * K")
        results.append(dict(d=row['d'], alphabet=row['alphabet'], certificate=cert, terms=terms, net_inserted_type=[2 * R, R + K], display_U=U, display_native_cost=native_cost, display_unit_cost=unit_cost, least_cost=v['cost']))
    first = results[0]
    if not (first['certificate']['D'] == 6487 and first['certificate']['N'] == '-350298'):
        raise AssertionError("first['certificate']['D'] == 6487 and first['certificate']['N'] == '-350298'")
    if not [r['H'] for r in first['terms']] == [627, -1930, 347, 405]:
        raise AssertionError("[r['H'] for r in first['terms']] == [627, -1930, 347, 405]")
    if not [r['coefficient'] for r in first['terms']] == [13122, 10368, 13824, 16384]:
        raise AssertionError("[r['coefficient'] for r in first['terms']] == [13122, 10368, 13824, 16384]")
    if not F(int(first['certificate']['N']), first['certificate']['D']) == -54:
        raise AssertionError("F(int(first['certificate']['N']), first['certificate']['D']) == -54")
    return results
    print(json.dumps([dict(d=r['d'], alphabet=r['alphabet'], certificate=r['certificate'], terms=r['terms'], display_U=r['display_U'], display_native_e=r['display_native_cost']['e'], display_unit_e=r['display_unit_cost']['e'], least_native_e=r['least_cost']['seed_native']['e'], least_unit_e=r['least_cost']['seed_unit']['e']) for r in results], indent=2))
