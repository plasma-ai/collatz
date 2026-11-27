"""Exact finite checks for synchronized; no infinite exclusion is asserted."""
from common import ROOT, BASE, TMP, need
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import levels as lr
from arithmetic import lift, val

def make(n, i, j, r):
    a, b = (lr.original(n, i), lr.original(n, j))
    need(a['X'] % 2 and b['X'] % 2 and (a['s'] < b['s']), "a['X'] % 2 and b['X'] % 2 and (a['s'] < b['s'])")
    O, L = (b['s'] - a['s'], j - i)
    q = a['s'] - r
    bi, bj = (i - (2 * r - 1), j - (2 * (r + O) - 1))
    if q <= 0 or not (1 <= bi <= i and 1 <= bj <= j) or 2 * 3 ** q <= max(a['X'], b['X']):
        return None
    left = lr.partial_rows(a, bi)[q]
    right = lr.partial_rows(b, bj)[q]
    need(left['Y'] == right['Y'] == 2 and left['k'] == right['k'] == 0, "left['Y'] == right['Y'] == 2 and left['k'] == right['k'] == 0")
    C = (b['C'] - 3 ** O * a['C']) // 2 ** i
    A = 2 * (2 ** L - 3 ** O) * 3 ** a['s'] - C * 3 ** r
    E = 2 ** (j + 1) * (a['X'] - b['X'])
    B = E - n * A
    need(A % 2 and C % 2 and E and (A < 0), 'A % 2 and C % 2 and E and (A < 0)')
    raw = lr.level_row(left, right)
    need(raw == (2 ** i * A, 2 ** i * B), 'raw == (2 ** i * A, 2 ** i * B)')
    g = gcd(A, B)
    need(g == gcd(A, abs(a['X'] - b['X'])) and g % 2, "g == gcd(A, abs(a['X'] - b['X'])) and g % 2")
    row = lr.pair(left, right)
    need((row['A'], row['B']) == (A // g, B // g), "(row['A'], row['B']) == (A // g, B // g)")
    need(row['nu'] == j + 1 + val(a['X'] - b['X']), "row['nu'] == j + 1 + val(a['X'] - b['X'])")
    shifted = (-row['A'], row['A'] - row['B'])
    price = lift(n + 1, j, *shifted)
    out = dict(n=n, i=i, j=j, r=r, q=q, left=left, right=right, C=C, A=A, B=B, E=E, full_content=g, row=row, J=lr.charge(left, right, row), shifted=shifted, Q_shift=F(2 ** row['nu'], sum(map(abs, shifted))), paid=price)
    return out

def bank(n, K):
    cache = {i: lr.original(n, 7 * i) for i in range(1, K + 1)}
    need(all((a['s'] == 5 * i and (i == K or a['X'] % 4 == 3) for i, a in cache.items())), "all((a['s'] == 5 * i and (i == K or a['X'] % 4 == 3) for i, a in cache.items()))")
    rows = []
    opt = []
    for i in range(1, K):
        for j in range(i + 1, K + 1):
            if cache[j]['X'] % 4 != 3:
                continue
            local = []
            for r in range(1, max(0, (7 * i - 3 * (j - i)) // 2) + 1):
                got = make(n, 7 * i, 7 * j, r)
                if got is not None:
                    need(got['row']['nu'] >= 7 * j + 3, "got['row']['nu'] >= 7 * j + 3")
                    if j < K:
                        need(got['paid'] is not None, "got['paid'] is not None")
                    local.append(got)
            rows.extend(local)
            if local:
                best = max(local, key=lambda x: x['Q_shift'])
                opt.append(dict(i=i, j=j, count=len(local), r=best['r'], Q=best['Q_shift'], nu=best['row']['nu'], g=best['full_content'], price=best['paid']['price'] if best['paid'] else None))
    return dict(n=n, K=K, count=len(rows), pair_optima=opt, best=max(rows, key=lambda x: x['Q_shift']) if rows else None, rows=rows)

def main():
    sources = [(9197231643956315, 9), (695043993217074413482397858526745179, 20)]
    reports = [bank(*s) for s in sources]
    (TMP / 'synchronized_top.json').write_text(json.dumps(reports, indent=2, default=str) + '\n')
    for b in reports:
        best = b['best']
        print(dict(n=b['n'], K=b['K'], rows=b['count'], pairs=len(b['pair_optima']), best=None if best is None else dict(i=best['i'], j=best['j'], r=best['r'], q=best['q'], Q=str(best['Q_shift']), Qn=str(best['row']['Q']), nu=best['row']['nu'], g=best['full_content'], primitive=best['shifted'], price=best['paid']['price'] if best['paid'] else None)))
        print('adjacent', [(r['i'], r['j'], str(r['Q']), r['r']) for r in b['pair_optima'] if r['j'] == r['i'] + 1])
    print('PASS synchronized literal top rows, same-source nonzero evaluation, complete content, and full paid lift')
