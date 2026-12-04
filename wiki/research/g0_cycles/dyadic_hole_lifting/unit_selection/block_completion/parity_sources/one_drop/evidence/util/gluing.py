"""Exact finite tests of exceptional equal-top patterns and gluing witnesses."""
from obligations import require
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import json
import math
import time
from source import canonical, g, literal, mpz, strip, uod_word, val
from top_coefficients import oriented, desc

def test(seed):
    src = literal(uod_word(seed)[0])
    D, n, hs = (src['D'], src['n'], src['h'])
    A = [0]
    for a in src['w']:
        A.append(A[-1] + a)

    def p(i, r):
        if i >= r:
            return g.mpq(mpz(3) ** (i - r), mpz(1) << A[i] - A[r])
        return g.mpq(mpz(1) << A[r] - A[i], mpz(3) ** (r - i))
    stats = Counter()
    equal = []
    for B in range(min(hs) + 10, min(hs) + 110):
        ref = src['byh'][B][0]
        slopes = defaultdict(list)
        for d in range(1, 9):
            for b, c in product(src['byh'][B], src['byh'][B - d]):
                slope = ((1 << d) * p(b, ref) - p(c, ref)) / ((1 << d) - 1)
                value = g.mpq((1 << d) * n[b] - n[c], D * ((1 << d) - 1))
                slopes[slope].append((d, b, c, value))
                stats['two_label_pieces'] += 1
        for slope, rows in slopes.items():
            for left, right in combinations(rows, 2):
                d, b, c, v1 = left
                e, bp, cp, v2 = right
                if d == e or len({b, c, bp, cp}) < 4:
                    continue
                stats['four_distinct_slope_matches'] += 1
                if len(equal) < 25:
                    equal.append(dict(B=B, first=[d, b, c], second=[e, bp, cp], constant=str(v2 - v1), numerator_at_reference=str(slope)))
    witness = None
    if seed == 2472:
        z, b, c, cp = (12113, 12082, 110, 124)
        cs1, v1 = oriented(src, (z, b, c), z)
        cs2, v2 = oriented(src, (z, b, cp), z)
        require((val(v1, 2), val(v1, 3), v1 > 0) == (val(v2, 2), val(v2, 3), v2 > 0), 'exact obligation: (val(v1, 2), val(v1, 3), v1 > 0) == (val(v2, 2), val(v2, 3), v2 > 0)')
        nn = abs(strip(v1) - strip(v2))
        require(0 < nn < 2 * D, 'exact obligation: 0 < nn < 2 * D')
        cs = {t: cs1.get(t, 0) - cs2.get(t, 0) for t in set(cs1) | set(cs2)}
        cs = {t: c for t, c in cs.items() if c}
        dd = math.gcd(*cs.values())
        cs = {t: c // dd for t, c in cs.items()}
        zz = sum((c * n[t] for t, c in cs.items()), mpz(0))
        require(strip(zz) < D, 'exact obligation: strip(zz) < D')
        witness = dict(first=desc(src, cs1, v1), second=desc(src, cs2, v2), primitive=desc(src, cs, zz), gap=str(g.mpq(nn, D)))
    out = dict(seed=seed, stats=dict(stats), matches=equal, gluing_witness=witness)
    print(json.dumps(out), flush=True)
    return out
if __name__ == '__main__':
    start = time.monotonic()
    out = {'sources': [test(s) for s in (2472, 1)], 'seconds': time.monotonic() - start}
    (Path(__file__).resolve().parents[1] / 'output' / 'gluing.json').write_text(json.dumps(out, indent=2))
