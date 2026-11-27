"""Exact finite checks for content congruence; no infinite exclusion is asserted."""
from common import ROOT, BASE, TMP, need
from math import gcd
from pathlib import Path
import json
from arithmetic import val
from synchronized import bank

def main():
    report = []
    for n, K in ((9197231643956315, 9), (695043993217074413482397858526745179, 20)):
        b = bank(n, K)
        for row in b['rows']:
            need(row['j'] == row['i'] + 7, "row['j'] == row['i'] + 7")
            i = row['i'] // 7
            D = row['right']['X'] - row['left']['X']
            a2, a3 = (val(D), val(D, 3))
            u = D // (2 ** a2 * 3 ** a3)
            r, q, c = (row['r'], row['q'], row['C'])
            g = gcd(u, 230 * 3 ** q + c)
            need(row['full_content'] == 3 ** min(r, a3) * g, "row['full_content'] == 3 ** min(r, a3) * g")
            need(gcd(230 * c, 230 * 3 ** q + c) == 1, 'gcd(230 * c, 230 * 3 ** q + c) == 1')
            if c == 287:
                need((230 * 3 ** q + c) % 13, '(230 * 3 ** q + c) % 13')
            report.append(dict(n=n, i=i, r=r, q=q, c=c, D=D, v2=a2, v3=a3, u=u, G=g, content=row['full_content'], missed_odd_part=u // g))
    residues = {}
    for c in (251, 287):
        residues[c] = [(230 * 3 ** q + c) % 13 for q in range(3)]
    need(residues[287] == [10, 2, 4] and residues[251] == [0, 5, 7], 'residues[287] == [10, 2, 4] and residues[251] == [0, 5, 7]')
    (TMP / 'content_congruence.json').write_text(json.dumps(dict(rows=report, mod13=residues), indent=2) + '\n')
    print(json.dumps(dict(rows=report, mod13=residues), indent=2))
    print('PASS exact nonternary content formula and phase-dependent order-of-three obstruction')
