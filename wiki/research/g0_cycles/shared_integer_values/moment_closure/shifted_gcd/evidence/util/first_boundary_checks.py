"""Exact author replay of retained cyclic-return mathematics.

Uses no discovery producer. This is not independent review.
"""

from .support import require
from .return_inputs import load_asset
from fractions import Fraction as F


def update(z,e):
    A,C=z
    return 3*A/2**e,(3*C+5*((2**(e-1)-1)//7))/2**e

def raw(P,Q):
    low=0 if P[0]<=Q[0] else 1
    lo,hi=(P,Q) if low==0 else (Q,P)
    ratio=hi[0]/lo[0];l=0
    while ratio>1:ratio/=8;l+=1
    require(ratio==1,'slope ratio')
    a=8**l*lo[1]-hi[1]
    require(a.denominator==1,'integer offset')
    a=int(a)
    if l==0 and a>0:a=-a;low=1-low
    return l,a,low

def canonical(l,a):
    h=0
    while l>=2 and (a-15)%64==0:l-=2;a=(a-15)//64;h+=1
    return l,a,h

def main():
    from .signed_return_checks import prefix
    residuals={tuple(z['root']):z['cylinders'] for z in load_asset('residual_pair_frontier.json')}
    count=0;earliest=None;largest=0
    for root in load_asset('first_boundary_entries.json.gz'):
        l,a=root['root']
        for rec in root['entries']:
            source=residuals[(l,a)][rec['cylinder']]
            require(rec['bits']>=source['bits'] and rec['residue']%2**source['bits']==source['residue'],
                    'first entrance refines its original common-input cylinder')
            require(len(rec['words'][0])==len(rec['words'][1])==rec['rows'], 'first entrance equal clock')
            for path,word in enumerate(rec['words']):
                prefix(l,a,rec['bits'],rec['residue'],path,word)
            P,Q=(F(1),F(0)),(F(8**l),F(-a))
            hit=None
            for k,(e,f) in enumerate(zip(*rec['words'])):
                ll,aa,lo=raw(P,Q);lc,ac,h=canonical(ll,aa)
                require(lc>=2,'no earlier low entrance')
                C=21*ac-5*(8**lc-1)
                require(C>0,'positive carry before the first low entrance')
                eh=(f if lo==0 else e)-6*h
                require(eh in (1,4),'canonical high exponent at most four')
                if k:
                    require(14*ac>=5*(8**lc-1),'above the strict crossing strip')
                P,Q=update(P,e),update(Q,f)
            ll,aa,_=raw(P,Q);lc,ac,_=canonical(ll,aa)
            require(lc<=1 and [lc,ac]==rec['target'],'exact first boundary target')
            count+=1;largest=max(largest,abs(ac))
    require(count==579,'complete retained first-entrance witness list')
    print('first low entrances replayed:',count,'largest recorded offset:',largest)
