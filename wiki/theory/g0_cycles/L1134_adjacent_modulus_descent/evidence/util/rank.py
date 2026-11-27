"""Exact six-modulus minima and the optimal one-coordinate barrier."""

from fractions import Fraction
from itertools import combinations_with_replacement
import json

from .transfer import (
    WORD_PATH, require, rotations, local_residue, envelope, tables,
    upper_table, signature_transfer, stripped, minimum_small,
)


def exact_table_minimum(rs,d,m):
    tab=tables(rs,d,m)
    n,ids=min((left[0]+tab[-r%m][0],
               tuple(sorted(left[1:]+tab[-r%m][1:])))
              for r,left in tab.items() if -r%m in tab)
    alternative=minimum_small(rs,d,m)
    require(alternative[0]==Fraction(n,m*d),
            'one-state and full pair tables give the same exact minimum')
    return n,ids,len(tab)


def integer_controls():
    cases=[(3,1,[2],1),(3,1,[1],-1),(3,1,[1,2],-5),
           (3,1,[1,1,1,2,1,1,4],-17),(3,-1,[1,2],5),
           (3,-1,[1,1,1,2,1,1,4],17),(5,1,[1,1,5],13),
           (5,1,[1,3,3],17)]
    out=[]
    for prime,offset,word,start in cases:
        d,rs=rotations(word,prime,offset)
        require(Fraction(rs[0],d)==start,'control has the stated starting point')
        require(all(r%d==0 for r in rs),'control consists of integers')
        # Every control lies entirely in one sign; absolute heights turn its
        # four-sum norm into the same positive-sum problem.
        hs=[abs(r//d) for r in rs]
        best=min(Fraction(stripped(sum(row),(2,prime)))
                 for row in combinations_with_replacement(hs,4))
        require(best>=1,'control has a minimum norm at least one')
        # A full smooth part attains the minimum on the modulus graph.  Hence
        # a local minimum >=1 really exists on each of these control inputs.
        out.append({'multiplier':prime,'offset':offset,'start':start,
                    'minimum_four_sum_norm':str(best)})
    return out


def verify():
    word=json.loads(WORD_PATH.read_text())
    word[155],word[147]=word[147],word[155]
    d,rs=rotations(word)
    require(len(set(rs))==len(rs),'primitive word by distinct states')
    require(d>0 and min(rs)>d and max(rs)<2**20*min(rs) and max(rs)<2**512,
            'source-specialization size hypotheses')
    lo,hi,z,c=envelope(word)
    require(all(l<=Fraction(r,d)<h for l,r,h in zip(lo,rs,hi)),
            'one global scale brackets all exact phases')
    cells=[(4,7),(3,7),(5,7),(4,6),(4,8),(3,8)]
    data={}
    for a,b in cells:
        m=2**a*3**b
        local=[local_residue(word,i,a,b)[0] for i in range(len(word))]
        inv=pow(d,-1,m)
        require(local==[r*inv%m for r in rs],
                'finite forward/backward windows supply every residue')
        n,ids,support=exact_table_minimum(rs,d,m)
        ratio=Fraction(n,m*d)
        require(sum(word[(i-1)%len(word)]%2 for i in ids)==2,
                'ternary cancellation has two predecessor parities of each kind')
        data[(a,b)]={'modulus':m,'ratio':ratio,'indices':ids,'sum_numerator':n,
                     'pair_support':support}
    origin=(4,7)
    expected = {
        (4,7): (101283186, (167,170,170,189), 11751),
        (3,7): (202566372, (167,170,170,189), 6818),
        (5,7): (202272807, (150,156,166,167), 18787),
        (4,6): (303849558, (167,170,170,189), 4863),
        (4,8): (167750924, (169,177,192,204), 23149),
        (3,8): (83950441, (156,156,171,191), 15518),
    }
    for cell, (lower, indices, support) in expected.items():
        require(Fraction(lower, 10**8) < data[cell]['ratio']
                < Fraction(lower+1, 10**8), 'displayed strict rational interval')
        require(data[cell]['indices'] == indices
                and data[cell]['pair_support'] == support,
                'displayed complete minimum and pair support')
    adjacent=[(3,7),(5,7),(4,6),(4,8)]
    require(data[origin]['ratio']>1,'the central modulus does not certify')
    require(all(data[v]['ratio']>data[origin]['ratio'] for v in adjacent),
            'all four adjacent moduli strictly increase the proposed rank')
    require(stripped(data[origin]['sum_numerator'])*data[origin]['modulus']
            ==data[origin]['sum_numerator'],
            'the old four-tuple has full smooth part equal to the central modulus')
    saddle=min(adjacent,key=lambda v:data[v]['ratio'])
    require(saddle==(4,8),'least possible first-step barrier is the ternary lift')
    destination=(3,8)
    require(data[destination]['ratio']<1,'one diagonal exchange restores a certificate')
    require(data[destination]['ratio']<data[saddle]['ratio'],
            'the explicit two-step path attains the first-step lower bound')
    m=data[destination]['modulus']
    residues=[local_residue(word,i,*destination)[0] for i in range(len(word))]
    matches=upper_table(residues,hi,m)
    require(bool(matches),'global height envelope certifies without selected phases')
    lifted=signature_transfer(word,d,rs,4,7)
    serial=[]
    for cell,row in data.items():
        serial.append({'cell':cell,'modulus':row['modulus'],
                       'ratio':str(row['ratio']),'ratio_approx':float(row['ratio']),
                       'indices':row['indices'],'pair_support':row['pair_support']})
    return {'swap':[155,147],'K':len(word),'A':sum(word),
                      'm':sum(e>=2 for e in word),'tables':serial,
                      'exact_barrier':str(data[saddle]['ratio']),
                      'barrier_path':[origin,saddle,destination],
                      'same_tuple_best_norm':str(data[origin]['ratio']),
                      'exponent_lift_classes':lifted,
                      'envelope_certificates':[{'indices':ids,'upper_sum':str(value),
                                               'upper_sum_ceiling':-(-value.numerator//value.denominator)}
                                              for ids,value in matches.items()],
                      'integer_controls':integer_controls(),
                      'standing':'Author calculation; unrestricted pair absence has the separately stated source premises.'}
