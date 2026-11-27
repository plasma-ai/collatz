"""Replay full controls and test the precise limits of last-layer selection."""
from fractions import Fraction
from math import comb
from pathlib import Path
import importlib.util
import json

HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'output'
spec=importlib.util.spec_from_file_location('window_coset',HERE/'binary_cosets.py')
w=importlib.util.module_from_spec(spec)
spec.loader.exec_module(w)
x,c,b,t,p=w.x,w.c,w.b,w.t,w.p


def full_cycles():
    reports=[]
    d,s,N=5,4,29
    for name,a,C in [('positive_three',3,2),('signed_three',3,-4),('positive_five',5,4)]:
        gs=[2**k if name=='positive_three' else 2**(k//2)
            if name=='signed_three' else 2**(3*(k//2)) for k in range(N)]
        variables=[(j,i) for j in range(d+1) for i in range(s+j+1)]
        powers=[p.pow_series(gs,j,N) for j in range(d+1)]
        columns=[[powers[j][k-i] if k>=i else 0 for k in range(N)]
                 for j,i in variables]
        K=b.kernel(columns,N)
        images=[]
        for v in K:
            poly=[0]*(d+1)
            for coefficient,(j,i) in zip(v,variables):
                scale=coefficient*2**i*a**(s+j-i)*(a-2)**(d-j)
                for k in range(j+1):
                    poly[k]+=scale*comb(j,k)*(-1)**k
            images.append(poly)
        values=[p.eval_poly(v,C) for v in images]
        w.need(not any(values),'complete cycle image keeps its actual root')
        w.need(w.class_lattice(K,values,30) is None,
               'cycle has no occupied nonzero binary value coset')
        reports.append(dict(name=name,multiplier=a,C=C,rank=len(K),binary_class_empty=True))
    # Reconstruct source seven again from the literal word and affine banks.
    word=list(map(int,'111010010001010'))
    powers,carries=[1],[0]
    state=7
    for clock,bit in enumerate(word):
        w.need(state%2==bit,'source-seven complete literal realization')
        state=(3*state+1)//2 if bit else state//2
        powers.append(powers[-1]*(3 if bit else 1))
        carries.append(3**bit*carries[-1]+bit*2**clock)
    banks=[(Fraction(powers[clock],2**(clock+depth)),
            Fraction(carries[clock]+2**clock,2**(clock+depth)))
           for clock,depth in ((0,3),(4,1),(7,1),(11,1))]
    weights=[629,-963,295,195]
    scales=[9,1,1,1]
    w.need(sum(a*v for a,v in zip(weights,[1,3,7,1]))==0,'complete toll cancellation')
    slope=sum(a*q*row[0] for a,q,row in zip(weights,scales,banks))
    constant=sum(a*q*row[1] for a,q,row in zip(weights,scales,banks))
    w.need((slope,constant)==(Fraction(9,4096),Fraction(-63,4096)),
           'source-seven determinant reconstructed without an assumed answer')
    w.need(slope*7+constant==0,'actual source-seven root is preserved')
    return reports


def finite_budget():
    # Exact witnesses are inputs; every consumed property is recomputed from
    # the entire literal source and modular lattice, not a cached pass count.
    records=json.loads((HERE.parent/'assets/binary_witnesses.json').read_text())
    w.need(records['input']==['actual',62,5,4,29], 'retained budget witness has the declared source and full contact')
    data=w.full_data('actual',62,5,4,29)
    v0=records['first_witness']
    v4=records['last_witness']
    polys=[]
    for h,v in [(0,v0),(4,v4)]:
        w.need(all(x.dot(v,row)==0 for row in zip(*data['columns'])),
               'budget-control witness obeys the entire source contact')
        poly=t.image_row(v,data['variables'],data['d'],data['s'])
        w.need(p.v2(p.eval_poly(poly,data['C']))==data['nu']+h,
               'budget-control witness is in the exact claimed binary layer')
        polys.append(poly)
    A=400
    w.need(x.dot(v0,v0)<A*A,'the first selected layer fits the fixed Euclidean allowance')
    offset,lattice,modulus,_=w.class_lattice(data['K'],data['values'],data['oldnu']-1)
    q=[Fraction(v) for v in records['odd_dual']]
    w.need(all(x.dot(q,v).denominator==1 for v in lattice),
           'budget-control lower certificate pairs integrally on the WHOLE class kernel')
    paired=2*x.dot(q,offset)
    w.need(paired.denominator==1 and int(paired)%2,
           'budget-control lower certificate detects the final binary class')
    w.need(4*A*A*x.dot(q,q)<1,
           'every final-layer representative exceeds the fixed allowance')
    p0,g0=p.primitive(polys[0]); p4,g4=p.primitive(polys[1])
    v0order=p.v2(p.eval_poly(p0,data['C']))
    v4order=p.v2(p.eval_poly(p4,data['C']))
    w.need(v4order>=v0order and
           (1<<(v4order-v0order))*x.norm(p0)<x.norm(p4),
           'best raw coefficient layer need not improve the primitive original-image price')
    return dict(allowance=A,first_squared=x.dot(v0,v0),
                final_lower_squared=str(1/(4*x.dot(q,q))),
                first_primitive=p0,last_primitive=p4,
                first_content=g0,last_content=g4)


def fixed_phase():
    records=[]
    for H in [1,7,1024,1<<40]:
        v=[1,H]
        dual=[Fraction(a,2*(1+H*H)) for a in v]
        w.need(x.dot(dual,[2*a for a in v])==1,'complete rank-one dual generator')
        w.need(x.dot(dual,v)==Fraction(1,2),'character order is always two')
        w.need(x.dot(v,v)*x.dot(dual,dual)==Fraction(1,4),
               'unbounded primal cost with fixed phase order and sharp dual price')
        records.append(dict(H=str(H),primal_squared=str(1+H*H),
                            dual_squared=str(x.dot(dual,dual))))
    return records


def main():
    OUT.mkdir(exist_ok=True)
    data=dict(cycles=full_cycles(),budget=finite_budget(),phase=fixed_phase())
    data.update(checks=w.CHECKS,helper_checks=x.CHECKS+c.CHECKS+b.CHECKS+t.CHECKS+p.CHECKS)
    (OUT/'coset_controls.json').write_text(json.dumps(data,indent=2)+'\n')
    print('PASS',w.CHECKS,'direct checks',flush=True)


if __name__=='__main__':
    main()
