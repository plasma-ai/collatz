"""Source-qualified all-weight affine absence on the five-swap word.

Normalize the two literal anchors, then apply the L1057 published-source
reductions to the bipartite set of anchor cores and original numerators.
This checks finite remainders and every tail interface, not source proofs.
"""

from fractions import Fraction
from itertools import product
from pathlib import Path
import importlib.util
import json
import time

from transfer import WORD_PATH,rotations,stripped,require
from anchors import anchors,closest,SWAPS


def main():
    started=time.monotonic()
    word=json.loads(WORD_PATH.read_text())
    for i,j in SWAPS:word[i],word[j]=word[j],word[i]
    d,rs=rotations(word)
    left=anchors(rs,d);right=sorted((r,j) for j,r in enumerate(rs))
    cs=[row[0] for row in left]
    numbers=cs+rs
    spread=(max(numbers)//min(numbers)).bit_length()
    require(d<min(numbers) and max(numbers)<2**512 and spread<=64,
            'state, anchor and source-application size bounds')
    require(len(cs)==355 and spread==28 and max(numbers).bit_length()==510,
            'literal cross-set count and height bounds')
    require(all(n%2 and n%3 for n in numbers),'all compared numerators are 6-units')
    source=WORD_PATH.parent.parent/'main.py'
    spec=importlib.util.spec_from_file_location('l1057_affine_source_helpers',source)
    lib=importlib.util.module_from_spec(spec);spec.loader.exec_module(lib)
    best_zero=min(stripped(c-eps*r) for c,r,eps in product(cs,rs,(-1,1)) if c-eps*r)
    require(best_zero>=d,'complete unweighted normalized cross-pair remainder')
    print(json.dumps({'stage':'normalized','anchor_cores':len(cs),'spread_bits':spread,
                      'minimum':str(Fraction(best_zero,d)),
                      'seconds':time.monotonic()-started}),flush=True)
    finite_axes={}
    for prime,bound in ((2,128),(3,64)):
        best=None;power=1
        for exponent in range(1,bound+1):
            power*=prime
            for c,r in product(cs,rs):
                for n in (c-power*r,c+power*r,power*c-r,power*c+r):
                    if not n:continue
                    value=stripped(n)
                    require(value>=d,'every signed bipartite pure-axis residual is at least D')
                    best=value if best is None else min(best,value)
        finite_axes[prime]=str(Fraction(best,d))
        print(json.dumps({'stage':'finite axis','prime':prime,'minimum':finite_axes[prime],
                          'seconds':time.monotonic()-started}),flush=True)
    same_min=None
    for a,b in product(range(1,spread+1),repeat=2):
        weight=2**a*3**b
        for q,p in ((1,weight),(weight,1)):
            value,_=closest(left,right,q,p)
            require(value is not None and value>=d,'both same-sign mixed orientations')
            same_min=value if same_min is None else min(same_min,value)
    # Equal cores need no logarithm theorem: their residual is c times an
    # S-integer, hence its nonzero norm exceeds D. All other ratios are
    # multiplicatively independent of 2 and 3 separately because both
    # entries are 6-units and the ratio is not 1.
    l3c=[lib.dlog_two_three_power(c,80) for c in cs]
    l3r=[lib.dlog_two_three_power(r,80) for r in rs]
    l2c=[lib.dlog_three_two_power(c,96) for c in cs]
    l2r=[lib.dlog_three_two_power(r,96) for r in rs]
    order3,order2=2*3**79,2**94
    min2,min3=order3,order2
    equal=0
    for i,c in enumerate(cs):
        for j,r in enumerate(rs):
            if c==r:
                equal+=1
                continue
            for direction,epsilon in product((1,-1),(-1,1)):
                residue=(direction*(l3c[i]-l3r[j])+(0 if epsilon==1 else order3//2))%order3
                if residue:min2=min(min2,residue)
                require(not 129<=residue<10**12,'no signed bipartite 2-axis tail residue')
                if l2c[i][0]!=epsilon*l2r[j][0]:continue
                residue=(direction*(l2c[i][1]-l2r[j][1]))%order2
                if residue:min3=min(min3,residue)
                require(not 65<=residue<10**12,'no signed bipartite 3-axis tail residue')
    print(json.dumps({'stage':'axis tails','least_positive_residues':[min2,min3],
                      'equal_core_pairs':equal,'seconds':time.monotonic()-started}),flush=True)
    p,q=3864812267597295609689840565,2438425051595107335801557824
    error=max(abs(q*t-p) for t in lib.log2(3))
    logs_c=[lib.log2(c) for c in cs];logs_r=[lib.log2(r) for r in rs]
    eta=Fraction(1);worst=None
    for i,c in enumerate(cs):
        for j,r in enumerate(rs):
            if c==r:continue
            lo=q*(logs_c[i][0]-logs_r[j][1])
            hi=q*(logs_c[i][1]-logs_r[j][0])
            margin=lib.integer_distance_lower(lo,hi)-10**20*error
            if margin<eta:eta,worst=margin,(left[i][1:3],j)
    require(eta>0,'positive certified bipartite inhomogeneous margin')
    eta_floor=Fraction(eta.numerator*10**12//eta.denominator,10**12)
    require(eta_floor>0 and eta>eta_floor,'strict displayed rational margin')
    cutoff=0
    while 3**cutoff*eta_floor<=3*q:cutoff+=1
    require(lib.ln(2*10**20+spread+1)[1]<62*lib.PREC,
            'same 10^20 source cutoff with the enlarged bipartite spread')
    opposite_min=None
    for t in range(1,cutoff):
        for a in range(1,2*t+spread+2):
            for q0,p0 in ((3**t,2**a),(2**a,3**t)):
                value,_=closest(left,right,q0,p0)
                require(value is not None and value>=d,'both opposite-sign mixed finite orientations')
                opposite_min=value if opposite_min is None else min(opposite_min,value)
    require(equal==0 and cutoff==73 and eta_floor==Fraction(277961,10**12),
            'displayed exact tail reduction')
    require(all(Fraction(v)==1 for v in finite_axes.values()) and same_min==d and opposite_min==d,
            'displayed exact finite minima')
    result={'swaps':SWAPS,'K':len(word),'A':sum(word),'D':str(d),
            'anchor_cores':len(cs),'equal_core_pairs':equal,'spread_bits':spread,
            'max_numerator_bits':max(numbers).bit_length(),
            'unweighted_minimum':str(Fraction(best_zero,d)),
            'axis_minima':finite_axes,'axis_least_residues':[min2,min3],
            'same_sign_mixed_minimum':str(Fraction(same_min,d)),
            'opposite_sign_mixed_minimum':str(Fraction(opposite_min,d)),
            'eta_lower':str(eta_floor),'mixed_cutoff':cutoff,'worst_pair':worst,
            'seconds':time.monotonic()-started,
            'standing':'All weights excluded conditional on the published Bugeaud-Laurent and Matveev bounds specialized in L1057; author check only.'}
    print(json.dumps(result,indent=2),flush=True)


if __name__=='__main__':main()
