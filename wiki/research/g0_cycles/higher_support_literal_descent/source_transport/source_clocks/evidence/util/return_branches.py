"""Attack a sign-crossing argument for the source-clock fixed-point gap.

The discrete intermediate-value shortcut is false. Freezing the complete
height profile restores an exact branch equation, with the full determinant
and the valuation-consistency guard, but does not force a new branch.
"""
import json
from fractions import Fraction as F

from quotient_recovery import cycle, require
from dyadic_clocks import valuate, two


def profile(w, m, b, Q, root):
    r = F(root)
    states, hs = [], []
    for e in w:
        _, h = valuate(r)
        states.append(r)
        hs.append(h)
        r = (m*r+b*Q*two(h))/(1<<e)
    K=len(w)
    D=(1<<sum(w))-m**K
    s=0
    C=F(0)
    for i,(e,h) in enumerate(zip(w,hs)):
        C += m**(K-1-i)*two(s+h)
        s += e
    fixed=b*Q*C/D
    require(r == F(m**K,1<<sum(w))*root+b*Q*C/(1<<sum(w)),
            'exact affine branch return')
    return {'root':str(root),'states':list(map(str,states)), 'height':hs,
            'return':str(r),'residual':str(r-root),'D':D,
            'weighted_carry':str(C),'branch_fixed_point':str(fixed)}


def main():
    # This is a rational 3x+1 source, not a hypothetical ordinary source.
    # The decoder seeks Q=1 ordinary targets at the same counts (3,5).
    w=(1,2,2)
    x=cycle(w)
    a,b=profile(w,3,1,1,6),profile(w,3,1,1,7)
    require(F(a['residual'])>0 and F(b['residual'])<0, 'opposite signs')
    require(F(a['branch_fixed_point']).denominator==5 and
            F(b['branch_fixed_point']).denominator==5, 'full admission fails')
    # A full-D ordinary control also has a sign change between adjacent roots.
    c,d=profile((1,1,5),5,1,1,20),profile((1,1,5),5,1,1,21)
    require(F(c['residual'])>0 and F(d['residual'])<0, 'ordinary control sign skip')
    # Exact repaired branch on the successful ordinary target.
    success=profile((1,1,5),5,1,1,17)
    require(F(success['branch_fixed_point'])==17 and success['height']==[0,0,2],
            'guarded integral branch')
    # The retained primitive p-cancelling branch keeps its residual factor 13.
    retained=profile((1,)*12+(2,3,7),3,1,13,131)
    require(retained['branch_fixed_point']=='131' and
            int(retained['weighted_carry'])==186793*131, 'retained full carry')
    print(json.dumps({'unit_rational_source':list(map(str,x)),
                      'unit_sign_skip':[a,b], 'ordinary_five_sign_skip':[c,d],
                      'ordinary_success':success, 'retained_success':retained},indent=2))


if __name__=='__main__':
    main()
