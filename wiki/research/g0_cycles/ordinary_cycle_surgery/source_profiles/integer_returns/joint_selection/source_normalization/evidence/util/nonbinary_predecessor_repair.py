"""Complete one-generation inverse fibres and cross-fibre separator test."""
from __future__ import annotations
import bisect
import json
import itertools
from fractions import Fraction
from quotient_graph_probe import HERE, OUTPUT, source, rho, require
from nonbinary_predecessor_probe import retract, step
from quotient_two_prime_tree import minimum_core


def fibres(xs,c):
    bound=max(xs)+2*c
    seeds=[]
    labels=[]
    for j,y in enumerate(xs):
        require(y%3!=0,'cyclic source has inverse parity')
        a=1 if (2*y-c)%3==0 else 2
        z=(2**a*y-c)//3
        k=0
        while z<bound:
            require(z%2==1 and step(z,c)[0]==y,'exact inverse fibre')
            if z>c:
                seeds.append(z);labels.append((j,a+2*k))
            z=4*z+c;k+=1
    require(len(seeds)==len(set(seeds)),'fibres are disjoint and levels distinct')
    return seeds,labels,bound


def main():
    w=json.loads((HERE/'nonbinary_predecessor_word.json').read_text())['word']
    c,xs,D=source(w)
    seeds,labels,bound=fibres(xs,c)
    ordered=sorted(xs);source_set=set(xs)
    rows=[]
    off_min=None
    for z,label in zip(seeds,labels):
        if z in source_set:continue
        j=bisect.bisect_left(ordered,z)
        delta=min(abs(ordered[q]-z) for q in [j-1,j] if 0<=q<len(ordered))
        if off_min is None or delta<off_min[0]:off_min=(delta,z,label)
        if delta<2*c:rows.append((label,str(Fraction(z,c)),str(Fraction(delta,c))))
    best,zeros,counts=minimum_core(seeds)
    d,i,j,a,b=best
    require(labels[i][0]!=labels[j][0],'chosen repair is cross-fibre')
    y,e=step(d,c)
    small=d<c
    near=d>c and y>c and e==2 and abs(y-d)<2*c
    out=dict(K=len(w),A=sum(w),source_rank=[sum(w)-len(w),sum(e>1 for e in w)],
             bounded_seeds=len(seeds),strict_bound_ratio=str(Fraction(bound,c)),
             off_source_seeds=len(seeds)-len(xs),
             nearest_off_source_ratio=str(Fraction(off_min[0],c)),near_off_seeds=rows,
             min_pair=dict(labels=[labels[i],labels[j]],v2=a,v3=b,ratio=str(Fraction(d,c)),
                           small=small,one_row=near,exponent=e,error_ratio=str(Fraction(abs(y-d),c))),
             zeros=zeros,tree_counts=counts)
    # The exact high-part shift and its correction forcing on the short input.
    v=[3,2,1,1,1,1,4,1,1]
    vc,vxs,vD=source(v);G=vD//vc
    aa=[1 if e%2 else 2 for e in v];kk=[(e-a)//2 for e,a in zip(v,aa)]
    transforms=[]
    for shift in range(len(v)):
        f=[a+2*kk[(i+shift)%len(v)] for i,a in enumerate(aa)]
        transforms.append(dict(shift=shift,word=f,highs=sum(e>1 for e in f),
                               numerator=rho(f),admitted=rho(f)%G==0))
    out['short_shift']=dict(word=v,G=G,c=vc,min_source_ratio=str(Fraction(min(vxs),vc)),
                            source_highs=sum(e>1 for e in v),shifts=transforms)
    strict=[]
    placements=0
    require(sorted(kk)==[0]*7+[1,1], 'declared two high-part positions')
    for positions in itertools.combinations(range(len(v)),2):
        placements+=1
        f=[a+2*(i in positions) for i,a in enumerate(aa)]
        if sum(e>1 for e in f)<3:
            strict.append(dict(positions=positions,word=f,highs=sum(e>1 for e in f),
                               numerator=rho(f),admitted=rho(f)%G==0))
    out['short_shift']['all_permutations']=dict(placements=placements,strict_rows=strict)
    # Complete positivity and all shifts are diagnostics, not a new ordinary premise.
    (OUTPUT / "nonbinary_predecessor_repair.json").write_text(json.dumps(out,indent=2)+'\n')
    print('source rank',out['source_rank'],'bounded seeds',len(seeds),'off-source',out['off_source_seeds'])
    print('minimum off-source gap/c',float(Fraction(out['nearest_off_source_ratio'])),'near candidates',rows)
    print('pair',out['min_pair']['labels'],a,b,float(Fraction(out['min_pair']['ratio'])),small,near)
    print('short shifts',G,vc,float(Fraction(min(vxs),vc)),[(r['shift'],r['highs'],r['admitted']) for r in transforms])
    print('all high-part permutations',placements,strict)


if __name__=='__main__':main()
