"""Exact Gauss reduction and a specified affine target, with dyadic weights."""
from fractions import Fraction as F
from math import log2
from common import model
need = model.need

def lg(x):
    x=F(x)
    return log2(x.numerator)-log2(x.denominator)

def clog(x):
    x=F(x); k=x.numerator.bit_length()-x.denominator.bit_length()
    while F(2)**k<x:k+=1
    while F(2)**(k-1)>=x:k-=1
    return k

def nearest(x):
    x=F(x)+F(1,2)
    return x.numerator//x.denominator

def pair_shape(a,b,M,U,V,delta=None):
    need(a%3,'unit coordinate')
    e1,e2=clog(U),clog(V);sh=-min(e1,e2)
    u,v=2**(e1+sh),2**(e2+sh)
    ratio=b*pow(a,-1,M)%M
    rows=[[M*u,0],[-ratio*u,v]]
    def dot(x,y):return sum(a*b for a,b in zip(x,y))
    while True:
        if dot(rows[1],rows[1])<dot(rows[0],rows[0]):rows.reverse()
        q=nearest(F(dot(rows[0],rows[1]),dot(rows[0],rows[0])))
        if not q:break
        rows[1]=[x-q*y for x,y in zip(rows[1],rows[0])]
    N=dot(rows[0],rows[0]);det=M*u*v
    need(abs(rows[0][0]*rows[1][1]-rows[0][1]*rows[1][0])==det,'exact determinant')
    need(dot(rows[1],rows[1])>=N and 2*abs(dot(rows[0],rows[1]))<=N,'Gauss reduction')
    cover2=F(N,2)+F(det*det,2*N)
    out={'cover_log':.5*lg(cover2)-sh,
         'lambda_log':.5*log2(N)-sh,
         'det_log':log2(det)-2*sh,
         'shape_loss':.5*(log2(det)-log2(N)),
         'basis':[[row[0]//u,row[1]//v] for row in rows]}
    if delta is not None:
        target=[(delta*pow(a,-1,M)%M)*u,0]
        b0=[F(x) for x in rows[0]]
        mu=F(dot(rows[1],rows[0]),N)
        b1=[F(x)-mu*y for x,y in zip(rows[1],rows[0])]
        for row,star in [(rows[1],b1),(rows[0],b0)]:
            q=nearest(sum(x*y for x,y in zip(target,star))/sum(x*x for x in star))
            target=[x-q*y for x,y in zip(target,row)]
        need(target[0]%u==target[1]%v==0,'weighted coordinates integral')
        x,y=target[0]//u,target[1]//v
        need((a*x+b*y-delta)%M==0,'actual affine correction')
        need((abs(x)*U+abs(y)*V)**2<=cover2/F(2)**(2*sh),'exact correction cover')
        out['correction']=[x,y]
    return out
