"""Exact small-block remainder for the unit-offset affine certificate family.

The unbounded reduction uses the written small-block height argument in
L1060 and its explicit L328/Rhin qualification.  This independently
reconstructs the 132 oriented two-block remainder words, without reading
that claim's code or cached output.
"""

from fractions import Fraction
from itertools import product
from pathlib import Path
import json

from transfer import rotations,require,stripped
from anchors import search


def controls():
    cases=[(3,1,[2],1),(3,1,[1],-1),(3,1,[1,2],-5),
           (3,1,[1,1,1,2,1,1,4],-17),(3,-1,[1,2],5),
           (3,-1,[1,1,1,2,1,1,4],17),
           (5,1,[1,1,5],13),(5,1,[1,3,3],17)]
    rows=[]
    for multiplier,offset,word,start in cases:
        d,rs=rotations(word,multiplier,offset)
        xs=[Fraction(r,d) for r in rs]
        require(xs[0]==start and all(x.denominator==1 for x in xs),
                'exact integral control orbit')
        tested=zeros=0
        for x,y,a,b,epsilon,eta in product(xs,xs,range(-4,5),range(-4,5),(-1,1),(-1,1)):
            weight=Fraction(2)**a*Fraction(3)**b
            z=x-epsilon*weight*y+eta
            if not z:
                zeros+=1
                continue
            h=Fraction(stripped(z.numerator),stripped(z.denominator))
            require(h>=1,'unit-offset family preserves every integral control')
            tested+=1
        rows.append({'multiplier':multiplier,'offset':offset,'start':start,
                     'nonzero_tests':tested,'excluded_zero_expressions':zeros})
    return rows


def main():
    rows=[];counts={1:0,2:0};exceptions=[]
    for m,cutoff in [(1,100),(2,320)]:
        for k in range(1,cutoff):
            b=(3**k).bit_length()
            for a in range(b,b+m):
                d=2**a-3**k
                if m==1 and not d*2**k<2**a:continue
                if m==2 and not d**13*2**(5*k)<2**(13*(a+1)):continue
                shapes=[[(k,a-k)]] if m==1 else [
                    [(j,l),(k-j,a-k-l)] for j in range(1,k) for l in range(1,a-k)]
                for blocks in shapes:
                    counts[m]+=1
                    word=[];starts=[]
                    for odd,even in blocks:
                        starts.append(len(word))
                        word += [1]*(odd-1)+[even+1]
                    dd,rs=rotations(word)
                    require(dd==d,'full-conductor reconstruction')
                    if all(e==2 for e in word):
                        rows.append({'blocks':blocks,'trivial':True});continue
                    coordinates=[Fraction(r,d) for r in rs]
                    quotients=[]
                    for s,(odd,even) in zip(starts,blocks):
                        n,rem=divmod(rs[s]+d,2**odd)
                        require(rem==0 and n%2==1,'odd integral quotient numerator')
                        quotients.append(Fraction(n,d))
                    if min(coordinates)<1:
                        i=min(range(len(rs)),key=lambda j:rs[j])
                        witness={'state':i,'norm':str(Fraction(stripped(rs[i]),d))}
                    elif min(quotients)<1:
                        j=min(range(len(quotients)),key=lambda t:quotients[t])
                        witness={'anchor':[starts[j],1],
                                 'norm':str(Fraction(stripped(rs[starts[j]]+d),d))}
                    else:
                        witness=search(rs,d)
                        require(witness is not None,'affine certificate on every exceptional word')
                        exceptions.append({'blocks':blocks,'witness':witness})
                    require(Fraction(witness['norm'])<1,'strict exact certificate')
                    rows.append({'blocks':blocks,'witness':witness})
    require(counts=={1:1,2:132},'complete filtered remainder counts')
    require(len(exceptions)==10,'five exceptions and both block orientations')
    # Algebraic tail comparisons, independent of approximate logarithms.
    require(2**1000>1080**10*100**133 and 2**10*100**133>101**133,
            'one-block tail and monotone propagation')
    require(2**16000>2160**130*320**1729 and 2**50*320**1729>321**1729,
            'two-block tail and monotone propagation')
    control_rows=controls()
    result={'counts':counts,'exceptions':exceptions,'rows':rows,'controls':control_rows,
            'standing':'Author exact remainder. Unbounded coverage uses the explicit L328/Rhin source premise.'}
    print(json.dumps({'counts':counts,'exceptions':exceptions,'controls':control_rows,
                      'passed':True},indent=2))


if __name__=='__main__':
    main()
