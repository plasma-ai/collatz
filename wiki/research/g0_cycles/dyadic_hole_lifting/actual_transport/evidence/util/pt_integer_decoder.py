"""Exact first tests and finite remainder for the integral-shift decoder."""
from fractions import Fraction as F
import json

def require(ok,message):
    if not ok:raise ArithmeticError(message)

blocks=[(1,1,1,1),(3,1,1,1),(1,3,1,1),(1,1,3,1),(1,1,1,3)]
maps=[]
for w in blocks:
    S=0;C=0
    for e in w:C=3*C+2**S;S+=e
    maps.append((2**S,C))
require(maps==[(16,65),(64,179),(64,125),(64,89),(64,65)],'exact inverse block maps')
trapped=range(-11,0,2)
edges=[]
for x in trapped:
    for w,(A,C) in zip(blocks,maps):
        y=F(A*x-C,81)
        if y.denominator==1 and y.numerator%2:
            z=y
            for e in w:
                require(z.denominator==1 and z.numerator%2,'all intermediate values odd')
                z=(3*z+1)/2**e
            require(z==x,'inverse endpoint exact')
            edges.append([x,int(y),list(w)])
require(edges==[[-1,-1,[1,1,1,1]],[-1,-3,[3,1,1,1]]], 'finite trapping remainder')

# Both infinite 1-word controls and all retained finite candidate shifts.
shifts=[-1459,-1155,-973,-649,-547,-433,-163,-131,-109,-91,-73,-67,-61,-55,-49,-45,-37,-33,-25,-19,-13,-9,-7,-3,-1,23,35,53,61]
rows=[]
for kap in shifts:
    if kap==-1:continue
    x=kap;total=0;w=[];payer='forbidden_exponent'
    for steps in range(1000):
        if x==-1:
            # Above this cap the initial word follows kappa to -1, and
            # the next ordinary pair has the same 6-free norm.
            binary_cap=total;payer='fixed_point_pair';e=None
            break
        n=3*x+1
        e=(abs(n)&-abs(n)).bit_length()-1
        if e not in (1,3):
            # A source initially congruent to kappa modulo 2^(total+e+1)
            # would have this forbidden exponent exactly.
            binary_cap=total+e
            break
        total+=e;w.append(e);x=n//2**e
    else:raise ArithmeticError('no finite binary obstruction')
    q=0;power=F(abs(kap))
    while power>=1:power*=F(64,81);q+=1
    # At most 3 letters to align a complete block. A strict excess over
    # q+1 complete blocks would put a literal predecessor in the trap.
    # Inverse partial steps multiply by <=(8/3)^3 with an offset <11.
    envelope=F(512,27)*abs(kap)+11
    qb=0
    while envelope>=1:envelope*=F(64,81);qb+=1
    backward_cap=3+4*(qb+1)
    rows.append(dict(kappa=kap,allowed_prefix=w,first_forbidden=e,
                     payer=payer,binary_congruence_cap=binary_cap,ternary_safe_cap=backward_cap))
print(json.dumps(dict(inverse_blocks=maps,trapping_edges=edges,finite_shift_bounds=rows),indent=2))
