"""Integer two-frequency normal form for the actual paired-half admission."""
from math import gcd
from pathlib import Path
import json
from rotation_tests import carry, need


def pword(w):
    return (2,5,4)+(1,)*(w+3)+(2,1)


def qword(w):
    return (3,1,1,2,5)+(1,)*w+(3,1,1)


def check(s,p):
    n=s+p
    need(gcd(s,p)==1,'primitive arrangement counts')
    inverse=pow(p,-1,n)
    x=(1+s*inverse)//n
    y=x-inverse
    need(p*x+s*y==1,'Bezout lift')
    sig=[int((j*p)%n>=s) for j in range(n)]
    ps=[pword(4),pword(8)]
    qs=[qword(4),qword(8)]
    z=(2,1,3,1,1,3)
    zz=(1,1,2,5,1,1)
    uprime=tuple(e for b in sig for e in ps[b])+z
    vprime=tuple(e for b in sig for e in qs[b])+zz
    u=(1,1,3)+tuple(e for b in sig for e in ps[b])+(2,1,3)
    v=(5,1,1)+tuple(e for b in sig for e in qs[b])+(1,1,2)
    t,r=len(u),sum(u)
    h=2**r-3**t
    need(h>1,'positive half conductor')
    e=2**r+3**t
    need(carry(v)-carry(u)==2*e,'complete other-half cancellation')
    need((carry(u)+carry(v)-32*pow(27,-1,h)*
          (carry(uprime)+4*carry(vprime)))%h==0,
         'weighted rotation retains actual half admission')
    mu=[2**sum(b)*pow(3,-len(b),h)%h for b in ps]
    muz=2**11*pow(3,-6,h)%h
    theta=pow(mu[0],x,h)*pow(mu[1],-y,h)%h
    need(pow(mu[0],s,h)*pow(mu[1],p,h)*muz%h==1,
         'wrapper twist relation')
    coeff=[0]*n
    lam=1
    for j,b in enumerate(sig):
        rank=j*p%n
        height=inverse*rank//n
        need(lam==pow(theta,rank,h)*pow(muz,height,h)%h,
             'exact integer two-frequency lift')
        coeff[rank]=(pow(3,t-len(ps[b]),h)*(carry(ps[b])+4*carry(qs[b]))*
                     pow(muz,height,h))%h
        lam=lam*mu[b]%h
    need(lam==pow(muz,-1,h),'literal loop product')
    wrapper=pow(3,t-6,h)*(carry(z)+4*carry(zz))*pow(muz,-1,h)%h
    coeff[0]=(coeff[0]+wrapper)%h
    polynomial=sum(c*pow(theta,i,h) for i,c in enumerate(coeff))%h
    need(polynomial==(carry(uprime)+4*carry(vprime))%h,
         'whole paired carry, not an independent word')
    differences=[(coeff[i-1]-coeff[i])%h for i in range(1,n)]
    boundary=(coeff[-1]*pow(theta,n,h)-coeff[0])%h
    derivative=(boundary+sum(d*pow(theta,i,h)
                           for i,d in enumerate(differences,1)))%h
    need(derivative==(theta-1)*polynomial%h,'exact finite-difference transfer')
    return dict(s=s,p=p,n=n,half_counts=(t,r),H_bits=h.bit_length(),
                full_admission_gcd=gcd(h,carry(u)+carry(v)),
                inverse_step=inverse,bezout=(x,y),
                maximum_twist_height=(inverse*(n-1))//n,
                nonzero_interior_differences=sum(d!=0 for d in differences),
                boundary_nonzero=bool(boundary))
