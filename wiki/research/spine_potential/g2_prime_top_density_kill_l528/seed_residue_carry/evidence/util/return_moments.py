"""Exact finite first-passage forcing costs, including half-power majorants.

Square-root costs live in Q(sqrt(2),sqrt(a)). Stored rational coordinates
are exact; decimal evaluations are summaries only. Raw forcing moments use
the full affine numerator, rather than this additive upper bound.
"""
from fractions import Fraction as F
from math import sqrt
from .checks import require


def add(x,y):return tuple(a+b for a,b in zip(x,y))


def scale(x,c):return tuple(v*c for v in x)


def display(x,a):
    return float(x[0])+float(x[1])*sqrt(2)+float(x[2])*sqrt(a)+float(x[3])*sqrt(2*a)


def sum_costs(a,limit=256):
    zero=(F(0),)*4
    live={0:(1,zero)};cost=zero;rows=[]
    for t in range(limit):
        new={}
        for o,(count,old) in live.items():
            for v in (0,1):
                oo=o+v;value=old
                if v:
                    term=[F(0)]*4
                    index=(t%2)+2*((o+1)%2)
                    term[index]=F(count*2**(t//2),a**((o+2)//2))
                    value=add(value,term)
                if a**oo>2**(t+1):
                    cost=add(cost,scale(value,F(1,a**oo)))
                else:
                    previous,weights=new.get(oo,(0,zero))
                    new[oo]=(previous+count,add(weights,value))
        live=new
        if t+1 in (8,16,32,64,128,256):
            if a==3:
                # Rational upper endpoints for the three radical basis values.
                upper=cost[0]+cost[1]*F(1414213563,10**9)+cost[2]*F(1732050808,10**9)+cost[3]*F(2449489743,10**9)
                require(upper<13, 'exact half-power upper bound')
            rows.append(dict(length=t+1,additive_half_cost=display(cost,a),
                             root_moment_lower=display(cost,a)/sqrt(t+1),
                             exact_radical_coefficients=list(map(str,cost))))
    return dict(a=a,rows=rows)


def constrained_moment(kind,V,limit=128):
    # Track current odd-run length solely to recognize the specified finite
    # language. The pd envelope with V>0 is only a necessary condition for
    # a pd start of depth at most V unless the initial depth is also fixed.
    # With V=0 the initial bit must be zero, so the finite pd test is exact.
    # No ordinary realization is asserted.
    live={(0,0):(1,0)};kraft=F(0);weight=F(0);reward=F(0);rows=[]
    for t in range(limit):
        new={};q=1<<t
        for (o,run),(count,Bsum) in live.items():
            for v in (0,1):
                rr=run+1 if v else 0
                if v:
                    if kind=='bounded' and rr>V:continue
                    if kind=='pd_envelope' and 3*rr>3*V+2*(t-run):continue
                oo=o+v;bb=3**v*Bsum+v*q*count
                if 3**oo>2*q:
                    kraft+=F(count,2*q);weight+=F(count,3**oo)
                    reward+=F(bb,3**(2*oo))
                else:
                    pc,pb=new.get((oo,rr),(0,0))
                    new[(oo,rr)]=(pc+count,pb+bb)
        live=new
        if t+1 in (8,16,32,64,128):
            if kind=='bounded':require(reward<=F((V+1)*2**(V+1),4), 'bounded-run raw cost bound')
            rows.append(dict(length=t+1,kraft=float(kraft),pressure=float(weight),
                             first_moment=float(reward),exact_moment=str(reward)))
    return dict(kind=kind,V=V,rows=rows)
