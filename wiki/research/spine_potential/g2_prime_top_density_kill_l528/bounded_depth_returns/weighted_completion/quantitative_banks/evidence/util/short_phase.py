"""First test of subcritical refinement in the phase occupancy bridge.

Clock and floor cells, all parity data, and the exhaustive Walsh bounds are
exact.  Integer dyadic lower weights and one global rational error allowance
certify every character simultaneously.  Floating logarithms are display only.
"""

import json
import math
from fractions import Fraction
from pathlib import Path
from refinement_law import walsh, need


def code(x,M,H,hcount=4,positions=None):
    vs=[0]*hcount
    for bit,s in enumerate(range(M+1) if positions is None else positions):
        a=0
        while 3**a*x < 2**s:
            a+=1
        for j in range(hcount):
            y=H*3**(a+j)*x/2**s
            vs[j] |= ((y.numerator//y.denominator)&1)<<bit
    return [vs[j]^vs[j+1] for j in range(hcount-1)]


def cells(M,H,positions=None):
    boundaries={Fraction(1),Fraction(3)}
    for s in range(M+1) if positions is None else positions:
        k=0
        while 3**k<2**s:
            k+=1
        pieces=[]
        cut=Fraction(2**s,3**max(0,k-1))
        if 1<cut<3:
            boundaries.add(cut)
            pieces=[(Fraction(1),cut,k),(cut,Fraction(3),k-1)]
        else:
            pieces=[(Fraction(1),Fraction(3),k)]
        for lo,hi,a in pieces:
            for j in range(4):
                f=H*Fraction(3**(a+j),2**s)
                l,r=f*lo,f*hi
                for z in range(l.numerator//l.denominator+1,
                               (r.numerator+r.denominator-1)//r.denominator):
                    x=Fraction(z)/f
                    if lo<x<hi:
                        boundaries.add(x)
    bs=sorted(boundaries)
    return [(a,b,code((a+b)/2,M,H,positions=positions)) for a,b in zip(bs,bs[1:])]


def cert_lower(intervals):
    # ln 3 < 11/10 follows from the atanh series and its geometric tail.
    k=8
    l3=sum((Fraction(2, (2*j+1)*2**(2*j+1)) for j in range(k)),Fraction(0))
    tail=Fraction(2,(2*k+1)*2**(2*k+1))*Fraction(4,3)
    need(l3+tail<Fraction(11,10),'certified logarithm upper bound')
    scale=2**40; total=0
    for a,b in intervals:
        r=(b-a)/(b+a)
        low=sum((2*r**(2*j+1)/ (2*j+1) for j in range(k)),Fraction(0))
        total+=(low.numerator*scale)//low.denominator
    return Fraction(10*total,11*scale)


def cert_upper(intervals):
    l3=sum((Fraction(2,(2*j+1)*2**(2*j+1)) for j in range(8)),Fraction(0))
    scale=2**40;total=0
    for a,b in intervals:
        z=(b-a)/(b+a)
        up=(2*z+2*z**3/(3*(1-z*z)))/l3
        total+=(up.numerator*scale+up.denominator-1)//up.denominator
    return Fraction(total,scale)


def test(M,h,R=Fraction(1)):
    H=R*3**h
    cc=cells(M,H)
    n=2**(M+1)
    ds=[[0]*n for _ in range(8)]
    k=8;scale=2**40
    l3=sum((Fraction(2,(2*j+1)*2**(2*j+1)) for j in range(k)),Fraction(0))
    u3=l3+Fraction(2,(2*k+1)*2**(2*k+1))*Fraction(4,3)
    uncertainty=0
    for a,b,vs in cc:
        z=(b-a)/(b+a)
        low=2*z/u3
        high=(2*z+2*z**3/(3*(1-z*z)))/l3
        weight=(low.numerator*scale)//low.denominator
        high_weight=(high.numerator*scale+high.denominator-1)//high.denominator
        uncertainty+=high_weight-weight
        for mask in range(8):
            v=0
            for j in range(3):
                if mask>>j & 1:
                    v^=vs[j]
            ds[mask][v]+=weight
    ws=list(map(walsh,ds))
    masses=[]
    for v in range(1,n):
        total=sum(w[v] for w in ws)
        need(total%8==0,'exact Walsh subset weight')
        masses.append(total//8)
    v=1+max(range(n-1),key=masses.__getitem__)
    maxlower=masses[v-1]
    certified_upper=Fraction(maxlower+uncertainty,scale)
    intervals=[]
    for a,b,vs in cc:
        if all((v&w).bit_count()%2==0 for w in vs):
            if intervals and intervals[-1][1]==a:
                intervals[-1]=(intervals[-1][0],b)
            else:
                intervals.append((a,b))
    best=sum(math.log(float(b/a))/math.log(3) for a,b in intervals)
    lower=cert_lower(intervals)
    need(float(lower)<=best+1e-10,'rational lower bound below numerical mass')
    need(Fraction(maxlower,scale)<=certified_upper,'complete character upper bound')
    return dict(M=M,h=h,R=str(R),H=str(H),cells=len(cc),characters=n-1,
                numerical_maximum_zero_mass=best,lambda_mask=v,
                certified_all_character_upper=str(certified_upper),
                certified_all_below_two_fifths=certified_upper<Fraction(2,5),
                certified_lower_mass=str(lower),
                certified_above_two_fifths=lower>Fraction(2,5),
                interval_count=len(intervals),
                bad_intervals=[[str(a),str(b)] for a,b in intervals])


def sparse_pair(M,h):
    cc=cells(M,3**h,positions=(0,M))
    intervals=[];mass=0.0
    for a,b,vs in cc:
        if all(w.bit_count()%2==0 for w in vs):
            mass+=math.log(float(b/a))/math.log(3)
            if intervals and intervals[-1][1]==a:
                intervals[-1]=(intervals[-1][0],b)
            else:
                intervals.append((a,b))
    low=cert_lower(intervals)
    up=cert_upper(intervals)
    return dict(M=M,h=h,H=3**h,selected_rows=[0,M],cells=len(cc),
                numerical_zero_mass=mass,certified_lower_mass=str(low),
                certified_upper_mass=str(up),
                certified_below_two_fifths=up<Fraction(2,5),
                certified_above_two_fifths=low>Fraction(2,5),
                bad_intervals=[[str(a),str(b)] for a,b in intervals])



def run():
    rows=[]
    for M in (4,8,12,16):
        hh=0
        while 3**hh < M:
            hh+=1
        for h in sorted({0,hh,hh+1}):
            r=test(M,h);rows.append(r)
    for M,h,R in ((8,0,Fraction(3,2)),(12,3,Fraction(3,2)),(8,0,Fraction(28))):
        r=test(M,h,R);rows.append(r)
    sparse=[]
    for M,h in ((19,0),(84,0),(84,4),(84,5),(485,0),(485,6)):
        r=sparse_pair(M,h);sparse.append(r)
    return dict(exhaustive=rows, sparse=sparse)
