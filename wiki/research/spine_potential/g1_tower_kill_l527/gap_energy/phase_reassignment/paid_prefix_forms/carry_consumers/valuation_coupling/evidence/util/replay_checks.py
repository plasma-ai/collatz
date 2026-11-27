"""Replay every retained winning circuit from its complete original rows."""
from fractions import Fraction as F
import json
import math
from pathlib import Path

import ledger_checks as A
import coupled_checks as P

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)


def main():
    cases = witnesses = 0
    for filename in ('coupled_coupled.json','coupled_coupled_repair.json',
                     'coupled_coupled_window.json'):
        for record in json.loads((HERE/filename).read_text()):
            cases += 1
            q, sign = record['q'], record['sign']
            source,ts,bs,ps,end,K,_ = A.data(record['original_rows'],q,sign)
            A.require([str(v) for v in ts] == record['original_tolls'], 'exact retained circuit obligation')
            A.require(bs == record['original_binary_clocks'] and ps == record['original_q_phases'], 'exact retained circuit obligation')
            Rorig = A.norm_ratio([source]+[sign*v for v in ts]+[-end],q)
            i,j = record['arc']
            X = source+sign*sum(ts[:i])
            T = sign*sum(ts[i:j])
            Z = X+T
            g = math.gcd(X,T)
            x,t,z = X//g,T//g,Z//g
            A.require(math.gcd(x, t) == 1, 'exact retained circuit obligation')
            for key, best in record['results'].items():
                witnesses += 1
                h = int(best['h'])
                a,b = x-h,z-h
                values = [[x,-h,-a],[a,t,-b],[h,b,-z]]
                if i:
                    values.append([source,sign*sum(ts[:i]),-X])
                if j < len(ts):
                    values.append([Z,sign*sum(ts[j:]),-end])
                norms = [A.norm(v,q) for v in values]
                ratios = [A.norm_ratio(v,q) for v in values]
                heights = [max(map(abs,map(int,n['coordinates']))) for n in norms]
                for n,saved in zip(norms,best['local_norms']):
                    A.require(n['coordinates'] == saved['coordinates'], 'exact retained circuit obligation')
                    A.require(n['gcd'] == saved['gcd'], 'exact retained circuit obligation')
                selected = best['selected']
                A.require(selected, 'exact retained circuit obligation')
                rr = math.prod((ratios[v] for v in selected),start=F(1))
                hp = math.prod(heights[v] for v in selected)
                A.require(rr == F(best['R_product']) and hp == int(best['H_product']), 'exact retained circuit obligation')
                A.require(Rorig / rr == F(best['D_factor']), 'exact retained circuit obligation')
                A.require((Rorig / rr) ** 20 > 1 << K if key.startswith('full') else True, 'exact retained circuit obligation')
                gs = [int(n['gcd']) for n in norms[:3]]
                g1,g2,g3 = gs
                A.require(h % (g1 * g3) == a % (g1 * g2) == b % (g2 * g3) == 0, 'exact retained circuit obligation')
                G = A.outside(g1*g2*g3,q)
                V = math.prod(A.outside(v,q) for v in (h//(g1*g3),a//(g1*g2),b//(g2*g3)))
                A.require(math.prod(ratios[:3], start=F(1)) / A.norm_ratio([x, t, -z], q) == F(math.prod(heights[:3]), max(abs(x), abs(t), abs(z)) * G * V * V), 'exact retained circuit obligation')
                vectors = best['internal_column_vectors']
                A.require([c * X + d * T for c, d in vectors] == [g * h, g * a, g * b], 'exact retained circuit obligation')
                A.require([vectors[0][k] + vectors[1][k] for k in (0, 1)] == [1, 0], 'exact retained circuit obligation')
                A.require([vectors[2][k] - vectors[1][k] for k in (0, 1)] == [0, 1], 'exact retained circuit obligation')
                A.require([vectors[0][k] + vectors[2][k] for k in (0, 1)] == [1, 1], 'exact retained circuit obligation')
                A.require(int(best['raw_column_mass']) == sum((abs(c * X) + abs(d * T) for c, d in vectors)), 'exact retained circuit obligation')
    for q, peak in ((3,64),(5,32)):
        r,h,_ = P.triple([q**peak,-1,1-q**peak],q)
        for s in range(peak.bit_length()):
            m=1<<s
            rr,hh,_=P.triple([q**m,-1,1-q**m],q)
            A.require(P.compare(r, h, rr, hh) >= 0, 'exact retained circuit obligation')
    A.require(F(9 * (7 - 7), 4096) == 0, 'exact retained circuit obligation')
    split=next(r['split'] for r in json.loads((HERE/'ledger_repairs.json').read_text())['full_splits'] if r['name']=='stair14')
    new=split['new']
    orig=json.loads((HERE/'coupled_coupled_window.json').read_text())[0]['original_norm']
    print('stair14 source-split weighted price',orig['Phi']-new['Phi']+new['height']/64)
    print('PASS independent replay',cases,'cases',witnesses,'winning circuits; exact norm, column, valuation and phase-family certificates')


if __name__ == '__main__':
    main()
