"""Exact period-projection and single-seam repair first tests."""
from fractions import Fraction
from math import gcd, lcm
from common import HERE
import json
import sympy as sp
from projection_profiles import require, states, terms, period

Y = sp.Symbol("Y")


def polynomial(e):
    s = 0
    z = 0
    for i, a in enumerate(e):
        z += 2**s * Y**(len(e)-1-i)
        s += a
    return sp.Poly(z, Y, domain=sp.QQ)


def source(tails):
    w = tuple(a for t in tails for a in (1, 1)+(2,)*t)
    return w[3:] + w[:3]


def data(e):
    K, A = len(e), sum(e)
    D = 2**A-3**K
    E = gcd(D, sum(terms(e)))
    b = D//E
    h = [int(e[i-1] == e[i] == 1) for i in range(K)]
    f = tuple(e[i]+h[(i+1)%K]-h[i] for i in range(K))
    W = []
    s = 0
    for a in e:
        W.append(2**s)
        s += a
    U = [Fraction(w*2**d) for w, d in zip(W, h)]
    xs = states(e, b)
    require(all(x>0 and x.denominator==1 and int(x)%2 for x in xs),"actual positive odd source")
    J = [u*((3*x-b)/5 if i in range(K) and h[i] else (6*x-b)/5)
         for i, (u,x) in enumerate(zip(U,xs))]
    return K,A,D,E,b,f,U,J,xs


def apply(poly, vec, A):
    out = [Fraction(0)]*len(vec)
    vec = list(vec)
    for i in range(max(poly.degree()+1, 0)):
        c = Fraction(poly.nth(i))
        out = [x+c*y for x,y in zip(out,vec)]
        vec = vec[1:] + [2**A*vec[0]]
    return out


def power_two_exponent(x):
    if x <= 0:
        return None
    a,b = x.numerator,x.denominator
    if a&(a-1) or b&(b-1):
        return None
    return a.bit_length()-b.bit_length()


def transplant(tails):
    e = source(tails)
    K,A,D,E,b,f,U,J,xs = data(e)
    P = sum((Y**6/sp.Integer(1024))**j for j in range(5))
    B = sp.Rational(1,6)+Y/24-Y**4/768
    F = sp.Poly(B*P,Y,domain=sp.QQ)
    V,H = apply(F,U,A),apply(F,J,A)
    require(all(x>=0 for x in V),"nonnegative transformed forcing in the tested transplants")
    ratios = [V[(i+1)%K]*(2**A if i+1 == K else 1)/V[i] if V[i] else None
              for i in range(K)]
    bad = [(i,str(r)) for i,r in enumerate(ratios)
           if r is None or power_two_exponent(r) is None or power_two_exponent(r)<1]
    require(not bad if K == 30 else bad[0] == (0, '3'), "displayed literal transplant outcome")
    require([i for i,x in enumerate(V) if x==0] == ([3] if K==33 else []),
            "complete zero-forcing positions")
    all_den = lcm(*(Fraction(c).denominator for c in F.all_coeffs()),
                  Fraction(F.eval(-2)/5).denominator)
    require(gcd(all_den,D)==1,"transplanted filter still full-D safe")
    require(all(gcd(h.denominator,D)==1 for h in H),"source-derived cofactor localization")
    G = sp.Poly(Y**K-2**A,Y,domain=sp.QQ)
    for i in range(K):
        hn = H[(i+1)%K]*(2**A if i+1==K else 1)
        require(hn-3*H[i]==b*V[i],"all transformed cofactor rows")
    row = dict(tails=tails,source=e,K=K,A=A,D=D,E=E,b=b,
               source_rank=[period(e),str(max(xs))],
               fixed_filter_literal=not bad,first_bad_ratio=bad[:1],
               negative_forcing_coordinates=sum(x<0 for x in V),
               zero_forcing_positions=[i for i,x in enumerate(V) if x==0])
    if K == 31:
        # Restore target counts by adding one final two to the period-six image.
        v = (2,1,1,2,2,2)*5 + (2,)
        inv = sp.invert(polynomial(f),G)
        Q = sp.rem(polynomial(v)*inv,G)
        qc = [Fraction(Q.nth(i)) for i in range(K)]
        q5 = Fraction(Q.eval(-2)/5)
        den = lcm(*(c.denominator for c in qc),q5.denominator)
        ys = states(v,b)
        literal = all(y.denominator==1 and int(y)%2 for y in ys)
        require(E == 1 and gcd(den,D) == 1 and literal and period(v) == K
                and max(ys) == 35821146073185749 and max(xs) == 45589690034353109,
                "displayed coprime full-safe strict repair and trivial scalar residual")
        require(sp.rem(Q*polynomial(f)-polynomial(v),G).is_zero,"refitted full-mode identity")
        if gcd(den,D)==1:
            V2,H2=apply(Q,U,A),apply(Q,J,A)
            expected=[];s=0
            for a in v:
                expected.append(2**s);s+=a
            require(V2==expected and H2==[w*y for w,y in zip(V2,ys)],"refitted entire cofactor")
            require(literal,"refitted actual integrality")
        row["seam_refit"] = dict(target=v,denominator=str(den),gcd_D=gcd(den,D),
            coefficient_count=sum(c!=0 for c in qc),negative_coefficients=sum(c<0 for c in qc),
            at_minus_two_over_five=str(q5),coefficients=list(map(str,qc)),
            integral=literal,target_rank=[period(v),str(max(ys))],
            strict=(period(v),max(ys))<(period(e),max(xs)))
    return row


def valuation(x,p):
    x=Fraction(x)
    if not x:
        raise ValueError("zero valuation")
    a,b=x.numerator,x.denominator
    v=0
    while a%p==0:a//=p;v+=1
    while b%p==0:b//=p;v-=1
    return v


def projection_checks():
    rows=[]
    for n,t,a in [(5,6,10),(25,6,10),(2,3,5),(4,3,5),
                  (5,7,11),(2,7,11),(10,7,11),(4,6,9),(20,6,9)]:
        z=Fraction((-2)**t,2**a)
        actual=sum(z**j for j in range(n))
        residue=z.numerator*pow(z.denominator,-1,5)%5
        order=next(h for h in (1,2,4) if pow(residue,h,5)==1)
        expected=(valuation(Fraction(n),5) if order==1 else
                  valuation(z**order-1,5)+valuation(Fraction(n//order),5)
                  if n%order==0 else 0)
        require(valuation(actual,5)==expected,"exact fifth absorption valuation")
        rows.append(dict(n=n,t=t,a=a,order_mod_five=order,valuation=expected))
    return rows


def nontrivial_residual():
    b=14303
    start=1152985
    x=start
    xs=[];e=[]
    while not xs or x!=start:
        require(x not in xs,"first return to the source anchor")
        xs.append(x)
        y=3*x+b
        a=0
        while y%2==0:y//=2;a+=1
        require(a>=1,"source odd branch")
        e.append(a);x=y
    require(len(e)==17 and sum(e)==27 and max(xs)==3618751,"least-source fixture")
    r=next(i for i,a in enumerate(e) if a>=2)
    e=tuple(e[r:]+e[:r]);xs=xs[r:]+xs[:r]
    K,A=len(e),sum(e)
    D=2**A-3**K
    require(D//gcd(D,b)==355,"nontrivial full admission modulus")
    runs=[]
    i=1
    while i<K:
        if e[i]!=1:i+=1;continue
        p=i
        while i<K and e[i]==1:i+=1
        runs.append((p,i-p))
    p,r=next((p,r) for p,r in runs if 4*xs[(p+r)%K] < 3*max(xs)+2*b)
    h=[-int(p<=i<p+r) for i in range(K)]
    v=tuple(e[i]+h[(i+1)%K]-h[i] for i in range(K))
    ys=states(v,b)
    require(max(ys)<max(xs),"rational strict rank region")
    G=sp.Poly(Y**K-2**A,Y,domain=sp.QQ)
    Q=sp.rem(polynomial(v)*sp.invert(polynomial(e),G),G)
    require(sp.rem(Q*polynomial(e)-polynomial(v),G).is_zero,"unique full-mode refit")
    cs=[Fraction(Q.nth(i)) for i in range(K)]
    den=lcm(*(c.denominator for c in cs))
    require(gcd(den,D)>1,"actual source does not force safe refit")
    require(any(y.denominator>1 for y in ys),"nonintegral literal rational target")
    require(gcd(den,D)==71 and set(y.denominator for y in ys)=={71}
            and max(ys)==Fraction(234256505,71), "exact retained prime-71 failure")
    return dict(source=e,states=xs,b=b,D=D,admission_modulus=355,run=[p,r],
                target=v,target_maximum=str(max(ys)),target_denominators=sorted(set(y.denominator for y in ys)),
                numerator_charge_modulus=(sum(terms(e))-sum(terms(v)))%355,
                coefficient_denominator=str(den),gcd_D=gcd(den,D),
                coefficients=list(map(str,cs)))


def run():
    out=dict(projection=projection_checks(),nontrivial_residual=nontrivial_residual(),transplants=[transplant(t) for t in
              [(2,3,4,5,6),(2,3,4,5,7),(2,3,4,5,9)]])
    (HERE / "projection_refits.json").write_text(json.dumps(out,indent=2)+"\n")
    for row in out["transplants"]:
        summary={k:v for k,v in row.items() if k not in ("source",)}
        if "seam_refit" in summary:
            summary["seam_refit"]={k:v for k,v in summary["seam_refit"].items() if k!="coefficients"}
        print(json.dumps(summary))
    print(json.dumps(out["projection"]))
    print(json.dumps({k:v for k,v in out["nontrivial_residual"].items() if k!="coefficients"}))


if __name__ == "__main__":
    run()
