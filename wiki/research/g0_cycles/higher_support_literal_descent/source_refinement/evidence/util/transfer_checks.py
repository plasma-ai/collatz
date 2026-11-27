"""Replay the argument's exact finite claims; not a cycle-exclusion proof."""
from fractions import Fraction as F
from pathlib import Path
from math import gcd
import json
import sys

from word_order import numerators, inversion, compositions

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())


def require(p, message):
    if not p:
        raise AssertionError(message)


def direct_inversion(w, ns):
    k = len(w)
    for d in range(1, k):
        sums = [sum(w[(i+t)%k] for t in range(d)) for i in range(k)]
        for i in range(k):
            for j in range(i+1,k):
                if sums[i] == sums[j] and (ns[i]-ns[j])*(ns[(i+d)%k]-ns[(j+d)%k]) < 0:
                    return d,i,j
    return None


def interior_counts(k,a,m=3):
    """Exactly 1 < 2**s/m**d < 2**a/m**k; no floating logs."""
    return [(d,s) for d in range(1,k) for s in range(1,a)
            if m**d < 2**s and 2**s*m**k < 2**a*m**d]


def check_word(w,m=3,b=1):
    d, ns = numerators(w,m)
    vals = [F(b*n,d) for n in ns]
    require(all(2**a*vals[(i+1)%len(w)] == m*vals[i]+b for i,a in enumerate(w)), 'literal rows')
    require(all(x.denominator%2 == 1 and x.numerator%2 == 1 for x in vals), 'exact odd valuations')
    require(len(set(vals)) == len(w), 'primitive word')
    return vals


def main():
    census = []
    for k in range(2,9):
        a = (3**k).bit_length()
        interior = set(interior_counts(k,a))
        total = mono = 0
        for w in compositions(a,k):
            if w != min(w[i:]+w[:i] for i in range(k)):
                continue
            d, ns = numerators(w)
            if len(set(ns)) != k:
                continue
            inv = inversion(w,ns)
            direct = direct_inversion(w,ns)
            require(bool(inv) == bool(direct), 'fibre equivalence')
            if inv:
                require(inv[:2] in interior, 'inversion requires an interior count')
            if not interior:
                require(inv is None, 'record cell has no inversions')
            total += 1
            mono += inv is None
        census.append(dict(K=k,A=a,words=total,monotone=mono,interior=sorted(interior)))

    record_pairs=[]
    for k in range(2,61):
        a = (3**k).bit_length()
        if not interior_counts(k,a):
            record_pairs.append((k,a))
    require(record_pairs == [(3,5),(5,8),(17,27),(29,46),(41,65)],'record pairs through sixty')

    longword=(1,)*12+(2,3,7)
    d,ns=numerators(longword)
    vals=check_word(longword)
    require(inversion(longword,ns) is None,'retained source monotone')
    mingap=min(y-x for x,y in zip(sorted(vals),sorted(vals)[1:]))
    require(mingap == F(8441856,2428309) and mingap>2,'retained source unit spacing')

    assets=ROOT/'wiki/research/g0_cycles/integer_cycle_divisibility/evidence/assets/spacing_controls.json'
    data=json.loads(assets.read_text())
    sys.path.insert(0,str(assets.parent.parent/'util'))
    from spacing_controls import cycle, spacing, minimum_ordering
    far=data['far_all_pairs']
    binary=list(map(int,far['word']))
    pos=[i for i,b in enumerate(binary) if b]
    w=tuple((pos[(i+1)%len(pos)]-x)%len(binary) for i,x in enumerate(pos))
    d,ns=numerators(w)
    require(inversion(w,ns) is None,'far all-pair control monotone')
    _,fine=cycle(binary)
    count,best=spacing(binary,fine)
    require(count == 2628 and best[0] == F(far['spacing_minimum']) and best[0]>1,'strong spacing repair fails')
    ordering=minimum_ordering(binary,fine)

    source=(1,3,2,1,1,2,5,1,1,4,7)
    target=(1,1,1,1,1,5)
    ds,ns=numerators(source)
    dt,nt=numerators(target)
    require(ds == 268258309 and ns[0] == 4546751,'offset source coefficients')
    require(dt == 295 and nt[0] == 665,'target determinant and numerator')
    require(ds%5 == 4 and nt[0]%5 == 0,'fresh five self-cancels')
    require(F(ns[0],ds) == F(1,59),'source root')
    coefficients=[int(x) for x in check_word(target,b=59)]
    require(coefficients == [133,229,373,589,913,1399],'target source-multiple identity')
    require(all(2**a*coefficients[(i+1)%6] == 3*coefficients[i]+59 for i,a in enumerate(target)), 'all transfer rows')
    require(check_word(source,b=59)[0] == 1, 'ordinary source control')

    controls=[((1,2),3,-1),((1,1,1,2,1,1,4),3,-1),
              ((1,2),3,1),((1,1,1,2,1,1,4),3,1),
              ((1,1,5),5,1),((1,3,3),5,1),
              (source,3,59),((1,2,1,2,1,3),3,59)]
    controls_out=[]
    for w,m,b in controls:
        xs=check_word(w,m,b)
        require(all(x.denominator == 1 for x in xs),'ordinary controls')
        _,ns=numerators(w,m)
        inv=inversion(w,ns)
        controls_out.append(dict(word=w,m=m,b=b,min=str(min(xs)),max=str(max(xs)),inversion=inv))

    from arc_refinement import decode, refine, source_test
    from neighbor_refinement import neighbors
    require(refine(F(1),3,3,59)['path'] == ['1','49'], 'positive-offset refinement two-cycle')
    require(refine(F(1),3,3,59)['outcome'] == 'refinement_cycle','two-cycle is not a return')
    offset_test=source_test(source,3,59)
    require(offset_test['seeds']==89 and offset_test['outcomes']=={'wrong_sign_root':61,'refinement_cycle':28},'complete nearest offset first test')
    arc=(1,3,2,1,1,2)
    da,na=numerators(arc)
    center=F(59*na[0],da)
    require(center == F(2053,5) and neighbors(center,1) == (F(409),F(411)), 'two-sided repair center')
    end,v,xs=decode(F(409),6,3,59)
    require(end == 409 and v == (1,2,1,4,1,1) and len(set(xs))==6, 'repaired literal lower return')
    require(decode(F(411),6,3,59)[0] == 235,'nearest candidate does not return')
    require(refine(F(3),10,3,-1)['outcome'] == 'projection_fixed_nonreturn','negative control limits fixed-point lemma')

    end,v,xs=decode(F(165),17,3,1)
    dv,nv=numerators(v)
    require(end == 167 and sum(v)==27 and dv>0,'unit-force negative drift can still increase value')
    require(F(nv[0],dv) == F(1106233681,5077565),'unit recoding center')
    require(refine(F(165),17,3,1)['path'] == ['165','217','1'],'unit root refinement need not decrease')

    balanced=(1,1,3)*5+(1,2,2)
    db,nb=numerators(balanced)
    require(len(set(nb))==18 and gcd(18,sum(balanced))==6>5,'block multiplicity can exceed reduced determinant')
    dz,nz=numerators((1,1,3)*5)
    require(dz==19205525 and nz[0]==72980995 and F(nz[0],dz)==F(19,5),'zero sum retains full prime-power obstruction')

    return dict(census=census,record_pairs=record_pairs,
          long_min_gap=str(mingap),far_spacing=str(best[0]),far_ordering=ordering,
          source_det=ds,target_det=dt,target_coefficients=coefficients,
          projection_repair=dict(center=str(center),seed=409,word=(1,2,1,4,1,1)),
          unit_ascent=dict(seed=165,length=17,endpoint=167,projected=217),
          balanced_multiplicity=dict(word=balanced,d=6,reduced_D=5),
          controls=controls_out)
