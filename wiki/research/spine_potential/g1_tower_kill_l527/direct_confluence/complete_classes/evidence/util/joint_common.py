"""First test: Schur blocks in wall/reset coordinates at order 116 and the first order change.
Exact rational arithmetic; reuses the retained evidence helpers read-only."""
import sys,json
from pathlib import Path
EV=Path(__file__).resolve().parents[3]/'evidence'
sys.path.insert(0,str(EV/'util'))
from grade_classes import odd_dual,complete_even_counts
from value_classes import (require,contacts,contact,rows,pair,image,price,fmpq,fmpq_poly,
                           fmpz_mat,dot,orbit_data,v2,norm1,fiber_setup,affine_cvp,mrows)
from flint import fmpq_mat
from math import isqrt

x0=int(json.loads((EV/'assets/block_phases.json').read_text())['source_realizer'])
C0=x0+1
G=62; wc=1<<31
cs,us=orbit_data(x0,130)
F=fmpq_poly(cs)

def embed(rr,n):
    U=pair(rr,n)
    return [wc*x for x in rows([U],G)[0]]+list(image(U,G))

def setup(n,N):
    bs=contacts(F,n,N)
    delta,u,L,R2=fiber_setup(bs,n,C0)
    return dict(n=n,N=N,rank=len(bs),delta=delta,nu=v2(delta),u=u,L=L)

def klass(S,t):
    h=t-S['nu']; require(h>=0,'class level available')
    q=1<<h; n=S['n']
    basis=mrows(fmpz_mat([embed(r,n) for r in S['L']+[[2*q*x for x in S['u']]]]).lll())
    target=embed([q*x for x in S['u']],n)
    return basis,target

def solve(basis,target,initial=None):
    ans,cert=affine_cvp(target,basis,cap=200000,initial=initial)
    dual=odd_dual(target,basis)
    return ans,cert,dual

def decode(vec):
    coeff=[x//wc for x in vec[:-2]]
    return coeff

def margin_of(vec):
    U=pair(decode(vec),G)
    return price(U,G,C0)['margin']

def guaranteed(t,norm2):
    return t-isqrt(2*int(fmpq(norm2))).bit_length()

def coords(vec,basis):
    gram=fmpq_mat([[dot(a,b) for b in basis] for a in basis])
    return fmpq_mat([[dot(vec,b) for b in basis]])*gram.inv()

def split_basis(newbasis,pimap):
    """Unimodular change of basis so that the last rows span ker(pimap) and first rows map to HNF."""
    P=fmpz_mat([pimap(v) for v in newbasis])
    H,T=P.hnf(transform=True)
    require(H==T*P and abs(T.det())==1,'unimodular quotient split')
    nb=[[sum(int(T[i,k])*newbasis[k][j] for k in range(len(newbasis))) for j in range(len(newbasis[0]))] for i in range(len(newbasis))]
    ext=[nb[i] for i in range(len(nb)) if any(H[i,j]!=0 for j in range(H.ncols()))]
    old=[nb[i] for i in range(len(nb)) if all(H[i,j]==0 for j in range(H.ncols()))]
    quot=[[int(H[i,j]) for j in range(H.ncols())] for i in range(H.nrows()) if any(H[i,j]!=0 for j in range(H.ncols()))]
    return old,ext,quot

def schur(oldbasis,ext,oldtarget,dualw):
    A=fmpq_mat([[dot(a,b) for b in oldbasis] for a in oldbasis])
    B=fmpq_mat([[dot(a,e) for e in ext] for a in oldbasis])
    D=fmpq_mat([[dot(a,b) for b in ext] for a in ext])
    Ai=A.inv()
    S=D-B.transpose()*Ai*B
    alpha=coords(oldtarget,oldbasis)
    m=fmpq_mat([[dot(dualw,b)] for b in oldbasis])
    j=fmpq_mat([[dot(dualw,e)] for e in ext])
    require(all(m[i,0].denominator==1 for i in range(m.nrows())) and all(j[i,0].denominator==1 for i in range(j.nrows())),'integral dual evaluations')
    par=sum(m[i,0]*alpha[0,i] for i in range(m.nrows()))
    y=B.transpose()*Ai*m
    first=(m.transpose()*Ai*m)[0,0]
    res=j-y
    second=(res.transpose()*S.inv()*res)[0,0]
    require(first+second==dot(dualw,dualw),'exact Schur identity (13) at the minimizer')
    return dict(m=[int(m[i,0]) for i in range(m.nrows())],j=[int(j[i,0]) for i in range(j.nrows())],
                twice_parity=str(2*par),y=[str(y[i,0]) for i in range(y.nrows())],
                first=str(first),second=str(second),
                S=[[str(S[i,k]) for k in range(S.ncols())] for i in range(S.nrows())],
                Sdet=str(S.det()))



def floor_log2(value):
    q=fmpq(value)
    require(q>0,'positive rational logarithm argument')
    a,b=int(q.numerator),int(q.denominator)
    k=a.bit_length()-b.bit_length()
    if (a < (b<<k)) if k>=0 else ((a<<(-k)) < b):
        k-=1
    return k

def checked_kernel(equations,columns=None):
    if not equations:
        return [[int(i==j) for i in range(columns)] for j in range(columns)]
    A=fmpz_mat(equations).transpose()
    HM,U=A.hnf(transform=True)
    require(HM==U*A,'exact complete HNF transform')
    piv=[next(j for j in range(HM.ncols()) if HM[i,j]) for i in range(HM.nrows())
         if any(HM[i,j] for j in range(HM.ncols()))]
    require(all(a<b for a,b in zip(piv,piv[1:])),'independent HNF image rows')
    ans=[[int(U[i,j]) for j in range(U.ncols())] for i in range(HM.nrows())
         if all(HM[i,j]==0 for j in range(HM.ncols()))]
    if ans:
        sf=fmpz_mat(ans).snf()
        require(all(sf[i,j]==int(i==j) for i in range(sf.nrows()) for j in range(sf.ncols())),
                'complete primitive kernel')
    require(len(ans)+len(piv)==A.nrows(),'complete kernel rank')
    return ans

import common
common.kernel=checked_kernel
