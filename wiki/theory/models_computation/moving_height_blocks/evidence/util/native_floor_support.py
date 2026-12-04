"""Exponentially many native small-carry prefixes close to a block clock.

All sources are positive integers of one height for each m.  This is not a
claim that their actual first blocks, let alone sixteen blocks, are unpaid.
"""
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]/'output'/'construction'
import json

from .floor_windows import require
from .carry_support import native_block


def exact_word(word):
    A=C=0
    for a in word:
        C=3*C+(1<<A)
        A+=a
    T=len(word)
    modulus=1<<(A+1)
    least=((1<<A)-C)*pow(3**T,-1,modulus)%modulus
    x=least+modulus
    require(x.bit_length()==A+2,'common source height')
    n=x
    minimum=x
    for a in word:
        v=3*n+1
        actual=(v&-v).bit_length()-1
        require(a==actual,'entire prescribed word is native')
        n=v>>a
        minimum=min(minimum,n)
    require(n<<A == 3**T*x+C,'one actual integer/full carry')
    require(minimum==x,'native R=1 prefix')
    require(0<C<2*3**T,'constant carry bound')
    return dict(x=x,z=n,T=T,A=A,C=C,minimum=minimum)


def main():
    rows=[]
    for m in (2,4,6,8,10,12,14,16):
        b=m//2
        carries=set()
        sources=set()
        kept=descended=unit=0
        qmax=Fraction(0)
        max_defect=0
        example=None
        for locations in combinations(range(m),b):
            pos=set(locations)
            word=[1]*m+[2 if i in pos else 1 for i in range(m)]
            r=exact_word(word)
            require(r['A']==2*m+b,'fixed total counts')
            require(r['x'].bit_length()-r['A']==2,'exactly two clock bits remain')
            require(r['C'] not in carries,'carries are distinct at fixed counts')
            require(r['x'] not in sources,'sources are distinct')
            carries.add(r['C'])
            sources.add(r['x'])
            qmax=max(qmax,Fraction(r['C'],3**r['T']))
            block=native_block(r['x'])
            kept+=block['z']>=r['x']
            descended+=block['z']<r['x']
            unit+=min(block['minimum'],block['z'])>=r['x']
            max_defect=max(max_defect,block['a']-block['t'])
            if example is None:
                example=dict(source=r['x'],prefix_endpoint=r['z'],
                             carry=r['C'],word=word,
                             block_endpoint=block['z'],
                             block_word=block['word'])
        require(len(carries)==comb(m,b),'full binomial family enumerated')
        if m==16:
            require((kept,descended,unit)==(12866,4,12866),'complete height-41 block counts')
        rows.append(dict(m=m,b=b,T=2*m,A=2*m+b,h=2*m+b+1,
                         source_count=len(sources),q_max=[qmax.numerator,qmax.denominator],
                         actual_first_block_unpaid=kept,
                         actual_first_block_paid=descended,
                         actual_first_block_unit_floor=unit,
                         actual_first_block_max_defect=max_defect,
                         first_example=example))
        print('native family m',m,'h',rows[-1]['h'],'sources',len(sources),
              'first block unpaid',kept,'paid',descended,
              'unit floor',unit,flush=True)
    # The all-twos suffix gives the simpler one-parameter closed formula.
    simple=[]
    for s in range(1,257):
        r=exact_word([1]*s+[2]*s)
        u=pow(3**s,-1,1<<(2*s))
        x=(1<<(s+1))*u-1+(1<<(3*s+1))
        require(r['x']==x,'closed native source formula')
        C=3**(2*s)-2*(2**s)*(3**s)+2**(3*s)
        require(r['C']==C,'closed native carry formula')
        simple.append(dict(s=s,h=r['x'].bit_length()-1,b=s,T=2*s,A=3*s))
    result=dict(binomial_families=rows,closed_family_checks=simple)
    (OUT/'native_floor_support.json').write_text(json.dumps(result,indent=2)+'\n')
