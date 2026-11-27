"""Exact first tests of adjacent redistribution and the high-gcd reduction.

The general proof is in the owning claim proof; these tests check the interfaces,
denominator and scope, not a finite proxy for that proof.
"""
from fractions import Fraction as F
from math import gcd
from random import Random
import json
from .diagnostics import nums, core, require


def finite_tests():
    # Exact finite leg and base for the one-site gap lemma used in the
    # symbolic span bound. Its infinite tail also consumes L328.
    for length in range(2,128):
        total=(3**length).bit_length()
        require(2**total-3**length>2**(total-length),'finite one-site gap')
    require(360*128**14<2**126,'one-site gap infinite-tail base')
    require(14*2<128,'one-site gap tail ratio')
    rng=Random(10347)
    count=0
    domain=0
    widest=0
    longest=0
    worst=F(0)
    example=None
    for d in range(4,32):
        ed=(3**d).bit_length()
        dd=2**ed-3**d
        for span in range(2,ed-d+1):
            # Each block varies only its first two exponents, whose sum
            # stays span+2. Allocate the remaining total to fixed columns.
            tail=[1]*(d-2)
            for _ in range(ed-span-d):
                tail[rng.randrange(d-2)]+=1
            exponents=[1,1+span//2,1+span]
            blocks=[[a,span+2-a]+tail for a in exponents]
            require(all(sum(w)==ed for w in blocks),'fixed block sum')
            cs=[nums(w)[1][0] for w in blocks]
            scale=2*3**(d-2)
            base=cs[0]-scale
            require(all(c==base+scale*2**(a-1) for c,a in zip(cs,exponents)),
                    'one-cut affine numerator')
            lengths=[rng.randrange(1,8) for _ in range(3)]
            tags=sum(([i]*n for i,n in enumerate(lengths)),[])
            w=sum((blocks[i] for i in tags),[])
            total_d,ns=nums(w)
            require(total_d>0,'contracting closed word')
            points=[F(n,total_d) for n in ns]
            boundary=points[::d]
            us=[(z-F(base,dd))/scale for z in boundary]
            require(all(u.denominator%2 and u.denominator%3 for u in us),
                    'folded values are integral at two and three')
            require(all(F(1,dd)<=u<=F(2**span,dd) for u in us),
                    'global folded interval')
            require(dd>2**(ed-d)>=2**span,'one-site gap and span budget')
            require(len(set(boundary))>1,'nonconstant boundary values')
            # Verify all boundary pairs, including equality if present.
            for i,z in enumerate(boundary):
                for j in range(i):
                    if z==boundary[j]:
                        continue
                    c=F(core(ns[i*d]-ns[j*d]),total_d)
                    du=us[i]-us[j]
                    cu=F(core(du.numerator),du.denominator)
                    require(c==cu,'two-prime rescaling invariance')
                    require(c<=abs(du)<=F(2**span-1,dd)<1,
                            'subunit pair certificate')
                    worst=max(worst,c)
            # The shift by d differs at exactly the three label changes.
            p=q=0
            delta=[]
            for l in range(1,len(w)):
                p+=w[l-1]
                q+=w[(d+l-1)%len(w)]
                if p!=q:
                    delta.append((l,p-q))
            require(len(delta)==3,'three-cut witness')
            require(len({l%d for l,z in delta})==1 and sum(z for l,z in delta)==0,
                    'single residue-class support')
            # Reconstruct the same invariant from cycle sums for every
            # rotation of this witness, so the block origin is not assumed.
            for shift in range(d):
                ww=w[shift:]+w[:shift]
                pp=qq=0
                sums=[0]*d
                support=[]
                for l in range(1,len(ww)):
                    pp+=ww[l-1]
                    qq+=ww[(d+l-1)%len(ww)]
                    val=pp-qq
                    sums[l%d]+=val
                    if val:
                        support.append(l%d)
                # Only agreeing origins preserve sparse support. Nonzero
                # origins subtract a constant and are deliberately skipped.
                if len(support)<=3:
                    require(all(s==0 for s in sums),'coset-sum cancellation')
                    require(len(set(support))==1,'high-gcd structure')
            count+=1
            domain+=min(points)>1
            widest=max(widest,span)
            longest=max(longest,len(w))
            if example is None:
                example={'d':d,'E_block':ed,'span':span,'run_lengths':lengths,
                         'block_types':blocks,'three_cut_support':delta}
            # Clearing the common unit denominator gives actual integer
            # offset-q rows; no subunit integer pair should be excluded.
            qden=1
            for z in points:
                qden=qden*z.denominator//gcd(qden,z.denominator)
            yy=[int(qden*z) for z in points]
            require(all(2**x*yy[(i+1)%len(w)]==3*yy[i]+qden for i,x in enumerate(w)),
                    'native offset clearing')
            require(all(core(yy[i*d]-yy[j*d])>=1
                        for i in range(len(tags)) for j in range(i)
                        if yy[i*d]!=yy[j*d]),'integer offset pairs survive')
    return {'block_family_cases':count,'all_vertices_gt_one':domain,
            'maximum_span':widest,'maximum_period':longest,
            'maximum_boundary_pair_core':str(worst),'example':example}


if __name__=='__main__':
    print(json.dumps(finite_tests(),indent=2))
