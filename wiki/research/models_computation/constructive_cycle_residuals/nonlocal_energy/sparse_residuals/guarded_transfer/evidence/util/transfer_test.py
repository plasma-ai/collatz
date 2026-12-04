"""Exact two-fibre count for the repaired pair-sum transfer and a cylinder."""

from common import ASSETS, LOCAL_WORD, OUTPUT, require
import json
import math
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

from source import source

ROOT = OUTPUT
w=json.loads((ASSETS/'near_critical_word.json').read_text())
D,ns,ls=source(w)
ix=sorted(range(len(ns)),key=ns.__getitem__)[:400]
images=Counter(ns[ix[i]]+ns[ix[j]] for i in range(len(ix)) for j in range(i,len(ix)))
M=2*3**7
groups=defaultdict(list)
for N,count in images.items():groups[N%M].append((N,count))
zero=sum(c*c for c in images.values())
near=0; spans=0; adjacent=0
for group in groups.values():
    group.sort()
    spans+=group[-1][0]-group[0][0]
    left=0; count=0
    for right,(N,m) in enumerate(group):
        while group[left][0]<=N-M*D:
            count-=group[left][1]; left+=1
        near+=2*m*count
        count+=m
        if right and N-group[right-1][0]<M*D: adjacent+=1
gap_count=len(images)-len(groups)
require((near>0 and spans>=M*D*gap_count), 'transfer_test: 31')

# Every coordinate of the quad is an affine dyadic function of x159.
start=159
aff={start:(Fraction(1),Fraction(0))}
A,B=aff[start]
for i in range(start,184):
    A=3*A/(1<<w[i]); B=(3*B+1)/(1<<w[i])
    aff[i+1]=(A,B)
qa,qb=aff[181][0]/8,(aff[181][1]+1)/8
alpha=aff[161][0]+qa-aff[159][0]-aff[167][0]
beta=aff[161][1]+qb-aff[159][1]-aff[167][1]
F=Fraction(ns[161]+ns[ls.index('q181')]-ns[159]-ns[167],D)
require((F==alpha*Fraction(ns[start],D)+beta and alpha>0), 'transfer_test: 44')
lo,hi=-beta/alpha,(M-beta)/alpha
require((lo<Fraction(ns[start],D)<hi), 'transfer_test: 46')
# Seven preceding source edges fix x159 modulo 3^7; eight certify exactness.
depths=[]
for t in (7,8):
    aa,bb,den=1,0,1
    for i in range(start-t,start):
        bb=3*bb+den; aa*=3; den<<=w[i]
    residue=bb*pow(den,-1,3**t)%(3**t)
    mod=3**t
    val=(alpha.numerator*pow(alpha.denominator,-1,mod)*residue+
         beta.numerator*pow(beta.denominator,-1,mod))%mod
    depths.append(dict(t=t,residue=residue,F_residue=val))
require((depths[0]['F_residue']==0 and depths[1]['F_residue']!=0), 'transfer_test: 58')
out=dict(pool_size=400,pair_coefficient_vectors=400*401//2,
         distinct_pair_images=len(images),residue_buckets=len(groups),modulus=M,
         ordered_zero_fibre=zero,ordered_strict_band=near,
         nonzero_adjacent_gaps=adjacent,
         averaged_span_ratio=float(Fraction(spans,M*D*gap_count)),
         cylinder=dict(start=start,alpha=str(alpha),beta=str(beta),
                       positive_interval=[str(lo),str(hi)],
                       endpoint_decimals=[float(lo),float(hi)],
                       actual_start=float(Fraction(ns[start],D)),
                       backward_residues=depths,v2=1,v3=7))
(ROOT/'transfer_test.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out))
