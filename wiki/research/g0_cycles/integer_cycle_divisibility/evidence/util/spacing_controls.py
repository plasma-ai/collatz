"""Replay exact spacing and rotation witnesses, using only the standard library.

This checks exact finite counterexamples, not the cycle conjecture. Expected
runtime: a few seconds. All obligations survive python -O. No search or
shared corpus module is imported; the retained spacing_controls.json asset is the only input.
"""
from collections import Counter
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import json


def require(condition, message):
    if not condition:
        raise ValueError(message)


def cycle(word, multiplier=3, offset=1):
    A, K = len(word), sum(word)
    delta = 2**A - multiplier**K
    positions = [j for j,b in enumerate(word) if b]
    rho = sum(multiplier**(K-1-i)*2**q for i,q in enumerate(positions))
    x = F(offset*rho,delta)
    first = x
    values = []
    for b in word:
        require(x.denominator%2 == 1 and x.numerator%2 == b, 'actual parity')
        values.append(x)
        x = (multiplier*x+offset)/2 if b else x/2
    require(x == first, 'exact return')
    return delta, values


def contexts(word,j,k):
    A = len(word)
    r = 0
    while r < A and word[(j+r)%A] == word[(k+r)%A]:
        r += 1
    rp = o = 0
    while rp < A and word[(j-1-rp)%A] == word[(k-1-rp)%A]:
        o += word[(j-1-rp)%A]
        rp += 1
    require(r < A and rp < A, 'distinct rotations')
    return r,rp,o


def spacing(word,values,multiplier=3,at_minimum=False):
    A = len(word)
    D = lcm(*(x.denominator for x in values))
    require(gcd(D,2*multiplier) == 1,'denominator prime to the branch factors')
    anchor = min(range(A),key=lambda j:values[j])
    best = None
    count = 0
    for j in range(A):
        for k in range(j+1,A):
            if at_minimum and anchor not in (j,k):
                continue
            require(values[j] != values[k], 'primitive rational orbit')
            r,rp,o = contexts(word,j,k)
            ratio = abs(values[j]-values[k])/(2**r*multiplier**o)
            require((D*ratio).denominator == 1,'two-sided rational congruence')
            row = (ratio,j,k,r,rp,o)
            if best is None or row < best:
                best = row
            count += 1
    return count,best


def minimum_ordering(word,values):
    A = len(word)
    j = min(range(A),key=lambda j:values[j])
    y = values[j]
    require(y > 1 and word[j] == 1 and word[(j+1)%A] == 1,
            'minimum starts with two odd branches')
    require(word[(j-1)%A] == 0 and values[(j-1)%A] == 2*y,
            'actual predecessor of the minimum')
    c = o = tested = 0
    for r in range(1,A+1):
        if word[(j+r-1)%A]:
            c = 3*c+2**(r-1)
            o += 1
        den = 2**r-3**o
        require(values[(j+r)%A] == (3**o*y+c)/2**r,'actual prefix transport')
        if den > 0:
            require(y <= F(c,den),'contracting prefix fixed-point ordering')
            tested += 1
    require(F(c,den) == y,'full prefix attains the minimum bound')
    longest_run = 0
    for j in range(A):
        if not word[j]:
            continue
        p = 0
        while p < A and word[(j+p)%A]:
            p += 1
        require(values[j] >= 2**p-1,'all odd-run integer size bounds')
        longest_run = max(longest_run,p)
    return dict(anchor=values.index(y), contracting_prefixes=tested,longest_odd_run=longest_run)


def check_far(data,all_pairs):
    word = list(map(int,data['word']))
    A,K,h,u = data['A'],data['K'],data['h'],data['u']
    require((len(word),sum(word)) == (A,K),'cell counts')
    require(A*h-K*u == 1 and 2**u > 3**h,'far Bezout choice')
    delta,values = cycle(word)
    require(delta > 0 and min(values) == F(data['minimum']),'positive minimum')
    require(values[0].denominator > 1,'not an integral cycle')
    count,best = spacing(word,values)
    count_min,best_min = spacing(word,values,at_minimum=True)
    if all_pairs:
        require(best[0] == F(data['spacing_minimum']) and best[0] > 1,'every unit spacing')
        require(list(best[1:]) == data['spacing_pair'],'worst pair')
        require(count == A*(A-1)//2,'complete pair coverage')
        ordering = minimum_ordering(word,values)
    else:
        require(best_min[0] == F(data['spacing_minimum_at_minimum']) and best_min[0] > 1,
                'every minimum-partner spacing')
        require(best[0] == F(data['spacing_minimum_all_pairs']) and best[0] < 1,
                'violation away from minimum')
        ordering = None
    return dict(A=A,K=K,point=str(values[0]),denominator=values[0].denominator,
                minimum=str(min(values)),pairs=count,minimum_pairs=count_min,
                spacing=str(best[0]),minimum_spacing=str(best_min[0]),
                pair=list(best[1:]),ordering=ordering)


def check_near(data):
    A,qs = data['A'],data['q']
    K=len(qs);h=pow(A,-1,K);u=(A*h-1)//K
    require(3**h > 2**u,'near choice')
    word = [int(i in qs) for i in range(A)]
    delta,values = cycle(word)
    ys = [values[i] for i in qs]
    if 'point' in data:
        require(ys[0] == F(data['point']),'original point')
    C=[A*i//K for i in range(K+1)]
    cs=[C[i+1]-C[i] for i in range(K)]
    heights=[qs[i]-C[i] for i in range(K)]
    aa=[2**(d-min(heights)) for d in heights]
    left=[2*a for a in aa]
    right=[(1 if A*i%K == 0 else 2)*aa[(i-h)%K] for i in range(K)]
    G=gcd(*(left+right))
    if 'primitive_coefficient_divisor' in data:
        require(G == data['primitive_coefficient_divisor'],'primitive coefficient clearing')
    bs=[(left[i]-right[i])//G for i in range(K)]
    xs=[(left[i]*ys[i]-right[i]*ys[(i-h)%K])/G for i in range(K)]
    require(min(xs)>0,'near transform positivity')
    D=lcm(*(x.denominator for x in xs))
    require(D == ys[0].denominator,'actual denominator retained')
    labels=list(zip(cs,bs))
    count=matched=0;best=None
    for i in range(K):
        require(2**cs[i]*xs[(i+1)%K] == 3*xs[i]+bs[i],'actual source recurrence')
        for j in range(i+1,K):
            require(xs[i] != xs[j],'distinct transformed entries')
            r=s=0
            while r<K and labels[(i+r)%K] == labels[(j+r)%K]:
                s += cs[(i+r)%K]
                r += 1
            t=0
            while t<K and labels[(i-1-t)%K] == labels[(j-1-t)%K]:
                t += 1
            require(r<K and t<K,'distinct labelled contexts')
            ratio=abs(xs[i]-xs[j])/(2**s*3**t)
            require((D*ratio).denominator == 1,'source-aware rational congruence')
            row=(ratio,i,j,r,s,t)
            if best is None or row<best:
                best=row
            matched += bool(s+t)
            count += 1
    if 'spacing_minimum' in data:
        require(best[0] == F(data['spacing_minimum']) and best[0]>1,'all source-aware unit spacings')
    require(matched>0,'nonempty repeated-source test')
    _,old=spacing(word,values)
    require(old[0] == F(data['original_spacing_minimum']),'original spacing minimum')
    require((old[0]>1) == data.get('original_passes',False),'original spacing scope')
    not_unit = any(2**cs[i]*xs[(i+1)%K] != 3*xs[i]+1 for i in range(K))
    require(not_unit,'the source word is not the unit-source word')
    return dict(A=A,K=K,h=h,u=u,denominator=D,G=G,source=bs,
                pairs=count,matched_pairs=matched,minimum=str(min(xs)),spacing=str(best[0]),
                original_spacing=str(old[0]),pair=list(best[1:]))


def check_joint(data):
    result=check_near(data)
    anchors=[]
    for q in data['q']:
        rotated=dict(A=data['A'],q=sorted((p-q)%data['A'] for p in data['q']),
                     original_spacing_minimum=data['original_spacing_minimum'],original_passes=True)
        anchors.append(F(check_near(rotated)['spacing']))
    require(min(anchors) == F(data['anchor_minimum']),'all-anchor spacing minimum')
    require(sum(x>=1 for x in anchors) == data['anchors_passing'],'all-anchor passing count')
    result.update(anchors=len(anchors),anchors_passing=sum(x>=1 for x in anchors),
                  anchor_minimum=str(min(anchors)))
    return result


def check_rotation(data):
    word=list(map(int,data['word']));A=len(word)
    delta,values=cycle(word)
    nums=[int(x*delta) for x in values]
    require(all(x*delta == n for x,n in zip(values,nums)),'integer conductor numerators')
    residues=[n%delta for n in nums]
    require(delta == data['Delta'] and nums == data['numerators']
            and residues == data['residues'],'word-rotation residue data')
    energy=sum(c*c for c in Counter(residues).values())
    require(energy == data['collision_energy'] < A*A,'magnitude-based energy certificate')
    shifted=[(r-residues[0])%delta for r in residues]
    require(shifted == data['translated_residues'] and 0<shifted.count(0)<A,
            'translation destroys full-rotation zero multiplicity')
    # Cyclic autocorrelation determines the squared Fourier magnitudes. Check
    # the translation invariance as an integer identity, avoiding complex floats.
    differences=lambda rs:Counter((a-b)%delta for a in rs for b in rs)
    require(differences(residues) == differences(shifted),'all squared Fourier magnitudes agree')
    require(0 not in residues,'zero exclusion')
    return dict(A=A,Delta=delta,energy=energy,zero_multiplicity=A,translated_zero=shifted.count(0))


def control(start,m,d):
    xs=[];x=start
    while x not in xs and len(xs)<100:
        xs.append(x)
        x=(m*x+d)//2 if x%2 else x//2
    require(x == start,'control has no transient')
    word=[x%2 for x in xs]
    _,computed=cycle(word,m,d)
    require(computed == xs,'control reconstruction')
    if len(xs)>1:
        count,best=spacing(word,computed,m)
        require(best[0]>=1 and best[0].denominator == 1,'control integer spacings')
        return dict(start=start,m=m,d=d,A=len(xs),pairs=count,spacing=str(best[0]))
    return dict(start=start,m=m,d=d,A=1,pairs=0)


def main():
    data=json.loads((Path(__file__).resolve().parents[1] / 'assets' / 'spacing_controls.json').read_text())
    report=dict(
        far_all_pairs=check_far(data['far_all_pairs'],True),
        far_minimum_partner=check_far(data['far_minimum_partner'],False),
        near_transformed_pairs=check_near(data['near_transformed_pairs']),
        near_joint_pairs=check_joint(data['near_joint_pairs']),
        rotation_magnitudes=check_rotation(data['rotation_magnitudes']),
        controls=[control(s,m,d) for s,m,d in
                  [(1,3,1),(5,3,-1),(17,3,-1),(-1,3,1),(-5,3,1),(-17,3,1),
                   (1,5,1),(13,5,1),(17,5,1)]]
    )
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
