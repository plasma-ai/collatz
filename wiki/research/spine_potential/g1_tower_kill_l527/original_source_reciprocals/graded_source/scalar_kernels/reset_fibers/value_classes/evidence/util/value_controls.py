"""Actual cycle controls and finite-realizer precision boundaries."""
from pathlib import Path
import importlib.util
import json
from math import comb, gcd, log2
from fractions import Fraction

HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'output'
spec=importlib.util.spec_from_file_location('dyadic_value',HERE/'dyadic_sections.py')
y=importlib.util.module_from_spec(spec)
spec.loader.exec_module(y)
x,c,b,t,p=y.x,y.c,y.b,y.t,y.p


def cycles():
    reports=[]
    d,s,N=5,4,29
    for name,a,C in [('positive_three',3,2),('signed_three',3,-4),('positive_five',5,4)]:
        gs=[2**k if name=='positive_three' else 2**(k//2) if name=='signed_three' else 2**(3*(k//2)) for k in range(N)]
        variables=[(j,i) for j in range(d+1) for i in range(s+j+1)]
        powers=[p.pow_series(gs,j,N) for j in range(d+1)]
        columns=[[powers[j][k-i] if k>=i else 0 for k in range(N)] for j,i in variables]
        K=b.kernel(columns,N)
        images=[]
        for v in K:
            poly=[0]*(d+1)
            for coefficient,(j,i) in zip(v,variables):
                scale=coefficient*2**i*a**(s+j-i)*(a-2)**(d-j)
                for k in range(j+1):
                    poly[k]+=scale*comb(j,k)*(-1)**k
            x.need(p.eval_poly(poly,C)==0,'cycle has no nonzero actual-value fiber')
            images.append(poly)
        rank=len(b.hnf(images,d+1))
        x.need(rank==d,'cycle keeps its complete actual-root hyperplane')
        reports.append(dict(control=name,multiplier=a,C=C,image_rank=rank,delta=0))
    word=list(map(int,'111010010001010'))
    powers,carries=[1],[0]
    state=7
    for clock,bit in enumerate(word):
        x.need(state%2==bit,'source-seven literal parity realization')
        state=(3*state+1)//2 if bit else state//2
        powers.append(powers[-1]*(3 if bit else 1))
        carries.append(3**bit*carries[-1]+bit*2**clock)
    banks=[(Fraction(powers[clock],2**(clock+depth)),
            Fraction(carries[clock]+2**clock,2**(clock+depth)))
           for clock,depth in ((0,3),(4,1),(7,1),(11,1))]
    weights=[629,-963,295,195]
    scales=[9,1,1,1]
    x.need(sum(v*a for v,a in zip(weights,[1,3,7,1]))==0,'source-seven complete toll annihilator')
    slope=sum(v*a*row[0] for v,a,row in zip(weights,scales,banks))
    constant=sum(v*a*row[1] for v,a,row in zip(weights,scales,banks))
    x.need((slope,constant)==(Fraction(9,4096),Fraction(-63,4096)), 'source-seven affine form reconstructed from the whole prefix')
    x.need(7*slope+constant==0,'source-seven admissible root retained')
    return reports


def finite_residue():
    records=[]
    # The SAME formal ramp contact matrix, different finite 2-adic centers.
    for B in (64,96):
        data=x.setup('ramp',None,5,4,29,precision=B)
        C=data['C']
        rho=p.source_residue(1024,'ramp')
        x.need((rho-C)%(1<<B)==0,'surrogate agrees with the formal source to its declared precision')
        images=[t.image_row(v,data['variables'],5,4) for v in data['K']]
        hb,_=c.transformed_hnf(images,data['K'])
        basis,lifts=zip(*hb)
        target_poly=[Fraction(0)]*5+[Fraction(data['delta'],C**5)]
        coordinates=c.row_coordinates(target_poly,basis)
        target=c.combine(coordinates,lifts)
        trials=[]
        for h in (0,16,32,64,128,256,512):
            lift,poly,primitive,content,error=y.round_to_target(data,h,target)
            formal_value=p.eval_poly(poly,rho)%(1<<1024)
            surrogate_value=p.eval_poly(poly,C)
            formal_order=p.v2(formal_value) if formal_value else 1024
            surrogate_order=p.v2(surrogate_value)
            x.need((formal_value-surrogate_value)%(1<<B)==0,'finite-center evaluation agreement has its full but finite scope')
            if surrogate_order<B:
                x.need(formal_order==surrogate_order,'valuations below the common cutoff are invariant')
            trials.append(dict(exponent=h,surrogate_order=surrogate_order,formal_order=formal_order,
                               polynomial=poly,content=content,
                               source_gain=(formal_order-p.v2(content)-log2(x.norm(primitive)))/5,
                               surrogate_gain=(surrogate_order-p.v2(content)-log2(x.norm(primitive)))/5))
        x.need(any(v['formal_order']!=v['surrogate_order'] for v in trials),'dyadic surrogate price does not transfer beyond finite precision')
        records.append(dict(precision=B,C=str(C),delta=str(data['delta']),cases=trials))
        print('FORMAL',B,[(v['exponent'],v['surrogate_order'],v['formal_order']) for v in trials],flush=True)
    return records


def main():
    OUT.mkdir(exist_ok=True)
    a=cycles()
    f=finite_residue()
    (OUT/'value_controls.json').write_text(json.dumps(dict(cycles=a,formal=f,checks=x.CHECKS,helper_checks=c.CHECKS+b.CHECKS+t.CHECKS+p.CHECKS),indent=2)+'\n')
    print('PASS',x.CHECKS,'direct checks',flush=True)


if __name__=='__main__':
    main()
