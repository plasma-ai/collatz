"""Exact un-cancelled source/intercept transport, with branch guards.

Replays the existing deep unit family as a forward/inverse cascade; this
is a construction test of the recurrence, not a new existence supplier.
"""
from fractions import Fraction as F
import json
from util.center_math import check, literal, clock
from util.complete_sources import closed_path

def step(state, n, bit, inverse=False, multiplier=3, offset=1):
    p,q,d=state
    x=F(q*n+d,p)
    check(x.denominator==1 and x>0,'incoming integral state')
    x=x.numerator
    B=F(q*n+d,q)
    gamma=F(p,q)
    if not inverse:
        check(x%2==int(bit), 'forward parity')
        new=(2*p,q,d) if bit=='0' else (2*p,multiplier*q,multiplier*d+offset*p)
    else:
        if bit=='0': new=(p,2*q,2*d)
        else:
            check((2*x-offset)%multiplier==0,'inverse conductor')
            new=(multiplier*p,2*q,2*d-offset*p)
        pp,qq,dd=new
        check(F(qq*n+dd,qq)==B-(offset*gamma/2 if bit=='1' else 0),'budget law')
    pp,qq,dd=new
    y=F(qq*n+dd,pp)
    check(y.denominator==1 and y>0, 'result integral state')
    return new

ys,v=closed_path(703)
M=ys.index(8930); V=v[:M]
check(M==74 and V.count('1')==49,'retained donor')
xs,W=literal(1567,7)
check(xs[-1]==8930 and W=='1111101','original prefix')
examples=[]
for j in (0,1,2,10):
    n=1567+2**7*3**44*j
    m=703+3*2**74*j
    state=(1,1,0)
    max_state=n
    for bit in W:
        state=step(state,n,bit)
        p,q,d=state; max_state=max(max_state,(q*n+d)//p)
    for bit in V[::-1]:
        state=step(state,n,bit,True)
        p,q,d=state; max_state=max(max_state,(q*n+d)//p)
    p,q,d=state
    check(F(q*n+d,p)==m and F(p,q)==F(3**43,2**67),'composite source and gain')
    check(m%3!=0 and m<n,'unit source order')
    examples.append({'lift':j,'max_intermediate':max_state,'source':n,'donor':m})

state=(1,1,0)
for bit in '01': state=step(state,31,bit,True)
check(state==(3,4,-1),'31 residual budget')

# Three elementary center bridges already leave integer effective centers.
center_state=(1,1,0)
for bit in '101': center_state=step(center_state,29,bit,True)
pp,qq,dd=center_state
check(F(qq*29+dd,pp)==25 and F(pp,qq)==F(9,8), 'changing-center gain')
effective_center=F(-5,3)
check(effective_center+F(29+1,1)/F(9,8)==25,'rational effective center')

# Cancelling affine formulas can erase a failed constituent guard.
z=F(1)
z1=(2*z-1)/3
z2=(3*z1+1)/2
check(z1.denominator==3 and z2==1,'guard cancellation example')

print(json.dumps({'V':V,'unit_family':examples,'31_inverse01':state,
                  'rational_effective_center':str(effective_center),
                  'fractional_intermediate':str(z1)},indent=2))
