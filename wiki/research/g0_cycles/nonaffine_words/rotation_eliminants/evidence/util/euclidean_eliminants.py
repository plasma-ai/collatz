"""Euclidean prefix reciprocity, with no nonunit modular divisions."""
from math import gcd
from pathlib import Path
import json
import sys
from rotation_tests import carry, need
from twisted_source import pword, qword


class Laurent:
    def __init__(self,t,r):
        self.t,self.r=t,r
        self.one={(0,0):1}

    def monomial(self,k,a,c=1):
        turns,k=divmod(k,self.t)
        a-=turns*self.r
        return {(k,a):c} if c else {}

    def add(self,*polys):
        result={}
        for poly in polys:
            for key,c in poly.items():
                result[key]=result.get(key,0)+c
        return {key:c for key,c in result.items() if c}

    def scale(self,poly,c):
        return {key:v*c for key,v in poly.items() if v*c}

    def mul(self,p,q):
        result={}
        for (k,a),c in p.items():
            for (l,b),d in q.items():
                turns,j=divmod(k+l,self.t)
                key=j,a+b-turns*self.r
                result[key]=result.get(key,0)+c*d
        return {key:c for key,c in result.items() if c}

    def evaluate(self,poly,h):
        return sum(c*pow(2,a,h)*pow(3,-k,h)
                   for (k,a),c in poly.items())%h

    def small_numerator(self,poly):
        if not poly:
            return 0,dict(terms=0,span=0,cut=0)
        ks=sorted({k for k,a in poly})
        # Place the largest empty arc outside the exponent interval.
        candidates=[]
        gaps=[(ks[(i+1)%len(ks)]-k)%self.t for i,k in enumerate(ks)]
        if len(ks)==1:
            gaps=[self.t]
        best=max(gaps)
        for i,gap in enumerate(gaps):
            if gap!=best:
                continue
            cut=ks[(i+1)%len(ks)]
            terms=[(k-self.t if k>=cut else k,
                    a-self.r if k>=cut else a,c) for (k,a),c in poly.items()]
            a_min=min(a for k,a,c in terms)
            k_max=max(k for k,a,c in terms)
            value=sum(c*2**(a-a_min)*3**(k_max-k) for k,a,c in terms)
            top=[(a,c) for k,a,c in terms if k==k_max]
            top_a=min(a for a,c in top)
            top_coefficient=sum(c*2**(a-top_a) for a,c in top)
            top_v3=0
            top_reduced=top_coefficient
            if top_reduced:
                while top_reduced%3==0:
                    top_reduced//=3
                    top_v3+=1
            gap_to_next=min((k_max-k for k,a,c in terms if k<k_max),default=None)
            raw_bits=abs(value).bit_length()
            v2=v3=0
            if value:
                while value%2==0:
                    value//=2
                    v2+=1
                while value%3==0:
                    value//=3
                    v3+=1
            candidates.append((abs(value),value,dict(terms=len(poly),
                span=self.t-best,cut=cut,raw_bits=raw_bits,v2=v2,v3=v3)))
            candidates[-1][2].update(top_coefficient=top_coefficient,
                top_v3=top_v3,gap_to_next=gap_to_next,
                certified_nonzero=bool(top_coefficient) and
                    (gap_to_next is None or top_v3<gap_to_next))
        _,value,meta=min(candidates,key=lambda row:row[0])
        return value,meta


def common_prefix_transfer(ring,n,e,x,y,lengths,balanced=False):
    """Return Q and [N_L] with Q*F_L=N_L modulo the count relation.

    x,y are monomial exponent pairs (k,a). The Q is the same for all L.
    Neither X-1 nor any subsequent nonunit is divided out.
    """
    one=ring.one
    if balanced and 2*e>n:
        xp=(x[0]+y[0],x[1]+y[1])
        yp=(-y[0],-y[1])
        q,ns,chain=common_prefix_transfer(ring,n,n-e,xp,yp,lengths,balanced)
        yi=ring.monomial(*yp)
        return q,[ring.add(q,ring.mul(yi,ring.add(nn,ring.scale(q,-1))))
                  if length else {} for nn,length in zip(ns,lengths)],chain
    xm=ring.monomial(*x)
    if e<=1:
        q=ring.add(xm,ring.scale(one,-1))
        ns=[ring.add(ring.monomial(x[0]*length,x[1]*length),
                     ring.scale(one,-1)) if length else {} for length in lengths]
        return q,ns,[(n,e,x,y)]
    div,rem=divmod(n,e)
    xp=(div*x[0]+y[0],div*x[1]+y[1])
    heights=[e*(length-1)//n if length else -1 for length in lengths]
    child_lengths=[height+1 for height in heights]
    qchild,nchild,chain=common_prefix_transfer(ring,e,rem,xp,x,child_lengths,balanced)
    coef=ring.add(ring.monomial(x[0]-y[0],x[1]-y[1]),ring.scale(xm,-1))
    ns=[]
    for length,height,nc in zip(lengths,heights,nchild):
        if not length:
            ns.append({})
            continue
        boundary=ring.add(ring.monomial(length*x[0]+height*y[0],
                                        length*x[1]+height*y[1]),
                          ring.scale(one,-1))
        ns.append(ring.add(ring.mul(boundary,qchild),
                           ring.mul(coef,ring.add(nc,ring.scale(qchild,-1)))))
    q=ring.mul(ring.add(xm,ring.scale(one,-1)),qchild)
    return q,ns,[(n,e,x,y)]+chain


def run(s,p,balanced=False):
    n=s+p
    need(gcd(s,p)==1,'coprime block multiplicities')
    ell=pow(p,-1,n)
    bx=(1+s*ell)//n
    by=bx-ell
    ps=(pword(4),pword(8))
    qs=(qword(4),qword(8))
    t=6+12*s+16*p
    r=11+21*s+25*p
    h=2**r-3**t
    need(h>1,'positive conductor')
    ring=Laurent(t,r)
    x=(12*bx-16*by,21*bx-25*by)
    y=(6,11)
    q,ns,chain=common_prefix_transfer(ring,n,ell,x,y,[n,s],balanced)
    d0=ring.monomial(12,0,carry(ps[0])+4*carry(qs[0]))
    d1=ring.monomial(16,0,carry(ps[1])+4*carry(qs[1]))
    z=(2,1,3,1,1,3)
    zz=(1,1,2,5,1,1)
    j=ring.monomial(0,-11,carry(z)+4*carry(zz))
    numerator=ring.add(ring.mul(d1,ns[0]),
        ring.mul(ring.add(d0,ring.scale(d1,-1)),ns[1]),ring.mul(j,q))
    sig=[int(i*p%n>=s) for i in range(n)]
    up=tuple(a for b in sig for a in ps[b])+z
    vp=tuple(a for b in sig for a in qs[b])+zz
    literal=(carry(up)+4*carry(vp))*pow(3,-t,h)%h
    qvalue=ring.evaluate(q,h)
    need(ring.evaluate(numerator,h)==qvalue*literal%h,'full source transfer')
    theta=ring.evaluate(ring.monomial(*x),h)
    muz=ring.evaluate(ring.monomial(*y),h)
    for length,nn in zip([n,s],ns):
        direct=sum(pow(theta,v,h)*pow(muz,ell*v//n,h) for v in range(length))%h
        need(ring.evaluate(nn,h)==qvalue*direct%h,'individual prefix transfer')
    value,meta=ring.small_numerator(numerator)
    need(gcd(h,ring.evaluate(numerator,h))==gcd(h,value),
         'integer clearing removes only units')
    return dict(s=s,p=p,n=n,ell=ell,balanced=balanced,half_counts=(t,r),H_bits=h.bit_length(),
        depth=len(chain),denominator_terms=len(q),numerator_terms=len(numerator),
        gcd_Q_H=gcd(h,qvalue),gcd_numerator_H=gcd(h,value),
        numerator_bits=abs(value).bit_length(),zero=(value==0),
        bound_pass=0<abs(value)<h,numerator_over_H_floor=abs(value)//h,
        height=meta,chain=[dict(n=nn,e=ee,
            x=list(ring.monomial(*xx))[0],y=list(ring.monomial(*yy))[0])
            for nn,ee,xx,yy in chain])
