"""Small complete controls, affine seeds, and a concrete width-two witness."""
from itertools import product
from fractions import Fraction
from math import gcd
from donor_cycles import need
from exit_split import setup,nums
from layered_split import HIGH_WORD,solve_layers


def compositions(n,k):
    if k==1:
        yield (n,)
        return
    for a in range(1,n-k+2):
        for tail in compositions(n-a,k-1):
            yield (a,)+tail

def full_control(q,b,word,start):
    original,delta=nums(word,q)
    need(b*original[0]==start*delta,'native source')
    exits=[i for i,e in enumerate(word) if e>=2]
    B=sum(word[i] for i in exits)
    admitted=[]
    for c in compositions(B,len(exits)):
        f=list(word)
        for i,e in zip(exits,c):
            f[i]=e
        f=tuple(f)
        nt,dt=nums(f,q)
        need(dt==delta,'control total')
        if b*nt[0]%delta==0:
            ys=[b*n//delta for n in nt]
            need(all(y>0 and y%2 for y in ys),'native ordinary target')
            need(all(q*ys[i]+b==2**f[i]*ys[(i+1)%len(ys)] for i in range(len(ys))), 'native incident rows')
            admitted.append(dict(word=f,states=ys,exits=sum(e>1 for e in f),minimum=min(ys)))
    return dict(q=q,b=b,start=start,admitted=admitted)
