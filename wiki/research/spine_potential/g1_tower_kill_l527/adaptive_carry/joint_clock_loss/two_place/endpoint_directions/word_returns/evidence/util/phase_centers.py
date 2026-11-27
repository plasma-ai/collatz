"""Full primitive prices of canonical centers from actual normalized words."""
from paths import ROOT, OUT, ASSETS
from checks import require
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from endpoint_centers import actual, build, price, val, lg
from chain import chain
from repairs import transitions, require

def test(family, n):
    ds = list(range(8, 9 + n)) if family != 'burst' else [10 + 6 * i for i in range(n + 1)]
    stretches = [[0]] * n if family == 'regular' else [[0, 0]] * n if family == 'two_zero' else [[0] + [1, 1, 0] * ((ds[i + 1] - 1) // 3) for i in range(n)]
    M, edges = actual(ds, stretches)
    ms, ns, ss, us, ts = build(M, edges)
    raw = chain(ds, stretches, M)
    vs = [val(m, 3) for m in raw['banks']]
    es = [d + v for d, v in zip(ds, vs)]
    r0 = 3 ** es[0] * M - 1
    t = val(r0, 2)
    x = r0
    odds = 0
    rows = []
    prefix_checks = 0
    best_prefix = None
    for i, (D, K, C) in enumerate(edges):
        tr = transitions(ms[i], ms[i + 1], D, K, C)
        require(any((z['e'] == es[i] and z['ep'] == es[i + 1] and (z['v_next'] == vs[i + 1]) for z in tr)), 'all ternary phases retained')
        for _ in range(K):
            odd = x & 1
            x = (3 * x + 1) // 2 if odd else x // 2
            odds += odd
        j = i + 1
        N, S = (ns[j], ss[j])
        O = S + es[j] - es[0]
        rj = 3 ** es[j] * ms[j] - 1
        require(x == rj and odds == O, 'independent ordinary shortcut replay')
        B = (rj << N) - 3 ** O * r0
        require(O >= 1 and B >= (1 << t) * 3 ** (O - 1), 'first odd letter gives positive toll lower bound')
        require(B % 3 != 0 and val(B, 2) == t, 'primitive smooth valuations')
        g = math.gcd(r0, B)
        q0, qj = (F(-1, 3 ** es[0]), F(-1, 3 ** es[j]))
        got = price(M, ms[j], N, S, q0, qj)
        W = (M + 1) * 3 ** (es[0] + es[j]) * (B // g)
        require(int(got['Q']) == B // g and int(got['paid']) == W, 'full primitive residual and price')
        lower = F((M + 1) * (1 << t), 3 * r0) * 3 ** (S + 2 * es[j])
        require(W >= lower, 'exact canonical-center lower charge')
        for e in range(j):
            re = 3 ** es[e] * ms[e] - 1
            L = N - ns[e]
            T = S - ss[e]
            Oe = T + es[j] - es[e]
            te = val(re, 2)
            Be = (rj << L) - 3 ** Oe * re
            ge = math.gcd(re, Be)
            require(Oe >= 1 and L > te and (Be > 0), 'positive complete post-run subword')
            require(ge <= 2 ** te * rj, 'terminal bank pays full common divisor')
            Ae = F((1 << ns[e]) * re, 3 ** (ss[e] + es[e]))
            qe = Ae - M
            pe = price(M, ms[j], N, S, qe, qj)
            We = int(pe['paid'])
            require(int(pe['Q']) == Be // ge, 'full global primitive pair after prefix elimination')
            require((M + 1) * max(abs(qe.numerator), qe.denominator) >= (1 << ns[e]) * re, 'original source height is fully paid')
            sharp = F(1 << N) * us[e] / us[j] * 3 ** (es[j] - 1) * F(re, re + 1) * F(rj + 1, rj)
            require(We >= sharp, 'sharp adaptive word-prefix price')
            require(We >= F(2, 3) * (1 << N) * us[e] / us[j], 'uniform adaptive word-prefix price')
            prefix_checks += 1
            candidate = dict(e=e, j=j, N=N, J_over_N=pe['J'] / N)
            if best_prefix is None or candidate['J_over_N'] < best_prefix['J_over_N']:
                best_prefix = candidate
        if j in (1, n // 2, n):
            rows.append(dict(j=j, N=N, S=S, e=es[j], J_over_N=got['J'] / N, exact_lower_over_N=lg(lower) / N))
    return dict(family=family, n=n, phases=vs, rows=rows, prefix_checks=prefix_checks, best_prefix=best_prefix)

def main():
    sys.set_int_max_str_digits(1000000)
    result = [test(f, n) for f in ('regular', 'two_zero', 'burst') for n in (8, 16)]
    (OUT / 'phase_centers.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=1))
if __name__ == '__main__':
    main()
