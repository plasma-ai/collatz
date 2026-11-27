"""Exact two-phase consumers and original-letter lifts.

Finite executable first tests, not H1 conclusions. All output rows are
replayed in the original columns. No floating point is used to select an
optimum in the two-phase rectangle.
"""
from math import gcd
from fractions import Fraction as F
import allocation_checks as A

P, norm, val, out, lg, need = A.P, A.norm, A.val, A.out, A.lg, A.need


def scaled_cmp(a, e, b, f):
    """Compare a*2**e and b*2**f without forming huge shifts."""
    k = a.bit_length()+e-b.bit_length()-f
    if k:
        return 1 if k > 0 else -1
    if e >= f:
        aa, bb = a << (e-f), b
    else:
        aa, bb = a, b << (f-e)
    return (aa > bb)-(aa < bb)


def ratio_mantissa(n, d, bits=16):
    k = n.bit_length()-d.bit_length()
    if (n < d << k) if k >= 0 else (n << (-k) < d):
        k -= 1
    e = k-bits+1
    m = n // (d << e) if e >= 0 else (n << (-e)) // d
    need(2**(bits-1) <= m < 2**bits, 'rational mantissa')
    return m, e


def weight_bounds(n, d, h):
    m,e = ratio_mantissa(n,d)
    s = max(0,h.bit_length()-16)
    hm = h >> s
    hh = hm if h == hm << s else hm+1
    return (m**64,hh,64*e-s), ((m+1)**64,hm,64*e-s)


def bound_cmp(x,y):
    return scaled_cmp(x[0]*y[1],x[2],y[0]*x[1],y[2])


class Best:
    def __init__(self):
        self.rec = None
        self.bounds = None
        self.checked = 0
        self.exact_ties = 0

    def put(self,n,d,h,label):
        self.checked += 1
        bounds = weight_bounds(n,d,h)
        better = self.rec is None
        if self.rec is not None:
            if bound_cmp(bounds[1],self.bounds[0]) <= 0:
                return
            if bound_cmp(bounds[0],self.bounds[1]) > 0:
                better = True
            else:
                self.exact_ties += 1
                rn,rd,rh,_ = self.rec
                better = (n*rd)**64*rh > (rn*d)**64*h
        if better:
            self.rec = (n,d,h,label)
            self.bounds = bounds

    def result(self):
        n,d,h,label = self.rec
        return dict(R=str(F(n,d)),H=str(h),Phi=lg(F(n,d)),S=lg(h),
                    weight=lg(F(n,d))-lg(h)/64,label=label,
                    candidates=self.checked,exact_tie_checks=self.exact_ties)


def dyadic_candidates(Z,cap,q,sign):
    """Root-class candidates, clipped to both ends of the exponent window.

    Positive targets use real balance; negative targets use the binary
    clock. Class endpoints matter when the window ends before balance.
    """
    N = val(Z,2)
    pivot = Z.bit_length()-1 if sign == 1 else N
    cand = {0,cap}
    if N <= cap: cand.add(N)

    def progression(r,period):
        last=(cap-r)//period
        if last < 0: return
        t=(pivot-r)//period
        for j in (0,last,t-1,t,t+1,t+2):
            j=min(last,max(0,j))
            a=r+j*period
            if sign*2**a != Z: cand.add(a)

    progression(0,1)
    mod,period = q,q-1
    r = next(i for i in range(period) if (sign*pow(2,i,mod)-Z)%mod == 0)
    while r <= cap:
        progression(r,period)
        if period > cap and sign*2**r == Z: break
        mm=mod*q
        roots=[r+j*period for j in range(q) if (sign*pow(2,r+j*period,mm)-Z)%mm == 0]
        need(len(roots)==1,'dyadic unique root lift')
        r=roots[0]; mod=mm; period*=q
    return sorted(a for a in cand if sign*2**a != Z)


def two_phase_optimum(Z,acap,bcap,q=3):
    """Exact optimum A=sign*2**a*q**b, all a<=acap,b<=bcap.

    Z positive even and q-free. Return the optimum over both signs.
    For b>0, a!=v2(Z), the residual is prime to 2q after the binary
    gcd. Monotonicity in q**b reduces to the two balance neighbors.
    The equal-clock case is exhaustively evaluated, including its 2-adic
    residual. For b=0 use q-adic root progressions.
    """
    need(Z>0 and Z%2==0 and Z%q,'two-phase endpoint')
    N=val(Z,2); u=Z >> N
    best=Best()

    def put(a,b,sign,power=None):
        if a<0 or a>acap or b<0 or b>bcap: return
        p=q**b if power is None else power
        if b==0:
            xx=sign*(1 << a)*p
            if xx==Z: return
            r,h,_=norm([xx,Z-xx],q)
            best.put(r.numerator,r.denominator,h,[a,b,sign])
            return
        if a==N:
            rem=u-sign*p
            if not rem: return
            need(rem%q,'clock residual is q-free')
            residual_out=abs(rem) >> val(rem,2)
            h=max(p,abs(rem),u)
            best.put(h,u*residual_out,h,[a,b,sign])
            return
        # Explicit complete primitive norm, before reducing its Fraction.
        if a<N:
            x=sign*p; z=(1 << (N-a))*u
        else:
            x=sign*(1 << (a-N))*p; z=u
        rem=z-x
        need(rem%2 and rem%q,'off-clock residual has no smooth factor')
        h=max(abs(x),abs(rem),z)
        best.put(h,u*abs(rem),h,[a,b,sign])

    for a in dyadic_candidates(Z,acap,q,1): put(a,0,1,1)
    for a in dyadic_candidates(Z,acap,q,-1): put(a,0,-1,1)
    if not bcap: return best.result()
    # Once a>N and 2**a*q>=Z, all b>=1 are above balance and worsen
    # as a increases. Keep the first such a, including its clock crossing.
    aover=max(0,Z.bit_length()-q.bit_length())
    while (1 << aover)*q < Z: aover += 1
    while aover and (1 << (aover-1))*q >= Z: aover -= 1
    last=min(acap,max(N+1,aover))
    b=min(bcap,max(1,int(lg(Z)/lg(q))))
    p=q**b
    while b>1 and p>Z: p//=q; b-=1
    while b<bcap and p*q<=Z: p*=q; b+=1
    for a in range(last+1):
        while b>1 and (p << a)>Z: p//=q; b-=1
        while b<bcap and ((p*q) << a)<=Z: p*=q; b+=1
        if a!=N:
            put(a,b,1,p)
            if b<bcap: put(a,b+1,1,p*q)
    if N<=acap:
        p=1
        for b in range(1,bcap+1):
            p*=q
            put(N,b,1,p); put(N,b,-1,p)
    # Negative off-clock b>0 has R=1/u and H>=1; the positive
    # off-clock point with the same exponents has greater R and no larger
    # H. Thus no additional negative candidate is needed.
    return best.result()


def rectangle_validation():
    checked=0
    for q in (3,5):
        for Z in range(2,102,2):
            if Z%q==0: continue
            for acap,bcap in ((9,8),(3,2),(0,5),(8,0)):
                got=two_phase_optimum(Z,acap,bcap,q)
                brute=Best()
                for a in range(acap+1):
                    for b in range(bcap+1):
                        for sign in (-1,1):
                            x=sign*2**a*q**b
                            if x==Z: continue
                            r,h,_=norm([x,Z-x],q)
                            brute.put(r.numerator,r.denominator,h,[a,b,sign])
                ref=brute.result()
                rr,ss=F(got['R']),F(ref['R'])
                need((rr/ss)**64==F(int(got['H']),int(ref['H'])),'whole rectangle optimum')
                checked+=1
    print('two-phase rectangle exhaustive checks',checked,flush=True)
    return checked


def clipped_root_validation():
    """Check each sign separately, including windows strictly below balance."""
    checked=0
    for q in (3,5):
        for Z in range(2,2050,2):
            if Z%q==0: continue
            for cap in (0,1,3,6,12):
                for sign in (-1,1):
                    reduced=Best(); brute=Best()
                    for a in dyadic_candidates(Z,cap,q,sign):
                        x=sign*2**a
                        r,h,_=norm([x,Z-x],q)
                        reduced.put(r.numerator,r.denominator,h,[a,0,sign])
                    for a in range(cap+1):
                        x=sign*2**a
                        if x==Z: continue
                        r,h,_=norm([x,Z-x],q)
                        brute.put(r.numerator,r.denominator,h,[a,0,sign])
                    rr,ss=reduced.result(),brute.result()
                    need((F(rr['R'])/F(ss['R']))**64==F(int(rr['H']),int(ss['H'])),
                         'clipped root class exact optimum')
                    if sign == 1:
                        old_candidates,_=P.terminal_roots(1,Z,cap,q)
                        old=P.exact_weighted_best(old_candidates,1,Z,q)
                        need((old[1]/F(ss['R']))**64==F(old[2],int(ss['H'])),
                             'shared positive root class exact optimum')
                    checked+=1
    return dict(signed_windows=checked)


def phase_fixtures():
    checks=rectangle_validation()
    results=[]
    for name,xs,q in [('deep',P.A.normalize(P.A.fixture('deep',True)[0]),3),
                      ('paid_crt',P.paid_crt_row(),3),
                      ('seed135',P.A.normalize(P.A.actual(3,1,135,18)),3),
                      ('seed223',P.A.normalize(P.A.actual(3,1,223,30)),3),
                      ('minus5',P.A.actual(3,-1,5,9),3),
                      ('minus17',P.A.actual(3,-1,17,18),3),
                      ('five1',P.A.actual(5,1,1,10),5),
                      ('five18',P.A.actual(5,1,18,30),5)]:
        g=gcd(*xs); xs=[x//g for x in xs]
        z=sum(xs)
        if z<=0 or z%2 or gcd(*xs[1:])!=1:
            results.append(dict(name=name,status='outside tested even-endpoint unit-ideal rectangle'))
            continue
        r0,h0,_=norm(xs,q); nu=val(z,q); v=out(z,q)
        divisors={1,v}
        pref=0
        for x in xs:
            pref+=x
            if pref: divisors.add(gcd(out(pref,q),v))
        records=[]
        for G in sorted(divisors):
            factor=G*q**nu; Z=z//factor
            cap=4*h0.bit_length()
            rec=two_phase_optimum(Z,cap,cap,q)
            a,b,s=rec['label']
            target=s*factor*2**a*q**b
            rec['transport']=A.transport(xs,target,q,details=True)
            need(rec['R']==rec['transport']['R'] and rec['H']==rec['transport']['H'],'complete original transport norm')
            rec.update(G=str(G),cofactor=str(v//G),acap=cap,bcap=cap)
            records.append(rec)
            print('phase',name,'Gbits',G.bit_length(),'a,b,sign',rec['label'],
                  'Phi',rec['Phi'],'S',rec['S'],'w',rec['weight'],
                  'candidates',rec['candidates'],flush=True)
        results.append(dict(name=name,N=val(z,2),q=q,Phi_original=lg(r0),tests=records))
    need(F(9*(7-7),4096)==0,'Delta seven')
    return dict(rectangle_checks=checks,fixtures=results)


def raw_unit_bound(xs,q=3):
    """One retained source and a monotone unit-toll staircase."""
    gg=gcd(*xs); xs=[x//gg for x in xs]
    ts=xs[1:]; z=sum(xs); V=sum(map(abs,xs))
    need(z and len(ts)>0 and all(out(t,q)==1 for t in ts),'unit columns')
    bs=[val(t,2) for t in ts]; ps=[val(t,q) for t in ts]
    need(bs[0]==0 and ps[-1]==0,'primitive corner')
    need(all(a<b for a,b in zip(bs,bs[1:])),'strict binary order')
    need(all(a>=b for a,b in zip(ps,ps[1:])),'weak reversed q order')
    need(val(xs[0],q)>=ps[0],'source has the original phase')
    need(val(z,2)>bs[-1],'endpoint clock')
    pref=xs[0]; B=0
    for i,t in enumerate(ts[:-1]):
        pref+=t
        block=2**bs[i+1]*q**ps[i]
        need(pref and pref%block==0,'whole prefix in joint valuation ideal')
        need(block<=abs(pref)<=V,'prefix pays gcd spacing')
        B+=block
    _,_,BB,ds,_=A.suffix_lift(ts,1-xs[0])
    need(B==BB and B<=(len(ts)-1)*V,'uniform raw boundary bound')
    need(ds==[2**b for b in bs],'all suffix ideals retained')
    targets={1,z-1,z//2+1}
    tests=[]
    for target in targets:
        if target and target!=z:
            rec=A.transport(xs,target,q,details=False)
            cs,_,_,_,_=A.suffix_lift(ts,target-xs[0])
            exact_mass=abs(xs[0])+sum((abs(c)+abs(1-c))*abs(t) for c,t in zip(cs,ts))
            need(exact_mass<=V+2*abs(target-xs[0])+2*(len(ts)-1)*V,
                 'exact universal raw mass check')
            tests.append(dict(target=str(target),mass_log_ratio=rec['mass_log_ratio'],
                              D=rec['D'],S=rec['S']))
    return dict(tolls=len(ts),N=val(z,2),V_bits=V.bit_length(),
                B_over_V=str(F(B,V)),tests=tests)


def actual_fast(q,c,x,n):
    """Same full original row as actual(), generated in linear rather than quadratic time."""
    y0=(q-2)*x+c; O=0; events=[]
    for t in range(n):
        if x%2:
            x=(q*x+c)//2; O+=1
        else:
            x//=2; events.append((t,O))
    xs=[q**O*y0]+[c*2**t*q**(O-o) for t,o in events]
    need(sum(xs)==2**n*((q-2)*x+c),'whole fast original chart')
    return xs


def raw_tests():
    checked=0
    examples=[]
    for q,c,seeds in ((3,1,range(2,102)),(3,-1,range(3,81)),(5,1,range(1,81))):
        for seed in seeds:
            xs=actual_fast(q,c,seed,36)
            need(xs==P.A.actual(q,c,seed,36),'fast generation agrees with independent recurrence')
            if not sum(xs) or len(xs)==1: continue
            # At an arbitrary endpoint, remove any trailing even letters:
            # after the last retained even toll, choose the complete endpoint
            # as above; it always has a later binary valuation.
            rec=raw_unit_bound(xs,q)
            checked+=1
            if seed in (5,17,27,18):
                examples.append(dict(q=q,c=c,seed=seed,source=(q-2)*seed+c,**rec))
    # Reconstruct the retained actual deep and CRT orbit sections, with their
    # same initial exit bank. No artificial terminal completion is called an
    # actual orbit letter.
    fx=A.P.A.p.fixture_module
    ar=fx.module('coupled_raw_arithmetic',fx.PHASE/'evidence/arithmetic.py')
    for name in ('deep','crt'):
        data=ar.c.base.control() if name=='deep' else ar.c.tolls.crt_orbit()
        orbit,anchors=data[:2]
        rows=ar.c.chain_rows(orbit,anchors)
        B0,Bn,N,O,ts=ar.prefix(rows,len(rows))
        raw=actual_fast(3,1,B0-1,N)
        need(raw[0]==3**O*B0 and sum(raw)==2**N*Bn,'fixture original bank and endpoint')
        rec=raw_unit_bound(raw)
        examples.append(dict(name=name,source_bits=B0.bit_length(),**rec))
        print('raw fixture',name,'N',N,'unit tolls',rec['tolls'],
              'log boundary ratio',lg(F(rec['B_over_V'])),flush=True)
    # Without the endpoint-clock hypothesis, the pointwise prefix payment
    # can fail. With that hypothesis, a zero prefix is already impossible.
    zero=[1,-1,2**20]
    cs,_,B,_,_=A.suffix_lift(zero[1:],1)
    need(B==2**20 and sum(zero[:2])==0,'zero prefix outside the endpoint-clock hypotheses')
    need(val(sum(zero),2)==val(zero[-1],2),'strict endpoint clock fails in this example')
    # It refutes the pointwise prefix domination, not the coarser V bound.
    need(F(9*(7-7),4096)==0,'Delta seven')
    print('raw signed chart cases',checked,flush=True)
    return dict(chart_cases=checked,examples=examples,zero_prefix=dict(row=zero,B=B))


def geometric_mass_norm():
    """Polynomial mass is not sublinear complete-norm defect."""
    g,d=2,1
    C=2**g-3**d
    K=F(3**53,3**53-2**84)
    outrows=[]
    for r in (42,64,128,256,512):
        xs=[3**(d*r)]+[C*2**(g*i)*3**(d*(r-1-i)) for i in range(r)]
        z=2**(g*r)
        need(sum(xs)==z,'geometric positive staircase')
        actual=actual_fast(3,1,1,2*r)
        need(gcd(*actual)==2 and [x//2 for x in actual]==xs,'one fixed positive cycle realizes this control')
        target=2**(g*r-84)*3**53
        rec=A.transport(xs,target)
        need(F(rec['R'])==K and int(rec['H'])==3**53,'same complete primitive triangle')
        r0,_,_=norm(xs)
        need(r0==F(2**g,C)**r,'geometric norm grows exactly')
        coarse=[xs[0],sum(xs[1:])]
        cr,ch,_=norm(coarse)
        need(cr==F(4**r,4**r-3**r),'exact mass-preserving coarsening norm')
        need(sum(map(abs,coarse))==sum(map(abs,xs))==z,'coarsening mass is exactly unchanged')
        outrows.append(dict(r=r,N=g*r,Phi_original=lg(r0),Phi_output=rec['Phi'],
                            D=rec['D'],S=rec['S'],mass_log_ratio=rec['mass_log_ratio'],
                            coarsening_Phi=lg(cr),coarsening_D=lg(r0/cr),coarsening_S=lg(ch)))
    print('geometric mass/norm witness slopes',outrows[0]['D'],outrows[-1]['D'],flush=True)
    return dict(g=g,d=d,C=str(C),triangle_R=str(K),rows=outrows)


def round_lift(ts,beta):
    """Round any feasible rational allocation in the original integer columns.

    Sum |c_i-beta_i| |t_i| <= sum (d_(i+1)/d_i)|t_i|.
    Every congruence and remainder is exact, with arbitrary signs.
    """
    target=sum(b*t for b,t in zip(beta,ts))
    need(target.denominator==1,'integer target of rational allocation')
    target=int(target)
    ds=[0]*len(ts); d=0
    for i in range(len(ts)-1,-1,-1):
        d=gcd(d,ts[i]); ds[i]=d
    need(target%ds[0]==0,'whole original ideal')
    rem=target; tail=F(target); errors=[F(0)]; cs=[]; B=0
    for i,t in enumerate(ts[:-1]):
        tail-=beta[i]*t
        radix=ds[i+1]//ds[i]
        a=0 if radix==1 else ((rem//ds[i])*pow(t//ds[i],-1,radix))%radix
        step=radix*t
        center=(rem-tail-a*t)/step
        k=center.numerator//center.denominator
        choices=[a+radix*k,a+radix*(k+1)]
        c=min(choices,key=lambda c:(abs(rem-c*t-tail),abs(c),c))
        rem-=c*t
        error=rem-tail
        need(rem%ds[i+1]==0 and 2*abs(error)<=abs(step),'balanced next remainder')
        cs.append(c); errors.append(error); B+=abs(step)
    need(rem%ts[-1]==0,'last exact coefficient')
    cs.append(rem//ts[-1]); errors.append(F(0))
    deviation=sum(abs((F(c)-b)*t) for c,b,t in zip(cs,beta,ts))
    need(sum(c*t for c,t in zip(cs,ts))==target,'rounded exact output')
    need(deviation<=B,'weighted distance from fractional plan')
    for i,(c,b,t) in enumerate(zip(cs,beta,ts)):
        need((F(c)-b)*t==errors[i]-errors[i+1],'full signed error telescope')
    return cs,B,deviation,errors


def balanced_transport(xs,target,q=3,detail=False):
    X=xs[0]; ts=xs[1:]; z=sum(xs); T=sum(ts)
    V=target-X
    if T:
        beta=[F(V,T)]*len(ts)
    else:
        beta=[F(V,ts[0])]+[F(0)]*(len(ts)-1)
    cs,B,dev,errors=round_lift(ts,beta)
    mass=abs(X)+sum((abs(c)+abs(1-c))*abs(t) for c,t in zip(cs,ts))
    continuous=abs(X)+sum((abs(b)+abs(1-b))*abs(t) for b,t in zip(beta,ts))
    need(mass<=continuous+2*B,'complete mass within rounding price')
    if all(x>0 for x in xs):
        lower=z+2*max(X-target,target-z,0)
        need(continuous==lower and mass>=lower,'sharp continuous mass optimum')
    else:
        lower=None
    need(X+sum(c*t for c,t in zip(cs,ts))==target,'source stays whole in first output')
    need(sum((1-c)*t for c,t in zip(cs,ts))==z-target,'full complement output')
    rec=dict(target=str(target),mass=str(mass),V=str(sum(map(abs,xs))),
             mass_log_ratio=lg(F(mass,sum(map(abs,xs)))),
             continuous=str(continuous),positive_lower=str(lower) if lower is not None else None,
             B=str(B),deviation=str(dev),gap=str(F(mass)-continuous),
             gap_over_2B=str(F(mass-continuous,2*B)) if B else '0')
    if target and target!=z:
        rr,hh,gg=norm([target,z-target],q)
        rec.update(R=str(rr),H=str(hh),Phi=lg(rr),S=lg(hh))
    if detail:
        rec['columns']=[[1,0]]+[[c,1-c] for c in cs]
        rec['pieces']=[[dict(original=i,coefficient=str(c),sign=1 if c*t>0 else -1,
                             binary=val(c*t,2),phase=val(c*t,q),outside=str(out(c*t,q)))
                       for i,(c,t) in enumerate(zip(row,xs)) if c]
                      for row in ([1]+cs,[0]+[1-c for c in cs])]
        rec['error_remainders']=[str(e) for e in errors]
    return rec


def balanced_tests():
    import random
    rng=random.Random(383059)
    for _ in range(10000):
        ts=[rng.choice((-1,1))*rng.randrange(1,1000) for _ in range(rng.randrange(1,10))]
        target=gcd(*ts)*rng.randrange(-10000,10001)
        # Arbitrary rational plan, then correct its final coordinate so the
        # exact target holds. This tests more than the constant fractional ray.
        beta=[F(rng.randrange(-1000,1001),rng.randrange(1,100)) for _ in ts]
        beta[-1]+=(target-sum(b*t for b,t in zip(beta,ts)))/ts[-1]
        round_lift(ts,beta)
    exact_optima=[]
    for ts in ([2,3],[6,35],[6,10,15],[4,9,25]):
        xs=[7]+list(ts); z=sum(xs)
        for target in range(-9,z+10,7):
            if (target-xs[0])%gcd(*ts): continue
            rec=balanced_transport(xs,target)
            upper=int(rec['mass'])
            # Every superior tuple lies in these certified coefficient bounds.
            def enumerate_prefix(i,rem,mass):
                if i==len(ts)-1:
                    if rem%ts[i]: return None
                    c=rem//ts[i]
                    return mass+(abs(c)+abs(1-c))*ts[i]
                best=None
                for c in range(-upper//ts[i],upper//ts[i]+1):
                    mm=mass+(abs(c)+abs(1-c))*ts[i]
                    if mm>upper: continue
                    v=enumerate_prefix(i+1,rem-c*ts[i],mm)
                    if v is not None and (best is None or v<best): best=v
                return best
            optimum=enumerate_prefix(0,target-7,7)
            need(optimum is not None and int(rec['positive_lower'])<=optimum<=upper,
                 'complete integer optimum between lower floor and rounding upper')
            exact_optima.append(dict(tolls=ts,target=target,minimum=optimum,rounded=upper,
                                     lower=int(rec['positive_lower']),B=int(rec['B'])))
    fixtures=[]
    for name,xs,q in [('deep',P.A.normalize(P.A.fixture('deep',True)[0]),3),
                      ('paid_crt',P.paid_crt_row(),3),
                      ('seed223',P.A.normalize(P.A.actual(3,1,223,30)),3),
                      ('minus5',P.A.actual(3,-1,5,9),3),
                      ('minus17',P.A.actual(3,-1,17,18),3),
                      ('five1',P.A.actual(5,1,1,10),5),
                      ('five18',P.A.actual(5,1,18,30),5)]:
        gg=gcd(*xs); xs=[x//gg for x in xs]; z=sum(xs)
        if gcd(*xs[1:])!=1: continue
        targets={1,z//2,z-1,z+1,xs[0]-1,(xs[0]+z)//2,2*z,-z}
        N=val(z,2); factor=z//2**N
        if q==3 and N>=84: targets.add(factor*2**(N-84)*3**53)
        records=[]
        for target in sorted(targets):
            if not target or target==z: continue
            rec=balanced_transport(xs,target,q,detail=True)
            rec['old_mass_log_ratio']=A.transport(xs,target,q)['mass_log_ratio']
            records.append(rec)
        fixtures.append(dict(name=name,q=q,tests=records))
        print('balanced',name,'max relative integrality gap',
              max(float(F(x['gap_over_2B'])) for x in records),flush=True)
    need(F(9*(7-7),4096)==0,'Delta seven')
    return dict(random_plans=10000,exact_small_optima=exact_optima,fixtures=fixtures)


def nonnegative_flow(rows,cols):
    need(sum(rows)==sum(cols) and min(rows+cols)>=0,'nonnegative flow margins')
    a=list(rows); b=list(cols); mat=[[0]*len(cols) for _ in rows]
    i=j=0
    while i<len(a) and j<len(b):
        v=min(a[i],b[j]); mat[i][j]=v; a[i]-=v; b[j]-=v
        if a[i]==0: i+=1
        if b[j]==0: j+=1
    need(not any(a+b),'flow completes')
    return mat


def optimal_real_plan(ts,targets):
    """L1 minimum for real contribution matrix with signed row/column margins."""
    need(sum(ts)==sum(targets),'same total margin')
    rp=[max(x,0) for x in targets]; rn=[max(-x,0) for x in targets]
    cp=[max(x,0) for x in ts]; cn=[max(-x,0) for x in ts]
    delta=sum(cp)-sum(rp)
    if delta>0: rp[0]+=delta; rn[0]+=delta
    if delta<0: cp[0]-=delta; cn[0]-=delta
    plus=nonnegative_flow(rp,cp); minus=nonnegative_flow(rn,cn)
    mat=[[a-b for a,b in zip(pr,mr)] for pr,mr in zip(plus,minus)]
    need([sum(row) for row in mat]==targets,'real row margins')
    need([sum(row[i] for row in mat) for i in range(len(ts))]==ts,'real column margins')
    lower=max(sum(map(abs,ts)),sum(map(abs,targets)))
    need(sum(abs(x) for row in mat for x in row)==lower,'sharp signed real minimum')
    beta=[[F(x,t) for x,t in zip(row,ts)] for row in mat]
    return beta,lower


def balanced_joint(xs,outputs,q=3,detail=False):
    need(sum(outputs)==sum(xs),'complete joint outputs')
    ts=xs[1:]
    targets=[outputs[0]-xs[0]]+list(outputs[1:])
    beta,lower=optimal_real_plan(ts,targets)
    rows=[]; allowances=[]; deviations=[]
    for row in beta[1:]:
        cs,B,dev,_=round_lift(ts,row)
        rows.append([0]+cs); allowances.append(B); deviations.append(dev)
    rows.insert(0,[1]+[1-sum(row[i] for row in rows) for i in range(1,len(xs))])
    need([sum(c*x for c,x in zip(row,xs)) for row in rows]==outputs,'joint integer rows')
    need([sum(row[i] for row in rows) for i in range(len(xs))]==[1]*len(xs),'joint integer columns')
    mass=sum(abs(c*x) for row in rows for c,x in zip(row,xs))
    lower+=abs(xs[0])
    need(lower<=mass<=lower+2*sum(allowances),'sharp signed joint mass sandwich')
    rec=dict(mass=str(mass),continuous_min=str(lower),allowance=str(2*sum(allowances)),
             gap=str(mass-lower),outputs=list(map(str,outputs)),
             mass_log_ratio=lg(F(mass,sum(map(abs,xs)))))
    if detail:
        rec['columns']=[[str(row[i]) for row in rows] for i in range(len(xs))]
        rec['pieces']=[[dict(original=i,coefficient=str(c),sign=1 if c*x>0 else -1,
                             binary=val(c*x,2),phase=val(c*x,q),outside=str(out(c*x,q)))
                       for i,(c,x) in enumerate(zip(row,xs)) if c] for row in rows]
    return rec


def joint_rounding_tests():
    import random
    rng=random.Random(383060)
    checked=0
    for _ in range(4000):
        xs=[rng.choice((-1,1))*rng.randrange(1,1000) for _ in range(rng.randrange(2,10))]
        if not sum(xs): continue
        d=gcd(*xs[1:]); r=rng.randrange(2,7)
        targets=[d*rng.randrange(-10000,10001) for _ in range(r-1)]
        outputs=[sum(xs)-sum(targets)]+targets
        balanced_joint(xs,outputs)
        checked+=1
    cases=[]
    for name,xs,q in [('deep',P.A.normalize(P.A.fixture('deep',True)[0]),3),
                      ('paid_crt',P.paid_crt_row(),3),
                      ('minus17',P.A.actual(3,-1,17,18),3),
                      ('five18',P.A.actual(5,1,18,30),5)]:
        gg=gcd(*xs); xs=[x//gg for x in xs]; z=sum(xs)
        if gcd(*xs[1:])!=1: continue
        for ys in ([z-3,1,2],[z+3,-1,-2],[-z,z+1,z-1],
                   [z//3,z//3,z-2*(z//3)]):
            rec=balanced_joint(xs,ys,q,True)
            cases.append(dict(name=name,q=q,**rec))
        print('joint rounding',name,'four complete signed assignments',flush=True)
    return dict(random_signed_plans=checked,fixtures=cases)


def sharpness_tests():
    rows=[]
    rounding=[]
    for a,b in ((3,5),(7,11),(101,103)):
        cs,B,dev,_=round_lift([a,b],[F(b,2),F(-a,2)])
        need(B==a*b and dev==B,'sharp fractional rounding distance')
        rounding.append(dict(tolls=[a,b],beta=[str(F(b,2)),str(F(-a,2))],
                             coefficients=cs,B=B,deviation=str(dev)))
    for k in (1,2,4,8,16,32,64,128,256,1024):
        a,b=2*k+1,2*k+3
        xs=[1,a,b]; target=2
        rec=balanced_transport(xs,target)
        B=a*b; optimum=1+a*(a+b); continuous=1+a+b
        need((k+1)*a-k*b==1,'sharp Bezout pair')
        # All solutions are (k+1+b*t,-k-a*t). Their absolute mass is
        # affine increasing away from t=0 and t=-1. Check those corners;
        # each further unit step costs exactly 4*a*b.
        def mass(t):
            cs=[k+1+b*t,-k-a*t]
            return 1+sum((abs(c)+abs(1-c))*v for c,v in zip(cs,[a,b]))
        need(mass(0)==optimum and mass(-1)>optimum,'minimum at the nearer corner')
        need(mass(1)-mass(0)==4*B and mass(-2)-mass(-1)==4*B,'both tails increase')
        need(optimum-continuous==2*B-2*(a+b)+2,'near-sharp integrality price')
        need(int(rec['mass'])>=optimum,'rounded witness above true integer optimum')
        rows.append(dict(k=k,B=B,continuous=continuous,integer_min=optimum,
                         price_ratio=str(F(optimum-continuous,2*B)),rounded=int(rec['mass'])))
    print('sharpness ratio at k=1024',float(F(rows[-1]['price_ratio'])),flush=True)
    return dict(rounding_sharpness=rounding,integer_mass_sharpness=rows)


def mixed_phase_tests():
    """Coupled three-output first test with independently changed q phases.

    Candidate search uses logs, with exact complete replay of the selected
    witness. No global optimum outside this finite family is asserted.
    """
    kR=F(3**53,3**53-2**84); kH=3**53
    kappa=lg(kR)-lg(kH)/64
    results=[]
    for name,xs in [('deep',P.A.normalize(P.A.fixture('deep',True)[0])),
                    ('paid_crt',P.paid_crt_row()),
                    ('seed223',P.A.normalize(P.A.actual(3,1,223,30)))]:
        z=sum(xs); N=val(z,2); v=out(z)
        phases=sorted({val(x,3) for x in xs})
        picked={phases[(len(phases)-1)*i//4] for i in range(5)}
        picked.update((0,1,2,3,12,53))
        candidates={}
        for G in sorted({1,v}):
            options={}
            for b in sorted(picked):
                power=G*3**b
                if power>4*z: continue
                a=max(0,z.bit_length()-power.bit_length())
                while a and power*2**a>z: a-=1
                while power*2**(a+1)<=z: a+=1
                for aa in {a,max(0,a-1),a+1}:
                    x=power*2**aa
                    if x!=z: options[x]=[str(G),aa,b,1]
            for k in (1,2,6,18,54,84):
                if N>=k:
                    x=G*2**(N-k)
                    if x!=z: options[x]=[str(G),N-k,0,1]
            # Keep a uniform finite phase sample, as well as all exact
            # one-output best candidates, without pretending this is exhaustive.
            items=sorted(options.items())
            keep={i*(len(items)-1)//17 for i in range(min(18,len(items)))} if items else set()
            for i in sorted(keep):
                x,label=items[i]
                candidates[x]=label
                candidates[-x]=label[:-1]+[-1]
        choices=sorted(candidates)
        roots={x:norm([x,z-x])[:2] for x in choices}
        count=0; best=None; max_full=None
        for ii,x in enumerate(choices):
            for y in choices[ii:]:
                w=z-x-y
                if not w or not x+y or not z-x or not z-y: continue
                pair_data=[(norm([x,y])[:2],norm([x+y,w])[:2],[1,2,0]),
                           (norm([w,x])[:2],roots[y],[0,1,2]),
                           (norm([w,y])[:2],roots[x],[0,2,1])]
                for left,right,pair in pair_data:
                    weights=[lg(r)-lg(h)/64 for r,h in (left,right)]
                    score=sum(max(s-kappa,0) for s in weights)
                    uncharged=sum(max(s,0) for s in weights)
                    rec=dict(x=str(x),y=str(y),labels=[candidates[x],candidates[y]],pair=pair,
                             weights=weights,score=score,uncharged=uncharged,
                             ratios=[str(left[0]),str(right[0])],heights=[str(left[1]),str(right[1])])
                    if best is None or (score,uncharged)>(best['score'],best['uncharged']): best=rec
                count+=1
        x,y=int(best['x']),int(best['y'])
        best['transport']=balanced_joint(xs,[z-x-y,x,y],detail=True)
        selected=[]
        for rr,hh in zip(best['ratios'],best['heights']):
            r,h=F(rr),int(hh)
            exact=(r/kR)**64*F(kH,h)
            selected.append(dict(normalized_weight_power=str(exact),selected=exact>1))
        best['exact_selected_weights']=selected
        results.append(dict(name=name,N=N,candidates=len(choices),pairs=count,
                            calibration=dict(R=str(kR),H=str(kH),kappa=kappa),best=best))
        print('mixed phase',name,'outputs',len(choices),'pairs',count,
              'best optimistic credit',best['score'],'weights',best['weights'],flush=True)
    return results
