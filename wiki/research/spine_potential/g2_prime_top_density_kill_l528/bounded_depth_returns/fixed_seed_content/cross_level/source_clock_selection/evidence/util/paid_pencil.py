"""Exact finite checks for paid pencil; no infinite exclusion is asserted."""
from common import ROOT, BASE, TMP, need
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
from arithmetic import pairs, form, record
from synchronized import make

def main():
    n = 695043993217074413482397858526745179
    u, v = (make(n, 126, 133, 1), make(n, 126, 133, 2))
    need(u and v and u['paid'] and v['paid'], "u and v and u['paid'] and v['paid']")
    need(u['E'] == v['E'] and u['C'] == v['C'], "u['E'] == v['E'] and u['C'] == v['C']")
    C = u['C']
    need((v['A'] - u['A'], v['B'] - u['B']) == (-6 * C, 6 * C * n), "(v['A'] - u['A'], v['B'] - u['B']) == (-6 * C, 6 * C * n)")
    lu, lv = (u['paid']['scalar'], v['paid']['scalar'])
    gu, gv = (u['full_content'], v['full_content'])
    cc = u['paid']['c']
    dd = v['paid']['c']
    need(len(cc) == len(dd), 'len(cc) == len(dd)')
    P = pairs(n + 1, 133 + len(cc) + 1)[133:]
    zero = [lv * gu * a - lu * gv * b for a, b in zip(cc, dd)]
    f0, f1 = (form(zero, P, 0), form(zero, P, 1))
    need(f0[0] % 2 == 0 and f0[0] * (n + 1) + f0[1] == 0, 'f0[0] % 2 == 0 and f0[0] * (n + 1) + f0[1] == 0')
    need(f1[0] * (n + 1) + f1[1] == 0, 'f1[0] * (n + 1) + f1[1] == 0')
    need(f1 == (-lu * lv * 6 * C, lu * lv * 6 * C * (n + 1)), 'f1 == (-lu * lv * 6 * C, lu * lv * 6 * C * (n + 1))')
    out = []
    for a in range(-5, 6):
        for b in range(-5, 6):
            if (a + b) % 2 != 1:
                continue
            row = [a * lv * gu * x + b * lu * gv * y for x, y in zip(cc, dd)]
            root, raw = (form(row, P, 0), form(row, P, 1))
            need(root[0] % 2 and root[0] * (n + 1) + root[1] == 0, 'root[0] % 2 and root[0] * (n + 1) + root[1] == 0')
            source = (a * u['A'] + b * v['A'], a * u['B'] + b * v['B'])
            shifted = (source[0], source[1] - source[0])
            need(raw == tuple((-lu * lv * x for x in shifted)), 'raw == tuple((-lu * lv * x for x in shifted))')
            rec = record(n + 1, *raw)
            need(rec['precision'] == u['row']['nu'], "rec['precision'] == u['row']['nu']")
            need(rec['value'], "rec['value']")
            content = gcd(*row)
            need(content % 2, 'content % 2')
            rec.update(a=a, b=b, row=row, root=root, raw=raw, price=sum(map(abs, row)), row_content=content, reduced_price=sum((abs(x // content) for x in row)))
            out.append(rec)
    best = max(out, key=lambda x: x['Q'])
    result = dict(n=n, T=133, u=u, v=v, zero=dict(row=zero, F0=f0, F1=f1, price=sum(map(abs, zero))), count=len(out), best=best)
    (TMP / 'paid_pencil.json').write_text(json.dumps(result, indent=2, default=str) + '\n')
    print(dict(count=len(out), zero_leading_even=True, best={key: best[key] for key in ('a', 'b', 'primitive', 'precision', 'Q', 'price', 'row_content', 'reduced_price')}))
    print('PASS full original paid pencil, exact zero boundary, odd initial roots and actual nonzero first failures')
