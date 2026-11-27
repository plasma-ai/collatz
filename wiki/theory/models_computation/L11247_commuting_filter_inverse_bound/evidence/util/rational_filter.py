"""Exact least-squares Toeplitz filters and bottleneck independent columns.

These are author tests of an explicit possible supplier. Real-word acquisition
and a uniform radius bound are not inferred from any finite outputs.
"""
import json
import math
import random
import sys
from pathlib import Path
from flint import fmpz_mat, fmpq_mat

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[2]/'L11246_periodic_inverse_square_ideal/evidence/util'))
from bezout_test import fam,need,OWNER


def selection(original,filtered):
    # The filter is invertible. Rank tests stay on small integer columns;
    # all filtered norm squares have one common denominator.
    norms=[sum(int(x)**2 for x in col) for col in filtered.transpose().tolist()]
    order=sorted(range(original.ncols()),key=lambda i:norms[i])
    sorted_mat=fmpq_mat([[original[r,i] for i in order] for r in range(original.nrows())])
    rr,rank=sorted_mat.rref()
    need(rank==original.nrows(),'selected columns span all contacts')
    pivots=[order[next(i for i in range(original.ncols()) if rr[r,i])]
            for r in range(original.nrows())]
    radius2=max(norms[i] for i in pivots)
    return pivots,radius2,max(norms)


def trial(e,j,label):
    c,ps,zs,monos,linear,h=fam.matrices(e,j)
    k=c.nrows()
    if not h.det():return None
    w=c*c.transpose()
    gram=fmpz_mat([[sum(w[r-i,r-a] for r in range(max(i,a),k))
                   for a in range(k)] for i in range(k)])
    # Solve the strictly convex problem min f^T G f with f_0=1.
    last=fmpq_mat([[gram[i,a] for a in range(1,k)] for i in range(1,k)])
    rhs=fmpq_mat([[-gram[i,0]] for i in range(1,k)])
    tail=last.solve(rhs)
    f=[1]+[tail[i,0] for i in range(k-1)]
    ff=fmpq_mat([[v] for v in f])
    grad=gram*ff
    need(all(grad[i,0]==0 for i in range(1,k)),'exact constrained optimum equations')
    den=math.lcm(*(int(x.denominator) if hasattr(x,'denominator') else 1 for x in f))
    nums=[int(den*x) for x in f]
    u=fmpz_mat([[nums[i-r] if i>=r else 0 for r in range(k)] for i in range(k)])
    filt=u*c
    energy_num=sum(int(x)**2 for row in filt.tolist() for x in row)
    need(energy_num==grad[0,0]*den**2 and energy_num<=gram[0,0]*den**2,
         'exact energy and improvement')
    oldsel,oldr,oldmax=selection(c,c)
    newsel,newrnum,newmaxnum=selection(c,filt)
    t=fmpz_mat([[filt[r,i] for i in newsel] for r in range(k)])
    cs=fmpz_mat([[c[r,i] for i in newsel] for r in range(k)])
    delta=abs(int(cs.det()))
    raw=fmpq_mat(cs).inv()*delta
    need(all(x.denominator==1 for row in raw.tolist() for x in row),
         'all rational filter denominators cancel from original inverse')
    raw=fmpz_mat([[int(x) for x in row] for row in raw.tolist()])
    s=fmpz_mat([[int(i==a+1) for a in range(k)] for i in range(k)])
    need(u*s==s*u and all(u[i,i]==den for i in range(k)),
         'scaled unit filter commutes with shift, determinant den^K')
    cross=raw*s*cs
    need(t*cross==delta*s*t,'exact filtered adjugate identity without rational inversion')
    bound=4*(delta+max(sum(abs(int(x)) for x in col) for col in cross.transpose().tolist()))
    need(bound**2*den**(2*k)<=16*(k+1)**2*newrnum**k,
         'rational filtered Hadamard family payer')
    psel=fmpz_mat([[ps[col,i] for i in range(ps.ncols())] for col in newsel])
    zsel=fmpz_mat([[zs[col,i] for i in range(zs.ncols())] for col in newsel])
    rows=delta*zsel-cross.transpose()*psel
    rowlist=rows.tolist()
    need(max(fam.norm(row) for row in rowlist)<=bound,'full integer endpoint payer')
    need(not any(fam.qd.efficient_contacts(e,rows,monos,k)),'whole family contacts')
    if label in ['control','fixed_ceiling_extended']:
        ys=fam.endpoints(e,7,3,2);p,q=3,2
    else:
        ys=fam.qd.native(e);p,q=243,128
    mv=fmpz_mat([[ys[a]*ys[b]] for a,b in monos])
    values=rows*mv
    useful=[i for i in range(k) if values[i,0]]
    need(useful and all(int(values[i,0])%q**k==0 for i in range(k)),
         'same positive original, useful family and complete endpoint conductor')
    best=min(useful,key=lambda i:fam.norm(rowlist[i]))
    price=dict(source=str(ys[0]),useful=len(useful),selected_norm=fam.norm(rowlist[best]),
               selected_value=str(values[best,0]))
    if p==243:
        d=j+1;original=(36*ys[0]-251)//115
        lines=fam.qd.line_coeffs(e,d,2,monos)
        pc=[sum(int(a)*b for a,b in zip(rowlist[best],line)) for line in lines]
        need(sum(a*original**i for i,a in enumerate(pc))==(36*q**d)**2*int(values[best,0]),
             'complete original polynomial')
        content=math.gcd(*pc);primitive=[a//content for a in pc]
        pv=sum(a*original**i for i,a in enumerate(primitive))
        precision=7*(k+2*d)+4-fam.qd.alg.valuation(content)
        need(precision<=0 or pv%(1<<precision)==0,'primitive original conductor')
        odd=content>>fam.qd.alg.valuation(content)
        paid=81*(ys[0]+1)**2*p**(2*d)*price['selected_norm']<q**(k+2*d)*odd
        price.update(original=str(original),content=str(content),primitive=list(map(str,primitive)),
                     precision=precision,strict_payer=paid)
    result=dict(label=label,J=j,K=k,word=e,filter=list(map(str,f)),
        raw_radius2=str(oldr),filtered_radius2=f'{newrnum}/{den**2}',
        raw_radius=float(oldr)**.5,filtered_radius=float(fmpq_mat([[newrnum]] )[0,0]/den**2)**.5,
        max_filtered_radius=float(fmpq_mat([[newmaxnum]])[0,0]/den**2)**.5,
        native_threshold_pass=newrnum*243**2<128**4*den**2,
        selected_columns=newsel,minor_scalar=str(delta),family_bound=str(bound),
        filter_energy=str(grad[0,0]),raw_energy=str(gram[0,0]),price=price,
        right_inverse=[[str(x) for x in row] for row in raw.tolist()])
    return result


OUT = HERE.parent / 'output'

def main():
    OUT.mkdir(exist_ok=True)
    cases=[]
    for label in ['native','control']:
        cases.extend((case['word'],case['J'],label) for case in
            json.loads((OWNER/f'evidence/assets/{label}_inverses.json').read_text())
            if case['J'] in [3,8,12,16,24])
    # Different finite native originals, deliberately not one infinite source.
    rng=random.Random(913)
    for j in [32,48]:
        while True:
            e=[rng.randrange(2) for _ in range(3*j+1)]
            h=fmpz_mat([[e[i+r] for r in range(j+1)] for i in range(j+1)])
            if h.det():break
        cases.append((e,j,'finite_random_word'))
    for target in [32,48]:
        for j in range(target,target+6):
            ys=[7];e=[]
            for _ in range(3*j+1):
                e.append(ys[-1]%2);ys.append((3*ys[-1]+e[-1])//2)
            h=fmpz_mat([[e[i+r] for r in range(j+1)] for i in range(j+1)])
            if h.det():
                cases.append((e,j,'fixed_ceiling_extended'));break
    out=[]
    for e,j,label in cases:
        result=trial(e,j,label)
        if result is None:continue
        out.append(result)
        print({key:result[key] for key in ['label','J','raw_radius','filtered_radius',
            'max_filtered_radius','native_threshold_pass','family_bound']},flush=True)
        (OUT/'rational_filter.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
