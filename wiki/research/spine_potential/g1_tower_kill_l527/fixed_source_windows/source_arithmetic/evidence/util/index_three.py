"""Re-derive the incoming index-three accounting on retained finite inputs.

Scaling tests use the same 82-row source. Rounding also tests independent
vectors of index 2^k inside the contact lattice, not an integral basis.
"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd, log2, isqrt
from flint import fmpz_mat, fmpq_mat
import json
import quotient_attack as qa

from common import OUT as HERE
model=qa.model
need=model.need


def source_form(d,a,rho,rows,banks):
    L=d['L'];P,C,K=model.compose(3,rows[:L])
    Ar,Br=qa.dot(a,d['acols']),qa.dot(a,d['ell'])
    g=gcd(Ar,Br);need(g>0,'nonzero pair content')
    A,B=Ar//g,Br//g
    Q=sum((x*y for x,y in zip(a,d['w'])),F())
    Pv=F(Br,3**d['H'])
    endpoint=F(3**d['H'],g)*Q*F(3**16,3**P)*2**K*banks[L]
    residual=F(3**d['H'],g)*(Q*3**16*F(C,3**P)-Pv)
    need(A*rho+B==endpoint-residual,'both complete residuals')
    e=d['E']-model.vp(g,2)
    need(model.vp(endpoint,2)>=e and model.vp(residual,2)>=e,'primitive full precision')
    need(A%3==0 and B%3 and A*rho+B,'integer nonroot')
    W=sum((abs(x)*y for x,y in zip(a,d['w'])),F())
    return dict(A=A,B=B,g=g,e=e,W=W,gain=e-log2(max(abs(A),abs(B))),s=model.vp(Br,3))


def main():
    depths=[16+i+isqrt(i) for i in range(83)]
    rows=[(depths[i],1,depths[i+1]+1) for i in range(82)]
    rho,anchors=model.source(rows,depths);banks=[a[2] for a in anchors]
    guards=json.loads((qa.ROOT/'wiki/theory/g1_tower/L11702_bounded_binary_basis_phase/evidence/assets/homogeneous_guards.json').read_text())
    scaling=[]
    for rec in guards:
        r=rec['r'];d=qa.build(r,[1]*82)
        a=list(map(int,rec['coefficients']))
        f=source_form(d,a,rho,rows,banks)
        need(f['s']==0,'retained homogeneous ternary unit')
        b=[3**(d['G']-1)*x for x in a]
        ff=source_form(d,b,rho,rows,banks)
        need((f['A'],f['B'],f['e'])==(ff['A'],ff['B'],ff['e']), 'scaling keeps primitive pair and precision')
        need(ff['s']==d['G']-1 and ff['g']==f['g']*3**(d['G']-1),'entire rescaled content')
        need(str(f['A'])==rec['A'] and str(f['B'])==rec['B'],'retained primitive coordinates')
        T=d['E']-log2(3)*(d['n']*(d['m']+17)+1)
        scaling.append(dict(r=r,primitive_gain=f['gain'],scaled_logW=model.lg(ff['W']),
                            index_three_gain_lower=T-model.lg(ff['W'])))
    rounding=[]
    for r in (2,4,8):
        d=qa.build(r,[1]*82);n=d['n'];G=d['G']
        p=next(i for i in range(1,n+1) if d['ev'][i]%3)
        initial=[3**(G-1)*x for x in d['rows'][p]]
        C=model.congruence(fmpz_mat(d['rows'][1:]),d['ell'],3,G)
        reduced=model.reduce(d,[[int(C[i,j]) for j in range(n+1)] for i in range(n)])
        # These vectors do not form an integral basis of K_G.
        bb=[[2*x for x in row] for row in reduced]
        coordinates=fmpq_mat([initial[1:]])*fmpq_mat([row[1:] for row in bb]).inv()
        integers=[model.nearest(F(str(coordinates[0,i]))) for i in range(n)]
        u=[initial[j]-sum(integers[i]*bb[i][j] for i in range(n)) for j in range(n+1)]
        need(u[0]==0 and model.vp(qa.dot(u,d['ell']),3)==G-1,'rounding retains nonzero index-three coset')
        need(all(qa.dot(u,row)%2**bits==0 for row,bits in d['obligations']),'whole binary membership')
        W=sum((abs(x)*y for x,y in zip(u,d['w'])),F())
        norms=[sum((abs(x)*y for x,y in zip(row,d['w'])),F()) for row in bb]
        need(W<=sum(norms,F())/2<=F(n,2)*max(norms),'independent-vector k/2 rounding')
        f=source_form(d,u,rho,rows,banks)
        rounding.append(dict(r=r,rank=n,independent_sublattice_index=str(2**n),
                             rounded_logW=model.lg(W),bound_logW=model.lg(F(n,2)*max(norms)),
                             primitive_gain=f['gain']))
    out=dict(scaling=scaling,independent_rounding=rounding,
             scope='elementary accounting only; no cofinal minimum or nearest-vector estimate')
    (HERE/'index_three.json').write_text(json.dumps(out,indent=2))
    print(json.dumps(out,indent=2),flush=True)


if __name__=='__main__':main()
