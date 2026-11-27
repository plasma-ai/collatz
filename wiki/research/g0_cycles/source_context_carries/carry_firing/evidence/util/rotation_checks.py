"""Author checks independent of the normalized-pivot enumeration."""
from pathlib import Path
from itertools import product, combinations
from collections import Counter
import json
import sympy as sp
from stable_carries import source,require
from rotation_integer_spans import rotations,charge,val2
from rotation_pair_spans import span
from rotation_triple_spans import triple_span

from locations import ASSETS, OUTPUT as HERE
def brute(word,c,g,minimum,columns):
    k,cap=len(word),sum(word)-len(word)
    matrix=sp.Matrix([[charge(word,z,g)[i] for z in columns] for i in range(k)])
    equations=matrix.T.nullspace()
    counts=Counter()
    masks=0
    for hs in product(range(cap+1),repeat=k):
        if min(hs):
            continue
        masks+=1
        f=sp.Matrix([c*(1<<h) for h in hs])
        if any((r.T*f)[0] for r in equations):
            continue
        counts['power_profiles']+=1
        target=[e+hs[(i+1)%k]-hs[i] for i,e in enumerate(word)]
        if min(target)<1:
            counts['illegal_height']+=1
            continue
        counts['legal_rational']+=1
        _,ys=source(target,g)
        native=[c*y for y in ys]
        if min(native)>=minimum:
            counts['not_smaller']+=1
            continue
        counts['strict_rational']+=1
        if native[0].denominator!=1:
            counts['native_admission_failure']+=1
        else:
            require(all(y.denominator==1 and y.numerator%2 for y in native),'independent native target')
            counts['strict_native']+=1
    return counts,masks


def main():
    fixtures=[([1,2,2],3),([1,1,2,2,2],3),([1,1,5],5),([1,3,3],5)]
    total_masks=total_families=0
    labels=('power_profiles','illegal_height','legal_rational','not_smaller',
            'strict_rational','native_admission_failure','strict_native')
    for word,g in fixtures:
        _,rs=source(word,g)
        c=rs[0].denominator
        xs=[int(c*x) for x in rs]
        pp=rotations(word,xs,c,g)
        for i,j in combinations(range(len(pp)),2):
            # These small domains have no crossing at any dyadic shift;
            # the full span is invariant under separate input scalings.
            fast,_=span(word,c,g,min(xs),pp[i]['z'],pp[j]['z'])
            slow,masks=brute(word,c,g,min(xs),[pp[i]['z'],pp[j]['z']])
            require(all(fast.get(k,0)==slow[k] for k in labels),'pair pivot versus nullspace census')
            total_masks+=masks
            total_families+=1
        seen=set()
        for i in range(len(pp)):
            indices=tuple(sorted({i,(i+1)%len(pp),(i+2)%len(pp)}))
            if len(indices)!=3 or indices in seen:
                continue
            seen.add(indices)
            selection=[pp[j] for j in indices]
            fast,_=triple_span(word,c,g,min(xs),selection)
            slow,masks=brute(word,c,g,min(xs),[p['z'] for p in selection])
            require(all(fast.get(k,0)==slow[k] for k in labels),'triple pivot versus nullspace census')
            total_masks+=masks
            total_families+=1
    power_solutions=0
    for a,b,c in product(range(13),repeat=3):
        if 2*(1<<a)+(1<<c)==3*(1<<b):
            require(a==b==c or (b==a+1 and c==a+2),'three-power lemma')
            power_solutions+=1
    inputs=[]
    for x in range(1,128,2):
        exponent=val2(3*x+1)
        if exponent<=2:
            inputs.append((x,exponent,(3*x+1)>>exponent))
    local_pairs=crossings=0
    for (x,ex,sx),(y,ey,sy) in product(inputs,repeat=2):
        if x==y:
            continue
        for ha,hb in product(range(6),repeat=2):
            d=(x<<ha)-(y<<hb)
            dn=(sx<<(ha+ex-1))-(sy<<(hb+ey-1))
            require(d!=0,'distinct current odd states')
            require(2*dn==3*d+(1<<ha)-(1<<hb),'aligned local row')
            local_pairs+=1
            if d>0 and dn<0:
                require(ha-hb<=-3,'positive-to-negative crossing height')
                crossings+=1
            if d<0 and dn>0:
                require(ha-hb>=3,'negative-to-positive crossing height')
                crossings+=1
    # A positive strict target must survive the enumerator when it is in
    # the supplied span; this fixture is not a source-rotation pair.
    fast,hits=span([1,2,2],5,3,23,[23,37,29],[38,62,49])
    require(any(h['minimum']==19 for h in hits),'strict target positive control')
    result={'nullspace_families':total_families,'direct_normalized_height_masks':total_masks,
            'three_power_solutions':power_solutions,'ordinary_local_pairs':local_pairs,
            'strict_crossings':crossings,'positive_control_minimum':19}
    (HERE/'rotation_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
