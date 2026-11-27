"""Exact circuit certificates, exchange obstructions and algebraic interfaces.

No search log is an input. This proves finite obstructions to selectors;
it does not refute the unrestricted lowbit-triple supplier or L526.
"""
from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

from tools import Checker

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
CHECKER = Checker(quiet=True)


def need(ok,message):
    CHECKER.check(message, ok)
    if not ok:
        raise ArithmeticError(message)


def strip23(n):
    n=abs(n)
    if n:
        n//=n&-n
        while n%3==0:
            n//=3
    return n


def norm(x):
    need(x!=0,'zero is not a nonzero S-certificate')
    return Fraction(strip23(x.numerator),strip23(x.denominator))


def cycle(w,q=3,c=1):
    C=E=0
    for a in w:
        C=q*C+c*(1 << E)
        E+=a
    x=Fraction(C,(1 << E)-q**len(w))
    xs=[]
    for a in w:
        need(x>0 and x.numerator%2 and x.denominator%2,'positive odd localized source')
        xs.append(x)
        y=q*x+c
        need(y>0 and (y.numerator&-y.numerator).bit_length()-1==a,'literal odd exponent')
        x=y/(1 << a)
    need(x==xs[0] and len(set(xs))==len(xs),'primitive rational closure')
    H=max((x.numerator//x.denominator).bit_length()-1 for x in xs)
    ts=[H-((x.numerator//x.denominator).bit_length()-1) for x in xs]
    us=[x*(1 << t) for x,t in zip(xs,ts)]
    need(len(set(us))==len(xs),'distinct annular representatives')
    return xs,us,ts


def coefficients(ids,us,ts):
    ids=tuple(sorted(ids,key=us.__getitem__))
    ls=[1 << ts[i] for i in ids]
    cs=[ls[1]-ls[2],ls[2]-ls[0],ls[0]-ls[1]]
    g=math.gcd(*cs)
    if not g:
        cs,g=[1,-2,1],1
    return ids,[c//g for c in cs]


def integer_data(w):
    xs,us,ts=cycle(w)
    D=math.lcm(*(u.denominator for u in us))
    need(math.gcd(D,6)==1,'3x+1 common denominator is prime to six')
    nums=[int(u*D) for u in us]
    return D,xs,nums,ts


def score(ids,us,ts):
    ids,cs=coefficients(ids,us,ts)
    return strip23(sum(c*us[i] for c,i in zip(cs,ids)))


def verify_full_exchange_trap(w):
    D,xs,us,ts=integer_data(w)
    ordinary_nums=[int(x*D) for x in xs]
    need(all(strip23(x-y)>=D for x,y in itertools.combinations(ordinary_nums,2)),
         'the frozen word passes every full two-prime pair')
    anchors={247,250,258}
    ids,cs=coefficients(anchors,us,ts)
    need(ids==(258,250,247) and cs==[1,-3,2],'frozen nondegenerate trap')
    need([ts[i] for i in ids] == [28,27,26], 'specified trap heights')
    n=score(anchors,us,ts)
    need(D<n and 4*n<5*D,'strictly between one and five quarters')
    count=0
    next_score=None
    for anchor in sorted(anchors):
        others=[i for i in range(len(w)) if i!=anchor]
        for j,k in itertools.combinations(others,2):
            triple={anchor,j,k}
            if min(triple&anchors)!=anchor or triple==anchors:
                continue
            z=score(triple,us,ts)
            need(z>n,'every proper-support replacement strictly raises the norm')
            next_score=z if next_score is None else min(next_score,z)
            count+=1
    need(count==138168,'complete one-or-two-vertex replacement family')
    return {'indices':list(ids),'heights':[ts[i] for i in ids],
            'coefficients':cs,'S_norm':str(Fraction(n,D)),
            'S_norm_approx':n/D,'strictly_larger_replacements':count,
            'least_replacement_norm':str(Fraction(next_score,D)),
            'least_replacement_norm_approx':next_score/D}


def verify_failed_anchors(minimum_word,pair_word):
    D,xs,us,ts=integer_data(minimum_word)
    m=xs.index(min(xs))
    others=[i for i in range(len(xs)) if i!=m]
    scores=[score((m,i,j),us,ts) for i,j in itertools.combinations(others,2)]
    need(m==252 and len(scores)==46360 and min(scores)>D,'minimum-state anchor is false')
    need(10000*min(scores)>26887*D, 'stated minimum-anchor lower bound')
    minimum_result={'minimum_index':m,'tested_triples':len(scores),
                    'least_norm':str(Fraction(min(scores),D))}
    D,xs,us,ts=integer_data(pair_word)
    nums=[int(x*D) for x in xs]
    best=min(strip23(x-y) for x,y in itertools.combinations(nums,2))
    pairs=[(i,j) for i,j in itertools.combinations(range(len(xs)),2) if strip23(nums[i]-nums[j])==best]
    need(pairs == [(159,171),(160,172),(161,173),(162,174),(163,175),(164,176)],
         'specified minimum-pair family')
    triples={tuple(sorted((i,j,k))) for i,j in pairs for k in range(len(xs)) if k not in (i,j)}
    scores=[score(ids,us,ts) for ids in triples]
    need(len(pairs)==6 and len(triples)==1824 and min(scores)==best>D,
         'extending any minimum pair fails')
    need(all(ts[i] == ts[j] for i,j in pairs), 'minimum-pair heights agree')
    return {'L2171_minimum_state':minimum_result,
            'L1057_minimum_pairs':{'pairs':[list(z) for z in pairs],
                                   'tested_triples':len(triples),'least_norm':str(Fraction(best,D))}}


def verify_relaxed_compression():
    # These are not a closed orbit. They retain positive odd localized
    # states, one common reduced denominator, literal heights and guards.
    xs=[Fraction(n,5) for n in (731,397,223,131)]
    ts=[0,1,2,3]
    us=[x*(1 << t) for x,t in zip(xs,ts)]
    need(all(math.gcd(x.numerator,30)==1 and x.denominator==5 for x in xs),
         'same reduced denominator and units at two and three')
    need(all(128<=u<256 for u in us),'literal common annulus')
    need(ts==[7-((x.numerator//x.denominator).bit_length()-1) for x in xs],
         'literal heights')
    pairs=[norm(x-y) for x,y in itertools.combinations(xs,2)]
    need(all(n>=1 for n in pairs),'all pairs pass')
    rows=[]
    for triple in itertools.combinations(range(4),3):
        ids,cs=coefficients(triple,us,ts)
        z=sum(c*us[i] for c,i in zip(cs,ids))
        need(z!=0 and norm(z)>=1,'every canonical triple passes')
        rows.append({'ids':list(ids),'coefficients':cs,'value':str(z),'norm':str(norm(z))})
    c=[-6,13,-9,2]
    need(sum(c)==0 and sum(a*(1 << t) for a,t in zip(c,ts))==0,
         'integer coefficient vector is in the same exact kernel')
    z=sum(a*u for a,u in zip(c,us))
    need(z==Fraction(4,5) and norm(z)==Fraction(1,5),'strict four-point certificate')
    need(z==9*Fraction(rows[0]['value'])-2*Fraction(rows[1]['value']),
         'integer combination of the two anchor circuits')
    for x in xs:
        y=3*x+1
        a=(y.numerator&-y.numerator).bit_length()-1
        need(y/(1 << a) not in xs,'this relaxation is explicitly not a closed orbit')
    return {'odd_coordinate_states':[str(x) for x in xs],'normalized_states':[str(u) for u in us],
            'pair_norms':[str(n) for n in pairs],'triple_rows':rows,
            'four_point_coefficients':c,'four_point_value':str(z),'four_point_norm':str(norm(z))}


def circuit_ideal(w):
    D,xs,us,ts=integer_data(w)
    need(0 in ts and 1 in ts,'unimodular lowbit anchors occur')
    i,j=ts.index(0),ts.index(1)
    ns=[]
    for k in range(len(w)):
        l=1 << ts[k]
        ns.append((2-l)*us[i]+(l-1)*us[j]-us[k])
    g=math.gcd(*ns)
    odd_numerators=[int(x*D) for x in xs]
    pair_gcd=math.gcd(*(n-odd_numerators[0] for n in odd_numerators))
    if 1 in w and 2 in w:
        need(pair_gcd>0 and pair_gcd&(pair_gcd-1)==0,'pair ideal is generated by a power of two')
    # The 1,2 anchor minor is one. Its circuits generate the entire
    # integer kernel; the positive generator is g/D before 2,3 units.
    return {'anchors':[i,j],'anchor_heights':[0,1],
            'S_ideal_generator':str(Fraction(strip23(g),D)),
            'reduced_denominator':D,'integer_gcd':g,'pair_integer_gcd':pair_gcd}


def verify_controls():
    out=[]
    for q,c,expected in ((3,-1,[5,7]),(3,-1,[17,25,37,55,41,61,91]),
                         (5,1,[13,33,83]),(5,1,[17,43,27])):
        w=[((q*x+c)&-(q*x+c)).bit_length()-1 for x in expected]
        xs,us,ts=cycle(w,q,c)
        need(xs==expected,'named literal integer control')
        ls=[1 << t for t in ts]
        checked=0
        def delta(ids):
            i,j,k=ids
            return (ls[j]-ls[k])*us[i]+(ls[k]-ls[i])*us[j]+(ls[i]-ls[j])*us[k]
        for ids in itertools.combinations(range(len(w)),3):
            ordered,cs=coefficients(ids,us,ts)
            z=sum(a*us[i] for a,i in zip(cs,ordered))
            need(not z or z.denominator==1 and norm(z)>=1,'control circuit retained')
        for i,j,k in itertools.permutations(range(len(w)),3):
            s=(i+1)%len(w)
            if s in (j,k):
                continue
            d=w[i]+ts[i]-ts[s]
            rhs=ls[i]*((q-(1 << w[i]))*(us[j]-us[k])+c*(ls[j]-ls[k]))
            rhs+=((1 << d)-q)*(ls[k]*us[j]-ls[j]*us[k])
            need((1 << d)*delta((s,j,k))-q*delta((i,j,k))==rhs,'q,c exchange identity')
            checked+=1
        out.append({'q':q,'c':c,'states':expected,'exchange_identities':checked})
    return out


def run():
    """Check the complete retained exchange and compression witnesses."""
    raw=json.loads((ROOT/'wiki/research/g0_cycles/dyadic_hole_lifting/evidence/assets/context_words.json').read_text())
    other=json.loads((ROOT/'wiki/theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/assets/word.json').read_text())
    out={'proper_support_trap':verify_full_exchange_trap(raw['comparison']['L2171']),
         'failed_anchors':verify_failed_anchors(raw['comparison']['L2171'],other),
         'relaxed_compression_counterexample':verify_relaxed_compression(),
         'circuit_ideals':{name:circuit_ideal(w) for name,w in (
             ('seed_2',raw['generic']['seed_2']),('L2171',raw['comparison']['L2171']),('L1057',other))},
         'controls':verify_controls()}
    for name, expected in (('seed_2', 4), ('L2171', 2), ('L1057', 4)):
        need(out['circuit_ideals'][name]['integer_gcd'] == expected, 'specified circuit ideal gcd')
    out['certificates'] = verify_certificates()
    out['adjacent_deformations'] = verify_deformations()
    return out


def verify_certificates():
    """Check three strict nonzero canonical certificates and their pair survivors."""
    words=json.loads((ROOT/'wiki/research/g0_cycles/dyadic_hole_lifting/evidence/assets/context_words.json').read_text())
    other=json.loads((ROOT/'wiki/theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/assets/word.json').read_text())
    results={}
    for name,w,ids,cs,bs,bound in (
        ('seed_2',words['generic']['seed_2'],[189,197,194],[1,-3,2],[2,-3,1],Fraction(1,1000)),
        ('L2171',words['comparison']['L2171'],[270,262,257],[-16,21,-5],[-1,21,-20],Fraction(1,3)),
        ('L1057',other,[144,204,171],[-28,31,-3],[-7,31,-24],Fraction(1,1000))):
        xs,us,ts=cycle(w)
        need(min(xs)>1,'integer-cycle comparison domain')
        need(len(w) == 306 and sum(w) == 485, 'specified comparison cell')
        actual_ids, actual_cs = coefficients(ids, us, ts)
        need(list(actual_ids) == ids and actual_cs == cs, 'canonical circuit coefficients')
        expected_heights = {'seed_2': [23,22,21], 'L2171': [22,26,28], 'L1057': [14,16,19]}
        need([ts[i] for i in ids] == expected_heights[name], 'specified certificate heights')
        need(all(norm(x-y) >= 1 for x,y in itertools.combinations(xs,2)), 'all full pairs pass')
        need(sum(cs)==0 and math.gcd(*cs)==1,'primitive constant-canceling circuit')
        need(sum(c*(1 << ts[i]) for c,i in zip(cs,ids))==0,'lowbit forcing canceled')
        B=[c*(1 << ts[i]) for c,i in zip(cs,ids)]
        g=math.gcd(*B)
        need(g&(g-1)==0 and [b//g for b in B]==bs,'only a power of two removed')
        need(sum(bs)==0,'ordinary unit forcing canceled')
        z=sum(b*xs[i] for b,i in zip(bs,ids))
        need(z!=0 and 0<norm(z)<bound,'strict integer obstruction')
        results[name]={'indices':ids,'heights':[ts[i] for i in ids],
                       'normalized_coefficients':cs,'ordinary_coefficients':bs,
                       'value':str(z),'S_norm':str(norm(z)),'S_norm_float':float(norm(z)),
                       'strict_bound':str(bound)}
    return results


def verify_deformations():
    """Check all 48 retained adjacent swaps and their pair/triple decisions."""
    assets = HERE.parent/'assets'
    word = json.loads((assets/'context_words.json').read_text())['comparison']['L2171']
    rows = json.loads((assets/'circuit_deformations.json').read_text())['rows']
    xs, _, _ = cycle(word)
    center = xs.index(min(xs))
    K = len(word)
    positions = [i for i in range(K) if word[i] != word[(i+1) % K]]
    positions.sort(key=lambda i: (min((i-center) % K, (center-i) % K), i))
    need(len(rows) == 48 and [row['swap_at'] for row in rows] == positions[:48],
         'complete deterministic adjacent-swap family')
    survivors = 0
    for row in rows:
        pos = row['swap_at']
        mutated = word.copy()
        mutated[pos], mutated[(pos+1) % K] = mutated[(pos+1) % K], mutated[pos]
        D, xs, us, ts = integer_data(mutated)
        need(len(mutated) == 306 and sum(mutated) == 485 and min(xs) > 1,
             'primitive deformation stays in the stated comparison domain')
        nums = [int(x*D) for x in xs]
        pair_pass = all(strip23(x-y) >= D for x,y in itertools.combinations(nums,2))
        ids = row['certificate']
        if ids is None:
            need(not pair_pass, 'an exact pair rejects this deformation')
        else:
            need(pair_pass and len(set(ids)) == 3 and all(0 <= i < K for i in ids),
                 'the retained triple is on a full-pair survivor')
            need(0 < score(ids, us, ts) < D, 'the retained canonical triple rejects this deformation')
            survivors += 1
    need(survivors == 45, 'specified full-pair survivor count')
    return {'deformations': len(rows), 'pair_survivors_rejected_by_triples': survivors}
