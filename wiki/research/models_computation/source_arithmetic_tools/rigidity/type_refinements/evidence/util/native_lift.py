"""A complete 5-integral lift in the refined native GE contact space.

The extra conductor is bought by coefficient choice.  Every denominator,
full original gcd and final native coefficient-sum guard is checked.
"""
from common import OUT, require
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
import importlib.util
import json
from flint import fmpz_mat,fmpq_mat
from sympy import Matrix

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('pc',HERE/'conductor.py')
pc=importlib.util.module_from_spec(spec)
spec.loader.exec_module(pc)
pq=pc.pq


def main():
    _,word=pq.prefix(9,8,891711488,18)
    p,q,chart=pq.local.core.NATIVE[1]
    a,b,h=chart
    ys=pq.local.core.realized(p,q,word,chart)
    rec=pc.work('native_guard_input',p,q,chart,ys,word,13,6,5)
    groups,mat=pq.local.grouped(word,13,6,5)
    bb=pq.local.core.rows(pq.local.core.kernel(mat))
    slope=[a*sum(p**j*q**(12-j) for j in group) for group in groups]
    weights=[F(9*sum(ys[j] for j in group),q**6) for group in groups]
    images=[[pq.dot(row,slope),pq.dot(row,weights)] for row in bb]
    require(all(F(x).denominator==1 for row in images for x in row), 'native_lift: all((F(x).denominator == 1 for row in images for x in row))')
    aug=fmpz_mat([[int(x) for x in row]+[int(i==j) for j in range(len(bb))]
        for i,row in enumerate(images)]).hnf()
    packed=pq.local.core.rows(aug)
    piv=[r for r in packed if any(r[:2])]
    zero=[r for r in packed if not any(r[:2])]
    lattice=[r[:2] for r in piv]
    require(lattice==[[115,1026],[0,1035]], 'native_lift: lattice == [[115, 1026], [0, 1035]]')
    lifts=[[sum(r[2+i]*bb[i][j] for i in range(len(bb))) for j in range(len(groups))] for r in piv]
    zeros=[[sum(r[2+i]*bb[i][j] for i in range(len(bb))) for j in range(len(groups))] for r in zero]
    require(len(zeros)==2, 'native_lift: len(zeros) == 2')
    for z in zeros:
        require(pq.dot(z,slope)==pq.dot(z,weights)==0, 'native_lift: pq.dot(z, slope) == pq.dot(z, weights) == 0')
    center=list(map(F,rec['center_coefficients']))
    correction=list(map(F,rec['correction_coefficients']))
    radial=F(rec['continuous']); C=F(rec['correction_cost'])
    xstar=F(rec['center_slope'])
    # A congruence class of odd u has mesh 50.  The target price loss is
    # at most 2^-12 before the localized zero-image correction.
    extra=0
    while 25*C>F(2**extra,2**12):
        extra+=1
    v=2**extra
    residue=15*v%25
    if residue%2==0:
        residue+=25
    u=residue+50*pq.nearest((v*xstar-residue)/50)
    require(u%2 and (u-15*v)%25==0, 'native_lift: u % 2 and (u - 15 * v) % 25 == 0')
    require(abs(F(u,v)-xstar)<=F(25,v), 'native_lift: abs(F(u, v) - xstar) <= F(25, v)')
    desired=[v*x+(u-v*xstar)*z for x,z in zip(center,correction)]
    require(pq.dot(desired,slope)==u and pq.dot(desired,weights)==v, 'native_lift: pq.dot(desired, slope) == u and pq.dot(desired, weights) == v')
    inverse=fmpq_mat(lattice).inv()
    coords=[sum(F(x)*pq.ff(inverse[i,j]) for i,x in enumerate((u,v))) for j in range(2)]
    require(all(x.denominator%5 for x in coords), 'native_lift: all((x.denominator % 5 for x in coords))')
    particular=[sum(x*r[j] for x,r in zip(coords,lifts)) for j in range(len(groups))]
    delta=Matrix([x-y for x,y in zip(desired,particular)])
    solved,params=Matrix(zeros).T.gauss_jordan_solve(delta)
    require(not params.rows, 'native_lift: not params.rows')
    coeff=[pq.ff(x) for x in solved]
    Zbudget=sum(sum(abs(x)*w for x,w in zip(z,weights)) for z in zeros)
    precision=0
    while Zbudget>F(2**(precision+1)*v,2**12):
        precision+=1
    approx=[F(pq.nearest(x*2**precision),2**precision) for x in coeff]
    selected=[particular[j]+sum(x*z[j] for x,z in zip(approx,zeros)) for j in range(len(groups))]
    require(all(x.denominator%5 for x in selected), 'native_lift: all((x.denominator % 5 for x in selected))')
    require(pq.dot(selected,slope)==u and pq.dot(selected,weights)==v, 'native_lift: pq.dot(selected, slope) == u and pq.dot(selected, weights) == v')
    cost=sum(abs(x)*w for x,w in zip(selected,weights))/v
    require(radial<=cost<=radial+F(2,2**12), 'native_lift: radial <= cost <= radial + F(2, 2 ** 12)')
    row=[F(0)]*13
    for x,g in zip(selected,groups):
        for j in g:
            row[j]=x
    D=lcm(*(x.denominator for x in row))
    integer=[int(x*D) for x in row]
    require(D%5 and sum(integer)%5 and gcd(*integer)==1, 'native_lift: D % 5 and sum(integer) % 5 and (gcd(*integer) == 1)')
    paid=pq.local.core.full_pair(ys,word,integer,p,q,chart,6)
    require(paid['full_gcd']==D, "native_lift: paid['full_gcd'] == D")
    require(paid['primitive_value']==2**(128+extra), "native_lift: paid['primitive_value'] == 2 ** (128 + extra)")
    require(paid['actual_v2']==128+extra, "native_lift: paid['actual_v2'] == 128 + extra")
    require(F(36*q**12*paid['price'],D*2**(128+extra))==cost, "native_lift: F(36 * q ** 12 * paid['price'], D * 2 ** (128 + extra)) == cost")
    out=dict(p=p,q=q,chart=chart,word=word,source=ys[0],n=13,k=6,ell=5,
        integer_image_lattice=lattice,zero_image_rows=zeros,
        continuous=str(radial),correction_cost=str(C),u=u,v=v,
        native_K=128,coefficient_generated_extra=extra,
        zero_image_precision=precision,normalized_price=str(cost),
        rational_type_row=list(map(str,selected)),clearing=D,
        coefficient_sum_mod5=sum(integer)%5,full_price=paid)
    (OUT / 'native_lift.json').write_text(json.dumps(out,indent=2)+'\n')
    print('NATIVE GUARDED', 'extra',extra,'zero-image-precision',precision,
        'price',float(cost),'D v2',(D&-D).bit_length()-1,
        'sum mod5',sum(integer)%5,flush=True)


if __name__=='__main__':
    main()
