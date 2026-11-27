"""Separate Fraction implementation of the complete three-cut search."""
from fractions import Fraction as F
from math import floor
from common import check

def minimum(Y,E,coords,exclude=None):
    # L3370's complete three-coordinate Gauss/kink search.
    def dot(w,z):
        return sum(x*y for x,y in zip(coords(w),coords(z)))
    b1,b2=(1,-Y),(0,2**E)
    while True:
        if dot(b2,b2)<dot(b1,b1):
            b1,b2=b2,b1
        k=floor(dot(b1,b2)/dot(b1,b1)+F(1,2))
        if not k:
            break
        b2=tuple(b2[i]-k*b1[i] for i in (0,1))
    candidates=[b1,b2,tuple(b1[k]+b2[k] for k in (0,1)),
                tuple(2*b1[k]+b2[k] for k in (0,1))]
    c1,c2=coords(b1),coords(b2)
    for j in range(1,6 if exclude else 3):
        for x,y in zip(c1,c2):
            if x:
                lo=floor(-j*y/x)
                for i in range(lo-(2 if exclude else 1),lo+(4 if exclude else 3)):
                    candidates.append(tuple(i*b1[k]+j*b2[k] for k in (0,1)))
    w=min((w for w in candidates if Y*w[0]+w[1] and
           (exclude is None or w[0]*exclude[1]-w[1]*exclude[0])),
          key=lambda w:sum(map(abs,coords(w))))
    check((Y*w[0]+w[1])%2**E == 0, 'causal minimum congruence')
    return w,sum(map(abs,coords(w)))


def triple_coords(h,s,idx):
    hs=[h[i] for i in idx]
    ss=[s[i] for i in idx]
    aa,bb=hs[0]-hs[2],hs[1]-hs[2]
    cc,dd=ss[0]-ss[2],ss[1]-ss[2]
    D=aa*dd-bb*cc
    if not D:
        return None
    def coords(w):
        u,v=w
        p,q=-hs[2]*u,v-ss[2]*u
        z0=(p*dd-bb*q)/D
        z1=(aa*q-p*cc)/D
        return [z0,z1,u-z0-z1]
    return coords
