"""Lowest-valuation phase repair with paid multiplier-adic preservation.

This tests a rule on fixed closed sources, not a larger word census.  The
parameter is forced by v_mu of the old norm; every selected shift is charged.
"""

from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

import sympy as sp
from first_tests import (X, source, frac, valuation, native, root_bounds,
                         square_bounds, need, odd_word)


def one_case(name, w, mu=3, c=1):
    K,A,B,D,xs,t,T,SX,f = source(w,mu,c)
    need(gcd(A,K) == 1 and K > 1, "coprime positive degree")
    N0 = frac(sp.resultant(f,T,X))
    E = [K*b+(K-1-j)*A + K*valuation(x,2) for j,(b,x) in enumerate(zip(B,xs))]
    j = min(range(K),key=E.__getitem__)
    e = E[j]
    need(valuation(N0,2) == e, "old lowest term")
    h = valuation(N0,mu)+1
    need(h >= 1, "source coefficients mu-integral")
    amplitude = mu**h
    # Unit shifts test the unprotected rule; the +/- mu^h pair is the repair.
    ns = sorted({-1,1,-amplitude,amplitude})
    lo,hi = root_bounds(K,A)
    ordinary = all(x.denominator == 1 for x in xs)
    records = []
    for n in ns:
        tt = list(t)
        tt[j] -= n*2**B[j]
        U = T - n*2**B[j]*X**(K-1-j)
        N = frac(sp.resultant(f,U,X))
        need(N != 0,"nonzero lower-degree polynomial in a field")
        ep = min(K*b+(K-1-i)*A+K*valuation(x-n if i==j else x,2)
                 for i,(b,x) in enumerate(zip(B,xs)) if i!=j or x!=n)
        need(valuation(N,2)==ep and ep>e,"exact two-adic gain")
        protected = abs(n)==amplitude
        if protected:
            need(valuation(N,mu)==h-1,"paid multiplier-adic preservation")
        if ordinary:
            need(N.denominator == 1 and native(N,mu)>=1,"ordinary norm floor")
        y = [tuple(sorted((v/lo**i,v/hi**i))) for i,v in enumerate(tt)]
        llo,lhi = sum(v[0] for v in y),sum(v[1] for v in y)
        dl,du = square_bounds(llo,lhi)
        Rhi = K*sum(square_bounds(*v)[1] for v in y)-dl
        need(Rhi>=0,"Parseval")
        H2 = 2**(2*A*(K-1))*du*(Rhi/(K-1))**(K-1)
        need(N*N<=H2,"charged all-conjugate height")
        div = F(2)**ep * F(mu)**valuation(N,mu)
        records.append(dict(n=n,protected=protected,native=str(native(N,mu)),
                            two_gain=ep-e,mu_change=valuation(N,mu)-(h-1),
                            contracted=native(N,mu)<native(N0,mu),
                            strict=native(N,mu)<1,paid_height_strict=H2<div*div,
                            nonzero=True))
    return dict(name=name,word=w,mu=mu,c=c,ordinary=ordinary,x0=str(xs[0]),
                phase=j,second_gap=min(E[i] for i in range(K) if i!=j)-e,
                old_native=str(native(N0,mu)),old_mu_valuation=h-1,
                shifts=records)


def main():
    cases = []
    for mu,c,x in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17),(3,1,-5),(3,1,-17)]:
        cases.append(one_case(f"{mu}x{c:+} through {x}",odd_word(mu,c,x),mu,c))
    for name,w in [("19/5",[1,1,3]),("1805/1319",[1,2,2,2,2,2]),
                   ("coprime norm-only",[1,1,1,1,2,2,1,4])]:
        cases.append(one_case(name,w))
        q = source(w)[4][0].denominator
        cases.append(one_case(name+" clearing",w,3,q))
    # The correction at one phase alters both adjacent affine forcings.
    for case in cases:
        w,mu,c,j = case['word'],case['mu'],case['c'],case['phase']
        xs = source(w,mu,c)[4]
        for row in case['shifts']:
            ys = list(xs)
            ys[j] -= row['n']
            fs = [2**a*ys[(i+1)%len(w)]-mu*ys[i] for i,a in enumerate(w)]
            predicted = [c]*len(w)
            predicted[(j-1)%len(w)] -= 2**w[(j-1)%len(w)]*row['n']
            predicted[j] += mu*row['n']
            need(fs==predicted,"both adjacent forcings, including seams")
            row['preserves_unit_forcing'] = all(v==c for v in fs)
            need(not row['preserves_unit_forcing'],"not a valid source descent")
    (Path(__file__).resolve().parents[1]/'output'/'phase_repair.json').write_text(json.dumps(cases,indent=2)+'\n')
    for case in cases:
        print(case['name'],'phase',case['phase'],'base',case['old_native'],
              'mu valuation',case['old_mu_valuation'])
        for row in case['shifts']:
            print(' ',row)


if __name__ == '__main__':
    main()
