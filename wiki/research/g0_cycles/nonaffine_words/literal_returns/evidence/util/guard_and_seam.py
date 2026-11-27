"""Exact first tests for the proposed spacing and residual-seam repairs.

Small fixed cells only: this is not an extension of the denominator census.
The crossing bounds exclude an entire declared span range without searching
carry vectors. The prime-source certificate checks all its full rows.
"""
import json
import sys
from fractions import Fraction as Q
from math import gcd
from pathlib import Path

SHARED = Path(__file__).resolve().parents[3] / 'positive_convolution/evidence/util'
sys.path.insert(0, str(SHARED))
from convolution import (Cone, canonical, compositions, conductor, guards,
                         literal, numerator, orbit, primitive)


def require(p, msg):
    if not p:
        raise ArithmeticError(msg)


def odd_crossing_bound(span):
    return sum((Q(3,2)**ell/3 for ell in range(1,span)),Q(0))


def dual_crossing_bound(span):
    return sum((Q(3,2)**ell/4 for ell in range(1,span)),Q(0))


def small_cell(w):
    k,a = len(w),sum(w)
    representatives = sorted({canonical(t) for t in compositions(a,k)})
    ranked = sorted((max(literal(t)),t) for t in representatives)
    X = orbit(w)
    require(ranked[0] == (max(X),canonical(w)), 'least same-count maximum')
    gap = ranked[1][0]-ranked[0][0]
    shortcut_gap = Q(3,2)*gap
    return {
        'source':w,'source_values':list(map(str,X)),
        'cell':[(t,str(M)) for M,t in ranked],
        'next_maximum_gap':str(gap),'shortcut_gap':str(shortcut_gap),
        'odd_excluded_spans':[r for r in range(1,8) if odd_crossing_bound(r)<gap],
        'dual_excluded_spans':[r for r in range(1,9) if dual_crossing_bound(r)<shortcut_gap],
    }


def denominator13():
    # Every exact-denominator-13 phase is >=1/13, hence A<=4K.
    # Since 2 has order 12 and 3=2^4 mod 13, A=4K mod 12.
    require(pow(2,12,13)==1 and all(pow(2,j,13)!=1 for j in range(1,12)),
            'order of two modulo thirteen')
    require(pow(2,4,13)==3, 'discrete logarithm of three')
    pairs = [(k,a) for k in range(1,6) for a in range(1,4*k+1)
             if 2**a>3**k and (2**a-3**k)%13==0]
    require(pairs==[(1,4),(2,8),(3,12),(4,16),(5,8),(5,20)],
            'complete small-period total range')
    # A=4K forces every phase to attain the minimum 1/13 in the
    # product identity, so its primitive period is one.
    require(literal((4,)) == (Q(1,13),), 'constant exact-denominator control')
    row = small_cell((1,2,1,2,2))
    require(len(row['cell'])==7 and row['next_maximum_gap']=='96/13', 'seven necklaces')
    require(row['odd_excluded_spans']==list(range(1,7)), 'odd span-six bound')
    require(row['dual_excluded_spans']==list(range(1,8)), 'dual span-seven bound')
    require(odd_crossing_bound(6)==Q(211,32)<Q(96,13), 'odd exact gap bound')
    require(dual_crossing_bound(7)==Q(1995,256)<Q(144,13), 'dual exact gap bound')
    X = sorted(orbit((1,2,1,2,2)))
    spacing = min(y-x for x,y in zip(X,X[1:]))
    require(spacing==Q(48,13)>2, 'odd source spacing does hold')
    descending = list(reversed(X))
    require(max(x+2*r for r,x in enumerate(descending))==descending[0],
            'all-span ordered odd guard lower bound')
    source_word = (1,2,1,2,2)
    shortcut = []
    for x,e in zip(orbit(source_word),source_word):
        shortcut.append(x)
        x = (3*x+1)/2
        for _ in range(e-1):
            shortcut.append(x)
            x /= 2
    shortcut.sort(reverse=True)
    require(len(set(shortcut))==8 and shortcut[0]==Q(842,13), 'whole shortcut source')
    require(max(x+(3*r//2) for r,x in enumerate(shortcut))==shortcut[0],
            'all-span ordered dual guard lower bound')
    row.update(period_total_pairs=pairs,minimum_spacing=str(spacing),
               all_span_odd_guard_lower_bound='96/13',
               all_span_dual_guard_lower_bound='144/13',
               exact_scope='least nonconstant exact-denominator-13 cycle; fixed 1/13 is smaller')
    return row


def residual_seam():
    # Ct-E*(lambda*x+beta)=q*(D*x-C) identically, with all
    # coefficients in Z[1/6]. This is a literal nonconstant-to-fixed fold.
    w,v = (1,2,1,2,2),(4,)
    D,C,E,Ct = conductor(w),numerator(w),conductor(v),numerator(v)
    lam,beta,q = Q(2),Q(-49),Q(-2)
    require((D,C,E,Ct)==(13,319,13,1), 'specific source and target carries')
    require(-E*lam==q*D and Ct-E*beta==-q*C, 'residual polynomial identity')
    X,Y = literal(w)[0],literal(v)[0]
    require(lam*X+beta==Y and (Y-beta)/lam==X, 'literal forward and inverse')
    require((len(primitive(v)),Y)<(len(primitive(w)),max(orbit(w))), 'actual period drop')
    # A clean target determinant cannot be supplied by this polynomial
    # ansatz without its target numerator already cancelling it.
    Eclean = conductor((3,))
    require(gcd(D,Eclean)==1 and numerator((3,))%Eclean != 0,
            'coprime target requires missing unit cancellation')
    return {'source':w,'target':v,'D':D,'C':C,'E':E,'Ct':Ct,
            'state':[str(lam),str(beta)],'residual_multiplier':str(q),
            'source_base':str(X),'target_base':str(Y),
            'coprime_rejected_target':(3,),'coprime_target_D':Eclean}


def prime_certificate():
    w = (1,)*12+(2,3,7)
    f = (1,2,1,2,2)*3
    c = (0,2,0,2,0,2,0,0,3,0,2,1,0,2,1)
    beta,lam,X,Y = Cone(w).admit(f,c)
    require(min(beta)>0, 'strict positive coefficients')
    require((X[0].denominator,Y[0].denominator)==(2428309,13), 'full prime removal')
    require(lam==7*186793, 'complete conductor multiplier')
    require((len(primitive(w)),len(primitive(f)))==(15,5), 'primitive periods')
    sorted_guard,ordered_guard,E = guards(w,f,c,beta)
    require(sorted_guard<2 and ordered_guard<2, 'both retained spacing guards pass')
    return {'source':w,'target':f,'carries':c,'beta':list(map(str,beta)),
            'conductor_multiplier':lam,'source_denominator':X[0].denominator,
            'target_denominator':Y[0].denominator,'primitive_periods':[15,5],
            'sorted_guard':str(sorted_guard),'ordered_guard':str(ordered_guard)}


def main():
    d13 = denominator13()
    f5 = small_cell((1,2,2))
    require(f5['next_maximum_gap']=='12/5', 'forcing-five normalized maximum gap')
    require(odd_crossing_bound(4)==Q(19,8)<Q(12,5), 'span-four exclusion without exponent cap')
    require(dual_crossing_bound(4)==Q(57,32)<Q(18,5), 'dual span-four exclusion')
    minus_words = {canonical(t) for t in compositions(3,2)}
    require(minus_words=={(1,2)}, 'no alternative necklace for the least minus control')
    result = {'denominator13':d13,'forcing5_normalized':f5,
              'minus5_same_cell':list(minus_words),
              'seam':residual_seam(),'prime186793':prime_certificate()}
    output = Path(__file__).resolve().parents[1] / 'output'
    output.mkdir(exist_ok=True)
    (output / (Path(__file__).stem+'.json')).write_text(json.dumps(result,indent=2)+'\n')
    for key,row in result.items():
        if key=='prime186793':
            row={k:v for k,v in row.items() if k!='beta'}
        print(key,json.dumps(row),flush=True)


if __name__=='__main__':
    main()
