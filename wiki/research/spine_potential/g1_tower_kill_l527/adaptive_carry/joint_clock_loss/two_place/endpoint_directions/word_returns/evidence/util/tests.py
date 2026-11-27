"""Exact finite tests for return prices and actual-word repairs.

Only displayed logarithms use floats. Run under the memory wrapper.
"""
from paths import ROOT, OUT, ASSETS
from checks import require
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from endpoint_centers import actual, build, lg, val

def incoming_controls():
    return json.loads((ASSETS / 'cycle_inputs.json').read_text())

def raw_depth_pairs(m, mn, D, K, C, depth_cap=None):
    """Exhaust every raw complete stretch's starting depth.

    A raw edge has d<=D, d'>=1, G=K-d'>=1 and length n=K+d-d'.
    Therefore d<=D and n<=K+d-1. Simulate the unique positive orbit;
    test its exact terminal valuation, bank, total odds and clock.
    """
    pairs = []
    for d in range(1, min(D, depth_cap or D) + 1):
        x = (m << d) - 1
        odds = 0
        for n in range(1, K + d):
            bit = x & 1
            x = (3 * x + 1) // 2 if bit else x // 2
            odds += bit
            if odds > D:
                break
            if n <= d or bit or x % 2 == 0:
                continue
            dn = val(x + 1, 2)
            if odds == D and n + dn == K + d and (x + 1 >> dn == mn):
                G = K - dn
                require(G >= 1 and C >= 1 << G - 1, 'raw toll lower bound')
                pairs.append([d, dn])
    return pairs

def cycle_test(row):
    b = row['start_bank']
    ms, ns, ss, edges = ([b], [0], [0], [])
    for D, K in row['edges_D_K']:
        x = 3 ** D * ms[-1]
        mn = x + (1 << K) - 1 >> K
        C = (mn << K) - x
        require(C > 0 and math.gcd(C * mn * ms[-1], 6) == 1, 'unit-six edge')
        require(C ** 1000 <= 1 << 951 * K, 'exact pointwise floor')
        edges.append((D, K, C))
        ms.append(mn)
        ns.append(ns[-1] + K)
        ss.append(ss[-1] + D)
    require(ms[-1] == b, 'return to same integer')
    N, S, r = (ns[-1], ss[-1], len(edges))
    lam = 1 - F(3 ** S, 1 << N)
    losses = [F(C, (1 << K) * ms[i + 1]) for i, (D, K, C) in enumerate(edges)]
    weighted = sum((F(3 ** (S - ss[i + 1]), 1 << N - ns[i + 1]) * ms[i + 1] * losses[i] / b for i in range(r)), F(0))
    require(lam == weighted and 0 < lam < 1, 'positive return identity')
    require(lam <= sum(losses), 'unweighted upper bound')
    require(lam ** 10 * 1080 ** 10 * S ** 133 > 1, 'L328 rational weaker lower bound')
    small = {}
    for B in (1, 7, 2 ** 8, 2 ** 16, 2 ** 32, 2 ** 64):
        hits = [i for i in range(r) if ms[i] <= B]
        cyclic = hits + [hits[0] + r]
        gaps = [(cyclic[i + 1] - cyclic[i], sum((edges[t % r][1] for t in range(cyclic[i], cyclic[i + 1])))) for i in range(len(hits))]
        small[str(B)] = dict(visits=len(hits), max_edge_gap=max((t[0] for t in gaps)), max_clock_gap=max((t[1] for t in gaps)))
    pairs = [raw_depth_pairs(ms[i], ms[i + 1], D, K, C) for i, (D, K, C) in enumerate(edges)]
    compatible = []
    for first in pairs[0]:
        states = {first[1]}
        for ps in pairs[1:]:
            states = {y for x, y in ps if x in states}
        if first[0] in states:
            compatible.append(first[0])
    gcd_pairs = []
    for i in range(r):
        for j in range(i + 1, r + 1):
            if ms[i] == ms[j]:
                continue
            H = max(ms[i], ms[j]) // math.gcd(ms[i], ms[j])
            kap = min((e[1] for e in edges[i:j]))
            ratio = max(1, lg(H)) * math.log2(max(2, ns[j] - ns[i])) / (0.049 * kap)
            gcd_pairs.append((ratio, i, j, H))
    best = min(gcd_pairs)
    return dict(r=r, N=N, S=S, minimum_D=min((d for d, k, c in edges)), minimum_K=min((k for d, k, c in edges)), bank_bits=max((lg(m) for m in ms)), simple=len(set(ms[:-1])) == r, log2_return_deficit=lg(lam), exact_losses_log2=lg(sum(losses)), small_banks=small, raw_edge_pair_counts=[len(p) for p in pairs], raw_first_pairs=pairs[0], raw_cycle_depths=compatible, best_nonreturn_pair=dict(ratio=best[0], i=best[1], j=best[2], H=str(best[3])), banks=[str(m) for m in ms], tolls=[str(c) for d, k, c in edges])

def actual_ratios(family, n):
    ds = list(range(8, 9 + n)) if family == 'regular' else [10 + 6 * i for i in range(n + 1)]
    stretches = [[0]] * n if family == 'regular' else [[0] + [1, 1, 0] * ((ds[i + 1] - 1) // 3) for i in range(n)]
    M, edges = actual(ds, stretches)
    ms, ns, ss, us, ts = build(M, edges)
    best = None
    count = 0
    for i in range(n):
        kap = None
        for j in range(i + 1, n + 1):
            kap = min(kap or edges[j - 1][1], edges[j - 1][1])
            H = max(ms[i], ms[j]) // math.gcd(ms[i], ms[j])
            charge = max(1, lg(H)) * math.log2(max(2, ns[j]))
            ratio = charge / (0.049 * kap)
            row = (ratio, i, j, lg(H), lg(math.gcd(ms[i], ms[j])), kap)
            if best is None or row < best:
                best = row
            count += 1
    for i in (0, n - 1):
        D, K, C = edges[i]
        require([ds[i], ds[i + 1]] in raw_depth_pairs(ms[i], ms[i + 1], D, K, C), 'actual raw control admitted')
    return dict(family=family, n=n, pairs=count, source_bits=lg(M), N=ns[-1], best=dict(ratio=best[0], i=best[1], j=best[2], height_bits=best[3], gcd_bits=best[4], min_clock=best[5]))

def main():
    sys.set_int_max_str_digits(1000000)
    result = dict(cycle_tests=[], actual_ratio_tests=[], controls={})
    for row in incoming_controls():
        got = cycle_test(row)
        result['cycle_tests'].append(got)
        print(json.dumps({k: v for k, v in got.items() if k not in ('banks', 'tolls', 'raw_edge_pair_counts')}, indent=1), flush=True)
    for family in ('regular', 'burst'):
        for n in (8, 16, 32, 64):
            got = actual_ratios(family, n)
            result['actual_ratio_tests'].append(got)
            print(json.dumps(got), flush=True)
    result['controls']['seed7_first'] = raw_depth_pairs(1, 7, 3, 2, 1)
    result['controls']['seed7_return'] = raw_depth_pairs(7, 1, 2, 7, 65)
    result['controls']['unit_cycle'] = raw_depth_pairs(1, 1, 1, 2, 1)
    require([3, 1] in result['controls']['seed7_first'], 'seed seven first edge')
    require([1, 1] in result['controls']['seed7_return'], 'seed seven return')
    require([1, 1] in result['controls']['unit_cycle'], 'trivial positive cycle')
    a = math.log2(3)
    result['rounded_constant'] = math.log2(720 / math.log(2)) - 13.3 * math.log2(a)
    (OUT / 'tests.json').write_text(json.dumps(result, indent=2) + '\n')
    print('all exact predicates passed', flush=True)
if __name__ == '__main__':
    main()
