"""Nonzero-offset repair of h=1 and its exact fixed-packet cutoff."""
from pathlib import Path
import importlib.util
from fractions import Fraction as Q
import json

P=Path(__file__).with_name('terminal_complement.py')
spec=importlib.util.spec_from_file_location('terminal',P)
T=importlib.util.module_from_spec(spec)
spec.loader.exec_module(T)
C=T.C
E=T.E


def literal(x, word):
    for c in word:
        C.require(c==('o' if x%2 else 'u' if x%4==0 else 'p'),'literal forward guard')
        x=(3*x+1)//2 if c=='o' else 3*x//4 if c=='u' else (x-2)//4
    return x


def inverse(x, word):
    for c in word:
        if c=='U':
            C.require(x%3==0,'U guard')
            y=4*x//3
        elif c=='V':
            C.require(x%3==2,'V guard')
            y=(2*x-1)//3
        else:
            y=4*x+2
        C.require(y>=0,'actual nonnegative inverse endpoint')
        x=y
    return x


def affine(word):
    m,c=Q(1),Q(0)
    maps={'o':(Q(3,2),Q(1,2)), 'u':(Q(3,4),Q(0)), 'p':(Q(1,4),Q(-1,2)),
          'P':(Q(4),Q(2)), 'U':(Q(4,3),Q(0)), 'V':(Q(2,3),Q(-1,3))}
    for s in word:
        mm,cc=maps[s]
        m,c=mm*m,mm*c+cc
    return m,c


def main():
    main=T.complete(80)
    mate=T.complete(8)
    mate_by_state={r[0]:r for r in mate['rows']}
    one=next(r for r in main['rows'] if r[0] in mate_by_state)
    other=mate_by_state[one[0]]
    g=one[4]
    alt=other[4]
    G=''.join({'o':'V','u':'U','p':'P'}[c] for c in alt[::-1])+'VV'+'PV'
    f='ou'+'o'*4+g
    meeting=literal(13,f)
    owner=inverse(meeting,G)
    C.require(owner==9 and owner<13,'h=1 original capture')
    C.require(literal(9,''.join({'U':'u','V':'o','P':'p'}[c] for c in G[::-1]))==meeting,
              'common future')
    aF,bF=C.counts(f)
    aG,bG=C.counts(G)
    slope,offset=affine(f+G)
    C.require(slope==Q(3**35,2**56) and slope<1,'contracting affine lift')
    for k in (0,1,2,17,1000000):
        n=13+2**bF*k
        m=9+2**bG*3**(aF-aG)*k
        C.require(inverse(literal(n,f),G)==m and 0<=m<n,'entire lifted certificate')
    boundary_slope,boundary_offset=affine('o'*4+g+G)
    D=boundary_offset+3-3*boundary_slope
    C.require(boundary_slope==Q(3**33,2**53),'boundary slope')
    C.require(D==Q(6*(2**54-3**34),2**53) and D>0,'nonzero retained offset')
    num=D.numerator
    v3=0
    while num%3==0:
        v3+=1
        num//=3
    C.require(v3==1,'exhausted even ternary reserve')
    cutoff=next(r for r in range(30) if boundary_slope*Q(9,8)**r>=1)
    C.require(cutoff==5,'fixed-packet cutoff')
    print(json.dumps(dict(original=13,owner=9,meeting=meeting,forward=f,inverse=G,
                         main_tail=g,companion_tail=alt,
                         main_tail_counts=one[1:3],companion_tail_counts=other[1:3],
                         forward_counts=[aF,bF],inverse_counts=[aG,bG],
                         lifted_original=f'13 + 2^{bF} k',
                         lifted_owner=f'9 + 2^{bG} 3^{aF-aG} k',
                         slope=str(slope),offset=str(offset),boundary_slope=str(boundary_slope),
                         shifted_boundary_offset=str(D),new_ternary_valuation=v3,
                         impossible_fixed_suffix_packet_count=cutoff),indent=2))


if __name__=='__main__':
    main()
