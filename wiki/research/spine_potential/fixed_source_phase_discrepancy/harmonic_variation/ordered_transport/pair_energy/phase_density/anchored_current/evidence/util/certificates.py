"""Exact masks, signed moving-cut currents, and a power-corrector first test."""
from collections import Counter
from fractions import Fraction as F
import json
from .model import bounds, orbit, cdf
from .checks import check


def step(x, o, sign=1):
    odd = x % 2
    return ((3*x+sign)//2 if odd else x//2, o+odd)


def member(x, o, xm, om):
    return x*3**om <= xm*3**o


def weighted(counts, n):
    lo, hi = F(0), F(0)
    for o, c in counts.items():
        wl, wh = bounds(o, n)
        lo += c*(wl if c >= 0 else wh)
        hi += c*(wh if c >= 0 else wl)
    return lo, hi


def dual_support():
    # Independent finite-state check, not just states reached by the word tree.
    count = 0
    for xm in range(1, 65):
        for x in range(1, 65):
            for d in range(-5, 6):
                om, o = max(0,-d), max(0,d)
                old = member(x,o,xm,om)
                xn,on=step(x,o)
                xmn,omn=step(xm,om)
                new = member(xn,on,xmn,omn)
                if new and not old:
                    check(d > 0 and xm % 2 == 1, "d > 0 and xm % 2 == 1")
                if old and not new:
                    check(d < 0 and x % 2 == 1, "d < 0 and x % 2 == 1")
                if d == 0:
                    check(new == old, "new == old")
                count += 1
    check(count == 45056, 'complete endpoint and lag grid')
    print(json.dumps(dict(test='integer pair mask directions',checks=count)),flush=True)


def anchored_flows():
    a0,a1=bounds(1,1)
    b0,b1=bounds(0,1)
    kaplo,kaphi=(a0+b0)/2,(a1+b1)/2
    witnesses = {}
    transfers=0
    for m in (27,31,41,47):
        horizon=80
        zmax=orbit(m,horizon)[2]
        companion_states={j:(j,0) for j in range(2,zmax.numerator//zmax.denominator+1,3)}
        xm,om=m,0
        for n in range(horizon):
            z=F(xm*2**n,3**om)
            xmn,omn=step(xm,om)
            zn=F(xmn*2**(n+1),3**omn)
            A=Counter(); An=Counter(); O=Counter(); E=Counter()
            exits=Counter(); query_gains=Counter(); crossing=Counter()
            low_exit=Counter(); high_entry=Counter()
            pairs=[]
            for j,(x,o) in companion_states.items():
                xn,on=step(x,o)
                old=member(x,o,xm,om)
                new=member(xn,on,xmn,omn)
                old_cut_newtime=F(xn*2**(n+1),3**on)<=z
                if old:
                    A[o]+=1
                    (O if x%2 else E)[o]+=1
                if new: An[on]+=1
                if old and not old_cut_newtime:
                    check(x%2, "x%2")
                    exits[o]+=1
                if new and not old_cut_newtime:
                    query_gains[on]+=1
                if old != new:
                    d=o-om
                    transfers+=1
                    crossing[on]+=1 if new else -1
                    pairs.append((j,d,'enter' if new else 'leave'))
                    if new:
                        check(d>0 and xm%2, "d>0 and xm%2")
                        high_entry[on]+=1
                    else:
                        check(d<0 and x%2, "d<0 and x%2")
                        low_exit[on]+=1
                companion_states[j]=(xn,on)
            # Exact polynomial identity in c=3^(1/4), after factoring b^(n+1).
            expected=Counter({o:v for o,v in E.items()})
            for o,v in O.items(): expected[o+1]+=v
            for o,v in crossing.items(): expected[o]+=v
            check(+expected == +An and all(v>=0 for v in expected.values()), "+expected == +An and all(v>=0 for v in expected.values())")
            # The separately retained query gain and exit yield that same flux.
            flux=Counter(query_gains)
            for o,v in exits.items(): flux[o+1]-=v
            check({o:v for o,v in flux.items() if v} == {o:v for o,v in crossing.items() if v}, "{o:v for o,v in flux.items() if v} == {o:v for o,v in crossing.items() if v}")
            fl,fh=weighted(crossing,n+1)
            al,ah=weighted(A,n)
            if fl>0 and 'positive_mask_flux' not in witnesses:
                witnesses['positive_mask_flux']=dict(m=m,n=n,z=str(z),zn=str(zn),current= dict(crossing),positive_lower=float(fl),pairs=pairs)
            eta=(zn-z)/z
            if fl-kaphi*ah*eta>0 and 'query_motion_slack_fails' not in witnesses:
                witnesses['query_motion_slack_fails']=dict(m=m,n=n,z=str(z),zn=str(zn),current=dict(crossing),excess_lower=float(fl-kaphi*ah*eta),pairs=pairs)
            # Positive cumulative crossing payment along the real query,
            # kept distinct from any assertion of all-depth summability.
            xm,om=xmn,omn
    check(transfers == 55, 'complete moving-mask change count')
    print(json.dumps(dict(test='complete anchored mask transfer',sources=[27,31,41,47],horizon=80,changed_memberships=transfers,witnesses=witnesses)),flush=True)
    for n in (80,120):
        for m in (27,31,41,47):
            z=orbit(m,n)[2]
            lo,hi,counts=cdf(n,z)
            print(json.dumps(dict(test='complete longer CDF',m=m,n=n,source_cut=z.numerator//z.denominator,ratio_lower=float(lo/z),ratio_upper=float(hi/z),sector_counts=counts)),flush=True)


def soft_potential():
    # The singular-power candidate V=q/r^(5/4) admits a scalar constant
    # correction but cannot dominate the sharp initial density seed q/r.
    for t in range(1,8):
        h=2**t-1
        q=3**(h+1)
        check((q-1)%2**t==0, "(q-1)%2**t==0")
        r=(q-1)//2**t
        seed=F(q,r)
        # V^4=q^4/r^5; these inequalities certify the separation without logs.
        check(seed>2**t, "seed>2**t")
        v4=F(q**4,r**5)
        if t>=6:
            check(v4 < F(1,1000)**4, "v4 < F(1,1000)**4")
        print(json.dumps(dict(test='reachable soft-potential seed failure',t=t,odd_steps=h,even_steps=t,seed_lower=2**t,V_upper=0.001 if t>=6 else None,q_digits=len(str(q)))),flush=True)
    # A minus-map positive orbit violates the plus-only crossing direction.
    found=None
    for m in (5,7,10):
        for j in range(1,32):
            xm,om=m,0; x,o=j,0
            for n in range(20):
                old=member(x,o,xm,om)
                xn,on=step(x,o,-1); xmn,omn=step(xm,om,-1)
                new=member(xn,on,xmn,omn)
                if old!=new and ((new and o<=om) or (old and o>=om)):
                    found=dict(anchor=m,companion=j,n=n,old_x=x,anchor_x=xm,odd_lag=o-om,change='enter' if new else 'leave')
                    break
                xm,om=xmn,omn; x,o=xn,on
            if found: break
        if found: break
    check(found, "found")
    print(json.dumps(dict(test='minus map defeats plus mask order',witness=found)),flush=True)
    check(F(5,4)>1, "F(5,4)>1")
    # AM-GM: kappa_5 >= (sqrt(5)/2)^(1/4) > 1.
    print(json.dumps(dict(test='five-map fair mean',strict_growth='(sqrt(5)/2)^(1/4)>1',divergence_assumed=False)),flush=True)


def fixed_certificates():
    kaphi=(bounds(0,1)[1]+bounds(1,1)[1])/2
    witnesses=((3,11,F(2867200,59049),F(7,100)),
               (4,11,F(8617984,177147),F(23,100)),
               (6,22,F(151934468096,3486784401),F(37,100)))
    for k,n,z,lower in witnesses:
        old=cdf(n,z); new=cdf(n+k,z)
        check(z<3*2**n, "z<3*2**n")
        check(new[0]-kaphi**k*old[1]>lower, "new[0]-kaphi**k*old[1]>lower")
    # Canonical anchor 2: a complete positive companion enters, with no
    # discarded original endpoint, first-period or completion boundary.
    m,n=2,21
    xm,om,z=orbit(m,n); xmn,omn,zn=orbit(m,n+1)
    old=Counter(); flux=Counter(); changes=[]
    for j in range(2,int(zn)+1,3):
        x,o,_=orbit(j,n); xn,on=step(x,o)
        i=member(x,o,xm,om); ii=member(xn,on,xmn,omn)
        if i: old[o]+=1
        if i!=ii:
            flux[on]+=1 if ii else -1
            changes.append((j,o-om,ii))
    check(old=={10:1} and flux=={16:1} and changes==[(41,6,True)], "old=={10:1} and flux=={16:1} and changes==[(41,6,True)]")
    lo,_=weighted(flux,n+1); _,ahi=weighted(old,n)
    check(lo-kaphi*ahi*(zn-z)/z>F(3,2), "lo-kaphi*ahi*(zn-z)/z>F(3,2)")
    # q=3^h, endpoint 17 is reached by O^(h-1) E^e; find e by
    # ternary lifting, never by executing the potentially enormous word.
    reached=[]
    for h in (3,7,10,20,40):
        q=3**h; r=17
        target=(-pow(r,-1,q))%q
        e=0 if target%3==1 else 1
        period=2
        for level in range(1,h):
            modulus=3**(level+1)
            hits=[e+j*period for j in range(3) if pow(2,e+j*period,modulus)==target%modulus]
            check(len(hits)==1, "len(hits)==1")
            e=hits[0]; period*=3
        check(((q-1)*pow(pow(2,e,q),-1,q))%q==r, "((q-1)*pow(pow(2,e,q),-1,q))%q==r")
        if h==7:
            check(F(q**4,r**5)<70**4, "F(q**4,r**5)<70**4")
            check(F(q,r)>120, "F(q,r)>120")
            t=(2**e*r+1)//q
            check(q*t==2**e*r+1, "q*t==2**e*r+1")
            m=3*2**(h-1)*t-1
            check(m%3==2 and 2<=m<3*2**(h-1+e), "m%3==2 and 2<=m<3*2**(h-1+e)")
            x=m
            for index in range(h-1+e):
                check(x%2 == (index<h-1), "x%2 == (index<h-1)")
                x=(3*x+1)//2 if x%2 else x//2
            check(x==r, "x==r")
        reached.append(dict(h=h,even_suffix_length=e,endpoint=r))
    print(json.dumps(dict(test='fixed exact certificates',block_lengths=[3,4,6],canonical_query_motion=dict(m=2,n=21,companion=41,excess_lower='3/2'),soft_seed_counterexample=dict(q=2187,r=17,superharmonic_candidate='50+q/r^(5/4)',candidate_upper=120,seed_lower=120),reachable_states=reached)),flush=True)


def original_source_controls():
    rows=[]
    for H in (22,55):
        for m in range(17,33):
            y=m; d=0; odds=0
            while y%2==0:
                y//=2; d+=1
            y=(3*y+1)//2; d+=1; odds+=1
            check(y%3==2 and y<=47, "y%3==2 and y<=47")
            x,o,theta=orbit(m,H)
            xx,oo,zz=orbit(y,H-d)
            check(x==xx and o==oo+1, "x==xx and o==oo+1")
            check(theta==zz/F(3,2**d), "theta==zz/F(3,2**d)")
            al,ah,counts=cdf(H-d,zz)
            check(counts.get(oo,0)>=1, "counts.get(oo,0)>=1")
            if m in (27,31):
                rows.append(dict(original=m,H=H,canonical=y,canonical_depth=H-d,ratio_upper=float(ah/zz)))
    for H in (120,400,2000):
        for m in (27,31):
            y=(3*m+1)//2
            x,o,z=orbit(m,H); xx,oo,zz=orbit(y,H-1)
            check((x,o)==(xx,oo+1) and z==F(2,3)*zz, "(x,o)==(xx,oo+1) and z==F(2,3)*zz")
    for h in (22,55,120):
        m=3*2**h-1
        x,o,z=orbit(m,h)
        check(x==3**(h+1)-1 and o==h and z<3*2**h, "x==3**(h+1)-1 and o==h and z<3*2**h")
        check(z==3*2**h-F(2,3)**h, "z==3*2**h-F(2,3)**h")
    print(json.dumps(dict(test='original I16 source and moving controls',interval=[17,32],horizons=[22,55],source_count=16,original_27_31_queries=rows,long_identity_horizons=[120,400,2000],long_scope='affine source identity only; no long companion bound',moving_all_odd_horizons=[22,55,120])),flush=True)
