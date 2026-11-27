"""Preserve one actual affine row, retain the full native ideal, pay height.

The row supplies nonvanishing.  This permits the weaker condition
gamma^{-1}P in R_mu instead of mu R_mu and removes the unnecessary mu^K
index.  It is a certificate remainder, not a new valid cycle.
"""

from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import json

import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
from first_tests import (X, source, frac, valuation, native, root_bounds,
                         square_bounds, need, odd_word)
from local_ideal_repair import as_integer_matrix, nearest, babai


def one_case(name,w,mu=3,c=1):
    K,A,B,D,xs,t,T,SX,f = source(w,mu,c)
    need(K>1 and gcd(A,K)==1,"coprime field")
    coeff = list(reversed(t))
    M = sp.Matrix(K,K,lambda r,j: sp.Rational(coeff[(r-j)%K])*(2**A if r<j else 1))
    Mi = M.inv()
    N0 = frac(M.det())
    # The strongest available nonclosing row. All source labels and closure
    # still enter T; the remainder is required to preserve only this row.
    j = max(range(K-1),key=lambda i: K*B[i]+(K-1-i)*A)
    d = K-1-j
    free = [i for i in range(K) if i!=d-1]
    V = sp.zeros(K,K-1)
    for col,i in enumerate(free):
        V[i,col] = 1
        if i==d:
            V[d-1,col] = mu
    need(all(v==0 for v in V.row(d-1)-mu*V.row(d)),"preserved actual affine row")
    inverse_restricted = Mi*V
    a = max([0]+[-valuation(frac(v),mu) for v in inverse_restricted if v])
    modmu = mu**a
    R = inverse_restricted.applyfunc(lambda v: int(sp.numer(modmu*v))*
                                    pow(int(sp.denom(modmu*v)),-1,modmu)%modmu)
    Jmu = hermite_normal_form((modmu*sp.eye(K-1)).row_join(R.T))
    H = as_integer_matrix(modmu*Jmu.inv().T)
    Hi = H.inv()
    lo,hi = root_bounds(K,A)
    weights = [nearest(lo**i*2**20) for i in range(K)]
    need(weights==[nearest(hi**i*2**20) for i in range(K)],"certified weights")
    e0 = valuation(N0,2)
    ceiling = K*B[j]+d*A
    above = [max(0,-(-(ceiling+1-i*A)//K)) for i in range(K)]
    need((c*2**B[j]) % 2**min(above[d],above[d-1]) != 0,
         "inconsistent preserved row above the exact ceiling")
    q = lcm(*(v.denominator for v in coeff))
    records = []
    for target_e in sorted({min(e0+1,ceiling),ceiling}):
        ss_full = [max(0,-(-(target_e-i*A)//K)) for i in range(K)]
        ss,residues = [],[]
        for i in free:
            if i==d:
                s = ss_full[d-1]
                mod2 = 2**s
                residue = (coeff[d-1].numerator*pow(coeff[d-1].denominator,-1,mod2)
                           *pow(mu,-1,mod2))%mod2
                need((residue*coeff[d].denominator-coeff[d].numerator)%2**ss_full[d]==0,
                     "row-compatible two-adic class")
            else:
                s = ss_full[i]
                mod2 = 2**s
                residue = coeff[i].numerator*pow(coeff[i].denominator,-1,mod2)%mod2
            ss.append(s)
            residues.append(residue)
        L2 = sp.diag(*(2**s for s in ss))
        common = lcm(2**max(ss),abs(int(H.det())))
        J = hermite_normal_form(as_integer_matrix((common*L2.inv()).row_join(common*Hi.T)))
        L = as_integer_matrix(common*J.inv().T)
        need(abs(int(L.det()))==2**sum(ss)*abs(int(H.det())),"complete intersection index")
        z0 = []
        for s,res in zip(ss,residues):
            mod2=2**s
            z=res*pow(modmu,-1,mod2)%mod2
            if 2*z>mod2:
                z-=mod2
            z0.append(modmu*z)
        z0=sp.Matrix(z0)
        p0=V*z0
        red,U=(L.T*V.T*sp.diag(*weights)).lll_transform()
        Lred=L*U.T
        target=[F(weights[i])*(coeff[i]-int(p0[i])) for i in range(K)]
        bz=babai([[int(v) for v in red.row(i)] for i in range(K-1)],target)
        z=z0+Lred*bz
        p=V*z
        quotient=Mi*p
        need(all(not v or valuation(frac(v),mu)>=0 for v in quotient),"local ideal")
        residual=[coeff[i]-int(p[i]) for i in range(K)]
        need(residual[d-1]-mu*residual[d]==c*2**B[j],"nonzero actual forcing")
        need(all(not v or K*valuation(v,2)+i*A>=target_e
                 for i,v in enumerate(residual)),"two-adic target")
        P=sum(int(v)*X**i for i,v in enumerate(p))
        Nt=frac(sp.resultant(f,T-P,X))
        need(Nt!=0 and valuation(Nt,mu)>=valuation(N0,mu),"nonzero and no native loss")
        need(valuation(Nt,2)>=target_e,"norm two-adic gain")
        Nc=frac(sp.resultant(f,q*(T-P),X))
        need(Nc==q**K*Nt and Nc.denominator==1 and native(Nc,mu)>=1,
             "literal degree-K clearing and ordinary floor")
        ordinary=all(x.denominator==1 for x in xs)
        if ordinary:
            need(Nt.denominator==1 and native(Nt,mu)>=1,"ordinary floor")
        tc=list(reversed(residual))
        yy=[tuple(sorted((v/lo**i,v/hi**i))) for i,v in enumerate(tc)]
        dl,du=square_bounds(sum(v[0] for v in yy),sum(v[1] for v in yy))
        Rhi=K*sum(square_bounds(*v)[1] for v in yy)-dl
        need(Rhi>=0,"Parseval")
        H2=2**(2*A*(K-1))*du*(Rhi/(K-1))**(K-1)
        need(Nt*Nt<=H2,"paid height")
        divisor=F(2)**valuation(Nt,2)*F(mu)**valuation(Nt,mu)
        scaled=H2/divisor**2*2**64
        reported=F(-(-scaled.numerator//scaled.denominator),2**64)
        records.append(dict(target_e=target_e,actual_e=valuation(Nt,2),
                            native=str(native(Nt,mu)),strict=native(Nt,mu)<1,
                            paid_height_strict=H2<divisor**2,
                            height_ratio_squared_upper=str(reported),
                            P_ascending=list(map(int,p)),
                            coefficient_l1=sum(abs(int(v)) for v in p),
                            local_index=int(H.det()),two_index=2**sum(ss),
                            norm=str(Nt),anchor_value=str(c*2**B[j]),
                            clearing_q=q,cleared_native=str(native(Nc,mu))))
    return dict(name=name,word=w,mu=mu,c=c,ordinary=all(x.denominator==1 for x in xs),
                anchor=j,two_ceiling=ceiling,old_native=str(native(N0,mu)),records=records)


def main():
    out=[]
    for mu,c,x in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17),(3,1,-5),(3,1,-17)]:
        out.append(one_case(f"{mu}x{c:+} through {x}",odd_word(mu,c,x),mu,c))
    for name,w in [("19/5",[1,1,3]),("1805/1319",[1,2,2,2,2,2]),
                   ("coprime norm-only",[1,1,1,1,2,2,1,4])]:
        out.append(one_case(name,w))
        q=source(w)[4][0].denominator
        out.append(one_case(name+" clearing",w,3,q))
    (Path(__file__).resolve().parents[1]/'output'/'anchored_repair.json').write_text(json.dumps(out,indent=2)+'\n')
    for case in out:
        print(case['name'],'anchor',case['anchor'],'ceiling',case['two_ceiling'])
        for row in case['records']:
            print({k:v for k,v in row.items() if k!='height_ratio_squared_upper'})


if __name__=='__main__':
    main()
