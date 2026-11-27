"""First test of record-free sibling donors with complete integer guards.

At z=(3x+1)/2, start from the other predecessor 2z.  An original source y
is free if its first path to z stays at most y.  Then its record discount
is exactly 1 under every record-only construction.  Sources y<=Y can be
enumerated inside [1,Y]; a path leaving that interval cannot qualify.
The omitted weighted-clock sum is at most z^2/Y.  Pure dyadic tails are
resummed exactly.  No orbit completion outside the finite interval is used.
"""
from fractions import Fraction as F


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def donors(z,Y):
    total=F(1)
    stack=[(2*z,0,1,0,2*z)]
    seen={z}
    count=0
    high=[]
    while stack:
        y,o,m,b,peak=stack.pop()
        if y>Y or y in seen:
            continue
        seen.add(y)
        P=3**o
        require((1<<m)*z == P*y+b, 'both affine coordinates at actual source')
        if y>=peak:
            count+=1
            mass=F(P*P,1<<(2*m))
            total+=mass
            if mass>=F(1,1000):
                high.append({'source':y,'clock_square':str(mass),
                             'length':m,'odd_count':o,'carry':b,
                             'physical_maximum':peak})
        twice=2*y
        if twice<=Y:
            stack.append((twice,o,m+1,2*b,max(peak,twice)))
        if y%3==2:
            odd=(2*y-1)//3
            if odd>0:
                stack.append((odd,o+1,m+1,P+2*b,max(peak,odd)))
    # Restore dyadic sources past the finite cutoff, without overlap.
    k=0
    while (1<<k)*z<=Y:
        k+=1
    dyadic_tail=F(4,3)*F(1,4**k)
    lower=total+dyadic_tail
    upper=lower+F(z*z,Y)
    require(lower>=F(4,3), 'complete dyadic supplier retained')
    return {'endpoint':z,'source_cutoff':Y,'sources_counted':count+1,
            'visited_states':len(seen),'lower':str(lower),'upper':str(upper),
            'lower_decimal':float(lower),'upper_decimal':float(upper),
            'above_critical':lower>F(9,4),'below_critical':upper<F(9,4),
            'large_free_sources':high}
