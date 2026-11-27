"""A fully priced growing source construction with exact ternary digits.

Each complete deposit receives a bounded S-unit weight eta^m/2^b. The
exponents make its valuation at the eta-divisible prime exactly j-G.
All two representatives in {-2,-1,0,1,2,3} of each ternary digit are
retained in the declared finite tests, not a beam or a selected sample.
"""

from fractions import Fraction as F
from functools import reduce
from math import gcd,lcm,log2
import json
from .resonant_source import OWNER,load,mul,conj,add,scale,norm,power

checks=0


def require(ok,label):
    global checks
    checks+=1
    if not ok:
        raise RuntimeError(label)


def eta_power(m):
    return power((0,1),m) if m>=0 else power((F(-1,3),F(-1,3)),-m)


def binary_clearing(m):
    if m==0:
        return 0
    bits=(3**abs(m)).bit_length()
    return (bits+1)//2 if m>0 else -((bits-1)//2)


def root_eta(k):
    root=0
    modulus=1
    for _ in range(k):
        root=next(root+j*modulus for j in range(3)
                  if ((root+j*modulus)**2+root+j*modulus+3)%(3*modulus)==0)
        modulus*=3
    return root


def make_data(source,blocks,start,k):
    a,tail=source.window_data(blocks,start,start+k-1)
    B=sum(tail.values(),F(0))
    G=source.vp(a.denominator,3)
    modulus=3**k
    theta=pow(-1-root_eta(k),-1,modulus)
    data=[]
    for j,block in enumerate(blocks[start:start+k]):
        L,E,r=block['L'],block['E'],block['r']
        T=L+E
        nu=source.vp(2**r-1,3)
        m=L-G+j-nu
        binary=binary_clearing(m)
        require(T-binary>=0,'no hidden binary denominator')
        gamma=scale(F(1,2**binary) if binary>=0 else F(2**(-binary)),eta_power(m))
        require(F(1,4)<norm(gamma)<=1,'uniform complex weight bound')
        b=F(2**T*(2**r-1),3**L)
        phi=scale(b,gamma)
        unit=(pow(2,T-binary,modulus)*((2**r-1)//3**nu)*pow(theta,m,modulus))%modulus
        require(unit%3!=0,'triangular ternary unit')
        data.append(dict(phi=phi,unit=unit,clock=T-binary,m=m,binary=binary,nu=nu))
    return a,B,G,modulus,data


def evaluate(source,C,a,G,k,alpha,digits,data):
    u,v=alpha
    D=lcm(F(u).denominator,F(v).denominator)
    h=source.vp(D,3)
    require(D==3**h,'complete odd denominator')
    A,V=int(D*u),int(D*v)
    raw=[A*A-A*V+3*V*V,D*(2*A-V),D*D]
    content=reduce(gcd,raw)
    kap=source.vp(content,3)
    require(content==3**kap,'complete primitive content has no omitted factor')
    nominal=min(h,max(0,h-G+k))
    require(kap>=nominal,'whole guaranteed ternary content')
    J=[z//content for z in raw]
    value=source.evaluate(J,C)
    if value==0:
        return None
    require(value>0,'nonzero norm value is positive')
    nu=source.vp(value)
    require(nu%2==0,'inert binary norm order')
    terms=[source.vp(C+a)]+[d['clock']+source.vp(abs(e)) for e,d in zip(digits,data) if e]
    low=min(terms)
    require(nu//2>=low,'full source order respects every literal term')
    if terms.count(low)==1:
        require(nu==2*low,'unique binary minimum has exact order')
    ratio=F(2**nu,sum(map(abs,J)))
    return dict(ratio=ratio,gain=log2(ratio)/2,degree=2,
                nonreal=bool(V),order=nu,h=h,content_order=kap,
                nominal_content_order=nominal,content_excess=kap-nominal,
                binary_extra=nu//2-low,digits=digits,coefficients=J)


def trial(source,x0,start,k):
    blocks=source.orbit_blocks(x0,400)
    require(len({b['before'] for b in blocks[start:start+k]})==k,
            'fixture has no repeated block within its window')
    C=x0+1
    a,B,G,modulus,data=make_data(source,blocks,start,k)
    states=[(int(a*3**G)%modulus,(a,F(0)),())]
    for j,d in enumerate(data):
        following=[]
        for residue,alpha,digits in states:
            require(residue%3**j==0,'all prior ternary digits preserved')
            wanted=(-(residue//3**j)*pow(d['unit'],-1,3))%3
            for digit in range(-2,4):
                if digit%3!=wanted:
                    continue
                updated=(residue+digit*3**j*d['unit'])%modulus
                require(updated%3**(j+1)==0,'next ternary digit canceled')
                following.append((updated,add(alpha,scale(digit,d['phi'])),digits+(digit,)))
        states=following
        require(len(states)==2**(j+1),'entire finite digit tree retained')
    best=None
    nonreal=zero=0
    max_binary=max_content=0
    for residue,alpha,digits in states:
        require(residue==0,'complete ternary contact')
        row=evaluate(source,C,a,G,k,alpha,digits,data)
        if row is None:
            zero+=1
            continue
        nonreal+=row['nonreal']
        max_binary=max(max_binary,row['binary_extra'])
        max_content=max(max_content,row['content_excess'])
        if best is None or row['ratio']>best['ratio']:
            best=row
    best['ratio']=str(best['ratio'])
    return dict(C=C,start=start,blocks=k,G=G,states=len(states),nonreal=nonreal,
                source_roots=zero,mass_ratio=str(B/(C+a)),
                clocks=[d['clock'] for d in data],phase_powers=[d['m'] for d in data],
                max_binary_extra=max_binary,max_content_excess=max_content,best=best)


def compute():
    global checks
    checks = 0
    source=load('growing_source',OWNER/'main.py')
    rows=[]
    for x0,start,ks in [(27,3,(2,4,6,8,10,12)),(2**16-1,3,(4,8,12))]:
        for k in ks:
            rows.append(trial(source,x0,start,k))
    return dict(checks=checks,rows=rows)
