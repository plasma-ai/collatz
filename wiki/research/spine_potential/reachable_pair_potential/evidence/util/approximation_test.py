"""Test the proposed completion approximation against its exact mesh.

For odd positions t_k (zero-based), after k odd inputs the numerator of
L_(t_k) has denominator 3^k and is divisible by 2^t_k.  A finite real
completion has next-term error >= 2^t_k/3^(k+1).  This gives no
exceptionally close rational approximation.  Exact geometric series
and the ordinary minus-map cycle test signs and the mesh without making
any divergence claim.
"""
from fractions import Fraction as F
import math


def require(ok, message):
    if not ok:
        raise AssertionError(message)



def certificate():
    rows=[]
    for a in (3,5):
        # Actual negative fixed point -1/(a-2) for the all-odd affine branch.
        # a=3 is an integer; a=5 is a rational diagnostic only.
        y=-F(1,a-2)
        for k in (1,4,16,64):
            partial=y+sum((F(2**j,a**(j+1)) for j in range(k)), F(0))
            error=-partial
            mesh=F(2**k,a**k)
            require(error == mesh/F(a-2), 'geometric remainder in its true mesh')
            require(error >= mesh/F(a), 'first unused carry term')
            rows.append({'a':a,'k':k,'error':str(error),
                         'mesh':str(mesh),'error_over_mesh':str(error/mesh)})
    # Actual 3x-1 cycle 5,7,10: completion tends to 0 because its clock is 9/8.
    x,o,t=5,0,0
    minus=[]
    while o<12:
        if x&1:
            completion_prefix=F((1<<t)*x,3**o)
            mesh=F(1<<t,3**o)
            require(completion_prefix/mesh == x, 'minus cycle scaled error is state')
            require(completion_prefix >= mesh/F(3), 'minus absolute next-term bound')
            minus.append({'odd_index':o,'time':t,'state':x,
                          'error_over_mesh':str(completion_prefix/mesh)})
            o+=1
            x=(3*x-1)//2
        else:
            x//=2
        t+=1
    out={'three_maximum_available_exponent':1-math.log(2,3),
         'five_maximum_available_exponent':1-math.log(2,5),
         'formal_geometric_checks':rows,'actual_minus_cycle':minus}
    return out
