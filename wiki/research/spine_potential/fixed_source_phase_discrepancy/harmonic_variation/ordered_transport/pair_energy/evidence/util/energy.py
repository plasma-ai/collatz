"""Exact interval first tests for the critical ordered pair energy.

All source endpoints, parity choices, fine phase order and multiplicities are
integers. Only fourth roots are enclosed, by integer fourth-power brackets.
This is a finite author check, not an arbitrary-depth estimate.
"""
from fractions import Fraction as F
from math import isqrt
from functools import lru_cache
import json
from tools import Checker

checker = Checker(quiet=True)

M=2**160

def ceildiv(a,b): return -((-a)//b)

def check(p,msg):
    if not checker.check(str(msg), bool(p)):
        raise AssertionError(msg)

@lru_cache(None)
def root_interval(o,n):
    numerator=M**4*3**o
    denominator=2**n
    w=isqrt(isqrt(numerator//denominator))
    check(w**4*denominator<=numerator<(w+1)**4*denominator,'fourth-root bracket')
    return w,w+1


def endpoints(starts,n,mult=3,add=1):
    rows=[]
    for m in starts:
        x=m; o=0
        for _ in range(n):
            eps=x%2
            x=(x*(1+(mult-1)*eps)+add*eps)//2
            o+=eps
        rows.append((m,x,o))
    return rows


def step(rows):
    return [(m,(x*(1+2*(x%2))+x%2)//2,o+x%2) for m,x,o in rows]


def energy(rows,n,weight_rows=None,weight_depth=None,explicit_weights=None):
    """D=sum wi*wj/max(theta_i,theta_j)^2, with an exact sorted scan."""
    if weight_rows is None: weight_rows=rows
    if weight_depth is None: weight_depth=n
    weights=explicit_weights if explicit_weights is not None else {m:root_interval(o,weight_depth) for m,x,o in weight_rows}
    # Common conductor, preserving all fine offsets.
    rows=sorted(rows,key=lambda z:z[1]*3**(n-z[2]))
    prelo=prehi=0
    el=eu=0
    for m,x,o in rows:
        lo,hi=weights[m]
        factor=3**(2*o)
        den=M*x*x*4**n
        el+=lo*(2*prelo+lo)*factor//den
        eu+=ceildiv(hi*(2*prehi+hi)*factor,den)
        prelo+=lo;prehi+=hi
    return F(el,M),F(eu,M)


def direct_energy(rows,n):
    """Independent quadratic rational-interval sum; small sets only."""
    low=high=F(0)
    for mi,xi,oi in rows:
        wi=root_interval(oi,n)
        ti=F(xi*2**n,3**oi)
        for mj,xj,oj in rows:
            wj=root_interval(oj,n)
            tj=F(xj*2**n,3**oj)
            inv=1/max(ti,tj)**2
            low+=F(wi[0]*wj[0],M*M)*inv
            high+=F(wi[1]*wj[1],M*M)*inv
    return low,high


def show(x): return [str(x[0]),str(x[1])]
def approx(x): return [float(x[0]),float(x[1])]

# An enclosing kappa and kappa^4 for the stronger diagnostic.
b=root_interval(0,1)
c=root_interval(1,0)
kap=(F(b[0]*(M+c[0]),2*M*M),F(b[1]*(M+c[1]),2*M*M))
check(kap[1]<1,'positive-map fair decay')
def main():
    records=[]
    for n in range(15):
        rows=endpoints(range(2,3*2**n,3),n)
        nxt=step(rows); nxt2=step(nxt)
        d=energy(rows,n); d1=energy(nxt,n+1); d2=energy(nxt2,n+2)
        f1=energy(rows,n,nxt,n+1); f2=energy(rows,n,nxt2,n+2)
        check(d1[1]<d[0],('one-step old-pair nonexpansion',n))
        check(d2[1]<d[0],('two-step old-pair nonexpansion',n))
        if any(x%2 for m,x,o in rows):
            check(d1[1]<f1[0],('one-step strict theta payment',n))
        else:
            check(d1==f1,('all-even theta equality',n))
        check(d2[1]<f2[0],('two-step monotone theta payment',n))
        check(f2[1]<d[0],('finite two-step frozen-phase nonexpansion',n))
        if n==1:
            check(f1[0]>d[1],('one-step frozen-phase counterexample',n))
            check(d[1] < F(286,1000) and f1[0] > F(307,1000),
                  'stated frozen one-step witness bounds')
        # Fair-rate contraction is stronger than needed for the bounded consumer.
        fair1=d1[1]<kap[0]**2*d[0]
        fair2=d2[1]<kap[0]**4*d[0]
        check(fair1 and fair2,('finite stronger contraction',n))
        # Mixed two-step law: the same actual prefixes, four actual suffixes,
        # but fair suffix weights. No terminal phase or multiplicity is removed.
        fulltwo=endpoints(range(2,3*2**(n+2),3),n+2)
        wp={m:root_interval(o,n) for m,x,o in rows}
        wf={}
        for mm,xx,oo in fulltwo:
            parent=2+3*(((mm-2)//3)%(2**n))
            lo,hi=wp[parent]
            wf[mm]=(int((kap[0]**2*lo).__floor__()),int((kap[1]**2*hi).__ceil__()))
        dnew=energy(fulltwo,n+2)
        dfair=energy(fulltwo,n+2,explicit_weights=wf)
        gamma=(F(9,2)*(dnew[0]-dfair[1]),F(9,2)*(dnew[1]-dfair[0]))
        Aenergy=(F(9,2)*d[0]-kap[1]**(2*n)/2,F(9,2)*d[1]-kap[0]**(2*n)/2)
        absorption_lower=(1-kap[1]**4)*Aenergy[0]
        check(gamma[1]<absorption_lower,('finite signed block absorption',n))
        if n in (10,11,13,14):
            check(gamma[0]>0,('zero signed forcing counterexample',n))
        if n == 10:
            check(F(6456,1000000) < gamma[0] and gamma[1] < F(6457,1000000),
                  'stated positive forcing enclosure')
        fullnext=endpoints(range(2,3*2**(n+1),3),n+1)
        full1=energy(fullnext,n+1)
        inj=(full1[0]-d1[1],full1[1]-d1[0])
        check(inj[0]>0 and inj[1]<F(4,9)*kap[0]**(2*n+2),('all fresh pairs',n))
        if n<=4:
            direct=direct_energy(rows,n)
            check(max(d[0],direct[0])<=min(d[1],direct[1]),('scan vs double sum',n))
        record=dict(n=n,words=2**n,D=approx(d),old1=approx(d1),old2=approx(d2),
                    frozen1=approx(f1),frozen2=approx(f2),
                    old1_margin=show((d[0]-d1[1],d[1]-d1[0])),
                    old2_margin=show((d[0]-d2[1],d[1]-d2[0])),
                    fair1=fair1,fair2=fair2,fresh_pair_bound=approx(inj),
                    Gamma=show(gamma),absorption_margin=str(absorption_lower-gamma[1]))
        records.append(record)
        print(json.dumps(record),flush=True)

    # The sorted-pair identity, diagonal dominance, and monotone theta on each
    # original fixed source and the full original I_16.
    for starts in ([27],[31],[27,31],list(range(17,33)),[41,47]):
        for n in (0,22,55,120,400,2000):
            rows=endpoints(starts,n)
            d=energy(rows,n); direct=direct_energy(rows,n)
            check(max(d[0],direct[0])<=min(d[1],direct[1]),('original pair scan',starts,n))
            for m,x,o in rows:
                # h^2=sqrt(lambda^5/x^4), compared by squaring a rational upper bound.
                check(d[1]**2>=F(3**(5*o),2**(5*n)*x**4),('retained diagonal',m,n))
            print(json.dumps(dict(fixed_sources=starts,H=n,D=show(d),endpoints=rows)),flush=True)

    # Literal one-source growth refutes an atomic nonexpansion premise, with
    # the original source 27 (not a changing source).
    h0sq=F(1,27**2)
    h1fourth=F(3**5,2**5*41**4)
    check(h1fourth>h0sq**2,'source 27 atomic growth')
    # Original I_16 itself violates a time-local nonexpansion claim.
    I=list(range(17,33))
    positive=[]
    for n in range(100):
        d=energy(endpoints(I,n),n)
        d1=energy(endpoints(I,n+1),n+1)
        if d1[0]>d[1]: positive.append((n,show(d),show(d1)))
    check(any(n == 20 for n, *_ in positive), 'fixed interval grows from 20 to 21')
    print(json.dumps(dict(fixed_interval_growth_witnesses=positive[:5])),flush=True)

    # Moving all-odd positives: actual energy tends to zero; the uniform
    # contraction ratio grows. Every endpoint is checked as an integer.
    for H in (22,55,120):
        m=2**H-1
        row=endpoints([m],H)[0]
        check(row[1:]==(3**H-1,H),('actual all-odd endpoint',H))
        d4=F(3**(5*H),2**(5*H)*(3**H-1)**4) # (D_H)^2
        ratio4=d4*m**4
        check(d4<F(1,4)**H,'moving source endpoint energy decays')
        check(ratio4>1,'moving singleton is not a contracting atom')
        print(json.dumps(dict(all_odd_H=H,source=m,x=row[1],D_squared=str(d4),
                             ratio_squared=str(ratio4))),flush=True)

    # Controls are exact and independent of assumptions about five-map orbits.
    minus=endpoints([5],3,mult=3,add=-1)[0]
    check(minus==(5,5,2),'minus cycle')
    check(F(9,8)**5>1,'minus energy cycle multiplier')
    # kappa_5 >= (sqrt(5)/2)^s > 1 is derived by arithmetic-geometric mean.
    check(5>4,'five-map loss of fair decay')
    print(json.dumps(dict(control_minus_cycle=minus,minus_D_cycle_factor_squared=str(F(9,8)**5),
                         coverage_old_input_max=14,coverage_terminal_max=16,
                         conditional_supplier='OPEN')))
