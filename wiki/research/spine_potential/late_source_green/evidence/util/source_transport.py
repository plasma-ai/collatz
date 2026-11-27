"""Exact source transport and short-envelope checks, with infinite tails bounded.

No finite test asserts an all-depth Green estimate. The two complete initial
binary-period and native-control identities are proved in L8943/L8944 and
source_transport.md. All comparison decisions here use integer arithmetic.
"""
from fractions import Fraction
import json

import max_envelope as me

def ord_step(x,A=3,sign=1):
    return (A*x+sign)//2 if x&1 else x//2

def run():
    need=me.need
    c4=Fraction(1024,729)
    eta=Fraction(32,27)
    points=set(range(1,4097))|{13,20,27,31,63728127,193750432677795965819}
    for j in (3,5,9,17,33,65,129):
        points|={3**j-1,(3**j-1)//2,3*2**(j-1)-1,2**(j+1)-1}
    pairs=0
    for m in sorted(points):
        r,b=0,m+1
        while b%3==0:r+=1;b//=3
        n=2**r*b-1
        need(n>=1 and (n+1)%3!=0,'positive transported source')
        x=n
        for _ in range(r):
            need(x&1,'source transport lost an odd guard')
            x=ord_step(x)
        need(x==m,'transport endpoint')
        lam=Fraction(3,2)**r
        source4=Fraction(1,(n+1)**5)*c4**r
        need(source4*lam==me.v4(m),'exact transported price')
        # beta=9/8; the eighth powers give an exact rational comparison.
        d8=Fraction(2**19,3**12)
        need(me.v4(m)**2 <= d8**r*Fraction(1,(n+1)**9)*lam**2,
             'unspiked power price')
        a=0;z=n+1
        while z%2==0:a+=1;z//=2
        need(0<=r<=a and 3**r*((n+1)//2**r)-1==m,'source-pair inverse')
        y,lt=m,Fraction(1)
        z,lu=n,Fraction(1)
        for t in range(r):
            lu*=Fraction(3,2) if z&1 else Fraction(1,2)
            z=ord_step(z)
        for t in range(65):
            need(z==y and lu==lam*lt,'shifted full-future boundary')
            need(source4*lu==me.v4(m)*lt,'full-future fixed-source price')
            lt*=Fraction(3,2) if y&1 else Fraction(1,2)
            lu*=Fraction(3,2) if z&1 else Fraction(1,2)
            y=ord_step(y);z=ord_step(z)
        pairs+=1

    # Exact finite binary moment; no complete-period mean is reused later.
    for k in range(13):
        for z in (Fraction(1),Fraction(3,2),Fraction(9,2)):
            lhs=Fraction(0)
            for n in range(2**k,2**(k+1)):
                a=0;b=n+1
                while b%2==0:a+=1;b//=2
                x,o=n,0
                for _ in range(k):o+=x&1;x=ord_step(x)
                lhs+=sum(eta**r for r in range(a+1))*z**o
            rhs=sum(eta**r*z**r*(1+z)**(k-r) for r in range(k+1))
            rhs+=eta**(k+1)*z**k
            need(lhs==rhs,('binary-prefix joint moment',k,z))
    need(2**19<3**12,'strict beta=9/8 source-price budget')
    need(32*144>27*169,'c/(c-1)<13')
    need(3**5<2**8 and Fraction(64,25)<Fraction(8,3),'d^2<8/3')
    need(Fraction(3**4)<Fraction(9,2)**3,'half-moment third-generation q<9/2')
    need(eta*Fraction(9,11)==Fraction(32,33),'joint-moment summation ratio')
    need(Fraction(27,11)+eta<4,'initial-run square-price mean')
    need(Fraction(1+Fraction(9,2),8)==Fraction(11,16),'third-generation geometric factor')
    need(19**4>6*12**4 and 3**12>2**19,'fourth-generation crude factor exceeds one')
    need(2**9<3**6,'zc<1/2 for the finite prefix correction')
    need(9*169*27*35+676<2000000,'complete three-segment constant')
    # Substituting exponents that tend to zero into a single Green sum fails
    # even at the positive two-cycle: lambda_(2j)(1)=(3/4)^j.
    for j in range(1,33):
        need(Fraction(3,4)**j > Fraction(1,2)**j and j<=2**j,
             'vanishing moments do not sum even the positive core')

    # Exact entire h_(1,2) at y=433, with all larger sources bounded away.
    y,M=433,10000
    short=me.v4(y);owner=(y,0)
    for n in range(1,M):
        x,q=n,Fraction(1)
        for j in (1,2):
            x,O,T,_=me.jump(x);q*=Fraction(3**O,2**T)
            if x==y and q*me.v4(n)>short:short=q*me.v4(n);owner=(n,j)
    need(short==Fraction(177147,6871947673600000) and owner==(159,2),'complete short envelope')
    need(Fraction(y**3,M**10)<short**3,'infinite-source tail for short envelope')
    x,O,T,_=me.jump(27,7)
    long=me.v4(27)*Fraction(3**O,2**T)
    need(x==y and long>13**4*short,'long path exceeds thirteen short payments')
    x,o3,t3,_=me.jump(111,3)
    third=me.v4(111)*Fraction(3**o3,2**t3)
    need(x==y and third>short,'short envelope fails next-generation supersolution')
    # Native control losses are exact and do not use floating diagnostics.
    x,O,T,_=me.jump(10,1,multiplier=3,sign=-1)
    need(x==10 and Fraction(3**O,2**T)==Fraction(9,8),'native minus expanding cycle')
    need(ord_step(1,3,-1)!=2 and ord_step(1,5,1)!=2,'plus-only all-odd source map')
    # (sqrt(3)+1)/(2sqrt(2))<1 and the corresponding five factor>1.
    need(3<4 and 5>1,'native half-moment sign certificates')
    print(json.dumps(dict(test='all_odd_source_transport',sources=pairs,
       future_terms_per_source=65,binary_bands=list(range(13)),
       short_envelope_endpoint=y,source_cutoff=M,short_fourth=str(short),
       short_owner=owner,long_source=27,long_depth=7,long_fourth=str(long),
       next_source=111,next_depth=3,next_fourth=str(third),
       standing='finite identities and scoped refutations; no all-depth norm')),flush=True)

if __name__=='__main__':run()
