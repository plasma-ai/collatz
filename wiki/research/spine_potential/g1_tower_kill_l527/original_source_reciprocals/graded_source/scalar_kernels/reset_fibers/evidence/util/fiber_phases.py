"""Whole coefficient-fiber phase and the new value quotient.

Tests whether exact annihilation of all coefficient-fiber Gram phases leaves
a new value class. No quotient or denominator is discarded before pricing.
"""
from math import comb,gcd
from pathlib import Path
import importlib.util
import json

from flint import fmpz_mat
from tools import evidence_parser

HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'output'
spec=importlib.util.spec_from_file_location('constructor',HERE/'boundary_constructor.py')
c=importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)
b,t,p=c.b,c.t,c.p


def trial(kind,seed,d,s,N):
    _,_,variables,columns=b.blocks(d+1,s,N+2,kind,seed)
    columns=[v[:N] for v in columns]
    oldcount=sum(s+j+1 for j in range(d+1))
    Kold=b.kernel(columns[:oldcount],N)
    K=b.kernel(columns,N)
    outputs=[t.image_row(v,variables,d+1,s) for v in K]
    hb,zeros=c.transformed_hnf(outputs,K)
    image=[v for v,_ in hb]
    Z=c.lll_basis([v for _,v in zeros])
    pairings=[[sum(x*y for x,y in zip(v,z)) for z in Z] for v in K]
    relations=b.kernel(pairings,len(Z))
    orth=[c.combine(v,K) for v in relations]
    c.need(len(orth)==d+2,'entire integral orthogonal section has the full image rank')
    c.need(all(sum(x*y for x,y in zip(v,z))==0 for v in orth for z in Z),
           'complete integral section annihilates every coefficient-fiber phase')
    orthimage=b.hnf([t.image_row(v,variables,d+1,s) for v in orth],d+2)
    c.need(all(b.member(v,image) for v in orthimage),'orthogonal section lies in the original raw image')
    oldimages=[t.image_row(v,variables[:oldcount],d,s) for v in Kold]
    detimage=abs(int(fmpz_mat(image).det()))
    detorth=abs(int(fmpz_mat(orthimage).det()))
    c.need(detorth%detimage==0,'whole phase-annihilator quotient index integral')
    C=seed+1 if kind=='actual' else p.source_residue(max(512,p.v2(detorth)+32),kind)
    delta=gcd(*[p.eval_poly(v,C) for v in image])
    odelta=gcd(*[p.eval_poly(v,C) for v in orthimage])
    olddelta=gcd(*[p.eval_poly(v,C) for v in oldimages])
    nu,onu,oldnu=map(p.v2,[delta,odelta,olddelta])
    c.need(odelta%delta==0,'whole phase-zero value ideal is a subideal')
    return dict(source=kind,seed=seed,d=d,s=s,N=N,zero_image_rank=len(Z),
                value_orders=dict(old=oldnu,new=nu,phase_zero=onu),
                new_value_quotient_bits=oldnu-nu,remaining_binary_quotient_bits=max(0,oldnu-onu),
                phase_quotient_index_bits=(detorth//detimage).bit_length(),
                phase_quotient_binary_index=p.v2(detorth//detimage),
                phase_zero_value_ratio=str(odelta//delta),
                phase_zero_value_ratio_odd_bits=((odelta//delta)>>p.v2(odelta//delta)).bit_length(),
                raw_image=image,phase_zero_image=orthimage)


def controls():
    records=[]
    d,s,N=4,4,29
    for name,multiplier,C in [('positive_three',3,2),('signed_three',3,-4),('positive_five',5,4)]:
        gs=[2**k if name=='positive_three' else 2**(k//2) if name=='signed_three' else 2**(3*(k//2))
            for k in range(N)]
        variables=[(j,i) for j in range(d+2) for i in range(s+j+1)]
        powers=[p.pow_series(gs,j,N) for j in range(d+2)]
        columns=[[powers[j][k-i] if k>=i else 0 for k in range(N)] for j,i in variables]
        oldcount=sum(s+j+1 for j in range(d+1))
        Kold=b.kernel(columns[:oldcount],N)
        K=b.kernel(columns,N)
        _,zeros=c.transformed_hnf([v[oldcount:] for v in K],K)
        c.need(b.hnf([v[:oldcount] for _,v in zeros],oldcount)==b.hnf(Kold,oldcount),
               'control retains the entire old boundary kernel')
        images=[]
        for v in K:
            poly=[0]*(d+2)
            for coefficient,(j,i) in zip(v,variables):
                scale=coefficient*2**i*multiplier**(s+j-i)*(multiplier-2)**(d+1-j)
                for k in range(j+1):
                    poly[k]+=scale*comb(j,k)*(-1)**k
            c.need(p.eval_poly(poly,C)==0,'complete control boundary value character is identically zero')
            images.append(poly)
        image=b.hnf(images,d+2)
        c.need(len(image)==d+1,'complete cycle image retains exactly its actual-root hyperplane')
        records.append(dict(source=name,multiplier=multiplier,C=C,d=d+1,s=s,N=N,
                            kernel_rank=len(K),image_rank=len(image),new_value_class=False))
    return records


def main():
    evidence_parser(__doc__).parse_args()
    OUT.mkdir(exist_ok=True)
    answers=[]
    for args in [('actual',62,4,4,29),('half',None,4,4,29),
                 ('actual',62,6,6,54),('ramp',None,6,6,54),('actual',27,6,6,62)]:
        result=trial(*args)
        answers.append(result)
        print(json.dumps({k:result[k] for k in ('source','seed','N','value_orders',
                                               'new_value_quotient_bits','remaining_binary_quotient_bits',
                                               'phase_quotient_index_bits','phase_quotient_binary_index',
                                               'phase_zero_value_ratio_odd_bits')}),flush=True)
        (OUT/'fiber_phases.json').write_text(json.dumps(dict(cases=answers,checks=c.CHECKS),indent=2)+'\n')
    control_results=controls()
    (OUT/'fiber_phases.json').write_text(json.dumps(dict(cases=answers,controls=control_results,
        checks=c.CHECKS,helper_checks=b.CHECKS+t.CHECKS+p.CHECKS),indent=2)+'\n')
    print('PASS',c.CHECKS,'direct checks;',b.CHECKS+t.CHECKS+p.CHECKS,'helper checks',flush=True)


if __name__=='__main__':
    main()
