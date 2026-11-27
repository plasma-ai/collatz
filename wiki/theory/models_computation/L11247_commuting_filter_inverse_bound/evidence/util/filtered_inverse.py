"""Fully priced contact families from a Toeplitz-filtered square minor."""
import json
import math
import sys
from pathlib import Path
from flint import fmpq_mat, fmpz_mat

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[2]/'L11246_periodic_inverse_square_ideal/evidence/util'))
from bezout_test import fam, need, OWNER


def identity(n):
    return fmpz_mat([[int(i==j) for j in range(n)] for i in range(n)])


def construct(e,j,filter_coeffs,source=None,p=243,q=128,cap2=None):
    c,ps,zs,monos,linear,h=fam.matrices(e,j)
    need(h.det()!=0,'normal block')
    k,d=2*j-1,j+1
    f=filter_coeffs[:k]+[0]*max(0,k-len(filter_coeffs))
    need(f[0] in [-1,1],'integral unit filter')
    u=fmpz_mat([[f[i-r] if i>=r else 0 for r in range(k)] for i in range(k)])
    s=fmpz_mat([[int(i==r+1) for r in range(k)] for i in range(k)])
    need(u.det() in [-1,1] and u*s==s*u,'unit Toeplitz filter commutes with shift')
    filtered=u*c
    rr,rank=fmpq_mat(filtered).rref()
    need(rank==k,'filtered full rank')
    pivots=[next(col for col in range(rr.ncols()) if rr[row,col]) for row in range(k)]
    t=fmpz_mat([[filtered[row,col] for col in pivots] for row in range(k)])
    delta=abs(int(t.det()))
    ai=fmpq_mat(t).inv()*delta
    need(all(x.denominator==1 for row in ai.tolist() for x in row),'full adjugate integrality')
    ai=fmpz_mat([[int(x) for x in row] for row in ai.tolist()])
    a=ai*u
    cs=fmpz_mat([[c[row,col] for col in pivots] for row in range(k)])
    need(cs*a==delta*identity(k),'entire original contact inverse')
    paid_similarity=ai*s*t
    need(a*s*cs==paid_similarity,'filter coefficient cancellation at endpoint row')
    psel=fmpz_mat([ps.tolist()[col] for col in pivots])
    zsel=fmpz_mat([zs.tolist()[col] for col in pivots])
    grows=delta*zsel-paid_similarity.transpose()*psel
    rows=[list(map(int,row)) for row in grows.tolist() if any(row)]
    bound=4*(delta+max(fam.norm(col) for col in paid_similarity.transpose().tolist()))
    need(rows and max(map(fam.norm,rows))<=bound,'complete family coefficient payer')
    need(not any(fam.qd.efficient_contacts(e,fmpz_mat(rows),monos,k)),
         'every literal product contact')
    # Determinant replacement bounds both the scalar and shifted numerator.
    m2=max(sum(int(x)**2 for x in col) for col in t.transpose().tolist())
    need(bound**2<=16*(k+1)**2*m2**k,'exact Hadamard family payer')
    if cap2 is not None:
        need(all(sum(int(x)**2 for x in col)<=cap2 for col in filtered.transpose().tolist()),
             'uniform filtered convolution bound on every available column')
    if source is None:
        ys=fam.qd.native(e);source=ys[0]
    else:
        ys=fam.endpoints(e,source,p,q)
    need(all(sum(a*ys[i] for i,a in enumerate(row))!=0 for row in linear),
         'all boundary linear factors are nonzero at positive increasing endpoints')
    values=[sum(a*ys[i]*ys[t] for a,(i,t) in zip(row,monos)) for row in rows]
    need(all(v%q**k==0 for v in values),'whole-family endpoint conductor')
    useful=[i for i,v in enumerate(values) if v]
    need(useful,'nilpotent-shift family has an actual nonzero value')
    best=min(useful,key=lambda i:fam.norm(rows[i]))
    result=dict(J=j,D=d,K=k,word=e,p=p,q=q,source=str(source),
        filter_coeffs=f,selected_columns=pivots,minor_scalar=str(delta),
        image_invariants=list(map(str,fam.image_invariants(c))),
        filtered_minor_max_column_norm2=m2,cap2=cap2,
        raw_inverse_max_l1=max(fam.norm(col) for col in a.transpose().tolist()),
        family_bound=str(bound),coefficient_rate=math.log2(bound)/k,
        rows=len(rows),useful=len(useful),max_row_norm=max(map(fam.norm,rows)),
        selected_norm=fam.norm(rows[best]),selected_value=str(values[best]),
        selected_quadratic=rows[best],
        right_inverse=[[str(x) for x in row] for row in a.tolist()])
    if p==243:
        need(q==128 and source%115==106,'native ordinary coset')
        original=(36*source-251)//115
        lines=fam.qd.line_coeffs(e,d,2,monos)
        priced=[]
        for ix in useful:
            row=rows[ix]
            coeff=[sum(a*b for a,b in zip(row,line)) for line in lines]
            need(sum(a*original**i for i,a in enumerate(coeff))==(36*q**d)**2*values[ix],
                 'complete original identity')
            content=math.gcd(*coeff)
            need(content>0,'entire nonzero original content')
            primitive=[a//content for a in coeff]
            pv=sum(a*original**i for i,a in enumerate(primitive))
            precision=7*(k+2*d)+4-fam.qd.alg.valuation(content)
            need(precision<=0 or pv%(1<<precision)==0,'full primitive conductor')
            odd=content>>fam.qd.alg.valuation(content)
            strict=81*(source+1)**2*p**(2*d)*fam.norm(row)<q**(k+2*d)*odd
            priced.append(strict)
            if ix==best:
                result.update(original=str(original),content=str(content),
                    primitive=list(map(str,primitive)),precision=precision,
                    primitive_value=str(pv),strict_payer=strict)
        result['any_strict_payer']=any(priced)
    else:
        need((p,q,source)==(3,2,7),'same-source ceiling control')
        need(fam.norm(rows[best])*64*3**(2*d)>=2**(k+2*d),
             'fixed-source necessary coefficient price')
    return result


OUT = HERE.parent / 'output'

def main():
    OUT.mkdir(exist_ok=True)
    out=[]
    for d in [7,13,25,41]:
        j=d-1;per=[1,1,0,1]+[0]*(d-4)
        base=(per*4)[:3*j+1]
        for pos in [None,2*d,3*d-4]:
            e=base[:]
            if pos is not None:e[pos]^=1
            filt=[1]+[0]*(d-1)+[-2]
            result=construct(e,j,filt,cap2=(6+int(pos is not None))**3)
            result.update(group='periodic_defect',flip=pos)
            out.append(result)
            print({key:result[key] for key in ['D','flip','minor_scalar','image_invariants',
                'filtered_minor_max_column_norm2','family_bound','coefficient_rate',
                'rows','useful','selected_norm','strict_payer']},flush=True)
            (OUT/'filtered_inverse.json').write_text(json.dumps(out,indent=2)+'\n')
    for case in json.loads((OWNER/'evidence/assets/control_inverses.json').read_text()):
        if case['J']>16:continue
        d=case['J']+1
        result=construct(case['word'],case['J'],[1]+[0]*(d-1)+[-2],source=7,p=3,q=2)
        result.update(group='fixed_ceiling')
        out.append(result)
        print({key:result[key] for key in ['J','family_bound','coefficient_rate','selected_norm']},flush=True)
    (OUT/'filtered_inverse.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
