"""Exact first tests for L2293's parameterized nonclosed construction.

Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L2293_bounded_kernel_compression_barrier/evidence/main.py
Constructs B=1,3,10,21,31,66 from the proof, tests all bounded directions,
pairs, literal binades and units, the strict larger certificate, and
nonclosure. Reads no files and writes none; standard library, under a
second. The uniform theorem is the prose proof, not the finite tests.
"""
from fractions import Fraction
from itertools import combinations
from math import gcd

from tools import Checker

CHECKER=Checker(quiet=True)


def need(ok,message):
    CHECKER.check(message,ok)
    if not ok:
        raise ArithmeticError(message)


def vals(n):
    if not n:
        raise ArithmeticError('zero valuation input')
    n=abs(n)
    a=(n & -n).bit_length()-1
    n >>= a
    b=0
    while n%3==0:
        n//=3
        b+=1
    return a,b


def strip(n):
    if not n:
        return 0
    a,b=vals(n)
    return abs(n)//((1 << a)*3**b)


def check(B):
    k=30*(B//30+1)+1
    lead=(4*k,4*k+2,2*k,3*k)
    rem=(11,13,11,k+12)
    directions=[(0,1)]+[(p,q) for p in range(1,B+1) for q in range(-B,B+1)
                        if gcd(p,q)==1]
    forms=[(2*(p+k*q),2*(p+(k+1)*q)) for p,q in directions]
    forms += [(lead[j]-lead[i],rem[j]-rem[i]) for i,j in combinations(range(4),2)]
    fixed=[(a,c) for a,c in forms if c]
    need(all(a and c for a,c in fixed),'nonzero slopes and constants')
    M2=max(vals(c)[0] for a,c in fixed)+1
    M3=max(vals(c)[1] for a,c in fixed)+1
    L=5*(1 << M2)*3**M3
    lower=max((5*(1 << vals(c)[0])*3**vals(c)[1]+abs(c))//abs(a)+1 for a,c in fixed)
    # A finite constructor for the four stated tests, not a bounded-height theorem.
    for H in range(2,100):
        b=1 << H
        N=max((lower+L-1)//L,(5*b+4*k*L-1)//(4*k*L))*L
        ns=[a*N+r for a,r in zip(lead,rem)]
        xs=[Fraction(n,5) for n in ns]
        if b<=xs[0]<xs[1]<2*b and Fraction(b,2)<=xs[2]<xs[3]<b:
            break
    else:
        raise ArithmeticError('finite constructor exhausted')
    need(N%L==0 and all(gcd(n,30)==1 for n in ns),'common reduced denominator five and units')
    need(min(xs)>1,'positive comparison domain')
    need([H-((n//5).bit_length()-1) for n in ns]==[0,0,1,1],'literal dyadic heights')
    need(all(vals(a*N+c)==vals(c) and strip(a*N+c)>5 for a,c in fixed),
         'fixed valuations and strict norm bounds for all affine forms')
    need(all(strip(ns[j]-ns[i])>=5 for i,j in combinations(range(4),2)),
         'all six nonzero odd-state pairs pass')
    ls=(1,1,2,2)
    un=[n*l for n,l in zip(ns,ls)]
    for i,j,k0 in combinations(range(4),3):
        c=(ls[j]-ls[k0],ls[k0]-ls[i],ls[i]-ls[j])
        g=gcd(*c)
        z=sum(v*un[t]//g for v,t in zip(c,(i,j,k0)))
        need(g and z and strip(z)>=5,'nonzero primitive canonical triangle passes')
    A,C=un[1]-un[0],un[3]-un[2]
    need(C-k*A==2 and gcd(A,C)==2,'full integer value ideal and strict larger certificate')
    need(all(p*A+q*C and strip(p*A+q*C)>=5 for p,q in directions),
         'complete bounded primitive two-circuit family passes')
    coeff=(k,-k,-1,1)
    need(gcd(*coeff)==1 and sum(coeff)==0 and sum(c*l for c,l in zip(coeff,ls))==0,
         'larger primitive vector satisfies both kernel equations')
    need(sum(c*u for c,u in zip(coeff,un))==2,'larger vector has norm one fifth')
    need((3*ns[0]+5)%4==2 and Fraction(3*ns[0]+5,10)>max(xs),
         'literal first image exits the four-state set')
    if B==3:
        need((k,N,H,ns)==(31,51840,20,[6428171,6531853,3214091,4821163]),
             'specified bound-three example')
    print(f'B={B}: {len(directions)} primitive directions, four triangles, six pairs; strict larger norm 1/5; not closed.')


def main():
    need([(5*3**t-3)//2 for t in (2,3)]==[21,66], 'two- and three-addition coefficient bounds')
    for B in (1,3,10,21,31,66):
        check(B)
    return CHECKER.finish()


if __name__=='__main__':
    raise SystemExit(main())
