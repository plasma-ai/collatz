"""Coupled coefficient repair with exact native constraints and charged height.

One lattice per closed source and two prescribed two-adic targets.  Exact LLL
and nearest-plane propose coefficients; independently recomputed identities,
valuations, norms and rational height bounds decide each reported outcome.
"""

from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import json

import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
from first_tests import (X, source, frac, valuation, native, root_bounds,
                         square_bounds, need, odd_word)


def as_integer_matrix(M):
    need(all(v.q==1 for v in M),"integer matrix")
    return M.applyfunc(int)


def nearest(q):
    q = F(q)+F(1,2)
    return q.numerator//q.denominator


def babai(rows,target):
    star, norms = [], []
    for row in rows:
        v = list(map(F,row))
        for old,norm in zip(star,norms):
            coeff = sum(a*b for a,b in zip(row,old))/norm
            v = [a-coeff*b for a,b in zip(v,old)]
        norm = sum(a*a for a in v)
        need(norm>0,"full-rank nearest-plane basis")
        star.append(v)
        norms.append(norm)
    rem, coeffs = list(map(F,target)), [0]*len(rows)
    for i in reversed(range(len(rows))):
        coeffs[i] = nearest(sum(a*b for a,b in zip(rem,star[i]))/norms[i])
        rem = [a-coeffs[i]*b for a,b in zip(rem,rows[i])]
    return sp.Matrix(coeffs)


def one_case(name,w,mu=3,c=1):
    K,A,B,D,xs,t,T,SX,f = source(w,mu,c)
    need(K>1 and gcd(A,K)==1,"coprime nonconstant source")
    coeff = list(reversed(t))
    M = sp.Matrix(K,K,lambda r,j: sp.Rational(coeff[(r-j)%K])*(2**A if r<j else 1))
    N0 = frac(M.det())
    need(N0 == frac(sp.resultant(f,T,X)),"multiplication norm")
    Mi = M.inv()
    a = max([0]+[-valuation(frac(v),mu) for v in Mi if v])
    h = a+1
    q = lcm(*(v.denominator for v in coeff))
    W = as_integer_matrix(q*M)
    H = hermite_normal_form((mu*W).row_join(mu**h*sp.eye(K)))
    Hi = H.inv()
    need(abs(int(H.det())) == mu**(K+valuation(N0,mu)),"complete local ideal index")
    lo,hi = root_bounds(K,A)
    weights = [nearest(lo**i*2**20) for i in range(K)]
    need(weights == [nearest(hi**i*2**20) for i in range(K)],"certified weights")
    e0 = valuation(N0,2)
    records = []
    for target_e in (e0+1,e0+K):
        ss = [max(0,-(-(target_e-i*A)//K)) for i in range(K)]
        L2 = sp.diag(*(2**s for s in ss))
        common = lcm(2**max(ss),abs(int(H.det())))
        dual = as_integer_matrix((common*L2.inv()).row_join(common*Hi.T))
        J = hermite_normal_form(dual)
        L = as_integer_matrix(common*J.inv().T)
        need(abs(int(L.det())) == 2**sum(ss)*abs(int(H.det())),"coprime index product")
        need(all(v.q==1 for v in L2.inv()*L) and all(v.q==1 for v in Hi*L),
             "exact lattice intersection")
        p0 = []
        for v,s in zip(coeff,ss):
            mod = 2**s
            residue = v.numerator*pow(v.denominator,-1,mod)%mod
            z = residue*pow(mu**h,-1,mod)%mod
            if 2*z>mod:
                z-=mod
            p0.append(mu**h*z)
        p0 = sp.Matrix(p0)
        need(all(v.q==1 for v in Hi*p0),"particular local ideal")
        scaled = L.T*sp.diag(*weights)
        red,U = scaled.lll_transform()
        need(red==U*scaled and abs(int(U.det()))==1,"unimodular LLL")
        Lred = L*U.T
        tar = [F(weights[i])*(coeff[i]-int(p0[i])) for i in range(K)]
        z = babai([[int(v) for v in red.row(i)] for i in range(K)],tar)
        p = p0+Lred*z
        P = sum(int(v)*X**i for i,v in enumerate(p))
        residual = [coeff[i]-int(p[i]) for i in range(K)]
        need(all(v.q==1 for v in Hi*p),"selected local ideal member")
        quotient = Mi*p
        need(all(not v or valuation(frac(v),mu)>=1 for v in quotient),
             "multiplier-adic preservation on all components")
        need(all(not v or K*valuation(v,2)+i*A>=target_e
                 for i,v in enumerate(residual)),"selected two-adic target")
        Nt = frac(sp.resultant(f,T-P,X))
        need(Nt!=0 and valuation(Nt,mu)==valuation(N0,mu),"preserved exact valuation")
        need(valuation(Nt,2)>=target_e,"gained two-adic norm valuation")
        ordinary = all(x.denominator==1 for x in xs)
        if ordinary:
            need(Nt.denominator==1 and native(Nt,mu)>=1,"ordinary floor")
        tc = list(reversed(residual))
        yy = [tuple(sorted((v/lo**i,v/hi**i))) for i,v in enumerate(tc)]
        llo,lhi = sum(v[0] for v in yy),sum(v[1] for v in yy)
        dl,du = square_bounds(llo,lhi)
        Rhi = K*sum(square_bounds(*v)[1] for v in yy)-dl
        need(Rhi>=0,"Parseval upper bound")
        H2 = 2**(2*A*(K-1))*du*(Rhi/(K-1))**(K-1)
        need(Nt*Nt<=H2,"paid all-conjugate height")
        divisor = F(2)**valuation(Nt,2)*F(mu)**valuation(Nt,mu)
        scaled_ratio = H2/divisor**2*2**64
        bound = F(-(-scaled_ratio.numerator//scaled_ratio.denominator),2**64)
        records.append(dict(target_e=target_e,actual_e=valuation(Nt,2),
                            native=str(native(Nt,mu)),strict=native(Nt,mu)<1,
                            paid_height_strict=H2<divisor**2,
                            height_ratio_squared_upper=str(bound),
                            P_ascending=list(map(int,p)),
                            coefficient_l1=sum(abs(int(v)) for v in p),
                            local_index=int(H.det()),two_index=2**sum(ss),
                            norm=str(Nt),full_word_rows=K))
    return dict(name=name,word=w,mu=mu,c=c,ordinary=all(x.denominator==1 for x in xs),
                local_modulus_power=h,old_native=str(native(N0,mu)),
                old_mu_valuation=valuation(N0,mu),records=records)


def main():
    out = []
    for mu,c,x in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17),(3,1,-5),(3,1,-17)]:
        out.append(one_case(f"{mu}x{c:+} through {x}",odd_word(mu,c,x),mu,c))
    for name,w in [("19/5",[1,1,3]),("1805/1319",[1,2,2,2,2,2]),
                   ("coprime norm-only",[1,1,1,1,2,2,1,4])]:
        out.append(one_case(name,w))
        q = source(w)[4][0].denominator
        out.append(one_case(name+" clearing",w,3,q))
    (Path(__file__).resolve().parents[1]/'output'/'local_ideal_repair.json').write_text(json.dumps(out,indent=2)+'\n')
    for case in out:
        print(case['name'],'base',case['old_native'])
        for row in case['records']:
            print({k:v for k,v in row.items() if k!='height_ratio_squared_upper'})


if __name__=='__main__':
    main()
