"""Exact checker for a restricted affine continuation simulation.

A mode is x=a*y+b for all ordinary y>=lower in one residue class.
It proves 0<x<=y, so it preserves every unchanged price. Transitions
cover every native right branch, give a fixed finite left response,
and return to a mode. All universal checks reduce to affine identities
and complete finite congruence classes, not a sample of y.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import gcd, lcm


def need(c, msg):
    if not c:
        raise ValueError(msg)


def first(r, d, lower):
    return r + max(0, (lower-r+d-1)//d)*d


def affine(word, mult=3, offset=1):
    a,b=Q(1),Q(0)
    for e in word:
        if e=='E': a,b=2*a,2*b
        elif e=='O': a,b=2*a/mult,(2*b-offset)/mult
        else: raise ValueError('unknown letter')
    return a,b


@dataclass(frozen=True)
class Mode:
    a: Q
    b: Q
    d: int=1
    r: int=0
    lower: int=1


@dataclass(frozen=True)
class Edge:
    src: int
    right: str
    d: int
    r: int
    left: str
    dst: int


def on_progression(a,b,r,d,lower):
    y=first(r,d,lower)
    val=a*y+b
    need(val.denominator==1 and (a*d).denominator==1,
         'not integral on the full progression')
    return int(val),a*d,y


def native_word(a,b,r,d,lower,word,mult=3,offset=1):
    z,step,y=on_progression(a,b,r,d,lower)
    need(z>0 and a>0,'positive initial domain')
    for e in word:
        if e=='E': a,b=2*a,2*b
        else:
            need(e=='O','unknown response')
            z,step,y=on_progression(a,b,r,d,lower)
            need((2*z-offset)%mult==0 and (2*step)%mult==0,
                 'response O is not native on its entire domain')
            a,b=2*a/mult,(2*b-offset)/mult
        z,step,y=on_progression(a,b,r,d,lower)
        need(z>0,'positive response prefix')
    return a,b


def verify(modes,edges,mult=3,offset=1):
    checks=0
    for j,m in enumerate(modes):
        need(m.d>0 and 0<=m.r<m.d and m.lower>=1,'mode domain')
        x,step,y=on_progression(m.a,m.b,m.r,m.d,m.lower)
        need(0<m.a<=1 and 0<x<=y,'mode does not prove terminal price')
        checks+=1
        for e in 'EO':
            chosen=[z for z in edges if z.src==j and z.right==e]
            period=lcm(m.d,mult,*(z.d for z in chosen))
            need(period<=1000000,'checker needs explicit larger-period proof')
            for r in range(m.r,period,m.d):
                if e=='O' and (2*r-offset)%mult: continue
                need(any(r%z.d==z.r for z in chosen),'uncovered native right branch')
            for z in chosen:
                need(z.d%m.d==0 and z.r%m.d==m.r and 0<=z.r<z.d,
                     'transition escapes source mode')
                if e=='O':
                    need(z.d%mult==0 and (2*z.r-offset)%mult==0,
                         'right O domain not native')
                aa,bb=native_word(m.a,m.b,z.r,z.d,m.lower,z.left,mult,offset)
                ra,rb=affine(e,mult,offset)
                t=modes[z.dst]
                need(aa==t.a*ra and bb==t.a*rb+t.b,
                     'response fails affine return identity')
                yy,dy,_=on_progression(ra,rb,z.r,z.d,m.lower)
                need(yy>=t.lower and yy%t.d==t.r and dy%t.d==0,
                     'response fails entire target domain')
                checks+=1
    return checks


def replay(x,word,mult=3,offset=1):
    for e in word:
        if e=='E': x*=2
        else:
            need((2*x-offset)%mult==0,'literal inverse guard')
            x=(2*x-offset)//mult
            need(x>0,'literal positive state')
    return x
