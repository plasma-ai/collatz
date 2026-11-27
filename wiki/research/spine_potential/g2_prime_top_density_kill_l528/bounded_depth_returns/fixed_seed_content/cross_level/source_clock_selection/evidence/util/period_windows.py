"""Exact finite checks for period windows; no infinite exclusion is asserted."""
from common import ROOT, BASE, TMP, need
from pathlib import Path
import json
from fractions import Fraction as F
from math import gcd
import sys
from arithmetic import pairs, record, lift

def main():
    D = json.loads((TMP / 'gebin.json').read_text())
    out = []
    count = 0
    lifts = 0
    for rec in D['floors']:
        z, K = (rec['z'], rec['k'])
        P = pairs(z, 7 * K)
        rows = []
        for i in range(K):
            ai, Ei, yi = P[7 * i]
            for j in range(i + 1, K + 1):
                aj, Ej, yj = P[7 * j]
                qL = 128 ** (j - i)
                A, B = (aj - qL * ai, Ej - qL * Ei)
                need(A > 0 and B > 0 and (yj > yi), 'A > 0 and B > 0 and (yj > yi)')
                need(A * z + B == 128 ** j * (yj - yi), 'A * z + B == 128 ** j * (yj - yi)')
                rr = record(z, A, B)
                need(rr['value'] > 0 and rr['Q'] <= z, "rr['value'] > 0 and rr['Q'] <= z")
                AP, BP = rr['primitive']
                need(AP % 2, 'AP % 2')
                rr.update(i=i, j=j, raw=[A, B], Q_fraction=rr['Q'] / z, real_center=F(B, A), lifts=[])
                localE = (Ej - 243 ** (j - i) * Ei) // 128 ** i
                localcenter = F(localE, 243 ** (j - i) - 128 ** (j - i))
                need(F(136, 115) <= localcenter <= F(172, 115), 'F(136, 115) <= localcenter <= F(172, 115)')
                need(F(B, A) == F(Ei, ai) + F(128, 243) ** i * localcenter, 'F(B, A) == F(Ei, ai) + F(128, 243) ** i * localcenter')
                for T in (7 * i, 7 * j):
                    ll = lift(z, T, AP, BP)
                    if ll is not None:
                        rr['lifts'].append(ll)
                        lifts += 1
                rows.append(rr)
                count += 1
        best = max(rows, key=lambda r: r['Q'])
        out.append(dict(k=K, z=z, rows=rows, best=best))
        print(dict(k=K, z=z, best_cuts=[best['i'], best['j']], primitive=best['primitive'], precision=best['precision'], Q=str(best['Q']), fraction=float(best['Q'] / z)))
    (TMP / 'moving_period.json').write_text(json.dumps(out, indent=2, default=str) + '\n')
    print('PASS', count, 'moving rows', lifts, 'paid same-direction lifts')
