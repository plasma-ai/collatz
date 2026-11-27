"""Exact tests of the norm-denominator repair and the lost affine-row condition.

No search reduction is claimed. The all-integer lower bound for the two-row
witness is proved in component_selection.md; these checks verify its identities.
"""

from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sys

import sympy as sp

(Path(__file__).resolve().parents[1]/"output").mkdir(exist_ok=True)

REPO=next(p for p in Path(__file__).resolve().parents if (p/"pyproject.toml").is_file())
sys.path.insert(0, str(REPO/"wiki/research/g0_cycles/cyclic_lag_minors/affine_row_norms/evidence/util"))
from first_tests import X, source, frac, native, valuation, need, odd_word


def norm(f, u):
    remainder=sp.rem(u,f,X)
    return frac(sp.resultant(f, remainder, X))


def lost_row():
    k, a, b, d, xs, ts, t, sx, f = source([1, 4])
    need((k, a, d) == (2, 5, 23), "witness totals")
    need(xs == [F(5, 23), F(19, 23)], "one closed source")
    need(t == (38 + 5 * X) / 23, "cofactor")
    n = sp.Symbol("n", integer=True)
    nn = sp.factor(sp.resultant(f, t - n * (X + 3), X))
    need(sp.expand(nn - (28 + 92*n - 529*n*n)/23) == 0,
         "complete row norm polynomial")
    z = sp.Symbol("z", integer=True)
    numerator = sp.expand(23*nn.subs(n, -2 + 8*z))
    need(numerator == -2272 + 17664*z - 33856*z*z,
         "complete ceiling residue class")
    need(all((28 + 92*r - 529*r*r) % 3 != 0 for r in range(3)),
         "no multiplier-prime divisor for any row solution")
    # If z <= 0, -23*N >= 2272. If z >= 1, writing z=1+h gives
    # -23*N = 18464 + 50048*h + 33856*h^2 >= 18464.
    h = sp.Symbol("h", integer=True, nonnegative=True)
    need(sp.expand(-numerator.subs(z, 1+h)) == 18464+50048*h+33856*h*h,
         "right-hand lower bound")
    relaxed = t - 2
    nr = norm(f, relaxed)
    need(nr == F(-32, 23) and native(nr, 3) == F(1, 23),
         "strict relaxed norm")
    need(sp.Poly(relaxed, X).nth(0)-3*sp.Poly(relaxed, X).nth(1) == -1,
         "relaxed certificate changes forcing")
    need(F(2272, 32*23) == F(71, 23), "complete row native minimum")
    # At this word R_3=O_3 and N(T)=28/23 is a 3-adic unit.
    need(valuation(norm(f, t), 3) == 0, "local three ideal is the whole order")
    # Genuine phase repair: rotate the actual source, not its coefficients alone.
    kr, ar, br, dr, xr, tr, t_rot, sr, fr = source([4, 1])
    need(xr == xs[::-1] and t_rot == (80+19*X)/23,
         "full rotated source")
    nrot = norm(fr, t_rot)
    need(nrot == F(-224, 23) and native(nrot, 3) == F(7, 23),
         "strict row-preserving rotated certificate")
    need(valuation(nrot, 2) == 5, "same ceiling")
    need(sp.Poly(t_rot, X).nth(0)-3*sp.Poly(t_rot, X).nth(1) == 1,
         "native forcing preserved")
    need(norm(fr, 23*t_rot) == 23**2*nrot and native(norm(fr,23*t_rot),3) == 161,
         "literal clearing preserves the ordinary floor")
    return dict(word=[1,4],labels=list(map(str,xs)),q=23,e=5,
                row_class="P=n(X+3), n=-2+8z",norm_polynomial=str(nn),
                row_native_minimum="71/23",row_minimizer_P=[-6,-2],
                relaxed_P=[2,0],relaxed_norm=str(nr),relaxed_native="1/23",
                relaxed_forcing=-1,rotation=[4,1],rotation_P=[0,0],
                rotation_norm=str(nrot),rotation_native="7/23",
                rotation_cleared_native=161)


def denominator_cases():
    specs = [(w,3,1) for w in ([1,1,3],[1,3],[1,4],[4,1],
                [1,2,3,2],[1,1,1,1,7],[1,1,1,1,2,2,1,4])]
    specs += [(odd_word(mu,c,x),mu,c) for mu,c,x in
              [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17),(3,1,-5),(3,1,-17)]]
    specs += [(w,3,source(w)[4][0].denominator) for w in ([1,1,3],[1,3],[1,4])]
    records=[]
    for w,mu,c in specs:
        k,a,b,d,xs,ts,t,sx,f=source(w,mu,c)
        s=int(sx.subs(X,mu)); g=gcd(abs(d),s); q=abs(d)//g
        need(q==xs[0].denominator,"exact source denominator")
        for p in (sp.Integer(0),sp.Integer(2),sum((i+1)*X**i for i in range(k))):
            u=t-p
            hh=sx-(X-mu)*p
            nh=int(sp.resultant(f,hh,X)); nu=norm(f,u)
            need(nh==(-1)**(k+1)*d*nu,"resultant denominator identity")
            need(nh%g==0 and (q*nu).denominator==1,"full-word norm denominator")
            if nu:
                need((q*native(nu,mu)).denominator==1,"native denominator")
                if q==1: need(native(nu,mu)>=1,"ordinary native floor")
            need(norm(f,q*u)==q**k*nu,"degree charge")
        records.append(dict(word=w,mu=mu,c=c,K=k,A=a,D=d,q=q,
                            gcd_AK=gcd(a,k),gcd_DK=gcd(abs(d),k),cases=3))
    return records


def retained_twists():
    rows=[]
    inputs=json.loads((Path(__file__).resolve().parents[1]/"assets/component_certificates.json").read_text())
    for name in ("field_certificates","ordinary_controls","floor_certificates"):
        data=[row for row in inputs if row["input_group"]==name]
        for case in data:
            if "best_P" not in case: continue
            w=case["word"]; mu=case["mu"]; c=case["c"]
            k,a,b,d,xs,ts,t,sx,f=source(w,mu,c)
            pvec=case["best_P"]; p=sum(v*X**i for i,v in enumerate(pvec))
            coeff=list(reversed(ts)); u=t-p; nu=norm(f,u)
            j=case["anchor"]; degree=k-1-j
            need(pvec[degree-1]==mu*pvec[degree],"retained row")
            need(valuation(nu,2)==case["ceiling"],"retained ceiling")
            m=sp.Matrix(k,k,lambda r,s:sp.Rational(coeff[(r-s)%k])*(2**a if r<s else 1))
            quotient=m.inv()*sp.Matrix(pvec)
            need(all(not v or valuation(frac(v),mu)>=0 for v in quotient),
                 "complete native local ideal, independently checked")
            need(native(nu,mu)==F(case["best_native"]),"retained exact norm")
            q=case["q"]
            need(q==xs[0].denominator,"retained source denominator")
            need(norm(f,q*u)==q**k*nu,"retained degree charge")
            if q==1: need(native(nu,mu)>=1,"native ordinary control")
            named_start=(int(case["name"].split(" through ")[1])
                         if " through " in case["name"] else None)
            matches_name=named_start is None or xs[0]==named_start
            if name=="ordinary_controls":
                need(matches_name and q==1,"actual named ordinary control")
            rows.append(dict(file=name,name=case["name"],native=str(native(nu,mu)),
                             norm=str(nu),cost=sum(abs(v) for v in pvec),
                             two=valuation(nu,2),multiplier=valuation(nu,mu),
                             x0=str(xs[0]),ordinary=(q==1),matches_named_start=matches_name,
                             P_ascending=pvec))
    return rows


def phase_repair():
    a,b,mu,c,n=sp.symbols("a b mu c n")
    u,v=sp.symbols("u v")
    # u=2^a, v=2^b. This is an identity, not a finite word census.
    d=u*v-mu**2
    r1=c*(mu+u)/d
    r0=mu*r1+c
    need(sp.factor(r0*r0-u*v*r1*r1-c*c*(u*v-u*u)/d)==0,
         "general two-block norm identity")
    cases=[]
    for w,m,f in [([3,1],3,1),([4,1],3,1),([2,1],3,-1),
                   ([2,1],3,1),([4,1],5,1)]:
        k,a,bs,d,xs,ts,t,sx,poly=source(w,m,f)
        nt=norm(poly,t)
        need(nt==F(f*f*(2**a-2**(2*w[0])),d),"two-block formula")
        cases.append(dict(word=w,mu=m,c=f,labels=list(map(str,xs)),norm=str(nt),
                          native=str(native(nt,m))))
    # Rotation transports the complete cofactor in the formal algebra.
    for w in ([1,4],[1,1,3],[1,2,3,2],[1,1,1,1,2,2,1,4]):
        k,a,bs,d,xs,ts,t,sx,poly=source(w)
        tr=source(w[1:]+w[:1])[6]
        need(sp.rem(2**w[0]*tr-X*t,poly,X)==0,"exact cofactor phase covariance")
        need(norm(poly,tr)==F((-1)**(k-1)*2**a,2**(k*w[0]))*norm(poly,t),
             "rotation has only a native two-factor")
    return cases


def component_repair():
    cases=[]
    for w,expected in [([1,3],{"X - 4":"6","X + 4":"2/7"}),
                       ([1,2,3,2],{"X - 4":"192","X + 4":"0",
                                     "X**2 + 16":"2048/25"}),
                       ([2,2],{"X - 4":"8","X + 4":"0"})]:
        k,a,b,d,xs,ts,t,sx,f=source(w)
        q=xs[0].denominator
        records=[]
        for factor,multiplicity in sp.factor_list(f)[1]:
            need(multiplicity==1,"separable component")
            component_degree=sp.degree(factor,X)
            nt=norm(factor,t)
            need(nt==F(expected[str(factor)]),"exact component norm")
            closing=int(factor.subs(X,3))
            g=gcd(abs(closing),int(sx.subs(X,3)))
            qi=abs(closing)//g
            need((qi*nt).denominator==1,"component closing denominator")
            nc=norm(factor,q*t)
            need(nc==q**int(component_degree)*nt,"component degree clearing")
            if nt: need(native(nc,3)>=1,"ordinary component floor")
            records.append(dict(factor=str(factor),degree=int(component_degree),norm=str(nt),
                                native=str(native(nt,3)),component_denominator_bound=qi,
                                cleared_native=str(native(nc,3))))
        cases.append(dict(word=w,labels=list(map(str,xs)),q=q,full_norm=str(norm(f,t)),
                          components=records))
    return cases


def main():
    out=dict(lost_row=lost_row(),denominator=denominator_cases(),twists=retained_twists(),
             phase_repair=phase_repair(),component_repair=component_repair())
    (Path(__file__).resolve().parents[1]/"output"/"component_checks.json").write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(dict(lost_row=out["lost_row"],denominator_sources=len(out["denominator"]),
                         retained_certificates=len(out["twists"])),indent=2))


if __name__=="__main__":
    main()
