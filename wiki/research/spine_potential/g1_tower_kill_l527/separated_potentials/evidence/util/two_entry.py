"""Exact finite controls for the two-entry obstruction; no asymptotic extrapolation."""
from fractions import Fraction as F
from collections import Counter
import math
from .bellman import check, edge, floor_log2_ratio


def next_unit(n):
    while math.gcd(n,6)!=1:
        n+=1
    return n


def previous_unit(n):
    while n>0 and math.gcd(n,6)!=1:
        n-=1
    return n


def classify(terms):
    zeros=[mask for mask in range(1,63) if sum(terms[i] for i in range(6) if mask&(1<<i))==0]
    if not zeros:
        return 'nondegenerate'
    # The proved classification says the block with R2 alone must contain
    # L3, and may contain one additional positive term.
    options={36:'I.a',37:'I.b',38:'I.c'}
    found=[label for mask,label in options.items() if mask in zeros]
    check(len(found)>=1,'unclassified degeneracy')
    return found[0]


def run(j):
    A=15+32*j
    B=13+32*j
    m=(7*3**A+11)//8
    n=(7*3**(A+B)+11*3**B+88)//64
    q0=edge(1,7,3,3,29,3)
    q1=edge(7,m,A,3,11,3)
    q2=edge(m,n,B,3,11,3)
    check(q0*q1*q2==F(2**(99*9),(29*11*11)**100*n),'three-edge complete weight')
    e1s=sorted(set(range(3,9))|{A+1,A+2,A+3})
    e2s=sorted(set(range(3,9))|{B,A+B})
    ks=[3,4,5,6,7,9]
    counts=Counter()
    best=None
    best_record=None
    for E1 in e1s:
        p1=3**E1
        for E2 in e2s:
            p2=3**E2
            for K1 in ks:
                lo=next_unit(p1//2**K1+1)
                for K2 in ks:
                    hi=previous_unit((2**K2*n-1)//p2)
                    if hi<lo:
                        continue
                    for v in sorted({lo,hi}):
                        C1=2**K1*v-p1
                        C2=2**K2*n-p2*v
                        q=edge(1,v,E1,K1,C1,3)*edge(v,n,E2,K2,C2,3)
                        N=K1+K2
                        t=N-6
                        terms=[7*2**t*3**(A+B),11*2**t*3**B,11*2**(t+3),-3**(E1+E2),-3**E2*C1,-2**K1*C2]
                        check(sum(terms)==0 and math.gcd(*terms)==1,'complete primitive six-tuple')
                        label=classify(terms)
                        counts[label]+=1
                        if label=='I.a':
                            check(K1==t+3 and K2==3 and C2==11 and E2==B,'I.a parameters')
                            check(3**E1+C1==2**t*(7*3**A+11),'I.a reduced four-tuple')
                        elif label=='I.b':
                            check(K1==t and C2==7*3**(A+B)+88 and E2==B,'I.b parameters')
                            check(3**E1+C1==11*2**t,'I.b reduced triple')
                        elif label=='I.c':
                            check(K1==t and C2==11*(3**B+8) and E2==A+B,'I.c parameters')
                            check(3**E1+C1==7*2**t,'I.c reduced triple')
                        if best is None or q>best:
                            best=q
                            best_record={'E1':E1,'E2':E2,'K1':K1,'K2':K2,'middle_bank_bits':v.bit_length(),'classification':label}
    check(best is not None,'nonempty comparison')
    ratio=q0*q1*q2/best
    return {'A':A,'B':B,'target_bits':n.bit_length(),'candidate_counts':dict(counts),'best_in_exponent_box':best_record,
            'three_step_minus_tested_two_step_floor':str(F(floor_log2_ratio(ratio.numerator,ratio.denominator),100)),
            'scope':'all intermediate banks optimized for the displayed finite exponent sets by concavity; not a full supremum computation'}
