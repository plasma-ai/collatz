"""Exact full-D three-commutator witness, controls, and mixed-fold obstruction."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path
import json

from fold_checks import (check, phases, parity, carry, exponent_word,
                          shortcut_phases, primitive, canon, fold_case, mix)

HERE=Path(__file__).resolve().parent


def swap_set(w, positions, m=3, b=1):
    bits=parity(w);A=len(bits);d=2**A-m**len(w)
    v=list(bits)
    for p in positions:v[p],v[(p+1)%A]=v[(p+1)%A],v[p]
    origin=1 if A-1 in positions else 0
    old=bits[origin:]+bits[:origin];new=tuple(v[origin:]+v[:origin])
    deltas=[]
    for p in positions:
        q=(p-origin)%A;u=list(old)
        check(q<A-1,'safe cyclic cut')
        u[q],u[q+1]=u[q+1],u[q]
        deltas.append(carry(u,m)-carry(old,m))
    check(sum(deltas)==carry(new,m)-carry(old,m),'exact disjoint defect identity')
    xs,ys=shortcut_phases(old,m,b),shortcut_phases(new,m,b)
    check(ys[0]==xs[0]+F(b*sum(deltas),d),'incident gluing root')
    ww=exponent_word(new)
    source_rank=(len(primitive(w)),max(phases(w,m,b)))
    target_rank=(len(primitive(ww)),max(phases(ww,m,b)))
    return dict(source=w,target=ww,positions=positions,origin=origin,D=d,m=m,b=b,
                weighted_defects=deltas,full_D_zero=sum(deltas)%abs(d)==0,
                source_root=str(xs[0]),target_root=str(ys[0]),
                source_rank=[source_rank[0],str(source_rank[1])],
                target_rank=[target_rank[0],str(target_rank[1])],
                admitted=ys[0].denominator==1,
                lower_positive=min(ys)>0 and len(primitive(ww))>1 and target_rank<source_rank,
                target_phases=list(map(str,phases(ww,m,b))))


def controls():
    specs=[('retained',(1,)*12+(2,3,7),3,1),
           ('eight',(1,1,3,1,1,2,1,3),3,233),
           ('minus5',(1,2),3,-1),('minus17',(1,1,1,2,1,1,4),3,-1),
           ('five13',(1,1,5),5,1),('five17',(1,3,3),5,1),('fiveleast',(1,4),5,1),
           ('negative5',(1,2),3,1),('negative17',(1,1,1,2,1,1,4),3,1),
           ('offset59raw',(1,1,1,3,1,3),3,59),
           ('offset59least',(1,2,1,2,1,3),3,59),
           ('offset59eleven',(1,3,2,1,1,2,5,1,1,4,7),3,59)]
    out=[]
    for name,w,m,b in specs:
        bits=parity(w);A=len(bits);atoms=[i for i in range(A) if bits[i]!=bits[(i+1)%A]]
        rows=[];counts={2:0,3:0};same=set(canon(exponent_word(bits[i:]+bits[:i])) for i in range(A))
        for r in (2,3):
            for ss in combinations(atoms,r):
                if len(set(i for p in ss for i in (p,(p+1)%A)))<2*r:continue
                counts[r]+=1
                row=swap_set(w,ss,m,b)
                if canon(row['target']) in same:continue
                if row['admitted'] and row['lower_positive']:rows.append(row)
        out.append(dict(name=name,primitive_K=len(primitive(w)),A=sum(w),count_gcd=gcd(len(w),sum(w)),
                        tests=counts,accepted=rows))
    return out


def main(swap_rows):
    w=(1,1,3,1,2)
    witness=swap_set(w,(2,4,6))
    check(witness['weighted_defects']==[36,-48,64] and witness['full_D_zero'],'full modulus 13 circuit')
    xs=phases(w)
    coeff=(-99,160,36,48,-192)
    root=sum(c*x for c,x in zip(coeff,xs))/13
    check(root==F(383,13)==xs[0]+4,'five actual odd-phase formula')
    check(witness['target_phases']==['383/13','581/13','439/13','665/13','251/13'],'every literal target phase')
    check(witness['lower_positive'],'primitive maximum decreases')
    for b in (1,-1,13,59,169):
        zs=phases(w,3,b)
        check(sum(c*x for c,x in zip(coeff,zs))/13==zs[0]+4*b,'same full boundary law for native forcing')
        check(phases(witness['target'],3,b)[0].denominator==zs[0].denominator,'full conductor retained')
    # Three swaps repair two-swap nonemptiness at a nontrivial native modulus.
    repair=[]
    for row in swap_rows:
        if row['kind']!='three_swap_repair':continue
        rr=swap_set(tuple(row['word']),tuple(row['cuts']),3,row['native_b'])
        check(rr['admitted'] and rr['lower_positive'],'native three-swap repair exact replay')
        repair.append(rr)
    # A three-fold with changing normalized height shape, yet constant odd mass.
    carryfold=fold_case('binary carry in three strand mass',(1,1,1,1,3,1,1,3,3),3)
    check(carryfold['literal'] and carryfold['normalizer']==3,'genuine changing-shape fold')
    shapes={tuple(sorted(h-min(row) for h in row)) for row in carryfold['h']}
    check(len(shapes)>1,'strict extension of a fixed height multiset')
    # Full support cannot remove a real native conductor mismatch.
    bad=(2,2,2,1,2,1,2,2,1)
    from literal import compositions
    mixtures=[mix(bad,v) for v in compositions(5,3)]
    check(phases(bad)[0].denominator==2617,'mixed-fold counterexample source')
    check(all(r['gcd_W_d']>1 and r['target_conductor']==5 for r in mixtures),'all targets retain the forbidden normalizer prime')
    native_source=phases(bad,3,2617)
    check(all(x.denominator==1 for x in native_source),'one positive integer native source')
    check(all(phases(v,3,2617)[0].denominator==5 for v in compositions(5,3)), 'no ordinary target in the entire proportional cell')
    retained=(1,)*12+(2,3,7)
    rx=phases(retained)
    rroot=sum(c*rx[i] for c,i in zip((-507,176,72,192),(10,11,13,14)))/13
    rmid=(81*rroot+73)/32
    check(rroot==F(283,13) and (3*rmid+2)/8==rroot,'retained four-boundary law and both blocks')
    check(rx[0].denominator==13*186793 and phases((1,1,2,2,2))[0].denominator==13,'retained first test loses 186793 exactly')
    fw=(1,3,2,1,1,2,5,1,1,4,7);fv=(1,1,1,1,1,5)
    fx=phases(fw);fy=phases(fv)
    check(fx[0]==F(1,59) and fy[0]==133*fx[0], 'fresh-prime actual-source identity')
    check((2**sum(fw)-3**len(fw))%5==4 and 2**sum(fv)-3**len(fv)==295,'fresh determinant prime five')
    check(all(x.denominator==1 for x in phases(fw,3,59)+phases(fv,3,59)),'ordinary offset-59 control at every phase')
    out=dict(full_D_witness=witness,coefficients=coeff,source_phases=list(map(str,xs)),
             binary_carry_fold=carryfold,mixed_fold_failure=mixtures,
             three_swap_repairs=repair,controls=controls(),
             retained_four_phase=dict(root=str(rroot),block_end=str(rmid),source_Q=rx[0].denominator,target_Q=13),
             fresh_prime_control=dict(source=fw,target=fv,source_D=2**sum(fw)-3**len(fw),target_D=295,source_Q=59,target_Q=59))
    return out
