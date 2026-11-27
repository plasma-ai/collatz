"""First tests of generating-series, finite-climb and inverse-tree proposals.

Climbing means only a finite trajectory predicate. Inverse branches are
enumerated exactly to depth 20, not by a scan of 2^20 formal words. No result
here asserts a divergent trajectory, a limiting parity frequency or analytic
continuation of a generating function.
"""
from collections import Counter
from fractions import Fraction
import json
from math import comb, gcd
from pathlib import Path


def need(b, message):
    if not b:
        raise AssertionError(message)


def v2(n):
    n=abs(n)
    need(n != 0, 'nonzero valuation')
    return (n & -n).bit_length()-1


def forward(z, p, length):
    H=[(z,1,0,0)]
    for t in range(length):
        y,a,e,o=H[-1]
        H.append((p*y//2,p*a,p*e,o+1) if y%2==0 else
                 ((y+1)//2,a,e+(1<<t),o))
        need((1<<(t+1))*H[-1][0]==H[-1][1]*z+H[-1][2], 'prefix identity')
    return H


def inverse(y,p,length):
    # Every predecessor has a unique length-length itinerary, so it cannot
    # appear twice at the same generation of this deterministic tree.
    layer=[(y,0)]
    for _ in range(length):
        nxt=[]
        for v,m in layer:
            nxt.append((2*v-1,m))
            if v%p==0:
                nxt.append((2*(v//p),m+1))
        need(len({v for v,_ in nxt})==len(nxt), 'unique forward itinerary')
        layer=nxt
    return layer


def residue_checks():
    cases=0
    for L in range(2,10):
        for R in range(1,1<<L):
            for P in range(L):
                if (1<<P) < R*R:
                    continue
                A,B=divmod(1<<P,R)
                need(v2(A*R+B)==P, 'exact finite prefix valuation')
                X=Fraction(1<<P,A+B)
                need(Fraction(R,2)<=X<=R, 'qualified lower bound')
                cases+=1
    neg=[]
    for L in (4,8,16,32):
        R=(1<<L)-1
        P=L-1
        # For zeta=-1, v2(B-A)=P implies H>=2^P. The following
        # row attains that minimum, so the exact maximum X is one.
        A,B=0,1<<P
        need(v2(A*R+B)==P, 'negative integer finite prefix control')
        neg.append(dict(L=L,R=R,P=P,max_X=1))
    # A simple row destroys the stronger "every row is within factor 2"
    # reading even when a large-P maximum is available.
    return dict(qualified_lower_bound_cases=cases,negative_integer=neg,
                small_row=dict(z=704,A=1,B=1,P=v2(705),X=[1,2]))


def inverse_checks():
    data=[]
    for p,z in ((3,28),(3,704),(3,77032),(3,63728128),(5,22)):
        H=forward(z,p,20)
        for L in (4,8,12,16,20):
            y,_,_,O=H[L]
            leaves=inverse(y,p,L)
            count=Counter(m for _,m in leaves)
            need((z,O) in leaves, 'original integral prefix present')
            if p==5:
                need(all(v%3==1 for v,_ in leaves), 'quinary shifted lattice')
            minseed,minO=min(leaves)
            need(forward(minseed,p,L)[-1][0]==y, 'minimal preimage forward check')
            data.append(dict(p=p,z=z,L=L,endpoint=y,original_O=O,
                             leaves=len(leaves),counts=dict(count),minimum=minseed,
                             smaller=minseed<z,
                             Haar_total=Fraction(p+1,p)**L,
                             Haar_counts={m:Fraction(comb(L,m),p**m) for m in count}))
    return data


def climbing():
    # Exclude only the known cycle minimum 2. Eventual periodicity is not
    # imposed; otherwise ordinary convergent calibrations would be excluded.
    Lmax=120
    answer={}
    examined=0
    for z in range(4,2000001):
        y=z
        duration=0
        for t in range(1,Lmax+1):
            y=3*y//2 if y%2==0 else (y+1)//2
            if y<z:
                break
            duration=t
        for L in range(1,duration+1):
            answer.setdefault(L,z)
        examined=z
        if len(answer)==Lmax:
            break
    segments=[]
    for L,z in sorted(answer.items()):
        if segments and segments[-1]['z']==z:
            segments[-1]['through']=L
        else:
            segments.append(dict(from_L=L,through=L,z=z))
    return dict(examined_through=examined,segments=segments,
                unresolved_lengths=[L for L in range(1,Lmax+1) if L not in answer])


def two_place():
    # G(X,Y) for the expanding periodic word 110 is X^2Y^2/(1-X^3Y^2).
    # Both completions give the same rational value at (2,1/p), while
    # the induced two-adic seed is negative; positivity is the real gap.
    result=[]
    for p in (3,5):
        sigma=Fraction(4,p*p-8)
        z=-sigma
        y=z
        for bit in (1,1,0):
            # For odd-denominator rationals parity is numerator parity.
            need(int(y.numerator%2==0)==bit, 'rational periodic tape')
            y=p*y/2 if bit else (y+1)/2
        need(y==z, 'expanding affine fixed point')
        partial=Fraction(0)
        for j in range(1,25):
            partial+=Fraction(4*8**(j-1),p**(2*j))
            tail=sigma-partial
            need(tail==sigma*Fraction(8,p*p)**j, 'two-place geometric tail')
            need(v2(tail.numerator)-v2(tail.denominator)==2+3*j,
                 'exact two-adic tail precision')
        result.append(dict(p=p,sigma=sigma,seed=z,
                           real_ratio=Fraction(8,p*p),twoadic_tail_v2=2+3*24))
    return result


def run():
    result=dict(residues=residue_checks(),inverse=inverse_checks(),
                climbing=climbing(),two_place=two_place())
    return result
