"""Cross-check selected Gaussian supports and every exceptional mean by direct residues."""
from decimal import Decimal as R,getcontext
from math import gcd
from windowK import constants,Q,S,C,T
from signK import A,tables,chi
assert __debug__
getcontext().prec=64
W,D=constants()
pi=R("3.14159265358979323846264338327950288419716939937510582097494459")
def cosine(t):
    u=2*pi*min(t,Q-t)/Q
    z=b=R(1)
    for j in range(1,48):
        b*= -u*u/((2*j-1)*(2*j))
        z+=b
    return z
cs=[cosine(i) for i in range(Q)]
gs=[(-R(i*i)/882).exp() for i in range(T+1)]
assert all(c*C<=v<=c*C+3 for c,v in zip(cs,D))
assert all(l<=v*S<=r for v,(l,r) in zip(gs,W))
print("decimal spot audit of generator",len(cs),len(gs))
def maximize(j,p):
    # Fractional optimization on the truncated window, direct extremal path recovery.
    h=R(-1)
    for _ in range(50):
        den,num=R(1),cs[p]
        for sign in (-1,1):
            acc=R(0)
            ratios=[]
            for i in range(T,0,-1):
                acc+=gs[i]*(cs[(p+sign*i*j)%Q]-h)
                b=R("1.062") if acc>0 else R("0.941")
                ratios.append(b)
                acc*=b
            u=R(1)
            for i,b in enumerate(reversed(ratios),1):
                u*=b
                num+=u*gs[i]*cs[(p+sign*i*j)%Q]
                den+=u*gs[i]
        if abs(h-num/den)<R("1e-48"):return num/den
        h=num/den
    raise ArithmeticError()
for j,p in [(138,12000),(5000,0),(220,0),(10000,0),(250,625)]:
    v=maximize(j,p)
    print('support',j,p,round(v,12))
    if p==12000:assert v<R("0.24439")
    else:
        z=R(3*192*A[min(4*j+4,40000)])/(280*100*10**6)
        assert v+R("0.000410")<R("0.995")*(z+(R("1.6")*z).sqrt())
V=tables()
for n,vals in V.items():
    nums=[0,0]
    counts=[0,0]
    for i in range(1,n//2,2):
        if gcd(i,n)!=1:continue
        s=chi(i)
        nums[s]+=A[80000*i//n]
        counts[s]+=1
    assert counts[0]==counts[1] and tuple(-(-x//k) for x,k in zip(nums,counts))==vals
print("PASS direct signed residue checks",2*len(V))
