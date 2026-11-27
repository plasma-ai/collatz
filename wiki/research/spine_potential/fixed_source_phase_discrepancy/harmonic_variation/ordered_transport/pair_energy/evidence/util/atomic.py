"""Exact atomic two-step absorption failures and reached state 7."""
from .energy import F, M, root_interval, check
import json
ci=root_interval(1,0); c=(F(ci[0],M),F(ci[1],M))
bi=root_interval(0,2); b2=(F(bi[0],M),F(bi[1],M))
kap4=((1+c[0])**4/32,(1+c[1])**4/32)

def trans(r,q):
    return ((r+q*(r%2))//2,q,0),((3*r+1+3*q*(1-r%2))//2,3*q,1)

def energy(rows):
    rows=sorted(rows)
    prelo=prehi=F(0);lo=hi=F(0)
    for t,(wl,wu) in rows:
        factor=(1/t**2-1)/2
        lo+=wl*(2*prelo+wl)*factor
        hi+=wu*(2*prehi+wu)*factor
        prelo+=wl;prehi+=wu
    return lo,hi

def main():
    for r in (1,2,7):
        for h in (1,2,4,8,16):
            q=3**(h+1)
            if r>=q:continue
            tilted=[];fair=[]
            for r1,q1,j in trans(r,q):
                for r2,q2,jj in trans(r1,q1):
                    k=j+jj;t=F(r2,q2)
                    tilted.append((t,(b2[0]*c[0]**k/4,b2[1]*c[1]**k/4)))
                    # Both rows have total mass kappa^2.
                    fair.append((t,(b2[0]*(1+c[0])**2/16,b2[1]*(1+c[1])**2/16)))
            p=energy(tilted);f=energy(fair)
            g=(p[0]-f[1],p[1]-f[0])
            e=(F(q*q,r*r)-1)/2
            absorb=((1-kap4[1])*e,(1-kap4[0])*e)
            if r==7 and not g[0]>absorb[1]:raise AssertionError((r,h,'atomic failure'))
            if r == 7 and q == 9:
                check(g[0] > F(347,1000) and absorb[1] < F(33,1000),
                      'stated atomic witness bounds')
            print(json.dumps(dict(r=r,q=q,Gamma=[float(v) for v in g],
                                 absorption=[float(v) for v in absorb],
                                 exact_gap_lower=str(g[0]-absorb[1]))),flush=True)

    x=149; count=0
    for _ in range(6):
        bit=x%2; count+=bit; x=(x*(1+2*bit)+bit)//2
    if (x,3**(count+1))!=(7,9): raise AssertionError("actual state-7 source")
    print(json.dumps(dict(actual_state7_source=149,depth=6,state=[x,3**(count+1)])))
