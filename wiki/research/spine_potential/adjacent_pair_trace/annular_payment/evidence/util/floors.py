"""Exact diagnostics for the two-generation floor identity; no infinite conclusion."""
from fractions import Fraction
from collections import defaultdict


def val(x):
    if x==0: return None
    return (abs(x)&-abs(x)).bit_length()-1


def trace(x,h):
    ac=0
    for _ in range(h):
        odd=x&1
        ac+=odd
        x=(3*x+1)//2 if odd else x//2
    return x,ac


def count_residue(lo,length,root,modulus):
    return (lo+length-1-root)//modulus-(lo-1-root)//modulus


def cell(h,residue,lo,length):
    x0,A=trace(residue,h)
    y0,B=trace(residue+1,h)
    ax,ay=3**A,3**B
    bx,by=x0+1,y0+1
    d=A-B
    sep=val(ax*by-ay*bx)
    g=Fraction(0) if sep is None else Fraction(12,1<<sep)
    actual=Fraction(0)
    gamma=0
    for j in range(lo,lo+length):
        x,y=ax*j+x0,ay*j+y0
        original=residue+(1<<h)*j
        if trace(original,h)!=(x,A) or trace(original+1,h)!=(y,B):
            raise RuntimeError(('literal affine prefix',original,h))
        r=val(x+1)-val(y+1)
        actual+=2*d*r+2*r*r-g
        gamma+=d*((x&1)-(y&1))
    closed_gamma=d*((x0&1)-(y0&1))*(-1 if lo&1 else 1)*(length&1)
    if gamma!=closed_gamma: raise RuntimeError(('gamma',h,residue,lo,length))
    if sep is None:
        if actual!=0: raise RuntimeError(('coincident roots',h,residue))
        return actual,gamma,1
    maximum=max(ax*(lo+length-1)+bx,ay*(lo+length-1)+by)
    last=max(0,maximum.bit_length()-1-sep)
    expanded=Fraction(0)
    counts_checked=0
    for ell in range(1,last+1):
        modulus=1<<(sep+ell)
        rx=(-bx*pow(ax,-1,modulus))%modulus
        ry=(-by*pow(ay,-1,modulus))%modulus
        cx=count_residue(lo,length,rx,modulus)
        cy=count_residue(lo,length,ry,modulus)
        direct_x=sum((ax*j+bx)%modulus==0 for j in range(lo,lo+length))
        direct_y=sum((ay*j+by)%modulus==0 for j in range(lo,lo+length))
        if (cx,cy)!=(direct_x,direct_y): raise RuntimeError(('floor counts',h,residue,ell))
        ex=Fraction(cx)-Fraction(length,modulus)
        ey=Fraction(cy)-Fraction(length,modulus)
        expanded+=2*((d+2*ell-1)*ex+(-d+2*ell-1)*ey)
        counts_checked+=2
    expanded-=Fraction(4*length*(2*last+3),1<<(sep+last))
    if expanded!=actual: raise RuntimeError(('floor identity',h,residue,actual,expanded))
    return actual,gamma,counts_checked


def annulus(n,h):
    modulus=1<<h
    groups=defaultdict(list)
    for x in range(n,2*n):
        j,residue=divmod(x,modulus)
        groups[residue].append(j)
    error=Fraction(0)
    gamma=0
    checks=0
    for residue,js in groups.items():
        if js!=list(range(js[0],js[-1]+1)): raise RuntimeError('nonconsecutive cell')
        e,g,c=cell(h,residue,js[0],len(js))
        error+=e; gamma+=g; checks+=c
    if h<n.bit_length()-1 and gamma!=0: raise RuntimeError(('early gamma',n,h))
    return error/n,Fraction(gamma,n),checks
