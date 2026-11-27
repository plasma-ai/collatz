"""Controls for the exact cell, sibling and pair-graph deductions."""
from fractions import Fraction as F
from math import gcd
from functools import reduce
from pathlib import Path
from util.support import require
import json

def cycle(es):
    K = len(es)
    D = 2 ** sum(es) - 3 ** K
    S = W = 0
    for e in es:
        W = 3 * W + 2 ** S
        S += e
    common = gcd(D, W)
    q = D // common
    ns = []
    for e in es:
        ns.append(W // common)
        require((3 * W + D) % 2 ** e == 0, 'exact obligation: (3 * W + D) % 2 ** e == 0')
        W = (3 * W + D) // 2 ** e
    require(W // common == ns[0], 'exact obligation: W // common == ns[0]')
    G = reduce(gcd, (n + q for n in ns))
    return (q, G, ns)

def run():
    records = []
    for es, qg in [((2,), (1, 2)), ((1, 1, 3), (5, 6)), ((1, 1, 1, 1, 4), (13, 14)), ((1, 1, 1, 4), (47, 14)), ((1, 2, 2), (5, 2)), ((1, 3, 1, 1, 1, 3), (59, 6))]:
        q, G, ns = cycle(es)
        require((q, G) == qg, 'exact obligation: (q, G) == qg')
        for i, e in enumerate(es):
            require(3 * ns[i] + q == 2 ** e * ns[(i + 1) % len(ns)], 'exact obligation: 3 * ns[i] + q == 2 ** e * ns[(i + 1) % len(ns)]')
            require(ns[i] % 2 == q % 2 == 1 and gcd(ns[i], q) == 1, 'exact obligation: ns[i] % 2 == q % 2 == 1 and gcd(ns[i], q) == 1')
        records.append(dict(word=es, q=q, G=G, ratio=str(F(G, 2 * q))))
    for xs, es, m, d in [([5, 7], [1, 2], 3, -1), ([13, 33, 83], [1, 1, 5], 5, 1), ([23, 37, 29], [1, 2, 2], 3, 5)]:
        require(all((m * x + d == 2 ** e * xs[(i + 1) % len(xs)] for i, (x, e) in enumerate(zip(xs, es)))), 'exact obligation: all((m * x + d == 2 ** e * xs[(i + 1) % len(xs)] for i, (x, e) in enumerate(zip(xs, es))))')
    ws = [(3 * x + 1) // 2 for x in (13, 33, 83)]
    require(ws == [20, 50, 125] and reduce(gcd, ws) == 5, 'exact obligation: ws == [20, 50, 125] and reduce(gcd, ws) == 5')
    for u, v, e in zip([4, 10, 25], [10, 25, 4], [1, 1, 5]):
        require(2 ** e * v == 5 * u + 3 * ((2 ** (e - 1) - 1) // 15), 'exact obligation: 2 ** e * v == 5 * u + 3 * ((2 ** (e - 1) - 1) // 15)')
    path = [169, 32, 48, 72, 108, 162, 243]
    es = [4, 1, 1, 1, 1, 1]
    require(all((2 ** e * v == 3 * u + 5 * ((2 ** (e - 1) - 1) // 7) for u, v, e in zip(path, path[1:], es))), 'exact obligation: all((2 ** e * v == 3 * u + 5 * ((2 ** (e - 1) - 1) // 7) for u, v, e in zip(path, path[1:], es)))')
    require(path[0] != path[-1] and (3 * (14 * 243 - 5) + 5) % 8 == 4, 'exact obligation: path[0] != path[-1] and (3 * (14 * 243 - 5) + 5) % 8 == 4')
    cases = 0
    for delta in range(2, 9):
        B = 2 ** delta
        M = B - 1
        s = 2 if delta % 2 else 3
        for d in range(1, M, 2):
            c = d * ((B ** s - 1) // M) // 3
            require(3 * M * c == d * (B ** s - 1), 'exact obligation: 3 * M * c == d * (B ** s - 1)')
            for u in (1, 2, 17):
                require(3 * M * (B ** s * u - c) - d == B ** s * (3 * M * u - d), 'exact obligation: 3 * M * (B ** s * u - c) - d == B ** s * (3 * M * u - d)')
            for l in range(1, 4):
                lo = F(d * (B ** l - 1), 3 * M)
                hi = F(d * (B ** l - 1), 2 * M)
                require(hi.denominator == 2, 'exact obligation: hi.denominator == 2')
                for a in range(lo.numerator // lo.denominator + 1, min(hi.numerator // hi.denominator + 1, lo.numerator // lo.denominator + 20)):
                    aa = B ** s * a + c
                    ll = l + s
                    require(F(d * (B ** ll - 1), 3 * M) < aa < F(d * (B ** ll - 1), 2 * M), 'exact obligation: F(d * (B ** ll - 1), 3 * M) < aa < F(d * (B ** ll - 1), 2 * M)')
                    require((aa - c) // B ** s == a, 'exact obligation: (aa - c) // B ** s == a')
                    cases += 1
    require(F(243, 2048) * F(11, 19) + F(1045, 2048) == F(11, 19), 'exact obligation: F(243, 2048) * F(11, 19) + F(1045, 2048) == F(11, 19)')
    require(F(27, 512) * F(81, 97) + F(405, 512) == F(81, 97), 'exact obligation: F(27, 512) * F(81, 97) + F(405, 512) == F(81, 97)')
    require(0 < F(11, 19) < 1 and 0 < F(81, 97) < 1, 'exact obligation: 0 < F(11, 19) < 1 and 0 < F(81, 97) < 1')
    print(json.dumps(dict(controls=records, sibling_lift_checks=cases, nonclosed_prefix=path), indent=2))
