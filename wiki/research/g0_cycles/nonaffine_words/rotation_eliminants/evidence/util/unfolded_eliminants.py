"""Attempt an unfolded support certificate for the balanced construction."""
from math import gcd
from pathlib import Path
import json
from rotation_tests import need,carry
from twisted_source import pword,qword
from euclidean_eliminants import Laurent


class Unfolded(Laurent):
    def monomial(self,k,a,c=1):
        return {(k,a):c} if c else {}

    def mul(self,p,q):
        result={}
        for (k,a),c in p.items():
            for (l,b),d in q.items():
                key=k+l,a+b
                result[key]=result.get(key,0)+c*d
        return {key:c for key,c in result.items() if c}

    def center(self,x):
        k,a=x
        turns=(k+self.t//2)//self.t
        return k-turns*self.t,a-turns*self.r


def plus(x,y):
    return x[0]+y[0],x[1]+y[1]


def minus(x,y):
    return x[0]-y[0],x[1]-y[1]


def times(c,x):
    return c*x[0],c*x[1]


def run(s,p):
    n=s+p
    ell=pow(p,-1,n)
    bx=(1+s*ell)//n
    by=bx-ell
    t,r=6+12*s+16*p,11+21*s+25*p
    h=2**r-3**t
    need(h>1,'positive half conductor')
    ring=Unfolded(t,r)
    one=ring.one
    z=(6,11)
    theta=ring.center((12*bx-16*by,21*bx-25*by))
    rho=(-4,-4)
    cs=[carry(pword(w))+4*carry(qword(w)) for w in (4,8)]
    d0=ring.monomial(12,0,cs[0])
    d1=ring.monomial(16,0,cs[1])
    d2=ring.add(d0,ring.scale(d1,-1))
    j=ring.monomial(0,-11,14867)
    chain=[]

    def rec(nn,ee,length,x,y,endpoint):
        xm,ym=ring.monomial(*x),ring.monomial(*y)
        direct=plus(times(length,x),times(ee*(length-1)//nn,y))
        need(ring.evaluate(ring.monomial(*direct),h)==
             ring.evaluate(ring.monomial(*endpoint),h),'prefix endpoint invariant')
        if 2*ee>nn:
            xp=ring.center(plus(x,y))
            yp=times(-1,y)
            ep=plus(endpoint,times(2 if length>1 else 1,y))
            q,ng=rec(nn,nn-ee,length,xp,yp,ep)
            return q,ring.mul(ring.monomial(*yp),ng)
        chain.append(dict(n=nn,e=ee,x=x,y=y,endpoint=endpoint))
        denominator=ring.add(xm,ring.scale(one,-1))
        en=minus(rho,y)
        if ee==1:
            ng=ring.add(ring.mul(d1,ring.monomial(*en)),
                        ring.mul(d2,ring.monomial(*endpoint)),
                        ring.scale(ring.mul(d0,xm),-1))
            return denominator,ng
        div,rem=divmod(nn,ee)
        height=ee*(length-1)//nn
        xp=ring.center(plus(times(div,x),y))
        ep=plus(endpoint,y) if rem==1 and (ee*length)%nn==nn-1 else plus(endpoint,minus(y,x))
        qchild,nchild=rec(ee,rem,height+1,xp,x,ep)
        boundary=ring.add(ring.mul(d1,ring.monomial(*en)),
                          ring.mul(d2,ring.monomial(*endpoint)),
                          ring.scale(ring.mul(d0,xm),-1))
        coef=ring.mul(ring.add(one,ring.scale(ym,-1)),
                       ring.monomial(*minus(x,y)))
        return ring.mul(denominator,qchild),ring.add(
            ring.mul(boundary,qchild),ring.mul(coef,nchild))

    q,ng=rec(n,ell,s,theta,z,(-22,-36))
    numerator=ring.add(ng,ring.mul(ring.add(d0,j),q))
    sig=[int(i*p%n>=s) for i in range(n)]
    up=tuple(a for b in sig for a in pword((4,8)[b]))+(2,1,3,1,1,3)
    vp=tuple(a for b in sig for a in qword((4,8)[b]))+(1,1,2,5,1,1)
    source=(carry(up)+4*carry(vp))*pow(3,-t,h)%h
    need(ring.evaluate(numerator,h)==ring.evaluate(q,h)*source%h,
         'unfolded admission transfer')
    amin=min(a for k,a in numerator)
    kmax=max(k for k,a in numerator)
    value=sum(c*2**(a-amin)*3**(kmax-k) for (k,a),c in numerator.items())
    raw=value
    v2=v3=0
    if value:
        while value%2==0:
            value//=2
            v2+=1
        while value%3==0:
            value//=3
            v3+=1
    span=kmax-min(k for k,a in numerator)
    return dict(s=s,p=p,half_counts=(t,r),H_bits=h.bit_length(),
        terms=len(numerator),span=span,
        denominator_span=sum(abs(row['x'][0]) for row in chain),
        numerator_bits=abs(value).bit_length(),bound_pass=0<abs(value)<h,
        raw_bits=abs(raw).bit_length(),v2=v2,v3=v3,chain=chain)
