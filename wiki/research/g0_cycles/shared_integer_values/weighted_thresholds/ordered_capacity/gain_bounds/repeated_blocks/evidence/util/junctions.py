"""Shared quotient junctions and the precise source-size estimate for V."""
from fractions import Fraction as Q
import json
from itertools import groupby
from pathlib import Path
from .common import affine, actual_cycle, need


def junction_cycle(xs,word,m,c):
    # Partition at the supplied phase into maximal constant-exponent runs.
    # Circular maximality is unnecessary for the identity.
    blocks=[]; pos=0
    for e,run in groupby(word):
        j=len(list(run))
        A,B,C=affine([e],m); D=A-B
        x=xs[pos]
        z=xs[(pos+j)%len(xs)]
        k=Q(D*x+c*C,2*B**j)
        need(k.denominator==1,'signed quotient is an integer')
        need(z==Q(2*A**j*k-c*C,D),'same shared endpoint')
        blocks.append((A,B,C,D,j,k,x,z))
        pos+=j
    for i,(A,B,C,D,j,k,x,z) in enumerate(blocks):
        AA,BB,CC,DD,jj,kk,xx,zz=blocks[(i+1)%len(blocks)]
        need(z==xx,'literal shared vertex')
        need(2*DD*A**j*k-2*D*BB**jj*kk==c*(DD*C-D*CC),
             'exact inhomogeneous quotient junction')
    need(sum(2*(A**j-B**j)*k/D for A,B,C,D,j,k,x,z in blocks)==0,
         'first linear sum still telescopes')
    return dict(blocks=len(blocks),quotients=[str(row[5]) for row in blocks])


def check():
    controls=[]
    for seed,m,c in ((1,3,1),(5,3,-1),(17,3,-1),(13,5,1),(17,5,1),
                      (187,3,5),(347,3,5),(217,3,59)):
        xs,w=actual_cycle(seed,m,c)
        controls.append(dict(seed=seed,m=m,c=c,**junction_cycle(xs,w,m,c)))
    # V: derive a rigorous size ceiling with positive omitted terms retained.
    count=0; maxratio=Q(0)
    for a in range(1,13):
        for b in range(1,13):
            for e in range(2,8):
                for f in range(2,8):
                    P=3**(a+b+2); B=1 << (b+e+f)
                    C=3**(b+1)*((1 << (e-1))-1)+((1 << (f-1))-1)*(1 << (b+e))
                    r=-C*pow(P,-1,B)%B
                    W=(P*r+C)//B
                    ell=(W & -W).bit_length()-1
                    if ell<1:
                        continue
                    vp=(3**(a+1)*r+(1 << (e-1))-1)//(1 << (b+e))
                    need(vp>0 and vp%2,'first shared cofactor')
                    need(3**(a+1)*r>3*(1 << (e-1)),'first additive term is <one third')
                    need(3**(b+1)*vp>3*(1 << (f-1)),'second additive term is <one third')
                    ratio=Q(W*B,P*r)
                    need(1<ratio<Q(16,9),'additive contributions are positive, bounded')
                    # W < 2^4 * 3^(a+b) r / 2^(b+e+f).
                    need(W*(1 << (b+e+f))<16*3**(a+b)*r,'correct size ceiling')
                    maxratio=max(maxratio,ratio); count+=1
    out=dict(controls=controls,V_size_cases=count,max_additive_ratio=str(maxratio))
    need(count==2595 and maxratio==Q(512,459),"stated two-descent size-check domain")
    return out
