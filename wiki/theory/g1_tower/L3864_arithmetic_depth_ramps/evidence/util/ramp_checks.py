"""Exact finite checks of the arithmetic-ramp height theorem."""
from fractions import Fraction as F
import math

def need(ok,msg):
    if not ok: raise ValueError(msg)


def v2(x):
    if isinstance(x,F): return v2(x.numerator)-v2(x.denominator)
    need(x!=0,'nonzero valuation')
    return (abs(x)&-abs(x)).bit_length()-1


def gaussian(n,q):
    a=[F(1)]
    for N in range(1,n+1):
        b=[F(0)]*(N+1)
        for j in range(N+1):
            if j<N: b[j]+=a[j]
            if j: b[j]+=q**(N-j)*a[j-1]
        a=b
    return a


def coefficients(m,n,b=1,qden=3):
    q=F(2,qden)**b
    ga=gaussian(n,q)
    Q=[(-1)**j*q**((m-1)*j)*ga[j] for j in range(n+1)]
    c=[q**(r*(r-1)//2) for r in range(m+n+5)]
    conv=lambda r: sum((Q[j]*c[r-j] for j in range(min(n,r)+1)),F(0))
    P=[conv(r) for r in range(m)]
    for r in range(m,m+n): need(conv(r)==0,'all annihilated coefficients')
    A=m*(m-1)//2+m*n-n
    lead=(-1)**n*q**A*math.prod((1-q**j for j in range(1,n+1)),start=F(1))
    need(conv(m+n)==lead and v2(lead)==b*A,'exact leading residual and valuation')
    for r in range(m+n,m+n+4):
        expected=b*(r*(r-1)//2+n*m+n*(n-1)//2-n*r)
        need(v2(conv(r))==expected,'successive residual valuations')
    E=((m-1)*(m-2)+n*(n+1))//2
    for x in Q+P: need(qden**(b*E)%x.denominator==0,'complete coefficient denominator')
    return Q,P,E,A


def ev(poly,z):
    r=F(0)
    for x in reversed(poly): r=r*z+x
    return r


def ramp_fixture(h,b,g,N,qden=3,sign=1):
    P=K=E=0
    C=(1<<g)-1
    for i in range(N):
        d=h+b*i; k=h+b*(i+1)+g
        E=qden**d*E+sign*C*(1<<K)
        K+=k; P+=d
    mod=1<<(K+1)
    u=(((1<<K)-E)*pow(qden**P,-1,mod))%mod
    if qden==5:
        wanted=pow(1<<h,-1,3)
        u+=mod*((wanted-u)*pow(mod,-1,3)%3)
        need((u<<h)%3==1,'multiplier-five source chart')
    need(u>0 and u%2,'one positive integer bank')
    u0=u
    for i in range(N):
        d=h+b*i; k=h+b*(i+1)+g
        numerator=qden**d*u+sign*C
        need(v2(numerator)==k,'every exact ramp row')
        u=numerator>>k
        need(u>0 and u%2,'all positive integer banks')
    need((u<<K)==qden**P*u0+E,'whole original-prefix identity')
    return u0,u,K,P,E


def pade_case(r,h=16,b=1,g=1,qden=3,sign=1):
    m,n=3*r,2*r
    q=F(2,qden)**b
    z=F(1<<(h+b+g),qden**(h+b))
    Q,P,E,A=coefficients(m,n,b,qden)
    qv,pv=ev(Q,z),ev(P,z)
    exponent=b*E+(h+b)*(m-1)
    V=b*A+(m+n)*(h+b+g)
    multiplier=qden**exponent
    need((qv*multiplier).denominator==(pv*multiplier).denominator==1,'evaluation denominators')
    need(v2(qv)==0,'unit denominator polynomial')
    need(abs(qv)<=F(6,5) and abs(pv)<=F(48,35),'uniform archimedean bounds')
    u0,un,K,phase,carry=ramp_fixture(h,b,g,m+n,qden,sign)
    C=(1<<g)-1
    L=multiplier*(qden**h*u0*qv+sign*C*pv)
    need(L.denominator==1 and L!=0 and v2(L)==V,'finite actual prefix has exact residual valuation')
    need(K>V,'endpoint is kept above the residual precision')
    need(abs(L)<=2*multiplier*(qden**h*u0+C),'all archimedean costs paid')
    need(1<<V<=2*multiplier*(qden**h*u0+C),'same integer on both sides')
    # Retain coefficient integers, source and complete finite endpoint.
    ans=dict(r=r,m=m,n=n,h=h,b=b,g=g,qden=qden,sign=sign,
             coefficient_exponent=b*E,H=exponent,V=V,K=K,phase=phase,
             source=str(u0),endpoint=str(un),carry=str(carry),
             Q_integer=str(qv*multiplier),P_integer=str(pv*multiplier),
             linear_form=str(L),source_bits=u0.bit_length(),
             paid_gap=V-math.log2(qden)*(exponent+h),
             gap_over_r2=(V-math.log2(qden)*(exponent+h))/(r*r))
    print('pade',r,h,b,g,qden,sign,'H',exponent,'V',V,'source bits',u0.bit_length(),
          'paid gap',round(ans['paid_gap'],5),flush=True)
    return ans


def pades():
    ans=[pade_case(r) for r in (1,2,4,8,16,24)]
    ans += [pade_case(6,h=12,b=b,g=g,sign=s) for b,g,s in ((2,1,1),(1,2,1),(1,1,-1))]
    ans += [pade_case(r,h=16,qden=5) for r in (4,8,16)]
    need(2**21>3**13 and 2**21<5**13,'proved coefficient sign and multiplier control')
    return ans
