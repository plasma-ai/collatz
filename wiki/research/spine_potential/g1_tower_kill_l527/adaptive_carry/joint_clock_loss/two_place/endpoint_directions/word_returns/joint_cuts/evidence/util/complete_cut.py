"""Complete finite center covers at two exceptional cuts; no infinite claim."""
from local_checks import require, OUT
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys
from source_phase import H, outside, price, lg
from cut_tradeoff import build, cycle_edges, exponent, convergents, check_candidate
HERE = OUT

def control(K):
    cyc = cycle_edges()
    nc = sum((x[1] for x in cyc))
    D = exponent(K)
    reps = (4 * D + nc - 1) // nc
    es = cyc * reps + [(D, K, 7)]
    m = 3 ** D + 7 >> K
    for _ in range(D // 10):
        d, C = next(((d, (8 - pow(3, d, 16) * (m % 16)) % 16) for d in range(2, 6) if (8 - pow(3, d, 16) * (m % 16)) % 16 in (1, 5, 7)))
        m = 3 ** d * m + C >> 3
        es.append((d, 3, C))
    return (es, len(cyc) * reps)

def cheap(W, N):
    n = 99 * N
    if W >= 1 << (n + 99) // 100:
        return False
    if W < 1 << n // 100:
        return True
    return W ** 100 < 1 << n

def run(K):
    es, e = control(K)
    hist = build(1, es)
    ms, ns, ss, us = hist
    j = len(es)
    m, N, S = (ms[j], ns[j], ss[j])
    L, T = (N - ns[e], S - ss[e])
    P0 = 2 * H(us[e] - 1)
    upper = 1 << (99 * N + 99) // 100
    cap = (upper - 1) // P0
    cells = tested = low = 0
    best = None
    if K == 6:
        for d in range(1, cap + 1):
            for u in range(-cap, cap + 1):
                if math.gcd(u, d) != 1 or m * d + u <= 0:
                    continue
                residual = (m * d + u) * (1 << L) - 3 ** T * d
                if not residual:
                    continue
                g = math.gcd(3 ** T * d, residual)
                Q = residual // g
                W = P0 * max(abs(u), d) * outside(Q)
                tested += 1
                low += cheap(W, N)
                if best is None or W < int(best['W']):
                    got = price(1, m, N, S, us[e] - 1, F(u, d))
                    require(got and got[0] == W and (got[1] == Q), 'got and got[0] == W and (got[1] == Q)')
                    best = dict(u=str(u), d=str(d), Q=str(Q), W=str(W), J_over_N=lg(W) / N)
        method = 'Every reduced endpoint shift with height at most cap, all valuation cases'
    else:
        require(P0 * (1 << L) >= upper, 'P0 * (1 << L) >= upper')
        require(F(2 * 3 ** S, m + 1) >= upper, 'F(2 * 3 ** S, m + 1) >= upper')
        for s in range(L):
            if 1 << s > cap:
                break
            params = [(0, w) for w in range(T)]
            z = 1
            while (1 << s) * 3 ** z <= cap:
                params.append((z, 0))
                z += 1
            for z, w in params:
                cells += 1
                den_scale = (1 << s) * 3 ** z
                rcap = cap // den_scale
                for b, r, Q, an in convergents(3 ** (T + z - w), 1 << L - s):
                    if r > rcap:
                        break
                    if b < 1 or math.gcd(r, 6) != 1 or b % 3 == 0 or (s and b % 2 == 0):
                        continue
                    u = 3 ** w * b - m * den_scale * r
                    d = den_scale * r
                    if max(abs(u), d) > cap:
                        continue
                    item = check_candidate(1, hist, es, e, j, 1, s, z, w, b, r, Q, an)
                    require(item is not None, 'item is not None')
                    tested += 1
                    W = int(item['W'])
                    low += cheap(W, N)
                    if best is None or W < int(best['W']):
                        got = price(1, m, N, S, us[e] - 1, F(u, d))
                        require(got and got[0] == W and (got[1] == Q), 'got and got[0] == W and (got[1] == Q)')
                        best = item
        method = 'All s,w,z and every proper convergent under the necessary height cap; both saturated cases excluded exactly; source bank at cut is one, so no omitted cofactor'
    row = dict(K=K, e=e, j=j, N=N, S=S, tail_N=L, tail_S=T, source=1, endpoint_height_cap=str(cap), cells=cells, checked_centers=tested, cheap=low, best=best, method=method)
    print(K, 'cap', cap, 'cells', cells, 'checked', tested, 'cheap', low, 'best', best['J_over_N'] if best else None, flush=True)
    return row
if __name__ == '__main__':
    sys.set_int_max_str_digits(1000000)
    result = [run(6), run(8)]
    (HERE / 'complete_cut.json').write_text(json.dumps(result, indent=2) + '\n')
