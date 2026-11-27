"""Full nontruncation classes on one fixed expanding formal source.

The integer residue Cmod is used only below its certified modulus. No ordinary
integer orbit or canonical real evaluation bound is inferred from it.
"""
from pathlib import Path
from math import isqrt
import json
import joint_common as H
from joint_common import (setup,klass,solve,decode,pair,contact,image,price,
                        require,fmpq,fmpq_poly,v2)
import common
from flint import fmpz_mat

def checked_kernel(equations,columns=None):
    if not equations:
        return [[int(i==j) for i in range(columns)] for j in range(columns)]
    A=fmpz_mat(equations).transpose()
    HM,U=A.hnf(transform=True)
    require(HM==U*A,'exact HNF transform identity')
    pivots=[next(j for j in range(HM.ncols()) if HM[i,j])
            for i in range(HM.nrows()) if any(HM[i,j] for j in range(HM.ncols()))]
    require(all(a<b for a,b in zip(pivots,pivots[1:])),'independent nonzero HNF rows')
    ans=[[int(U[i,j]) for j in range(U.ncols())] for i in range(HM.nrows())
         if all(HM[i,j]==0 for j in range(HM.ncols()))]
    # An exact small-rank saturation check avoids det(U)'s enormous modular
    # height bound. H=UA proves rank(A)>=len(pivots); these primitive kernel
    # rows prove the reverse bound. Primitivity and equal rational span then
    # identify the ENTIRE integer kernel, without a large determinant.
    if ans:
        snf=fmpz_mat(ans).snf()
        require(all(snf[i,j]==int(i==j) for i in range(snf.nrows()) for j in range(snf.ncols())),
                'Smith invariants certify primitive kernel rows')
    require(len(ans)+len(pivots)==A.nrows(),'full kernel dimension')
    return ans

common.kernel=checked_kernel

HERE=Path(__file__).resolve().parents[1]/'output'
HERE.mkdir(parents=True,exist_ok=True)
precision=1024
modulus=1<<precision
cs=[0]*1400
k=E=0
anchors=[]
for i in range(1,100):
    d=i+8
    e=(3**d).bit_length()-1-d-1
    if k+d>=len(cs):
        first_omitted_v=k+d+E
        break
    k+=d
    cs[k]=2**E*(2**e-1)
    E+=e
    anchors.append((i,k,E,d))
require(first_omitted_v>=precision,'all omitted coefficients are beyond the one fixed precision')
Cmod=(-sum(c*pow(2,j,modulus)*pow(pow(3,j,modulus),-1,modulus)
           for j,c in enumerate(cs) if c))%modulus
H.C0=Cmod
H.F=fmpq_poly(cs)
out=dict(precision=precision,Cmod=Cmod,source='d_i=i+8; e_i=floor(log2(3/2)*d_i)-1',rows=[])
for i,extra in ((10,2),(10,5),(15,2),(15,5)):
    _,k,E,d=anchors[i-1]
    N=k+d+1
    n=(N+1)//2+extra
    H.G=n
    H.wc=1<<n
    print('BUILD',i,n,N,flush=True)
    S=setup(n,N)
    # Same natural tail valuation as the fully retained truncation at this cut.
    t=N+E
    require(S['nu']<=t<precision,'full nontruncation class at certified original valuation')
    basis,target=klass(S,t)
    ans,cert,dual=solve(basis,target)
    require(cert['exact_minimum'] and dual['exact_minimum'],'complete formal class minima')
    coeff=decode(ans)
    U=pair(coeff,n)
    contact(U,H.F,n,N)
    a,b=image(U,n)
    require(v2(a*Cmod+b)==t,'exact formal valuation below the fixed source precision')
    pp=price(U,n,Cmod)
    row=dict(i=i,n=n,N=N,G=n,weight_bits=n,t=t,nu=S['nu'],rank=S['rank'],
             guaranteed=t-isqrt(2*int(fmpq(cert['norm2']))).bit_length(),
             margin=pp['margin'],coefficients=coeff,primitive_image=pp['primitive_image'],
             norm2=cert['norm2'],dual_minimum2=dual['minimum2'],
             primal_nodes=cert['nodes'],dual_nodes=dual['nodes'],exact=True)
    out['rows'].append(row)
    print('FORMAL CONTACT',{key:row[key] for key in ('i','n','N','t','nu','rank','guaranteed','margin',
                                                   'primal_nodes','dual_nodes')},flush=True)
    (HERE/'formal_contacts.json').write_text(json.dumps(out,indent=2))

if __name__ == "__main__":
    from common import C
    raise SystemExit(C.finish())
