"""Exact finite Laplace witnesses with outward elementary-function intervals.

All orbit states and polynomial inputs are integers or Fractions. Decimal
exp and sqrt are correctly rounded; adjacent representable values widen each
endpoint before directed arithmetic. The completed geometric tails remain
in the intervals. No verdict depends on a bare assert or a binary float.
"""
"""Exact algebraic hinge tests and outward Decimal Laplace witnesses.

All mathematical inputs are generated from ordinary integer trajectories.
Decimal.exp/sqrt are correctly rounded; adjacent decimals enclose each result.
The rational coefficient tail uses exp(-z) <= 1/(1+z).
"""
from collections import defaultdict
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as Q
from math import comb

from .checks import need

CLO=Q(1316074012952492,10**15)
CHI=Q(1316074012952493,10**15)


def state(m,n):
    x=m
    o=0
    for _ in range(n):
        if x%2:
            x=(3*x+1)//2
            o+=1
        else:
            x//=2
    return o,Q(x*2**n,3**o)


def add(poly,o,coef):
    poly[o%4]+=coef*3**(o//4)


def interval(poly):
    low=high=Q(0)
    for i,x in enumerate(poly):
        low+=x*(CLO if x>=0 else CHI)**i
        high+=x*(CHI if x>=0 else CLO)**i
    return low,high


def hinge_tests():
    for root in (False,True):
        for n in range(9):
            cutoff=256
            events=defaultdict(lambda:[Q(0) for _ in range(4)])
            for m in range(1,cutoff+1):
                if root and m%3!=2:
                    continue
                o,theta=state(m,n)
                if theta<=cutoff:
                    add(events[theta],o,Q(-1))
            for o in range(n+1):
                step=Q(2**n,3**o)
                for k in range(1,int(cutoff//step)+1):
                    add(events[k*step],o,Q(comb(n,o),(3 if root else 1)*3**o))
            events[Q(cutoff)]
            slope=[Q(0)]*4
            value=[Q(0)]*4
            old=Q(0)
            for t,jump in sorted(events.items()):
                value=[v+s*(t-old) for v,s in zip(value,slope)]
                lower,upper=interval(value)
                need(lower>=0, ('integrated actual-c sign', root,n,t,value,lower,upper))
                slope=[s+j for s,j in zip(slope,jump)]
                old=t


def d_constant(n):
    # b^n is suppressed. The 1/z coefficients cancel exactly.
    ans=[Q(0)]*4
    for m in range(2,3*2**n,3):
        o,theta=state(m,n)
        add(ans,o,Q(1,2)-theta/(3*2**n))
    for m in range(1,2**n+1):
        o,theta=state(m,n)
        add(ans,o,-(Q(1,2)-theta/2**n)/3)
    return ans


def dec(q,direction):
    with localcontext() as c:
        c.prec=60
        c.rounding=direction
        return Decimal(q.numerator)/Decimal(q.denominator)


def exp_negative(q):
    lo,hi=dec(q,ROUND_FLOOR),dec(q,ROUND_CEILING)
    with localcontext() as c:
        c.prec=60
        return (-hi).exp().next_minus(),(-lo).exp().next_plus()


def fourth(q):
    lo,hi=dec(q,ROUND_FLOOR),dec(q,ROUND_CEILING)
    with localcontext() as c:
        c.prec=60
        lo=lo.sqrt().next_minus().sqrt().next_minus()
        hi=hi.sqrt().next_plus().sqrt().next_plus()
        return lo,hi


def laplace(n,z,bound,residue=None):
    total_lo=total_hi=Decimal(0)
    weights={o:fourth(Q(3**o,2**n)) for o in range(n+1)}
    for m in range(1,bound+1):
        if residue is not None and m%3!=residue:
            continue
        o,theta=state(m,n)
        flo,fhi=weights[o]
        if z*theta>=100:
            elo,ehi=Decimal(0),dec(Q(1,2**100),ROUND_CEILING)
        else:
            elo,ehi=exp_negative(z*theta)
        with localcontext() as c:
            c.prec=60
            c.rounding=ROUND_FLOOR
            total_lo+=flo*elo
            c.rounding=ROUND_CEILING
            total_hi+=fhi*ehi
    # This is a deliberately simple tail for all ordinary sources.
    factor=Q(1,1)/(1+z)
    tail=dec(Q(3,2)**n * factor**(bound+1)/(1-factor),ROUND_CEILING)
    # a^n <= (3/2)^n; all tails may use that weaker rational bound.
    with localcontext() as c:
        c.prec=60
        c.rounding=ROUND_CEILING
        total_hi+=tail
    return total_lo,total_hi


def complete_laplace(n,z,residue=None):
    # One exact positive period, then its entire geometric tail.
    period=(3 if residue is not None else 1)*2**n
    sources=(range(2,period,3) if residue is not None else range(1,period+1))
    low=high=Decimal(0)
    weights={o:fourth(Q(3**o,2**n)) for o in range(n+1)}
    for m in sources:
        o,theta=state(m,n)
        fl,fh=weights[o]
        el,eh=exp_negative(z*theta)
        with localcontext() as c:
            c.prec=60
            c.rounding=ROUND_FLOOR
            low+=fl*el
            c.rounding=ROUND_CEILING
            high+=fh*eh
    el,eh=exp_negative(z*period)
    with localcontext() as c:
        c.prec=60
        c.rounding=ROUND_FLOOR
        denlow=1-eh
        c.rounding=ROUND_CEILING
        denhigh=1-el
        high/=denlow
        c.rounding=ROUND_FLOOR
        low/=denhigh
    return low,high


def general_state(m,n,mult=3,sign=1):
    x=m
    o=0
    for _ in range(n):
        o+=x%2
        x=(mult*x+sign)//2 if x%2 else x//2
    lam=Q(mult**o,2**n)
    return lam,Q(x,1)/lam


def source_checks():
    for n in (0,1,2,22,55,120):
        for m in (2,5,8,41,182,127563191):
            p=(2*m-1)//3
            lp,tp=general_state(p,n)
            lm,tm=general_state(m,n)
            need(lp>=lm and 2*tm>=3*tp, ('positive predecessor',m,n))
    witnesses=[(m,n) for m in (27,31) for n in (22,55,120)]
    witnesses += [(63728127,n) for n in (100,375,800)]
    witnesses += [(2**n-1,n) for n in (10,22,55)]
    for mult,sign in ((3,1),(3,-1),(5,1)):
        for m,n in witnesses:
            lm,tm=general_state(m,n+1,mult,sign)
            nxt=(mult*m+sign)//2 if m%2 else m//2
            ln,tn=general_state(nxt,n,mult,sign)
            factor=Q(mult,2) if m%2 else Q(1,2)
            need(lm==factor*ln and tm==tn/factor,
                 ('first-branch realizer',mult,sign,m,n))
    for k in (1,10,100):
        lm,tm=general_state(5,3*k,3,-1)
        need(lm==Q(9,8)**k and tm==5*Q(8,9)**k, ('minus cycle',k))
    need(Q(84,100)**4<Q(1,2) and Q(5,4)**4<Q(5,2)
         and Q(84,100)+Q(5,4)>2, 'five-map fair factor exceeds one')


def run():
    need(CLO**4<3<CHI**4, 'rational enclosure for 3^(1/4)')
    p=d_constant(9)
    need(p==[Q(-2,3),Q(-14,3),Q(-11,3),Q(19,3)],
         'nine-step zero-scale defect polynomial')
    need(interval(p)[0]>0, 'positive zero-scale defect')
    left=laplace(23,Q(1,4),256)
    right=laplace(24,Q(1,4),256)
    need(right[0]>left[1], 'full E24(1/4) exceeds full E23(1/4)')
    need(Decimal('0.00213034737491026220')<left[0]
         and left[1]<Decimal('0.00213034737491026222')
         and Decimal('0.00226540625744436837')<right[0]
         and right[1]<Decimal('0.00226540625744436839'),
         'published full-sum intervals with source tails')
    ez=complete_laplace(9,Q(1,2**30))
    zz=complete_laplace(9,Q(1,2**30),2)
    with localcontext() as c:
        c.prec=60
        c.rounding=ROUND_CEILING
        ep=ez[1]/3
        c.rounding=ROUND_FLOOR
        dlo=zz[0]-ep
        em=ez[0]/3
        c.rounding=ROUND_CEILING
        dhi=zz[1]-em
    need(Decimal('0.26859922389162899679')<dlo
         and dhi<Decimal('0.26859922389162899680'),
         'positive full-period d9(2^-30) interval')
    hinge_tests()
    source_checks()
    print('Laplace witnesses: full tails, two false signs, actual-c hinges n=0..8 t<=256, and original-source controls passed')
