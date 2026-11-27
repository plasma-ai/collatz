"""Exact finite checks for period determinants; no infinite exclusion is asserted."""
from common import ROOT, BASE, TMP, need
from pathlib import Path
from math import gcd
from fractions import Fraction as F
import json

def main():
    data = json.loads((TMP / 'gebin.json').read_text())
    report = []
    for src in data['rows']:
        p, q = (243, 128)
        z, K = (src['z'], src['k'])
        eps = [(m['c'] - 136) // 36 for m in src['macros']]
        a, E = (1, 0)
        forms = []
        for j, ep in enumerate(eps):
            a, E = (p * a, p * E + (136 + 36 * ep) * q ** j)
            forms.append((a - q ** (j + 1), E))
        rows = []
        for j in range(1, K):
            A, B = forms[j - 1]
            C, D = forms[j]
            contrast = (p ** j - q ** j) * eps[j] - (p - q) * sum((eps[l] * p ** (j - 1 - l) * q ** l for l in range(j)))
            weighted = (p - q) * sum((p ** (j - 1 - l) * q ** l for l in range(j) if eps[l] != eps[j]))
            need(abs(contrast) == weighted, 'abs(contrast) == weighted')
            det = A * D - B * C
            need(det == 36 * q ** j * contrast, 'det == 36 * q ** j * contrast')
            need((det == 0) == all((ep == eps[j] for ep in eps[:j])), '(det == 0) == all((ep == eps[j] for ep in eps[:j]))')
            if det:
                need(abs(det) >= 36 * (p - q) * q ** (2 * j - 1), 'abs(det) >= 36 * (p - q) * q ** (2 * j - 1)')
            gi, gj = (gcd(A, B), gcd(C, D))
            primdet = det // (gi * gj)
            li = src['macros'][j - 1]['first_return_lift']
            lj = src['macros'][j]['first_return_lift']
            need(li is not None and lj is not None, 'li is not None and lj is not None')
            lam_i, lam_j = (li['scalar'], lj['scalar'])
            paid_det = li['raw'][0] * lj['raw'][1] - li['raw'][1] * lj['raw'][0]
            need(paid_det == lam_i * lam_j * primdet, 'paid_det == lam_i * lam_j * primdet')
            common = gcd(lam_i, lam_j)
            rows.append(dict(j=j, det=det, gi=gi, gj=gj, primitive_det=primdet, raw_area_scaled=str(F(abs(det), q ** (2 * j))), primitive_area_scaled=str(F(abs(primdet), q ** (2 * j))), paid_scalars=[lam_i, lam_j], paid_det=paid_det, common_output_content=common, divided_bank_det=paid_det // common ** 2, original_rows=[li['c'], lj['c']], prices=[li['price'], lj['price']]))
        report.append(dict(k=K, z=z, eps=eps, rows=rows))
    (TMP / 'two_bank.json').write_text(json.dumps(report, indent=2) + '\n')
    print('PASS', sum((len(r['rows']) for r in report)), 'binary mismatch determinants, primitive contents and actual paid banks')
