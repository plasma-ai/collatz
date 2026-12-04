"""Exact tests for low-branch matched-top repairs and residual lower pencils."""
from obligations import require
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import json
import math
from source import g, literal, mpz, strip, uod_word, val
from top_coefficients import oriented

def run(seed):
    src = literal(uod_word(seed)[0])
    hs, D, n = (src['h'], src['D'], src['n'])
    byh = src['byh']
    H = min(hs)
    J = H + 64
    top = byh[J][0]
    groups = defaultdict(list)
    stats = Counter()
    for m in range(1, 25):
        for d in range(1, 13):
            if J - m - d < H:
                continue
            for b, c in product(byh[J - m], byh[J - m - d]):
                cs, z = oriented(src, (top, b, c), top)
                if not z:
                    continue
                s, t = (val(z, 2), val(z, 3))
                key = g.mpq((1 if z > 0 else -1) * cs[top], (mpz(1) << s) * mpz(3) ** t)
                wn = (mpz(1) << m) * ((1 << d) - 1) * n[b] - ((mpz(1) << m) - 1) * (n[c] - n[b])
                wd = (mpz(1) << m) * ((1 << d) - 1)
                require(z * wd == cs[top] * (n[top] * wd - wn), 'exact obligation: z * wd == cs[top] * (n[top] * wd - wn)')
                groups[key].append((m, d, b, c, s, t, wn, wd, strip(z)))
                stats['forms'] += 1
    for key, rows in groups.items():
        for first, other in zip(rows, rows[1:]):
            m, d, b, c, s, t, wn, wd, N = first
            mm, dd, bp, cp, ss, tt, wwn, wwd, NN = other
            diff = abs(N - NN)
            require(abs(key.numerator * (wwn * wd - wn * wwd)) == diff * key.denominator * wd * wwd, 'exact obligation: abs(key.numerator * (wwn * wd - wn * wwd)) == diff * key.denominator * wd * wwd')
            stats['matched_comparisons'] += 1
            if abs(m - mm) >= 3:
                V2, V3 = (s, t) if m < mm else (ss, tt)
                require(diff * 2 * (mpz(1) << V2) * mpz(3) ** V3 >= D * (mpz(1) << J), 'exact obligation: diff * 2 * (mpz(1) << V2) * mpz(3) ** V3 >= D * (mpz(1) << J)')
                stats['separated_middle_bound'] += 1
            if d == dd and len({b, c, bp, cp}) == 4 and (abs(m - mm) <= 2):
                stats['same_d_four_distinct'] += 1
                stats['same_d_unequal_units'] += (s, t) != (ss, tt)
    print(json.dumps(dict(seed=seed, stage='matched_top', stats=dict(stats))), flush=True)
    last = byh[H + 98][-1]
    P = [g.mpq(1)]
    for a in src['w'][:last]:
        P.append(3 * P[-1] / (1 << a))
    pencils = defaultdict(list)
    for B in range(H + 34, H + 95):
        for d in range(1, 33):
            for b, c in product(byh[B], byh[B - d]):
                slope = ((1 << d) * P[b] - P[c]) / ((1 << d) - 1)
                pencils[slope].append((B, d, b, c))
                stats['lower_pencils'] += 1
    matches = []
    for rows in pencils.values():
        for a, b in combinations(rows, 2):
            B, d, i, j = a
            BB, e, ii, jj = b
            if abs(B - BB) > 2 or len({i, j, ii, jj}) < 4:
                continue
            require(d != e, 'exact obligation: d != e')
            v = g.mpq((1 << d) * n[i] - n[j], D * ((1 << d) - 1))
            vv = g.mpq((1 << e) * n[ii] - n[jj], D * ((1 << e) - 1))
            stats['four_distinct_constant_F'] += 1
            stats['four_distinct_zero_F'] += v == vv
            if len(matches) < 25:
                matches.append(dict(first=[B, d, i, j], second=[BB, e, ii, jj], constant=str(vv - v)))
    result = dict(seed=seed, stats=dict(stats), matches=matches)
    print(json.dumps(result), flush=True)
    return result
if __name__ == '__main__':
    out = {'sources': [run(s) for s in (1, 2472)]}
    (Path(__file__).resolve().parents[1] / 'output' / 'matched_top.json').write_text(json.dumps(out, indent=2))
