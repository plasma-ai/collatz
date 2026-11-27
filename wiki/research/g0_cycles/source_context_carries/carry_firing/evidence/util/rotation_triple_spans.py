"""First repair beyond pairs: every consecutive triple of source rotations.

Within each three-dimensional span the real coefficients and legal heights
are covered completely. This does not cover arbitrary triples or envelopes
of three profiles. Author computation, with exact native target checks.
"""
from pathlib import Path
from collections import Counter
from itertools import product
from math import gcd
import json
from stable_carries import source, require
from rotation_integer_spans import rotations, power_height, charge

from locations import ASSETS, OUTPUT as HERE
def inverse_numerator(rows):
    (a,b,c),(d,e,f),(g,h,i)=rows
    adj=[[e*i-f*h,c*h-b*i,b*f-c*e],
         [f*g-d*i,a*i-c*g,c*d-a*f],
         [d*h-e*g,b*g-a*h,a*e-b*d]]
    det=a*adj[0][0]+b*adj[1][0]+c*adj[2][0]
    if det<0:
        det=-det
        adj=[[-x for x in row] for row in adj]
    return det,adj


def triple_span(word,c,g,minimum,profiles):
    k,cap=len(word),sum(word)-len(word)
    rows=[[1<<r['height'][i] for r in profiles] for i in range(k)]
    counts=Counter()
    seen=set()
    successes=[]
    for i in range(k):
        pivot=None
        for j in range(k):
            if j==i:
                continue
            if all(rows[i][0]*rows[j][s]==rows[j][0]*rows[i][s] for s in (1,2)):
                continue
            for l in range(k):
                det,adj=inverse_numerator([rows[i],rows[j],rows[l]])
                if det:
                    pivot=(j,l,det,adj)
                    break
            if pivot:
                break
        if pivot is None:
            # These experiments have rank three; a lower-rank family is
            # already part of the pair test and is reported distinctly.
            return {'rank_below_three':1},[]
        j,l,det,adj=pivot
        polys=[[sum(row[s]*adj[s][r] for s in range(3)) for r in range(3)] for row in rows]
        for h1,h2 in product(range(cap+1),repeat=2):
            counts['normalized_pivots']+=1
            t,s=1<<h1,1<<h2
            hs=[]
            for a,b,d in polys:
                value=a+b*t+d*s
                if value%det:
                    break
                h=power_height(value//det)
                if h is None or h>cap:
                    break
                hs.append(h)
            if len(hs)<k or tuple(hs) in seen:
                continue
            seen.add(tuple(hs))
            counts['power_profiles']+=1
            target=[e+hs[(r+1)%k]-hs[r] for r,e in enumerate(word)]
            if min(target)<1:
                counts['illegal_height']+=1
                continue
            ns=[a+b*t+d*s for a,b,d in adj]
            zs=[sum(n*p['z'][r] for n,p in zip(ns,profiles)) for r in range(k)]
            require(min(zs)>0,'positive inverse')
            require(charge(word,zs,g)==[det*c*(1<<h) for h in hs],'triple coefficient rows')
            counts['legal_rational']+=1
            if not any(z<minimum*(det<<h) for z,h in zip(zs,hs)):
                counts['not_smaller']+=1
                continue
            counts['strict_rational']+=1
            if zs[0]%(det<<hs[0]):
                counts['native_admission_failure']+=1
                continue
            require(all(z%(det<<h)==0 for z,h in zip(zs,hs)),'native closure')
            ys=[z//(det<<h) for z,h in zip(zs,hs)]
            require(all(y%2 for y in ys),'odd target')
            counts['strict_native']+=1
            divisor=det
            for n in ns:
                divisor=gcd(divisor,abs(n))
            successes.append({'height':hs,'target_word':target,'target_states':ys,
                              'minimum':min(ys),'maximum':max(ys),
                              'coefficient_numerators':[n//divisor for n in ns],
                              'coefficient_denominator':det//divisor})
    return dict(counts),successes


def test(name,word,g=3):
    _,rs=source(list(word),g)
    phase=min(range(len(word)),key=rs.__getitem__)
    word=list(word[phase:])+list(word[:phase])
    _,rs=source(word,g)
    c=rs[0].denominator
    xs=[int(c*x) for x in rs]
    pp=rotations(word,xs,c,g)
    seen=set()
    counts=Counter()
    hits=[]
    for j in range(len(pp)):
        indices=tuple(sorted({j,(j+1)%len(pp),(j+2)%len(pp)}))
        if len(indices)!=3 or indices in seen:
            continue
        seen.add(indices)
        selection=[pp[r] for r in indices]
        tally,examples=triple_span(word,c,g,min(xs),selection)
        counts.update(tally)
        counts['consecutive_triples']+=1
        for x in examples:
            if len(hits)<100:
                hits.append({'rotations':[p['rotation'] for p in selection],**x})
    return {'name':name,'multiplier':g,'word':word,'forcing':c,
            'source_minimum':min(xs),'source_maximum':max(xs),
            'counts':dict(counts),'successes':hits}


def main():
    rows=json.loads((HERE/'stable_carries.json').read_text())
    fixtures=[(r['name'],r['word'],3) for r in rows if r['K']<=40]
    fixtures.extend([('five13',[1,1,5],5),('five17',[1,3,3],5)])
    results=[]
    for args in fixtures:
        row=test(*args)
        results.append(row)
        print(json.dumps({k:v for k,v in row.items() if k not in ('word','successes')}),flush=True)
        (HERE/'rotation_triple_spans.json').write_text(json.dumps(results,indent=2)+'\n')


if __name__=='__main__':
    main()
