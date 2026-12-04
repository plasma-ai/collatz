"""Exact balance controls and the complete 201-word balanced-neighborhood test."""
from fractions import Fraction as F
from math import gcd, lcm, log2, log
from pathlib import Path
import json
import sympy as sp

HERE = Path(__file__).resolve().parent.parent / "output"
HERE.mkdir(exist_ok=True)
Y = sp.Symbol('Y')

from checks import require as need

def rho(w, m=3):
    s = 0
    r = 0
    for i, a in enumerate(w):
        r += m**(len(w)-1-i) * 2**s
        s += a
    return r

def states(w, b=1, m=3):
    w = list(w)
    D = 2**sum(w)-m**len(w)
    return [F(b*rho(w[i:]+w[:i],m), D) for i in range(len(w))]

def period(w):
    return next(d for d in range(1,len(w)+1)
                if len(w)%d==0 and all(w[i]==w[i%d] for i in range(len(w))))

def polynomial(w):
    s = 0
    d = {}
    for i,a in enumerate(w):
        d[(len(w)-1-i,)] = 2**s
        s += a
    return sp.Poly.from_dict(d,Y,domain=sp.QQ)

def prefixes(w):
    v=[];s=0
    for a in w:
        v.append(s);s+=a
    return v

def mechanical(K,A):
    return sorted({tuple(((i+1)*A+h)//K-(i*A+h)//K for i in range(K))
                   for h in range(K)})

def balance(e,b,m=3):
    K,A=len(e),sum(e);D=2**A-m**K
    xs=states(e,b,m)
    need(all(x>0 for x in xs),'positive balance states')
    need(all(m*xs[i]+b==2**e[i]*xs[(i+1)%K] for i in range(K)),'rows')
    lo,hi=min(xs),max(xs)
    s=prefixes(e)
    # Floating logs below are diagnostics, not a proof of an integer inequality.
    corr=sum(log2(1+float(F(b,m*x))) for x in xs)
    exact_drift=A-K*log2(m)
    need(abs(corr-exact_drift)<1e-11,'log identity diagnostic')
    H=[F(K*s[i]-A*i,K) for i in range(K)]
    mech=mechanical(K,A)
    closest=min(mech,key=lambda v:sum(a!=c for a,c in zip(e,v)))
    targets=[]
    for v in mech:
        ys=states(v,b,m)
        if not all(y>0 for y in ys):
            continue
        sig_e=rho(e,m)-D
        sig_v=rho(v,m)-D
        lam=F(sig_v,sig_e) if sig_e else None
        targets.append(dict(word=v,period=period(v),max=str(max(ys)),
                            integral=all(y.denominator==1 for y in ys),
                            lambda_at_c1=str(lam),
                            denominator_gcd_D=gcd(lam.denominator,abs(D)) if lam else None,
                            strict=(period(v),max(ys))<(period(e),hi),
                            rotation=any(tuple(e[i:]+e[:i])==v for i in range(K))))
    return dict(word=e,b=b,multiplier=m,K=K,A=A,D=D,primitive_period=period(e),
                minimum=str(lo),maximum=str(hi),spread=str(hi/lo),
                B_positive_forcing=(log2(float(hi/lo))+K*float(F(b,m*lo))/log(2)) if b>0 else None,
                B_signed_bound=log2(float(hi/lo))+K*float(F(abs(b),m*lo-(abs(b) if b<0 else 0)))/log(2),
                signed_exact_total_drift=exact_drift,
                prefix_width_A_over_K=str(max(H)-min(H)),
                closest_mechanical=closest,
                hamming=sum(a!=c for a,c in zip(e,closest)),targets=targets)

def signed_escape():
    tails=[2,3,4,5,6]
    e=sum(([1,1]+[2]*t for t in tails),[])
    K,A=len(e),sum(e);D=2**A-3**K
    b=D//gcd(D,rho(e));xs=states(e,b)
    z=set();p=0
    for t in tails:z.add(p+1);p+=t+2
    h=[int(i in z) for i in range(K)]
    f=[e[i]+h[(i+1)%K]-h[i] for i in range(K)]
    G=sp.Poly(Y**K-2**A,Y,domain=sp.QQ)
    PU=polynomial(f)
    need(sp.gcd(PU,G).degree()==0,'regular virtual source')
    inverse=sp.invert(PU,G)
    # A bounded literal neighborhood of the balanced word: all one transpositions.
    base=mechanical(K,A)[0]
    candidates={base}
    for i in range(K):
        for j in range(i+1,K):
            if base[i]!=base[j]:
                v=list(base);v[i],v[j]=v[j],v[i];candidates.add(tuple(v))
    admitted=0;strict=0;safe_hits=[];failed_certificates=[]
    for v in sorted(candidates):
        if b*rho(v)%D:continue
        admitted+=1
        ys=states(v,b)
        need(all(y.denominator==1 and y>0 and y.numerator%2 for y in ys),'actual target')
        if period(v)==1 or (period(v),max(ys))>=(K,max(xs)):continue
        strict+=1
        Q=sp.rem(polynomial(v)*inverse,G)
        cs=[F(Q.nth(i)) for i in range(K)]
        qminus=sum(c*(-2)**i for i,c in enumerate(cs))
        den=lcm(*(c.denominator for c in cs),(qminus/5).denominator)
        safe=gcd(den,D)==1
        if not safe:
            failed_certificates.append(dict(word=v,period=period(v),maximum=str(max(ys)),
                                             coefficient_denominator_gcd=gcd(lcm(*(c.denominator for c in cs)),D),
                                             certificate_gcd=gcd(den,D),
                                             fifth_gcd=gcd((qminus/5).denominator,D)))
            continue
        U=[F(2**(s+t)) for s,t in zip(prefixes(e),h)]
        J=[u*((3*x-b)/5 if i in z else (6*x-b)/5) for i,(u,x) in enumerate(zip(U,xs))]
        VV=[F(0)]*K;HH=[F(0)]*K
        for c in cs:
            VV=[a+c*u for a,u in zip(VV,U)]
            HH=[a+c*j for a,j in zip(HH,J)]
            U=U[1:]+[2**A*U[0]];J=J[1:]+[2**A*J[0]]
        V=[F(2**s) for s in prefixes(v)]
        need(VV==V,'literal full forcing identity')
        need(HH==[u*y for u,y in zip(V,ys)],'full cofactor identity')
        need(all(3*ys[i]+b==2**v[i]*ys[(i+1)%K] for i in range(K)),'target rows')
        # A union word contains at least one whole translate of z.
        ones={i for i,a in enumerate(v) if a==1}
        shifts_inside=[s for s in range(K) if {(i-s)%K for i in z}<=ones]
        safe_hits.append(dict(word=v,period=period(v),maximum=str(max(ys)),
                              states=list(map(str,ys)),coefficients=list(map(str,cs)),
                              negative=sum(c<0 for c in cs),support=sum(c!=0 for c in cs),
                              common_denominator=str(lcm(*(c.denominator for c in cs))),
                              at_minus_two_over_five=str(qminus/5),
                              certificate_gcd_D=gcd(den,D),contained_zero_shifts=shifts_inside))
    out=dict(source=e,tails=tails,K=K,A=A,D=D,b=b,E=D//gcd(D,b),
             source_maximum=str(max(xs)),candidate_count=len(candidates),admitted=admitted,
             strict=strict,full_safe=len(safe_hits),hits=safe_hits,failed_certificates=failed_certificates,
             D_factors={str(p):int(a) for p,a in sp.factorint(D).items()},
             inverse_denominator_gcd=gcd(lcm(*(int(c.q) for c in inverse.all_coeffs())),D))
    print('signed escape', {k:v for k,v in out.items() if k not in ('hits','source','failed_certificates')},flush=True)
    print('certificate obstructions', sorted({(r['coefficient_denominator_gcd'],r['fifth_gcd']) for r in failed_certificates}),flush=True)
    return out

def main():
    cases=[('denominator2617',[2,2,2,1,2,1,2,2,1],1,3),
           ('K30',sum(([1,1]+[2]*t for t in [2,3,4,5,6]),[]),36800350989919,3),
           ('minus5',[1,2],-1,3),('minus17',[1,1,1,2,1,1,4],-1,3),
           ('five13',[1,1,5],1,5),('five17',[1,3,3],1,5)]
    data={name:balance(e,b,m) for name,e,b,m in cases}
    # Primitive positive rational cycles with arbitrary range and no adjacent ones.
    data['no_long_run']=[]
    for n in (4,16,64):
        t=0
        while 2**(3*n+2*t)<=3**(2*n+t):t+=1
        e=[1,2]*n+[2]*t
        xs=states(e)
        need(period(e)==len(e) and min(xs)>3,'primitive no-long-run word above three')
        need(all(not (e[i]==e[(i+1)%len(e)]==1) for i in range(len(e))),'no adjacent ones')
        # Each 12 block maps x to (9x+5)/8, so the range is at least (9/8)^n.
        need(xs[2*n]/xs[0]>F(9,8)**n,'exponential range without long one core')
        data['no_long_run'].append(dict(n=n,t=t,K=len(e),A=sum(e),
                                      minimum=str(min(xs)),spread=str(max(xs)/min(xs)),
                                      spread_log2=log2(float(max(xs)/min(xs))),max_one_run=1))
    data['loose_B']=[]
    for n in (4,16,64):
        e=[1,2,2]*n+[1,2]*2
        xs=states(e)
        need(min(xs)>3 and max(xs)/min(xs)<4,'bounded spread despite growing B')
        need(period(e)==len(e),'primitive bounded-spread word')
        data['loose_B'].append(dict(n=n,K=len(e),A=sum(e),minimum=str(min(xs)),
                                   spread=str(max(xs)/min(xs)),
                                   B=log2(float(max(xs)/min(xs)))+len(e)/(3*float(min(xs))*log(2))))
    data['signed_escape']=signed_escape()
    (HERE/'balance_limits.json').write_text(json.dumps(data,indent=2)+'\n')
    for name,row in data.items():
        if isinstance(row,dict) and name!='signed_escape':
            print(name,{k:row[k] for k in ('K','A','B_positive_forcing','prefix_width_A_over_K','hamming')},flush=True)
    print('all exact checks passed',flush=True)

if __name__=='__main__':main()
