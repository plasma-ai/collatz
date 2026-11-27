"""Focused arithmetic tests of the smoothed-window repair and its controls.

Uses exact finite profiles only, plus unchanged ordinary integer trajectories.
No source census or infinite-horizon numerical inference.
"""
from __future__ import annotations

from fractions import Fraction as Q
import numpy as np
from .four_weight import step, windows, totals



def certificate(hh, n):
    rows = []
    for height, j, numerator, radius in windows(n):
        v, vx, _, _ = totals(hh, np.zeros(len(hh), dtype=np.int64), radius)
        hn = numerator*v - 2**n*vx
        den = numerator*4**height
        rows.append(dict(h=height,R=radius,K=hn,D=den,passes=2*hn < den))
    return rows


def make_exact(n):
    hh=np.zeros(1,dtype=np.int16)
    zz=np.ones(1,dtype=np.int64)
    for k in range(1,n+1):
        hh,zz=step(hh,zz,3**(k-1),3**k)
    return hh,zz


def scalar_fakes():
    n=7;x=13;newheight=6
    hh,zz=make_exact(n)
    if int(hh[x])!=4:raise ValueError('literal smoothed witness height')
    hh[x]=newheight
    prior=certificate(hh,n)
    nxt,_=step(hh,zz,3**n,3**(n+1))
    child=certificate(nxt,n+1)
    if not all(r['passes'] for r in prior):raise ValueError('smoothed parent fails')
    bad=next(r for r in child if r['h']==7)
    if Q(bad['K'],bad['D'])!=Q(91940516,143327232):
        raise ValueError('smoothed counterexample ratio')
    if all(r['passes'] for r in child):raise ValueError('smoothed child passes')
    return dict(prior=prior,child=child)


def progressions():
    # Check the Bernoulli primitive, preserving the positive zero lift and
    # every rational cut, including cuts before the first atom.
    checked=0
    def b2(t):
        frac=t-(t.numerator//t.denominator)
        return frac*frac-frac+Q(1,6)
    for modulus in (1,3,9,27):
        for r in range(1,modulus+1):
            for numerator in range(0,4*modulus+3):
                R=Q(numerator,2)
                direct=sum((R-x for x in range(r,int(R)+1,modulus) if x<R),Q(0))
                formula=(R*R/(2*modulus)+R*(Q(1,2)-Q(r,modulus))
                         +Q(modulus,2)*(b2(Q(r,modulus))-b2((R-r)/modulus)))
                if direct != formula:
                    raise AssertionError((modulus,r,R,direct,formula))
                checked+=1
    return checked


def controls_and_sources():
    samples=[]
    for a,c,m in ((3,1,27),(3,1,31),(3,-1,5),(5,1,7)):
        x=m;o=0;first=None;max_ratio=Q(0)
        for n in range(1,401):
            if x%2:
                x=(a*x+c)//2;o+=1
            else:
                x//=2
            p=a**o
            j=max(0,p.bit_length()-n)
            theta=Q(x*2**n,p)
            if theta<=0:
                raise AssertionError('positive source left its map')
            max_ratio=max(max_ratio,Q(j,2)/theta)
            if j>0 and 2*theta<j and first is None:
                first=dict(n=n,o=o,x=x,j=j,theta=str(theta))
            if (a,c)==(3,1) and n in (22,55,100,400):
                samples.append(dict(a=a,c=c,m=m,n=n,o=o,x=x,j=j,theta=str(theta),
                                    half_bit=2*theta>=j))
            if (a,c)==(3,1) and 2*theta<j:
                raise AssertionError('literal half-bit counterexample')
        samples.append(dict(a=a,c=c,m=m,first_half_bit_failure=first,
                            max_half_bit_ratio=str(max_ratio)))
    moving=[]
    for horizon in (2,4,8,16,32,64,128):
        m=2**horizon-1
        x=m
        for _ in range(horizon):
            if x%2 != 1:
                raise AssertionError('moving word is not all odd')
            x=(3*x+1)//2
        theta=Q(x*2**horizon,3**horizon)
        if theta != 2**horizon-Q(2,3)**horizon:
            raise AssertionError('moving source phase lost')
        moving.append(dict(H=horizon,m=m,theta=str(theta)))
    return samples,moving
