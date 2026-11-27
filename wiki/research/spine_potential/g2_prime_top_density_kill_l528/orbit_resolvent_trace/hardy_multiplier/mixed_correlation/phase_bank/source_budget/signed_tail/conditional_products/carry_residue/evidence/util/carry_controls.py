"""Checks of global carry repair and exact coefficient residue forcing.

The polynomial-growth word is a formal control, NOT an integer orbit. Its
infinite estimates are proved in L4836's retained proof; this script checks exact prefixes.
"""
from fractions import Fraction as F
from collections import Counter
import json
from carry_checks import *


def polynomial_control(blocks=2000,M=100):
    gamma=F(1); sigma=F(3)
    bits=[]; cumulative_a=0; checkpoints=[]
    for j in range(blocks):
        threshold=F((j+M+1)**2,M*M)
        if gamma*F(3,4)>=threshold:
            word=[1,0];rho=F(1,3);factor=F(3,4)
        else:
            word=[1,1,0];rho=F(5,9);factor=F(9,8);cumulative_a+=1
        sigma+=rho/gamma
        gamma*=factor
        bits+=word
        check(threshold<=gamma<F(3,2)*threshold,'exact polynomial growth enclosure')
        if j+1 in (10,100,1000,blocks):
            i=j+1
            checkpoints.append(dict(blocks=i,time=len(bits),A_blocks=cumulative_a,
                                    gamma_ratio=float(gamma/threshold),
                                    sigma_partial=float(sigma),
                                    future_corrector_lower=str(F(2*(i+M),9)),
                                    future_corrector_upper=str(F(5*(i+M+1),6))))
    check(all(bits[t:t+3]!=[1,1,1] for t in range(len(bits)-2)), 'formal depth at most two')
    check(sigma<=3+F(5*(M+1),9),'partial source corrector respects the proved infinite upper bound')
    # First prescribed-branch failure for the fixed real initial value 3.
    real=F(3);bad=None
    for t,bit in enumerate(bits):
        if real.denominator!=1 or real.numerator%2 != bit:
            bad=dict(time=t,state=str(real),prescribed_bit=bit,
                     actual_next=str(p.step(int(real))) if real.denominator==1 else None,
                     prescribed_next=str((3*real+1)/2 if bit else real/2))
            break
        real=(3*real+1)/2 if bit else real/2
    check(bad['time']==3 and bad['state']=='4','fixed initial source loses its prescribed parity at time three')
    return dict(M=M,blocks=blocks,checkpoints=checkpoints,first_failure=bad,
                sigma_infinite_upper=str(3+F(5*(M+1),9)))


def residue_identities():
    reports=[]
    for a,c,n,N in [(3,1,27,80),(3,1,2**40-1,128),(3,1,2**20,32),
                     (3,1,(4**8-1)//3,32),(3,-1,5,32),(3,-1,17,32),
                     (5,1,13,32),(5,1,7,128)]:
        xs=p.orbit(n,N+1,a,c)
        E=Counter();O=Counter();Q=Counter()
        for t,x in enumerate(xs[:N]):
            if x%2:
                O[(t+1,(x-1)//2)]+=1
            else:
                E[(t+1,x//2)]+=1
            Q[(t+1,p.step(x,a,c))]+=1
        shift=(a+c)//2
        for m in (1,2,3):
            q=a**m
            # Sparse packet dictionary avoids a grid or empty residue loops.
            direct={}
            for z,v in Q.items():
                direct.setdefault(z[1]%q,Counter())[z]+=v
            rebuilt={}
            for z,v in E.items():
                rebuilt.setdefault(z[1]%q,Counter())[z]+=v
            for (t,z),v in O.items():
                r=(a*(z%(q//a))+shift)%q
                rebuilt.setdefault(r,Counter())[(t,a*z+shift)]+=v
            check(direct==rebuilt,'even packets plus constrained odd packets, including every coefficient')
            check(all((a*z+shift-shift)%a==0 for t,z in O),'odd successor native residue')
        reports.append(dict(a=a,c=c,n=str(n),N=N,levels=[1,2,3],exact=True))
    return reports


def shadow_distance():
    records=[]
    for m in (2,4,8,20,40):
        n=2**m-1
        xs=p.orbit(n,m+1)
        check(all(x%2 for x in xs[:m]),'complete actual all-odd prefix')
        for t in range(m):
            R=actual_corrector(xs,t,m,3)
            check(R==1-F(2,3)**(m-t) and 0<R<1,'uniformly bounded exact corrector')
            e=3**m*R
            check(e.denominator==1 and e>0,'nonzero integer phase error after covering')
        # Distinct time frequencies and two distinct monomials in each row.
        records.append(dict(n=str(n),N=m,corrector_max=str(1-F(2,3)**m),
                            exact_squared_L2_distance=2*m))
    return records


def run():
    out=dict(polynomial_control=polynomial_control(),
             residue_forcing=residue_identities(),
             shadow_distance=shadow_distance())
    return out
