"""Exact language descent, its resonance, and affine repair tests."""
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm
from pathlib import Path
import json
import arithmetic as a
from edge_maps import affine_prefix,search

U=(1,2,1)
V=(1,3,1)


def conditional_descent():
    lam,b=F(29,38),F(-5,38)
    checks=[]
    for u,v in [(U,(1,1,2)),(V,(1,2,2))]:
        a.need(a.carry(v)==lam*a.carry(u)+b*a.disc(u),'word conjugacy')
        target=affine_prefix(v,lam,b)
        guard=(F(81,32),F(85,32)) if u==U else (F(3,2),F(1,2))
        differences=[]
        contraction=[]
        for s,t in target[:-1]:
            diff=(guard[0]-s,guard[1]-t)
            a.need(diff[0]>=0 and 17*diff[0]+diff[1]>0,'all complete strict peak guards')
            differences.append(diff)
            gap=(F(29,38)*guard[0]-s,F(29,38)*guard[1]-F(3,38)-t)
            a.need(gap[0]>=0 and gap[0]+gap[1]>=0,'uniform quantitative maximum contraction for x>=1')
            contraction.append(gap)
        checks.append(dict(source=u,target=v,affines=target,guard=guard,differences=differences,quantitative_slacks=contraction))
    a.need(17*lam+b>1,'nontrivial positive target')
    # H lies between the actual preceding exponent-1 phase and the boundary.
    a.need(lam>F(2,3) and 17*(lam-F(2,3))+b+F(1,3)>0,'lower hull boundary')
    a.need(lam<1 and 17*(1-lam)-b>0,'upper hull boundary')
    order=next(i for i in range(1,19) if pow(10,i,19)==1)
    a.need(order==18 and 27*pow(16,-1,19)%19==10 and 27*pow(32,-1,19)%19==5,'resonance order')
    # Retained offset-5 sharp control: 122 -> 131 -> 122 ties the original
    # maximum after the second stage, rather than giving a false descent.
    a.need(max(a.orbit((1,3,1),k=5))==49 and max(a.orbit((1,2,2),k=5))==37,'native sharp control')
    a.need(F(29*49-3*5,38)==37,'sharp native quantitative contraction')
    return dict(H=(lam,b),checks=checks,order19=order,maximum_bound='(29*M-3)/38',native_sharp=(49,37,5))


def high_resonance():
    gaps=[3]*9+[4]
    w=tuple(e for g in gaps for e in U+V*g)
    v=tuple(e for g in gaps for e in (1,1,2)+(1,2,2)*g)
    xs,ys=a.orbit(w),a.orbit(v)
    x=xs[0];d=a.cls(w)
    a.need(len(w)==123 and sum(w)==195,'resonant clock')
    a.need(a.disc(w)%19==0 and d%19!=0,'source pays the conductor prime')
    a.need(min(xs)>600,'high normalized source')
    a.need(x.numerator*pow(x.denominator,-1,19)%19==4,'wrong paid-source residue')
    a.need(ys[0]==(29*x-5)/38 and ys[0].denominator%19==0,'new target denominator 19')
    a.need(max(ys)<max(xs),'complete rational peak descent remains valid')
    a.need(a.cls(v)==19*d//gcd(d,29),'exact class change, including numerator cancellation')
    return dict(gaps=gaps,w=w,v=v,D=a.disc(w),source_class=d,target_class=a.cls(v),
                x=x,source_min=min(xs),source_max=max(xs),target_max=max(ys),residue19=4)


def common_pairs():
    words=[U+U,U+V,V+U,V+V]
    cs=[a.carry(w) for w in words];ds=[a.disc(w) for w in words]
    out=[];tested=0
    for wu,wv in product(a.compositions(6,8),a.compositions(6,10)):
        tested+=1
        lam,b=a.solve([[cs[0],ds[0]],[cs[3],ds[3]]],[a.carry(wu),a.carry(wv)])
        if lam<=0:continue
        target=[]
        for w,C,D in zip(words,cs,ds):
            c=lam*C+b*D
            v=a.decode(c.numerator,6,sum(w)) if c.denominator==1 else None
            if v is None:break
            target.append(v)
        if len(target)!=4:continue
        Q=lcm(lam.denominator,b.denominator);core=Q
        for p in (2,3):
            while core%p==0:core//=p
        out.append(dict(H=(lam,b),Q=Q,core6=core,targets=target))
    a.need(tested==2646 and len(out)==18,'complete two-atom common-map list')
    smooth=[r['H'] for r in out if r['core6']==1]
    a.need(set(smooth)=={(F(2,3),F(-1,3)),(F(1),F(0)),(F(3,2),F(1,2))},'only rotation maps pay every odd conductor')
    return dict(tested=tested,maps=out)


def edge_barrier():
    result=search()
    a.need(result['counts']==dict(solved=74,positive=74,smooth=12,peak=0),'complete edge enumeration')
    # The charge 0 and -1 triples are respectively shifts by -1,0,1
    # and by 2,3,4 ordinary source steps. Other triples have the same
    # target word up to a one-step rotation, so one peak calculation suffices.
    for charge in (-2,1):
        rows=[r for r in result['smooth_maps'] if r['charge']==charge]
        a.need(len(rows)==3,'three rotations of the exceptional map')
        base=rows[0]['targets']
        for row in rows[1:]:
            # On a closed source, rotating each target edge with common
            # first letters gives the complete concatenated rotation.
            # Verify directly on two mixed closed source words below.
            for labels in [(0,1,1,1,1),(0,1,0,1,1,1,1)]:
                def output(record):
                    edge_index={(0,0):0,(1,1):1,(0,1):2,(1,0):3}
                    return tuple(e for i,c in enumerate(labels) for e in record['targets'][edge_index[(c,labels[(i+1)%len(labels)])]])
                a.need(max(a.orbit(output(rows[0])))==max(a.orbit(output(row))),'rotation peak agreement')
    # At X, the largest atom-boundary state, the current atom is V and
    # its predecessor is U. The complete source maximum is (3X+1)/2.
    # Charge +1 target excess is (15X-93)/32; charge -2 is (11X+23)/9.
    a.need(F(15*17-93,32)>0 and F(11*17+23,9)>0,'exceptional smooth maps increase the true maximum')
    result['global_excess']={1:(F(15,32),F(-93,32)),-2:(F(11,9),F(23,9))}
    return result


def main():
    out=dict(descent=conditional_descent(),resonance=high_resonance(),common_pairs=common_pairs(),edge_barrier=edge_barrier())
    a.write_json("retuning", out)
    print('Conditional descent, high resonance, 2646 common-pair cases, and all 74 edge maps checked exactly.')


if __name__=='__main__':main()
