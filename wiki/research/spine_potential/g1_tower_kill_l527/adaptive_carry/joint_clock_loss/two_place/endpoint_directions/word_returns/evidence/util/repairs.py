"""Complete normalized-word membership and simple-cycle first tests."""
from paths import ROOT, OUT, ASSETS
from checks import require
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from endpoint_centers import actual, build, val, lg
from chain import chain

def floorlog3(C):
    e, p = (0, 1)
    while p * 3 <= C:
        e += 1
        p *= 3
    return e

def transitions(m, mn, D, K, C, depth_floor=1, raw_pd=False):
    """Exhaustive after arbitrary ternary restoration at both banks.

    Raw banks are 3^v*m and 3^v'*mn, and e=d+v.
    Start after the source odd run: y=3^e*m, x=y-1.
    A complete G-letter stretch gives A=3^v'*C, G+d'=K,
    D=e+o-v'. The output combined depth is e'=d'+v'.
    A<=3^(G-1), so v'<=G-1-floor(log_3 C). This bounds e<=D+v'.
    """
    Gmax = K - depth_floor
    if raw_pd:
        Gmax = min(Gmax, (3 * K - 1) // 5)
    vmax = Gmax - 1 - floorlog3(C)
    if vmax < 0:
        return []
    rows = []
    for e in range(depth_floor, D + vmax + 1):
        x = 3 ** e * m - 1
        A = 0
        o = 0
        for G in range(1, Gmax + 1):
            bit = x & 1
            if bit:
                x = (3 * x + 1) // 2
                A *= 3
                o += 1
            else:
                x //= 2
                A += 1 << G - 1
            require(0 <= A <= 3 ** (G - 1), 'universal toll maximum')
            if bit or x % 2 == 0:
                continue
            dp = val(x + 1, 2)
            if dp < depth_floor or G + dp != K:
                continue
            odd = x + 1 >> dp
            vp = val(odd, 3)
            if odd // 3 ** vp != mn or e + o - vp != D:
                continue
            require(A == 3 ** vp * C, 'full word toll, every letter included')
            rows.append(dict(e=e, ep=dp + vp, depth_next=dp, v_next=vp, G=G, o=o))
    return rows

def cycle_membership(row):
    m = row['start_bank']
    edges = []
    for D, K in row['edges_D_K']:
        t = 3 ** D * m
        mn = t + (1 << K) - 1 >> K
        C = (mn << K) - t
        edges.append((m, mn, D, K, C))
        m = mn
    maps = [transitions(*z) for z in edges]
    pdmaps = [transitions(*z, raw_pd=True) for z in edges]
    starts = []
    for t in maps[0]:
        live = {t['ep']}
        for mp in maps[1:]:
            live = {s['ep'] for s in mp if s['e'] in live}
        if t['e'] in live:
            starts.append(t['e'])
    return dict(r=len(edges), minimum_K=min((z[3] for z in edges)), general_counts=[len(z) for z in maps], raw_pd_counts=[len(z) for z in pdmaps], first_general=maps[0], cycle_combined_depths=starts)

def actual_check(family, n=8):
    ds = list(range(8, 9 + n)) if family == 'regular' else [10 + 6 * i for i in range(n + 1)]
    stretches = [[0]] * n if family == 'regular' else [[0] + [1, 1, 0] * ((ds[i + 1] - 1) // 3) for i in range(n)]
    M, edges = actual(ds, stretches)
    ms, ns, ss, us, ts = build(M, edges)
    raw = chain(ds, stretches, M)
    vs = [val(b, 3) for b in raw['banks']]
    for i, (D, K, C) in enumerate(edges):
        tr = transitions(ms[i], ms[i + 1], D, K, C)
        require(any((z['e'] == ds[i] + vs[i] and z['ep'] == ds[i + 1] + vs[i + 1] and (z['v_next'] == vs[i + 1]) for z in tr)), 'normalized actual word admitted')
    return dict(family=family, n=n, all_original_transitions_admitted=True, phases=vs)

def pump_test(t):
    edges = [(7, 9, 373)] + [(5, 8, 65)] * t + [(2, 6, 19)]
    m = 1
    banks = [1]
    N = S = 0
    for D, K, C in edges:
        top = 3 ** D * m + C
        require(top % (1 << K) == 0, 'integral pumped edge')
        m = top >> K
        require(math.gcd(m * C, 6) == 1 and C ** 1000 <= 1 << 951 * K, 'pumped strict floor')
        banks.append(m)
        N += K
        S += D
    require(m == 1 and all((b == 5 for b in banks[1:-1])), 'only one low-bank visit')
    return dict(t=t, edges=len(edges), N=N, S=S, B=1, small_bank_gap=t + 2, gap_over_log_clock=(t + 2) / math.log2(N))

def gcd_lower_tests():
    rows = []
    for family in ('regular', 'burst'):
        for n in (8, 16, 32, 64):
            ds = list(range(8, 9 + n)) if family == 'regular' else [10 + 6 * i for i in range(n + 1)]
            stretches = [[0]] * n if family == 'regular' else [[0] + [1, 1, 0] * ((ds[i + 1] - 1) // 3) for i in range(n)]
            M, es = actual(ds, stretches)
            ms, ns, _, _, _ = build(M, es)
            lower = None
            for i in range(n):
                kap = es[i][1]
                for j in range(i + 1, n + 1):
                    kap = min(kap, es[j - 1][1])
                    H = max(ms[i], ms[j]) // math.gcd(ms[i], ms[j])
                    bound = F(1000 * max(1, H.bit_length() - 1) * max(1, ns[j].bit_length() - 1), 49 * kap)
                    require(bound > 1, 'even unit-constant height charge exceeds floor precision')
                    lower = bound if lower is None else min(lower, bound)
            rows.append(dict(family=family, n=n, certified_ratio_lower=str(lower)))
    return rows

def main():
    sys.set_int_max_str_digits(1000000)
    data = json.loads((ASSETS / 'cycle_inputs.json').read_text())
    result = dict(cycles=[], actual=[], pumping=[], gcd_lower=[])
    for row in data:
        got = cycle_membership(row)
        result['cycles'].append(got)
        print('cycle', got, flush=True)
    for family in ('regular', 'burst'):
        got = actual_check(family)
        result['actual'].append(got)
        print('actual', got, flush=True)
    seed = [transitions(1, 7, 3, 2, 1), transitions(7, 1, 2, 7, 65), transitions(1, 1, 1, 2, 1)]
    require(any((x['e'] == 3 and x['ep'] == 1 for x in seed[0])), 'seed seven first')
    require(any((x['e'] == 1 and x['ep'] == 1 for x in seed[1])), 'seed seven return')
    require(any((x['e'] == 1 and x['ep'] == 1 for x in seed[2])), 'unit cycle')
    result['seed_seven'] = seed
    result['pumping'] = [pump_test(t) for t in (0, 1, 2, 8, 64, 1024)]
    result['gcd_lower'] = gcd_lower_tests()
    (OUT / 'repairs.json').write_text(json.dumps(result, indent=2) + '\n')
    print('all normalized membership and pumping checks passed', flush=True)
if __name__ == '__main__':
    main()
