"""Exact finite-state test for every concatenation of fixed equal-clock blocks."""
from fractions import Fraction
from math import ceil, floor, gcd


def sd(w,q):
    s,a=0,0
    for k in w:
        s=q*s+(1<<a)
        a+=k
    return s,(1<<a)-q**len(w)


from checks import check


fixtures=[
    (3,1,((1,1,4,2,7),(10,1,1,1,2))),
    (3,1,((1,1,2,1,2,2,1,3),(4,1,1,1,2,1,1,2))),
    (9,1,((3,4,2,5,3,2,2,4,5,2,3),(4,4,3,5,5,4,2,2,2,2,2))),
    (5,1,((1,9,1,1,1,1),(2,1,5,2,1,3))),
    (3,-1,((2,1,1,1,1,2,1,2,1,2),(4,1,1,2,1,1,1,1,1,1))),
    # Positive control: the two words of the actual 5x+1 cycle.
    (5,1,((1,4),(4,1))),
]
for q,sign,blocks in fixtures:
    x=1<<sum(blocks[0]);y=q**len(blocks[0])
    check(all(sum(w)==sum(blocks[0]) and len(w)==len(blocks[0]) for w in blocks),
          'Unequal clocks')
    points=[Fraction(sign*sd(w,q)[0],x-y) for w in blocks]
    lo,hi=ceil(min(points)),floor(max(points))
    residues=[(-sign*sd(w,q)[0]*pow(y,-1,x))%x for w in blocks]
    candidates=[]
    for i,r in enumerate(residues):
        first=r+ceil(Fraction(lo-r,x))*x
        for m in range(first,hi+1,x):
            candidates.append((i,m))
    print(dict(Q=q,sign=sign,integer_interval=(lo,hi),modulus=x,
               residues=residues,candidates=candidates),flush=True)
    if q==5 and blocks==((1,4),(4,1)):
        check(candidates==[(0,1),(1,3)],'Lost positive control')
    else:
        check(not candidates,'Seed alphabet has a legal integer entry')

    # Verify the stronger fixtures: intermediate rational banks, exact
    # binary valuations of numerator/denominator, and denominator reduction.
    w=blocks[0]+blocks[1]
    sw,dw=sd(w,q)
    m=Fraction(sign*sw,dw);start=m;minimum=m
    for k in w:
        v=q*m+sign
        check(v.denominator%2==1,'Even rational denominator')
        valuation=(abs(v.numerator)&-abs(v.numerator)).bit_length()-1
        check(valuation==k,'Wrong exact valuation')
        m=v/(1<<k)
        check(m>0 and gcd(m.numerator*m.denominator,2*q)==1,'Rational unit')
        minimum=min(minimum,m)
    check(m==start,'Rational closure')
    print('rational concatenation:',start,'minimum=',minimum,
          'reduced denominator=',start.denominator)
