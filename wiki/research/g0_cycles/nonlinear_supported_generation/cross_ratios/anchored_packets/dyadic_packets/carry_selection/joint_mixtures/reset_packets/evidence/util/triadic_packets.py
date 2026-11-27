"""Exact triadic-anchor template, uniform prefix guard, and concatenation tests."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
from arithmetic import carry, disc, orbit, need
from affine import pref

U = tuple(map(int, '1111312123'))
V = tuple(map(int, '1221131212'))
P, C, Q = 47, 23, 24


def h(x, k=1):
    return F(P*x+C*k, Q)


def affine_target(v):
    return [(p*F(P,Q), p*F(C,Q)+c) for p,c in pref(v)]


def template():
    need(len(U)==len(V) and sum(U)==sum(V), 'common clocks')
    need(Q*carry(V)==P*carry(U)+C*disc(U), 'functional conjugacy')
    ps=pref(U);tv=affine_target(V)
    hh=tuple(sum(ps[j][i] for j in (0,1,3))/3 for i in (0,1))
    need(hh==(F(P,Q),F(C,Q)), 'positive triadic anchor')
    guards=[]
    for i,(a,b) in enumerate(tv):
        da,db=ps[4][0]-a,ps[4][1]-b
        need(da>=0 and da+db>0, 'all-x>=1 source phase-four peak guard')
        peak_a,peak_b=tv[5][0]-a,tv[5][1]-b
        need(peak_a>=0 and peak_a+peak_b>=0, 'phase five is the complete target peak for x>=1')
        guards.append(dict(i=i,slope=str(da),offset=str(db),at1=str(da+db)))
    # The two affine maps have the same fixed point -1, so H commutes with T_1.
    need(C==P-Q, 'commutation with one-step exponent 1')
    # Ordinary exact open realization U followed by 111, with x=2 mod3.
    word=U+(1,1,1);A=sum(word);mod=2**(A+1)
    r=((2**A-carry(word))*pow(3**len(word),-1,mod))%mod
    x=r
    while x<17 or x%3!=2:x+=mod
    xs=[x]
    for a in word:
        y=3*xs[-1]+1
        need((y&-y).bit_length()-1==a, 'source exact valuation')
        xs.append(y>>a)
    z=h(x);need(z.denominator==1 and z.numerator%2, 'target integer anchor')
    zs=[int(z)]
    for a in V:
        y=3*zs[-1]+1
        need((y&-y).bit_length()-1==a, 'target exact valuation')
        zs.append(y>>a)
    need(F(zs[-1])==h(xs[len(U)]), 'shared boundary')
    need(max(zs)<xs[4], 'ordinary complete peak')
    return dict(U=U,V=V,clock=[len(U),sum(U)],C_U=carry(U),C_V=carry(V),D=disc(U),
                H=[P,C,Q],guards=guards,ordinary_window=dict(source=xs,target=zs,source_word=word))


def padded_test(pads):
    w=tuple(a for r in pads for a in (1,)*r+U)
    v=tuple(a for r in pads for a in (1,)*r+V)
    D=disc(w)
    if D<=0:return None
    xs=orbit(w);zs=orbit(v)
    need(h(xs[0])==zs[0], 'closed normalized initial identity')
    pos=0
    for r in pads:
        for i in range(r):
            need(zs[pos+i]==sum(xs[(pos+i+j)%len(w)] for j in (0,1,3))/3,
                 'padded-one convex boundary')
        j=pos+r
        need(zs[j]==sum(xs[(j+t)%len(w)] for t in (0,1,3))/3, 'tile positive boundary')
        if xs[j]>=1:
            need(all(zs[(j+i)%len(v)]<xs[(j+4)%len(w)] for i in range(len(V)+1)), 'tile uniform guard')
        pos+=r+len(U)
    if min(xs)>=1:need(max(zs)<max(xs), 'global maximum descent')
    return dict(pads=pads,l=len(w),A=sum(w),D=D,source_class=xs[0].denominator,
                target_class=zs[0].denominator,minimum=str(min(xs)),source_peak=str(max(xs)),
                target_peak=str(max(zs)),above17=min(xs)>=17,strict_max=max(zs)<max(xs))


def main():
    ans=template();tests=[]
    for n in (1,4,5,8,12):
        for r in (0,1,2,3):
            pads=(r,)+(0,)*(n-1)
            z=padded_test(pads)
            if z is not None:tests.append(z)
    for pads in ((1,0,0,0,1,0,0,0),(1,0,0,0,0,1,0,0,0,0),
                 (1,0,1,0,0,0,0,0),(2,0,0,0,1,0,0,0,0,0,0,0)):
        z=padded_test(pads)
        if z is not None:tests.append(z)
    ans['concatenations']=tests
    (Path(__file__).resolve().parents[1] / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(ans,indent=1))
    print(json.dumps(ans,indent=1))


if __name__=='__main__':main()
