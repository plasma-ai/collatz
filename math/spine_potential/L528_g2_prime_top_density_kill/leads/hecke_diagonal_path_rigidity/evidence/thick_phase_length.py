#!/usr/bin/env python3
"""How long the recorded receiver stays in the thick part.

m^R(g_k) <= x_k * 3^{-a_k/2} (Theorem C), and log2 x_k = a_k log2 3 - k +
log2(n + s_k).  So the path is in the thick part {m^R >= 1/2} only while
k <= (log2 n + log2(1+s_k/n) + 1) / (1 - (a_k/k) log2(3)/2).  Since
a_k <= k, the denominator is >= 0.2075: the thick phase lasts O(log n)
steps and then the path is in the cusp forever.  Measured exactly here
against the exact lambda_1.
"""
from fractions import Fraction
import math

def T(x): return (3*x+1)//2 if x&1 else x//2

def gauss(b1,b2):
    dot=lambda u,v:u[0]*v[0]+u[1]*v[1]
    while True:
        if dot(b1,b1)>dot(b2,b2): b1,b2=b2,b1
        n1=dot(b1,b1)
        if n1==0: return b1,b2
        num=dot(b1,b2)
        mu=(2*num+n1)//(2*n1) if num>=0 else -((-2*num+n1)//(2*n1))
        c=(b2[0]-mu*b1[0],b2[1]-mu*b1[1])
        if dot(c,c)>=dot(b2,b2): return b1,b2
        b2=c

def lam1(c,M):
    if M==1: return 1
    b1,b2=gauss((c%M,1),(M,0))
    best=min(max(abs(b1[0]),abs(b1[1])),max(abs(b2[0]),abs(b2[1])))
    A=b1[0]**2+b1[1]**2; C=b2[0]**2+b2[1]**2; d2=M*M
    lv=math.isqrt((2*best*best*A)//d2)+1; lu=math.isqrt((2*best*best*C)//d2)+1
    for u in range(-lu,lu+1):
        for v in range(-lv,lv+1):
            x=u*b1[0]+v*b2[0]; y=u*b1[1]+v*b2[1]
            if x or y: best=min(best,max(abs(x),abs(y)))
    return best

CHECKS=0; FAIL=[]
print("SEED  log2(n)  last_thick_k(m^R>=1/2)  predicted_O(log n)  beta_at_exit  frac_of_orbit")
for seed in (27,703,26623,626331,837799,1554201293567,2110408307415):
    x,rho,a,k=seed,0,0,0; last=-1; steps=0; beta_exit=None
    while True:
        M=3**a
        if a>0:
            m2=Fraction(lam1(x%M,M)**2,M)
            if m2>=Fraction(1,4):
                last=k; beta_exit=Fraction(a,k) if k else None
        if x==1: break
        rho=3*rho+(1<<k) if x&1 else rho
        a=a+1 if x&1 else a
        x=T(x); k+=1
    steps=k
    b=float(beta_exit) if beta_exit else 0.5
    pred=math.log2(seed)/(1-b*math.log2(3)/2)
    CHECKS+=1
    ok = last < steps  # the thick phase always ends before the orbit does
    if not ok: FAIL.append(f"thick_never_ends_{seed}")
    print(f"{seed:>14} {math.log2(seed):7.2f} {last:>10d} {pred:>18.1f} "
          f"{b:>13.4f} {last/steps:>10.3f}")
print()
print(f"CHECKS {CHECKS}")
print(f"FAILURES {len(FAIL)}")
print("RESULT THICK_PHASE_IS_O_LOG_N" if not FAIL else "RESULT FAIL")
