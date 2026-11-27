"""Focused exact checks for literal-anchor transport and its counterwords.

Infinite all-weight absence is proved and checked separately. This driver
reconstructs the fixed words, directly checks their rotation numerators,
checks complete unweighted normalized minima, and certifies the surviving
four-sum branch without reading any discovery output.
"""

from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
import json

from transfer import (WORD_PATH,rotations,stripped,require,
    local_residue,signature_transfer,envelope,upper_table)
from anchors import anchors,SWAPS


def norm(z):
    z=Fraction(z)
    return Fraction(stripped(z.numerator),stripped(z.denominator))


def direct_rotations(word):
    out=[];k=len(word)
    for i in range(k):
        total=0;power=1
        for j in range(k):
            total+=3**(k-1-j)*power
            power*=2**word[(i+j)%k]
        out.append(total)
    return out


def exact_anchor_data(word):
    d,rs=rotations(word)
    require(rs==direct_rotations(word),'independent defining sums for all rotations')
    require(len(word)==306 and sum(word)==485 and gcd(len(word),sum(word))==1,
            'primitive positive common cell')
    require(d<min(rs),'all original states exceed one')
    table={}
    for i,eta in product(range(len(word)),(-1,1)):
        n=rs[i]+eta*d;c=stripped(n);s=n//c
        require(c>0 and s>0 and stripped(s)==1,'positive normalized anchor and smooth factor')
        table[i,eta]=c,s
    for i,eta,eta_next in product(range(len(word)),(-1,1),(-1,1)):
        j=(i+1)%len(word);c,s=table[i,eta];cn,sn=table[j,eta_next]
        boundary=1+2**word[i]*eta_next-3*eta
        require(2**word[i]*sn*cn==3*s*c+d*boundary,
                'full normalized-core transport retains literal boundary')
    cores=anchors(rs,d)
    minimum=min(stripped(c-epsilon*r) for c,_,_,_ in cores
                for r,epsilon in product(rs,(-1,1)) if c-epsilon*r)
    require(minimum>=d,'normalization alone does not force a cross-pair')
    return d,rs,cores,minimum


def homogeneous_table():
    actual=[]
    for e,eta,eta_next in product(range(1,101),(-1,1),(-1,1)):
        v=1+2**e*eta_next-3*eta
        if v and stripped(v)==1:
            actual.append((e,eta,eta_next,v))
    expected=[(1,-1,-1,2),(1,-1,1,6),(1,1,-1,-4),
              (2,-1,1,8),(2,1,-1,-6),(2,1,1,2),
              (3,-1,-1,-4),(3,-1,1,12),(3,1,1,6),
              (4,-1,-1,-12),(4,1,-1,-18),(5,-1,1,36)]
    require(actual==expected,'complete displayed table through 100; unbounded exclusion is written proof')
    # The finite directed transition test records the monotonicity used
    # in the unbounded periodic classification, not a bounded word census.
    require(all(not(v>0 and eta==1 and eta_next==-1) and
                not(v<0 and eta==-1 and eta_next==1)
                for e,eta,eta_next,v in actual),'offset sign cannot return after a flip')
    return actual


def controls():
    cases=[(3,1,[2],1),(3,1,[1],-1),(3,1,[1,2],-5),
           (3,1,[1,1,1,2,1,1,4],-17),(3,-1,[1,2],5),
           (3,-1,[1,1,1,2,1,1,4],17),
           (5,1,[1,1,5],13),(5,1,[1,3,3],17)]
    for p,offset,word,start in cases:
        d,rs=rotations(word,p,offset);xs=[Fraction(r,d) for r in rs]
        require(xs[0]==start,'control phase')
        for i,j,eta,eta_next,v in product(range(len(word)),range(len(word)),
                                        (-1,1),(-1,1),(Fraction(8),Fraction(-4),Fraction(12,9))):
            r=xs[i]-v*xs[j]+eta
            vn=v*Fraction(2)**(word[j]-word[i])
            rn=xs[(i+1)%len(word)]-vn*xs[(j+1)%len(word)]+eta_next
            b=offset*(1-v)+2**word[i]*eta_next-p*eta
            require(2**word[i]*rn==p*r+b,'general offset/multiplier transport preserves controls')
            require(not r or norm(r)>=1,'no forbidden norm on an integer control')
    return len(cases)


def main():
    base=json.loads(WORD_PATH.read_text());rows=[]
    for swaps in (SWAPS[:-1],SWAPS):
        word=base.copy()
        for i,j in swaps:word[i],word[j]=word[j],word[i]
        d,rs,cores,minimum=exact_anchor_data(word)
        row={'swaps':swaps,'normalized_unweighted_minimum':str(Fraction(minimum,d)),
             'anchor_cores':len(cores),'e6_positions':[i for i,e in enumerate(word) if e==6]}
        if swaps==SWAPS[:-1]:
            z=Fraction(rs[183],d)-Fraction(8192,81)*Fraction(rs[170],d)-1
            require(z and norm(z)<1,'four-swap word has a rescaled affine repair')
            row['rescaled_affine']={'indices':[183,170],'weight':'8192/81',
                                   'constant':-1,'norm':str(norm(z))}
        else:
            ids=[151,159,169,170];m=41472;a,b=9,4
            total=sum(rs[i] for i in ids)
            require(m==2**a*3**b and total%m==0 and 0<total<m*d,
                    'surviving exact four-sum at the stated modulus')
            residues=[local_residue(word,i,a,b)[0] for i in range(len(word))]
            require(residues==[r*pow(d,-1,m)%m for r in rs],'independent local CRT residues')
            signature_transfer(word,d,rs,a,b)
            _,upper,_,_=envelope(word)
            matches=upper_table(residues,upper,m)
            require(bool(matches),'global height envelope finds a four-sum without supplied indices')
            best=min((value,indices) for indices,value in matches.items())
            row['four_sum']={'indices':ids,'M':m,'sum_over_M':str(Fraction(total,m*d)),
                             'full_smooth_part':total//stripped(total),'norm':str(Fraction(stripped(total),d)),
                             'upper_envelope':str(best[0]),'envelope_indices':best[1]}
        rows.append(row)
    result={'rows':rows,'homogeneous_table':homogeneous_table(),'integer_controls':controls(),
            'standing':'Author exact checks. All-weight absence uses the separate source-qualified proof.'}
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
