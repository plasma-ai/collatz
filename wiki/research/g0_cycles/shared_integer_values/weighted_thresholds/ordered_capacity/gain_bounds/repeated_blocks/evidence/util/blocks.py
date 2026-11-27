"""Compressed block schedule and outward exact affine enclosures.

The fixed input is read by the certificate; no search is rerun. The power
bounding helper is imported by repository-relative path from L10323.
"""
from fractions import Fraction as Q
import importlib.util
import json
from pathlib import Path
from .common import ROOT, affine, need

ASSETS=Path(__file__).resolve().parents[1]/'assets'
PATH=ROOT/'wiki/theory/g0_cycles/L10323_literal_window_cost/evidence/util/certificate.py'
spec=importlib.util.spec_from_file_location('lwcert',PATH)
cert=importlib.util.module_from_spec(spec)
spec.loader.exec_module(cert)


def squarefree(length):
    s='0'
    morph={'0':'012','1':'02','2':'1'}
    while len(s)<length:
        s=''.join(morph[x] for x in s)
    return [int(x) for x in s[:length-1]]+[3]


def requirements(blocks,depth):
    need(all(w[:depth]==blocks[0][:depth] for w in blocks),'common initial context')
    result=[]
    for w in blocks:
        ext=w+blocks[0][:depth]
        gain,add=Q(1),Q(0)
        bound=Q(0)
        arg=None
        for i,e in enumerate(w):
            r=cert.least(ext[i:i+depth])
            v=(r-add)/gain
            if v>bound:
                bound,arg=v,i
            gain*=Q(3,1 << e)
            add=(3*add+1)/(1 << e)
        result.append((bound,arg))
    return result


def certify_blocks(blocks,depth,J,h,req):
    L=len(blocks[0]); E0=sum(blocks[0]); grid=1 << 176
    A=3**L
    Ns=[affine(w)[2] for w in blocks]
    Es=[sum(w) for w in blocks]
    rho_lo,rho_hi=cert.normalized_power_bounds(Q(A,1 << E0),J,h,grid)
    if not 0<rho_lo<=rho_hi<1:
        return None
    Hlo=Q(J*L,3)/(1-rho_lo)
    Hhi=Q(J*L,3)/(1-rho_hi)
    if not (2**(depth-2)<Hlo<=Hhi<=2**(depth-1)):
        return None
    letters=squarefree(J)
    types=[2*letters[i]+((i+1)*h//J-i*h//J) for i in range(J)]
    need(all(0<=s<8 for s in types),'mechanical binary bits')
    req_grid=[cert.ceilq(x[0]*grid) for x in req]
    def walk(lo,hi,checks=False):
        min_dip,max_dip=lo,hi
        margin=None
        for typ in types:
            if checks:
                v=lo-req_grid[typ]
                margin=v if margin is None else min(margin,v)
            lo=(A*lo+Ns[typ]*grid) >> Es[typ]
            hi=(A*hi+Ns[typ]*grid+(1 << Es[typ])-1) >> Es[typ]
            min_dip=min(min_dip,lo)
            max_dip=max(max_dip,hi)
        return lo,hi,min_dip,max_dip,margin
    test=1600000000
    lo,hi,*_=walk(test*grid,test*grid)
    rs=(Q(lo,grid)-test,Q(hi,grid)-test)
    ds=(1-rho_hi,1-rho_lo)
    shifts=[r/d for r in rs for d in ds]
    fixlo,fixhi=test+min(shifts),test+max(shifts)
    _,_,diplo,diphi,margin=walk(cert.floorq(fixlo*grid),cert.ceilq(fixhi*grid),True)
    return dict(L=L,J=J,h=h,depth=depth,H=[Hlo,Hhi],rho=[rho_lo,rho_hi],
                fixed=[fixlo,fixhi],dips=[Q(diplo,grid),Q(diphi,grid)],margin=Q(margin,grid))
