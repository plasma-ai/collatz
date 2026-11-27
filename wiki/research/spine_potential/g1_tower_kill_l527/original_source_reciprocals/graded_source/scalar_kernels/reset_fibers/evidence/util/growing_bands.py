"""Changing degree across complete reset boundaries, with paid old images."""
from fractions import Fraction
from pathlib import Path
import json

import reset_transport as c
from flint import fmpz_mat
from tools import evidence_parser


def divide_root(v,C):
    v=v[:]
    while len(v)>1 and v[-1]==0:
        v.pop()
    r=0
    start=sum(map(abs,v))
    while len(v)>1 and c.p.eval_poly(v,C)==0:
        q=[0]*(len(v)-1)
        q[-1]=v[-1]
        for j in range(len(q)-2,-1,-1):
            q[j]=v[j+1]+C*q[j+1]
        c.need(v[0]==-C*q[0],'exact actual-root quotient')
        c.need(sum(map(abs,q))*(C-1)<=sum(map(abs,v)), 'paid root division norm bound')
        v=q
        r+=1
    value=c.p.eval_poly(v,C)
    c.need(value!=0,'peeling stops at a genuine nonzero value')
    primitive,g=c.p.primitive(v)
    value=c.p.eval_poly(primitive,C)
    e=c.p.v2(value)
    bits=sum(map(abs,primitive)).bit_length()
    degree=len(primitive)-1
    c.need(2**e<=abs(value)<=max(1,C**degree)*sum(map(abs,primitive)), 'peeled value obeys one-source integer ceiling')
    return dict(multiplicity=r,degree=degree,source_order=e,norm_bits=bits,
                gain=str(Fraction(e-bits,max(1,degree))),
                initial_norm=str(start),polynomial=list(map(str,primitive)))


def run():
    evidence_parser(__doc__).parse_args()
    c.OUT.mkdir(exist_ok=True)
    result=[]
    fixtures=[('ramp',None),('half',None),('actual',62),('actual',27)]
    # R_j=j(j+3)/2; retain all rows including the reset deposit at R_j.
    for kind,seed in fixtures:
        previous=None
        for d,j in [(6,8),(7,9),(8,10)]:
            N=j*(j+3)//2+1
            fs,gs=c.source_data(kind,seed,N+2)
            image,raw=c.contact(gs,d,d,N)
            c.need(image is not None,'declared growing band full rank')
            a=c.p.v2(abs(int(fmpz_mat(image).det())))
            rho=seed+1 if kind=='actual' else c.p.source_residue(a+16,kind)
            prices=c.t.priced_basis(image,N,kind,seed)
            row=dict(source=kind,seed=seed,d=d,N=N,full_image=image,
                     jets=c.jets(image,rho),prices=prices)
            if previous is not None:
                old=previous['full_image']
                generated=c.b.hnf([v+[0] for v in old]+[[0]+v for v in old],d+1)
                generated=c.b.odd_image(generated,d+1)
                exps=[]
                for v in generated:
                    lo,hi=-1,a
                    while hi-lo>1:
                        mid=(hi+lo)//2
                        if c.b.member([x*2**mid for x in v],image):
                            hi=mid
                        else:
                            lo=mid
                    c.need(c.b.member([x*2**hi for x in v],image),'whole old-image conductor paid')
                    c.need(hi==0 or not c.b.member([x*2**(hi-1) for x in v],image),'old-row conductor exact')
                    exps.append(hi)
                tau=max(exps)
                row['old_row_conductors']=exps
                row['old_whole_conductor']=tau
                row['common_contact_increase']=N-previous['N']
                scaled=[[x*2**tau for x in v] for v in generated]
                row['paid_old_prices']=c.t.priced_basis(scaled,N,kind,seed)
            if kind=='actual':
                reduced,trans=fmpz_mat(image).lll(transform=True)
                c.need(trans*fmpz_mat(image)==reduced and abs(int(trans.det()))==1,'whole growing image unimodular reduction')
                row['root_peeling']=[divide_root(v,rho) for v in c.t.rows(reduced)]
            print(kind,seed,d,N,'index',a,'old',row.get('old_whole_conductor'),
                  'gain',prices.get('admissible_root_free_gain'),
                  'actual',prices.get('best_nonroot_actual_gain'),flush=True)
            result.append(row)
            previous=row
    out=dict(rows=result,checks=c.CHECKS,helper_checks=c.b.CHECKS+c.t.CHECKS+c.p.CHECKS)
    (c.OUT/'growing_bands.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS',out['checks'],'checks; helper checks',out['helper_checks'],flush=True)


if __name__=='__main__':
    run()
