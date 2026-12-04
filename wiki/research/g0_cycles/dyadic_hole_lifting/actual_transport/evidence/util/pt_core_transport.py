"""Exact first tests for finite-core transport and its unconditional word payer."""
from fractions import Fraction as F
from itertools import product
import json

def require(ok,message):
    if not ok:raise ArithmeticError(message)

def val(x,p):
    if not x:return 10**9
    n,d=abs(x.numerator),x.denominator;v=0
    while n%p==0:n//=p;v+=1
    while d%p==0:d//=p;v-=1
    return v

blocks=[((1,1,1,1),F(1,2)),((3,1,1,1),F(1,8)),((1,3,1,1),F(1,8)),
        ((1,1,3,1),F(1,8)),((1,1,1,3),F(1,8))]

def word_mass(w,phase):
    # Unconditioned cylinder probability, with both partial endpoint blocks.
    groups={}
    for i,e in enumerate(w,start=phase):groups.setdefault(i//4,{})[i%4]=e
    mass=F(1)
    for fixed in groups.values():
        mass*=sum((p for b,p in blocks if all(b[i]==e for i,e in fixed.items())),F(0))
    return mass

transport=0;mass_checks=0;denominator_checks=0
roots=[F(-45),F(61),F(-1),F(-3),F(1,3),F(7,9),F(13,27),
       F(7,2),F(-5,4),F(19,8),F(1,6),F(-1,3)]
for length in range(1,9):
    for w in product((1,3),repeat=length):
        for phase in range(4):
            mass=word_mass(w,phase);full=max(0,(length-6)//4)
            require(mass<=F(1,2)**full,'whole-block entropy bound')
            mass_checks+=1
        for rho in roots:
            values=[rho]
            for e in w:values.append((3*values[-1]+1)/2**e)
            if values[-1].denominator==1 and int(values[-1])%2:
                require(all(val(z,2)==0 for z in values),'forward oddness cannot be recovered after loss')
                q=max(0,-val(rho,3))
                if length>=q:
                    require(values[q].denominator==1,'forward ternary denominator clears in q steps')
                    for i in range(q,length):
                        require(val(3*values[i]+1,2)==w[i],'integer forward continuation is unique')
                transport+=1
            back=[rho]
            for e in reversed(w):back.append((2**e*back[-1]-1)/3)
            if back[-1].denominator==1 and int(back[-1])%2:
                require(all(val(z,3)>=0 for z in back),'negative ternary valuation cannot be repaired backwards')
                q=max(0,-val(rho,2))+1
                if length>=q:require(back[q].denominator==1 and int(back[q])%2,'one extra backward step ensures oddness')
                denominator_checks+=1

# A unit-slope canonical root can have a wholly literal, nonfixed virtual word.
v=[F(-45)]
for e in (1,3,1,1):v.append((3*v[-1]+1)/2**e)
require(v==list(map(F,[-45,-67,-25,-37,-55])),'nonfixed literal virtual counterexample')
require(3*v[0]-v[2]-2*v[4]==0,'actual primitive coefficients annihilate this root')
require(val(3*v[-1]+1,2)==2,'next virtual step exits the odd alphabet')

# A long backward word ending at -1 can start at -3; retain this exception.
z=F(-3)
for e in [3]+[1]*39:z=(3*z+1)/2**e
require(z==-1,'long backward -3 exception')
require(word_mass([3]+[1]*39,0)==F(1,8)*F(1,2)**9,'unconditional prescribed-word mass')

# Native control cycles and their shifted constants remain exact.
controls=[(3,-1,[5,7],[1,2]),(3,-1,[17,25,37,55,41,61,91],[1,1,1,2,1,1,4]),
          (5,1,[13,33,83],[1,1,5]),(5,1,[17,43,27],[1,3,3])]
for q,c,xx,ee in controls:
    for x,y,e in zip(xx,xx[1:]+xx[:1],ee):
        require(q*x+c==2**e*y and val(F(q*x+c),2)==e,'native control cycle survives')
require(F(-(-1),3-2)==1 and F(-1,5-2)==F(-1,3),'control shifts x-1 and x+1/3')
print(json.dumps(dict(forward_integer_transports=transport,backward_integer_transports=denominator_checks,
                     exact_word_mass_checks=mass_checks,virtual_nonfixed_word=[int(x) for x in v],
                     backward_minus_three_exception=True,native_controls=len(controls)),indent=2))
