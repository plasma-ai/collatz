"""Full finite trees forcing one ternary and one F4 binary digit per block.

The two phase directions are 1 and eta/3. No image-zero or residue
direction is removed: all three bounded digit pairs at each stage are
kept. The window-dependent initial binary clock and full original
denominator are included in the final price.
"""

from fractions import Fraction as F
from functools import reduce
from math import gcd,lcm,log2
import json
from .resonant_source import OWNER,load,add,scale,mul,norm
from .growing_digits import eta_power,binary_clearing,root_eta

checks=0


def require(ok,label):
    global checks
    checks+=1
    if not ok:
        raise RuntimeError(label)


def mod_fraction(x,p):
    x=F(x)
    return x.numerator*pow(x.denominator,-1,p)%p


def trial(source,x0,start,k):
    C=x0+1
    blocks=source.orbit_blocks(x0,400)
    selected=blocks[start:start+k]
    require(len({b['before'] for b in selected})==k,'distinct finite source states')
    a,tail=source.window_data(blocks,start,start+k-1)
    mass=sum(tail.values(),F(0))
    G=source.vp(a.denominator,3)
    powers=[b['L']-G+j-source.vp(2**b['r']-1,3) for j,b in enumerate(selected)]
    ceilings=[b['L']+b['E']-binary_clearing(m) for b,m in zip(selected,powers)]
    initial=min([source.vp(C+a)]+[v-j for j,v in enumerate(ceilings)])
    require(initial>=0,'paid initial binary clock is integral')
    modulus=3**k
    theta3=pow(-1-root_eta(k),-1,modulus)
    theta=(F(0),F(1,3))
    data=[]
    for j,(b,m) in enumerate(zip(selected,powers)):
        L,T=b['L'],b['L']+b['E']
        clock=initial+j
        exponent=T-clock
        eta=eta_power(m)
        gamma=scale(F(1,2**exponent) if exponent>=0 else F(2**(-exponent)),eta)
        require(norm(gamma)<=1,'both phase channels have bounded complex weight')
        phi=scale(F(2**clock*(2**b['r']-1),3**L),eta)
        second=mul(theta,phi)
        nu=source.vp(2**b['r']-1,3)
        unit=pow(2,clock,modulus)*((2**b['r']-1)//3**nu)*pow(theta3,m,modulus)%modulus
        require(unit%3!=0,'exact good-prime triangular unit')
        u=tuple(mod_fraction(z/F(2**clock),2) for z in phi)
        v=tuple(mod_fraction(z/F(2**clock),2) for z in second)
        require((u[0]*v[1]-u[1]*v[0])%2==1,'two complete F4 residue directions')
        data.append((clock,phi,second,unit,u,v))
    states=[(int(3**G*a)%modulus,(a,F(0)),())]
    for j,(clock,phi,second,unit,u,v) in enumerate(data):
        following=[]
        for residue,alpha,digits in states:
            require(residue%3**j==0,'previous ternary contact retained')
            full=add((C,0),alpha)
            r=tuple(mod_fraction(z/F(2**clock),2) for z in full)
            wanted=(-(residue//3**j)*pow(unit,-1,3))%3
            choices=[]
            for d in range(-2,4):
                for e in range(-2,4):
                    if (d+theta3*e-wanted)%3:
                        continue
                    if any((r[i]+d*u[i]+e*v[i])%2 for i in (0,1)):
                        continue
                    choices.append((d,e))
            require(len(choices)==3,'all three simultaneous local lifts retained')
            for d,e in choices:
                updated=(residue+3**j*unit*(d+theta3*e))%modulus
                beta=add(alpha,add(scale(d,phi),scale(e,second)))
                require(updated%3**(j+1)==0,'one more complete ternary digit')
                value=add((C,0),beta)
                require(all(F(z/F(2**(clock+1))).denominator%2 for z in value),
                        'one more complete binary digit')
                following.append((updated,beta,digits+((d,e),)))
        states=following
        require(len(states)==3**(j+1),'full finite lift tree, no beam selection')
    best=None
    roots=0
    max_extra=0
    for residue,alpha,digits in states:
        require(residue==0,'all requested ternary digits')
        u,v=alpha
        D=lcm(F(u).denominator,F(v).denominator)
        h=source.vp(D,3)
        require(D==3**h,'full denominator, no binary denominator discarded')
        A,V=int(D*u),int(D*v)
        raw=[A*A-A*V+3*V*V,D*(2*A-V),D*D]
        content=reduce(gcd,raw)
        kap=source.vp(content,3)
        nominal=min(h,max(0,h-G+k))
        require(content==3**kap and kap>=nominal,'full primitive content with guaranteed contact')
        J=[z//content for z in raw]
        value=source.evaluate(J,C)
        if not value:
            roots+=1
            continue
        require(value>0,'original norm is positive unless its exact source vanishes')
        order=source.vp(value)
        require(order%2==0 and order>=2*(initial+k),'both binary coordinates retain all digits')
        ratio=F(2**order,sum(map(abs,J)))
        extra=order//2-initial-k
        max_extra=max(max_extra,extra)
        guarantee=initial+k-(h-nominal/2)*log2(3)-log2(1+a+5*mass)
        lower=F(2**(2*(initial+k))*3**nominal,3**(2*h))/(1+a+5*mass)**2
        require(ratio>=lower,'exact fully paid lower price')
        row=dict(gain=log2(ratio)/2,ratio=ratio,order=order,h=h,content_order=kap,
                 nominal_content_order=nominal,paid_guarantee=guarantee,
                 binary_extra=extra,nonreal=bool(V),digits=digits,coefficients=J)
        if best is None or ratio>best['ratio']:
            best=row
    best['ratio']=str(best['ratio'])
    return dict(C=C,start=start,k=k,initial_binary_clock=initial,phase_powers=powers,
                maximal_bounded_clocks=ceilings,states=len(states),source_roots=roots,
                max_binary_extra=max_extra,best=best)


def compute():
    global checks
    checks = 0
    source=load('two_channel_source',OWNER/'main.py')
    rows=[trial(source,x0,3,k) for x0 in (27,2**16-1) for k in (2,4,6,8)]
    return dict(checks=checks,rows=rows)
