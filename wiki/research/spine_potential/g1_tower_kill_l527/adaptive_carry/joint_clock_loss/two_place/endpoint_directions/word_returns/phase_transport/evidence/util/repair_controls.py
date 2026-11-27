from local_checks import OUT, require
"""Exact signed-cycle, monotone-coarsening and phase-relaxation controls."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
import math
import sys
HERE = OUT
from phase_tests import anchors, edge, realizer, val, orbit

def plateau():
    d, count = (12, 4)
    word = ([1] * d + [0]) * (count + 1)
    x0 = realizer(word)
    while (x0 + 1) // (1 << d) % 3 == 0:
        x0 += 1 << len(word)
    x, xs = (x0, [x0])
    for b in word:
        require(x % 2 == b, 'repair_controls:21: x % 2 == b')
        x = (3 * x + 1) // 2 if b else x // 2
        xs.append(x)
    aa = anchors(xs, word, d)
    es = [edge(word, a, b) for a, b in zip(aa, aa[1:])]
    require(len(es) == count, 'repair_controls:26: len(es) == count')
    require(all((t['D'] == d and t['K'] == d + 1 and (t['C'] == 1) for t in es)), "repair_controls:27: all((t['D'] == d and t['K'] == d + 1 and (t['C'] == 1) for t in es))")
    grouping = {}
    for r in range(1, count + 1):
        C = sum((3 ** (d * (r - 1 - i)) * (1 << (d + 1) * i) for i in range(r)))
        require(math.gcd(C, 6) == 1, 'repair_controls:32: math.gcd(C, 6) == 1')
        grouping[r] = dict(K=r * (d + 1), C=str(C), floor=C ** 1000 <= 1 << 951 * r * (d + 1))
    accepted = []
    for mask in range(1 << count - 1):
        cuts = [0] + [i for i in range(1, count) if mask & 1 << i - 1] + [count]
        sizes = [b - a for a, b in zip(cuts, cuts[1:])]
        if all((grouping[r]['floor'] for r in sizes)) and all((a < b for a, b in zip(sizes, sizes[1:]))):
            accepted.append(sizes)
    require(not accepted, 'repair_controls:40: not accepted')
    require(grouping[1]['floor'] and grouping[2]['floor'], "repair_controls:41: grouping[1]['floor'] and grouping[2]['floor']")
    require(not grouping[3]['floor'] and (not grouping[4]['floor']), "repair_controls:42: not grouping[3]['floor'] and (not grouping[4]['floor'])")
    return dict(x0=str(x0), M=str(aa[0]['m']), initial_w=aa[0]['w'], depth=d, banks=[str(t['m']) for t in aa], edges=es, grouped=grouping, partitions_checked=1 << count - 1, valid_strictly_increasing_clock_partitions=accepted)

def signed_cycles():
    rows = []
    for start in (-5, -17):
        xs, bits = ([start], [])
        x = start
        while not bits or x != start:
            b = x % 2
            bits.append(b)
            x = (3 * x + 1) // 2 if b else x // 2
            xs.append(x)
        w = bits * 2
        yy = xs[:-1] * 2 + [start]
        aa = anchors(yy, w, 1)
        aa = [a for a in aa if a['pos'] <= len(bits)]
        es = []
        for l, r in zip(aa, aa[1:]):
            seg = w[l['pos'] + l['d']:r['pos']]
            toll = 0
            for i, b in enumerate(seg):
                toll = 3 * toll if b else toll + (1 << i)
            D = l['z'] + sum(seg) - r['w']
            K = len(seg) + r['d']
            C = toll // 3 ** r['w']
            require(D > 0 and r['m'] << K == 3 ** D * l['m'] + C, "repair_controls:73: D > 0 and r['m'] << K == 3 ** D * l['m'] + C")
            require(math.gcd(C * abs(l['m'] * r['m']), 6) == 1, "repair_controls:74: math.gcd(C * abs(l['m'] * r['m']), 6) == 1")
            require(C <= 3 ** (K - r['z'] - 1), "repair_controls:75: C <= 3 ** (K - r['z'] - 1)")
            es.append(dict(D=D, K=K, C=C, m=l['m'], mp=r['m'], z=l['z'], zp=r['z']))
        N, S = (sum((t['K'] for t in es)), sum((t['D'] for t in es)))
        require(1 << N < 3 ** S, 'repair_controls:78: 1 << N < 3 ** S')
        rows.append(dict(start=start, cycle=xs, edges=es, N=N, S=S, mirrored_positive_drift=str(F(1 << N, 3 ** S)), positive_toll_sign_reversed=True))
    rows.append(dict(start=-1, cycle=[-1, -1], exception='y=x+1=0; no finite ternary phase or nonzero bank'))
    return rows

def weak_cycle():
    D, K, C, z = (5, 8, 13, 3)
    require(3 ** D + C == 1 << K and C ** 1000 <= 1 << 951 * K, 'repair_controls:89: 3 ** D + C == 1 << K and C ** 1000 <= 1 << 951 * K')
    G, o, w = (6, 3, 1)
    require(D == z + o - w and z == w + 2, 'repair_controls:91: D == z + o - w and z == w + 2')
    toll = 3 ** w * C
    require(1 << G - 1 <= toll <= 3 ** (G - 1), 'repair_controls:93: 1 << G - 1 <= toll <= 3 ** (G - 1)')
    require(toll >= 3 ** o and toll * 2 ** o < (1 << G) * 3 ** o, 'repair_controls:94: toll >= 3 ** o and toll * 2 ** o < (1 << G) * 3 ** o')
    require(C <= 3 ** (K - z - 1), 'repair_controls:95: C <= 3 ** (K - z - 1)')
    possible = []
    for positions in combinations(range(1, G - 1), o):
        bits = [int(i in positions) for i in range(G)]
        A = 0
        for i, b in enumerate(bits):
            A = 3 * A if b else A + (1 << i)
        possible.append(A)
    require(toll not in possible, 'repair_controls:103: toll not in possible')
    return dict(edge=[D, K, C], bank=1, phase=z, depth=2, G=G, o=o, w=w, toll=toll, actual_tolls=possible, status='constant-clock repeated cycle satisfies necessary phase inequalities only')

def fixed_drop():
    xs, bits = orbit(123)
    aa = anchors(xs, bits, 2)
    es = [edge(bits, l, r) for l, r in zip(aa, aa[1:])]
    p, q = es[1:3]
    require((p['D'], p['K'], p['C'], p['m'], p['mp']) == (2, 6, 5, 35, 5), "repair_controls:114: (p['D'], p['K'], p['C'], p['m'], p['mp']) == (2, 6, 5, 35, 5)")
    require((q['D'], q['K'], q['C'], q['m'], q['mp']) == (3, 3, 1, 5, 17), "repair_controls:115: (q['D'], q['K'], q['C'], q['m'], q['mp']) == (3, 3, 1, 5, 17)")
    return dict(source=123, preceding=p, departure=q)
if __name__ == '__main__':
    ans = dict(plateau=plateau(), signed=signed_cycles(), weak_cycle=weak_cycle(), fixed_factor_drop=fixed_drop())
    (HERE / 'repair_controls.json').write_text(json.dumps(ans, indent=2) + '\n')
    print('plateau', ans['plateau']['x0'], ans['plateau']['M'], ans['plateau']['grouped'])
    print('signed', ans['signed'])
    print('weak cycle', ans['weak_cycle'])
