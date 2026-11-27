"""First higher mixed correction after leaving the quartic lattice.

The low-time square supplies a bounded exact first nonlinear test while
the complete covariance directions and all product endpoints stay present.
"""
from fractions import Fraction as F
from pathlib import Path
import json
from . import growing_rank as G

C=G.C
OUT=Path(__file__).resolve().parents[1] / 'output'

def main():
    basis=[C.ONE]
    rows=[]
    old_alpha=None
    old_energy=None
    for N in [76,84,91]:
        p=G.positive_weight(N)
        low={k:v for k,v in p.items() if k[0]<=2}
        square=C.mul(low,low)
        basis.extend([p,square])
        print('candidate',N,'low',len(low),'square',len(square),'directions',len(basis),flush=True)
        row,alpha=G.fit(N,basis)
        row['low_terms']=len(low);row['square_terms']=len(square)
        if old_alpha is not None:
            carried,_=G.fit(N,basis,old_alpha+[F(0),F(0)])
            row['inherited']=carried
            row['forcing']=str(F(carried['energy'])-old_energy)
            row['new_credit']=str(F(carried['energy'])-F(row['energy']))
            row['net_increment']=str(F(row['energy'])-old_energy)
        print('nonlinear',N,row['energy_decimal'],row.get('net_increment','initial'),flush=True)
        rows.append(row);old_alpha=alpha;old_energy=F(row['energy'])
    old=json.loads((OUT/'growing_rank.json').read_text())['nested_returns']
    for row,linear in zip(rows,old):
        C.require(F(row['energy'])<F(linear['energy']),'strict higher mixed improvement')
    out=dict(source=871,cuts=[76,84,91],rows=rows,
             cumulative_increment=str(F(rows[-1]['energy'])-F(rows[0]['energy'])))
    (OUT/'quadratic_repair.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':
    main()
