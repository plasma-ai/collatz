"""Exact affine-lattice, moving-context and repeated-block checks."""

import json
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm

from closed_cut_checks import CONTROLS, need, cut_table, least_lifts
from exact_helpers import affine_window, linear_cut, translation, follows
from arithmetic import cycle, N, core6, v
from minor_windows import L2171


def basis_forms():
    M1, M2 = 2**12*3**17, 2**11*3**9
    return [
        (F(-2808119272316465277694532824400506044627, 2**104*M1),
         F(-3128087168442506768605184226239139459987, 2**104*M1)),
        (F(2129739, 256*M2), F(-989020149, 256*M2)),
    ]


def endpoint_norm(f, H, lo=1):
    a, b = f
    return max(abs(a*lo+b), abs(a*H+b))


def ceil(x):
    return -((-x.numerator)//x.denominator)


def exact_rank_two():
    """Enumerate every eligible lattice member using the inverse endpoint map.

    This is a complete enumeration at H0, not an unexplained coefficient box.
    Hence it optimizes all possible longer intervals in this fixed lattice.
    """
    (a,b),(c,d) = basis_forms()
    delta = a*d-b*c
    H0 = F(34465)
    p,q,r,s = a+b,c+d,H0*a+b,H0*c+d
    det = p*s-q*r
    bu,bv = (abs(s)+abs(q))/abs(det),(abs(r)+abs(p))/abs(det)
    # Strict |u| < bu and |v| < bv from the inverse image of the open square.
    candidates = []
    for u in range(-ceil(bu)+1, ceil(bu)):
        for w in range(-ceil(bv)+1, ceil(bv)):
            if not (u or w):
                continue
            aa,bb = u*a+w*c,u*b+w*d
            if endpoint_norm((aa,bb),H0) >= 1:
                continue
            need(aa != 0, "no constant short integer-valued function")
            lo,hi = sorted([(-1-bb)/aa,(1-bb)/aa])
            candidates.append((hi,u,w,aa,bb))
    pairs = []
    for f,g in combinations(candidates,2):
        index = abs(f[1]*g[2]-f[2]*g[1])
        if index:
            pairs.append((min(f[0],g[0]),f[1:3],g[1:3],index))
    best = max(pairs)
    need(best[0] > H0, "rank-two interval persists beyond known integer cap")
    need(best[0]*abs(delta) < 2+abs(delta), "elementary determinant upper limit")
    data = dict(delta=str(delta),H0=str(H0),bounds=[str(bu),str(bv)],
                candidates=[list(map(str,t)) for t in candidates],
                best=[str(best[0]),list(best[1]),list(best[2]),best[3]],
                endpoint_float=float(best[0]),cap=ceil(best[0])-1)
    print("exact rank-two",json.dumps(data))
    return data


def xgcd(a,b):
    """Return positive gcd and exact Bezout coefficients."""
    old_r,r,old_s,s,old_t,t=a,b,1,0,0,1
    while r:
        q=old_r//r
        old_r,r=r,old_r-q*r
        old_s,s=s,old_s-q*s
        old_t,t=t,old_t-q*t
    if old_r<0:
        old_r,old_s,old_t=-old_r,-old_s,-old_t
    need(old_s*a+old_t*b==old_r,"Bezout identity")
    return old_r,old_s,old_t


def context_class(word,k,h,lag,mu=3,c=1):
    """Exact ordinary designated class for h past and lag future rows."""
    K=len(word)
    past=[word[(k+j)%K] for j in range(-h,0)]
    future=[word[(k+j)%K] for j in range(lag)]
    C,E=translation(past,mu)
    S,A=translation(future,mu)
    mp,mf=mu**h,1 << (A+1)
    rp=(c*C*pow(1 << E,-1,mp))%mp if mp>1 else 0
    rf=((1 << A)-c*S)*pow(mu**lag,-1,mf)%mf
    r=rf+mf*((rp-rf)*pow(mf,-1,mp)%mp) if mp>1 else rf
    Delta=mp*mf
    need(0<r<Delta,"odd positive residue representative")
    need(r%mp==rp and r%mf==rf,"two-prime CRT")
    return r,Delta


def affine_window_native(word,designated,mu=3,c=1):
    out={designated:(F(1),F(0))}
    a,b=F(1),F(0)
    for j in range(designated,len(word)):
        a,b=mu*a/(1 << word[j]),(mu*b+c)/(1 << word[j])
        out[j+1]=a,b
    a,b=F(1),F(0)
    for j in range(designated-1,-1,-1):
        a,b=(1 << word[j])*a/mu,((1 << word[j])*b-c)/mu
        out[j]=a,b
    return out


def saturation_test():
    """Add the source label and its native forcing constant; pay exact index."""
    r,Delta=context_class(L2171,252,10,88)
    forms=basis_forms()
    ints=[(int(a*Delta),int(a*r+b)) for a,b in forms]
    for (a,b),(p,t) in zip(forms,ints):
        need(a*Delta==p and a*r+b==t,"basis integer on context class")
    (p,t),(q,u)=ints
    I=abs(p*u-q*t)
    need(I==abs(forms[0][0]*forms[1][1]-forms[1][0]*forms[0][1])*Delta,
         "full selected-lattice index")
    g1=gcd(gcd(abs(p),abs(q)),gcd(abs(t),abs(u)))
    g,vp,vq=xgcd(p,q)
    h,vg,vm=xgcd(g,Delta)
    cs=[vg*vp,vg*vq,vm]
    T=Delta//h
    rT=r%T
    constant=cs[0]*forms[0][1]+cs[1]*forms[1][1]+F(rT,T)
    need(constant.denominator==1,"integer constant in augmented lattice")
    cs.append(-int(constant))
    aa=cs[0]*forms[0][0]+cs[1]*forms[1][0]+cs[2]
    bb=cs[0]*forms[0][1]+cs[1]*forms[1][1]+cs[3]
    need((aa,bb)==(F(1,T),F(-rT,T)),"exact augmented lattice basis")
    need(gcd(Delta,g)==h and T*h==Delta,"saturation deficit charged")
    if rT>1:
        H=rT-1
        need(endpoint_norm((aa,bb),H)<1,"first saturated short form")
        need(endpoint_norm((aa,bb+1),H)<1,"second saturated short form")
    # Homogeneous source-label representation of 1 uses native c=1:
    # 1=2^e_252 x_253 -3 x_252. Each coefficient is retained explicitly.
    M1,M2=2**12*3**17,2**11*3**9
    co1=dict(zip((25,259,265,271),(-57,20,-8,45)))
    co2=dict(zip((252,253,255,259),(-483985422,598815343,-109667682,-5162239)))
    raw={i:cs[0]*co1.get(i,0)+cs[1]*(M1//M2)*co2.get(i,0)
         for i in co1.keys()|co2.keys()}
    raw[252]=raw.get(252,0)+M1*(cs[2]-3*cs[3])
    raw[253]=raw.get(253,0)+M1*(1 << L2171[252])*cs[3]
    D,S,xs=cycle(L2171)
    z=(xs[252]-rT)/T
    need(sum(raw[i]*xs[i] for i in raw)/M1==z,"all raw coefficients charged")
    q0=xs[252].denominator
    need((q0*z).denominator==1,"literal clearing integral, not subunit")
    need(N(q0*z)>=1,"cleared norm floor")
    ww=[L2171[(252+j)%306] for j in range(-10,88)]
    ab=affine_window_native(ww,10)
    lift={j:a*r+b for j,(a,b) in ab.items()}
    need(all(y.denominator==1 and int(y)%2 for y in lift.values()),
         "least ordinary local lift")
    need(all(y>r for j,y in lift.items() if j!=10),
         "least ordinary local lift has the designated strict minimum")
    need(r==rT and r>1,"augmented family attains full local exclusion ceiling")
    data=dict(r=str(r),Delta=str(Delta),integer_coordinate_matrix=ints,
              index=str(I),smith=[str(g1),str(I//g1)],
              augmented_index=str(h),modulus=str(T),residue=str(rT),
              bezout_coeff=list(map(str,cs)),
              raw_coeff={str(i):str(a) for i,a in raw.items()},
              clearing=str(M1),max_coefficient_bits=max(abs(a).bit_length() for a in raw.values()),
              finite_cap=str(rT-1),rational_value=str(z),least_lift_is_strict_minimum=True)
    print("saturation",json.dumps(data))
    return data


def determinant_recurrence_tests():
    """Rank-one determinant update, both seams, all prime factors retained."""
    out=[]
    tests=CONTROLS+[("306",L2171,3,1)]
    for name,word,mu,c in tests:
        if len(word)<2:
            continue
        K,A=len(word),sum(word)
        D,S,xs=cycle(word,mu,c)
        co1={0:1,1:-1}
        co2={0:2,K-1:3}
        if name=="306":
            co1=dict(zip((25,259,265,271),(-57,20,-8,45)))
            co2=dict(zip((252,253,255,259),(-483985422,598815343,-109667682,-5162239)))
        l1=sum(a*xs[i] for i,a in co1.items())
        l2=sum(a*xs[i] for i,a in co2.items())
        ds=[]
        for k in range(K):
            (a,b),(g,h)=linear_cut(word,co1,k,mu,c),linear_cut(word,co2,k,mu,c)
            (an,bn),(gn,hn)=linear_cut(word,co1,(k+1)%K,mu,c),linear_cut(word,co2,(k+1)%K,mu,c)
            delta=a*h-b*g
            dn=an*hn-bn*gn
            rhs=delta+F(D,1 << A)*(co2.get(k,0)*l1-co1.get(k,0)*l2)
            need(F(mu,1 << word[k])*dn==rhs,"joint cut determinant recurrence")
            ds.append(delta)
        out.append(dict(name=name,nonzero=sum(bool(d) for d in ds),cuts=K,
                        determinant_values=list(map(str,ds if K<8 else ds[:4]))))
    # Parametric contexts: two independently varying exponents, not only fixtures.
    for e,f in product(range(1,7),repeat=2):
        word=[1,e,2,f]
        for mu,c in ((3,1),(3,-1),(5,1)):
            D,S,xs=cycle(word,mu,c)
            l1=xs[0]-2*xs[2]
            l2=3*xs[1]+xs[3]
            aa={0:1,2:-2};bb={1:3,3:1}
            for k in range(4):
                A,B=linear_cut(word,aa,k,mu,c),linear_cut(word,bb,k,mu,c)
                C,E=linear_cut(word,aa,(k+1)%4,mu,c),linear_cut(word,bb,(k+1)%4,mu,c)
                det=A[0]*B[1]-A[1]*B[0]
                det_next=C[0]*E[1]-C[1]*E[0]
                need(F(mu,1 << word[k])*det_next==det+F(D,1 << sum(word))*(bb.get(k,0)*l1-aa.get(k,0)*l2),
                     "parameter family joint recurrence")
    print("joint determinant recurrence",len(out),"controls plus 108 variable-context words")
    return out


def window_transport_tests():
    """Exact moving-window residue/carry recurrence, including native mu=5."""
    out=[]
    for name,word,mu,c in CONTROLS+[("306",L2171,3,1)]:
        K=len(word)
        D,S,xs=cycle(word,mu,c)
        specs=[(1,1),(2,2),(3,3)]
        if K==306:
            specs.append((10,88))
        for h,lag in specs:
            residues=[context_class(word,k,h,lag,mu,c) for k in range(K)]
            js=[]; ts=[]
            for k,(r,delta) in enumerate(residues):
                rn,dn=residues[(k+1)%K]
                E=sum(word[(k+j)%K] for j in range(lag))
                G=mu**h*(1 << (E-word[k]+1))
                ee=word[(k+lag)%K]
                need(dn==(1 << ee)*G and F(mu*delta,1 << word[k])==mu*G,
                     "context transition exact overlap index")
                j=(F(mu*r+c,1 << word[k])-rn)/G
                need(j.denominator==1,"moving-window carry integer")
                t=(xs[k]-r)/delta
                tn=(xs[(k+1)%K]-rn)/dn
                need((1 << ee)*tn==mu*t+j,"mixed-window seam recurrence")
                if c==1:
                    need(-(1 << ee)<j<mu,"unit-forcing carry bound")
                if xs[k].denominator==1:
                    need(t.denominator==1,"ordinary source integral moving index")
                r_unit,delta_unit=context_class(word,k,h,lag,mu,1)
                need(delta_unit==delta and (r-c*r_unit)%delta==0,
                     "literal forcing scales the residue class")
                f=(xs[k]-c*r_unit)/delta
                qden=xs[k].denominator
                for val in (f,f+c):
                    need((qden*val).denominator==1,"degree-one forcing clearing")
                    if val:
                        need(N(qden*val)>=1,"native and cleared two-form norm floor")
                raw=((1+mu*r_unit)*xs[k]-(1 << word[k])*r_unit*xs[(k+1)%K])/delta
                need(raw==f,"homogeneous affine realization with charged native multiplier")
                # Three whole ordinary lifts check exact oddness and all row divisors.
                ww=[word[(k+j)%K] for j in range(-h,lag)]
                ab=affine_window_native(ww,h,mu,c)
                for t0 in (-1,0,1):
                    labs=[a*(r+t0*delta)+b for a,b in ab.values()]
                    need(all(y.denominator==1 and int(y)%2 for y in labs),"whole context integrality")
                js.append(int(j));ts.append(t)
            out.append(dict(name=name,h=h,lag=lag,carry_min=min(js),carry_max=max(js),
                            positive=sum(j>0 for j in js),negative=sum(j<0 for j in js),
                            zero=sum(j==0 for j in js),negative_indices=sum(t<0 for t in ts)))
    print("mixed-window transports",json.dumps(out))
    return out


def first_crossing_words(max_K=12):
    """All first-contracting words up to max_K whose fixed point is >=3.

    Before the last row, 2^E <= 3^j. At the last row the test S/D>=3
    bounds its exponent, so there is no undeclared exponent cutoff.
    """
    states=[((),0,0)]
    for K in range(1,max_K+1):
        nxt=[]
        p=3**K
        for word,E,C in states:
            S=3*C+(1 << E)
            e=1
            while (1 << (E+e))<=p:
                nxt.append((word+(e,),E+e,S))
                e+=1
            while S>=3*((1 << (E+e))-p):
                yield word+(e,),S,(1 << (E+e))-p
                e+=1
        states=nxt


def minimum_crossing_tests():
    """Execute the proposed minimum-sensitive repair, and test its ordering."""
    counts={}
    survivors=[]
    smallest_ratio=None
    by_totals={}
    examples={"increase":None,"decrease":None}
    for word,S,D in first_crossing_words():
        K,A=len(word),sum(word)
        M=1 << (A+1)
        r=((1 << A)-S)*pow(3**K,-1,M)%M
        need(follows(r,word,3,1) is not None,"first-crossing ordinary residue")
        need(S<=K*3**(K-1),"prefix-balanced upper translation bound")
        H=F(S,D)
        counts[K]=counts.get(K,0)+1
        ratio=F(r,H)
        if smallest_ratio is None or ratio<smallest_ratio[0]:
            smallest_ratio=(ratio,word,r,H)
        if r<=H:
            survivors.append(dict(word=word,residue=r,height=str(H)))
        # Order repair: move one exponent from row i+1 to row i, when
        # the resulting word remains first-contracting with H>=3.
        for i in range(K-1):
            if word[i+1]<2:
                continue
            other=list(word)
            other[i]+=1;other[i+1]-=1
            B=0
            good=True
            for j,e in enumerate(other[:-1],1):
                B+=e
                if (1 << B)>3**j:
                    good=False
                    break
            if not good:
                continue
            S1,A1=translation(other,3)
            need(A1==A and S1>S,"ordered translation strictly increases")
            Ei=sum(word[:i+1])
            ds=3**(K-2-i)*(1 << Ei)
            need(S1-S==ds,"exact adjacent-transfer translation defect")
            r1=((1 << A)-S1)*pow(3**K,-1,M)%M
            need((r1-r+ds*pow(3**K,-1,M))%M==0,"residue wrapping charged")
            direction="increase" if r1*D*S>r*D*S1 else "decrease"
            if examples[direction] is None:
                examples[direction]=dict(word=word,other=other,S=S,S1=S1,D=D,
                                         residue=r,other_residue=r1,
                                         ratio=str(F(r*D,S)),other_ratio=str(F(r1*D,S1)))
    need(not survivors,"finite first-crossing residue inequalities")
    need(all(examples.values()),"both signs defeat monotone transfer repair")
    control=[]
    for name,word,mu,c in CONTROLS+[("306",L2171,3,1)]:
        D,S,xs=cycle(word,mu,c)
        if c<0 or min(xs)<=1 or (mu==3 and c==1 and max(xs)<0):
            continue
        k=xs.index(min(xs))
        E=0; C=0
        for j in range(1,len(word)+1):
            C=mu*C+(1 << E)
            E+=word[(k+j-1)%len(word)]
            if (1 << E)>mu**j:
                H=F(c*C,(1 << E)-mu**j)
                r,Delta=context_class(word,k,0,j,mu,c)
                need(xs[k]<=H,"minimum supplies closed-source height at first contraction")
                if xs[k].denominator==1:
                    need(r<=H,"ordinary native control must not be excluded")
                control.append(dict(name=name,minimum_phase=k,first_crossing=j,
                                    H=str(H),r=str(r),excluded=r>H))
                break
        else:
            need(False,"positive c closed source must contract")
    data=dict(max_K=12,counts=counts,total=sum(counts.values()),survivors=survivors,
              minimum_ratio=[str(smallest_ratio[0]),list(smallest_ratio[1]),
                             smallest_ratio[2],str(smallest_ratio[3])],
              ordering_counterexamples=examples,controls=control)
    print("minimum crossing",json.dumps(data))
    return data


def repeated_block_tests():
    """Two-context repair, with all affine fixed-point and forcing costs."""
    controls=0
    for name,word,mu,c in CONTROLS+[("306",L2171,3,1)]:
        D,S,xs=cycle(word,mu,c)
        K=len(word)
        for k in range(K):
            for length in (1,2,3):
                block=[word[(k+j)%K] for j in range(length)]
                C,A=translation(block,mu)
                B=mu**length-(1 << A)
                x=xs[k]
                y=xs[(k+length)%K]
                need((1 << A)*(B*y+c*C)==mu**length*(B*x+c*C),
                     "affine fixed-point conjugacy identity")
                if x.denominator==1:
                    val=B*x+c*C
                    need(val.denominator==1,"ordinary fixed-point numerator integral")
                    if val:
                        need(int(val)%(1 << (A+1))==0,"extra odd terminal bit")
                controls+=1
    out=[]
    for r,s in product(range(1,17),repeat=2):
        prefix=[1,2]*r+[1,1,2]*s
        K=len(prefix)+1
        p=3**K
        b=p.bit_length()-sum(prefix)
        word=prefix+[b]
        D,S,xs=cycle(word)
        need(D>0 and xs[0]==min(xs),"two-block closed rational minimum")
        m,y,z=xs[0],xs[2*r],xs[-1]
        need(y+5==F(9,8)**r*(m+5),"u^r exact conjugacy")
        need(11*z+19==F(27,16)**s*(11*y+19),"v^s exact conjugacy")
        # Ordinary realizations of the literal two-block prefix check the
        # lower bounds without assuming that the rational cycle is ordinary.
        C,A=translation(prefix,3)
        M=1 << (A+1)
        rho=((1 << A)-C)*pow(3**len(prefix),-1,M)%M
        for t in (0,1):
            n=rho+t*M
            mid=follows(n,[1,2]*r,3,1)
            end=follows(mid,[1,1,2]*s,3,1)
            need((n+5)%(2*8**r)==0,"u^r charged divisor")
            need((11*mid+19)%(2*16**s)==0,"v^s charged divisor")
            need(n+5>=2*8**r,"positive u^r lower bound")
            need(n+5>=F(2*16**s+36,11)*F(8,9)**r,"positive v^s lower bound")
            # Square to avoid real roots: m+5 > 2^((K-3)/2).
            need((n+5)**2>(1 << (K-3)),"combined exponential minimum bound")
        lower=max(F(2*8**r-5),F(2*16**s+36,11)*F(8,9)**r-5)
        out.append(dict(r=r,s=s,K=K,b=b,minimum=str(m),q=str(m.denominator),
                        prefix_lift=str(rho),lower_bound=str(lower),
                        excluded_by_repetition_height=lower>m))
    # Rational inequalities behind the uniform K>=65536 tail calibration.
    need(F(9,8)**4<2,"no uncharged logarithmic estimate")
    need(65536**48 < (1 << 65536),"K^48<2^K base case")
    need(F(65537,65536)**48<2,"K^48<2^K induction ratio")
    need(F(3*65536,8)>18438,"full L2921 constant charged in tail")
    # Removing the base-word height charge is false even for an ordinary
    # increasing prefix with its designated minimum retained.
    seed=27
    lab=seed
    base=[]
    E=0
    for j in range(1,21):
        z=3*lab+1
        e=(z & -z).bit_length()-1
        lab=z >> e
        base.append(e); E+=e
        need(3**j>(1 << E) and lab>seed,"long ordinary expanding-prefix control")
    C,A=translation(base,3)
    B=3**len(base)-(1 << A)
    need((B*seed+C)%(1 << (A+1))==0,"large-base fixed-point charge")
    need(F((1 << (A+1))-C,B)<=seed,"correct charged lower bound")
    need((seed+5)**2<(1 << (len(base)-3)),"free exponential-in-length bound is false")
    data=dict(native_row_checks=controls,parameter_box=[1,16],tested=len(out),
              excludes=sum(d["excluded_by_repetition_height"] for d in out),
              large_K_threshold=65536,large_K_result="conditional on L2921, only this two-block family",
              uncharged_counterexample=dict(seed=seed,word=base,endpoint=lab,A=A,B=B,C=C,
                                             charged_lower=str(F((1 << (A+1))-C,B))),
              witnesses=out)
    print("repeated blocks",json.dumps({k:v for k,v in data.items() if k!="witnesses"}))
    return data


def repeated_block_finite_tail():
    """Collapse the finite two-parameter check to one exact bound per period.

    Larger terminal b only lowers S/D, so only the least contracting b is
    tested. Exceptions to the coarse bound are checked by their actual S.
    """
    p=1
    exceptions=[]
    checked=0
    for K in range(1,65536):
        p*=3
        if K<6:
            continue
        D=(1 << p.bit_length())-p
        # ceil(K*3^(K-1)/D+5), computed by one small-quotient division.
        U=(K*(p//3)+6*D-1)//D
        if U*U >= (1 << (K-3)):
            exceptions.append(K)
        checked+=1
    exact=[]
    for K in exceptions:
        for r in range(1,(K-4)//2+1):
            rem=K-1-2*r
            if rem<3 or rem%3:
                continue
            s=rem//3
            prefix=[1,2]*r+[1,1,2]*s
            b=(3**K).bit_length()-sum(prefix)
            word=prefix+[b]
            D,S,xs=cycle(word)
            low1=F(2*8**r-5)
            low2=F(2*16**s+36,11)*F(8,9)**r-5
            lower=max(low1,low2)
            need(lower>xs[0],"all exceptional two-block periods excluded exactly")
            exact.append(dict(K=K,r=r,s=s,b=b,minimum=str(xs[0]),lower=str(lower)))
    data=dict(checked_periods=checked,coarse_exceptions=exceptions,
              exact_exceptional_pairs=len(exact),witnesses=exact,
              conclusion="all r,s>=1 and contracting terminal b, conditional on L2921 for K>=65536")
    print("two-block finite tail",json.dumps({k:v for k,v in data.items() if k!="witnesses"}))
    return data
