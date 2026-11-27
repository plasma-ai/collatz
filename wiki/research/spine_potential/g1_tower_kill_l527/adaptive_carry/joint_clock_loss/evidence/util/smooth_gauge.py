"""Smooth diagonal coefficient/point rescaling with all local charges retained."""

from checks import require
import json
import random
import sys
from math import gcd
from pathlib import Path


from chain import chain, out, realizer, set_partitions, v2, v3, word_from_blocks
from orbit import orbit_chain, select_chain, anchors_stretches


def check(ch, groups, rng):
    ys=[sum(ch["terms"][i] for i in group) for group in groups]
    C=gcd(*ys)
    p=[y//C for y in ys]
    c=[out(z) for z in p]
    u=[z//cc for z,cc in zip(p,c)]
    r=len(p)
    b=[rng.randrange(41) for _ in range(r)]
    e=[rng.randrange(41) for _ in range(r)]
    b=[z-min(b) for z in b]
    e=[z-min(e) for z in e]
    coeff=[cc*(1<<bb)*3**ee for cc,bb,ee in zip(c,b,e)]
    require(gcd(*coeff)==1, 'smooth_gauge: gcd(*coeff) == 1')
    B=max(bb-v2(z) for bb,z in zip(b,u))
    E=max(ee-v3(z) for ee,z in zip(e,u))
    require(B>=0 and E>=0, 'smooth_gauge: B >= 0 and E >= 0')
    v=[(1<<(B+v2(z)-bb))*3**(E+v3(z)-ee) for z,bb,ee in zip(u,b,e)]
    require(gcd(*v)==1, 'smooth_gauge: gcd(*v) == 1')
    scale=(1<<B)*3**E
    require([a*z for a,z in zip(coeff,v)] == [scale*z for z in p], 'smooth_gauge: [a * z for a, z in zip(coeff, v)] == [scale * z for z in p]')
    require(max(c)<=max(coeff), 'smooth_gauge: max(c) <= max(coeff)')
    require((1<<B)<=max(coeff) and 3**E<=max(coeff), 'smooth_gauge: 1 << B <= max(coeff) and 3 ** E <= max(coeff)')
    require(max(v)<=max(u)*max(coeff)**2, 'smooth_gauge: max(v) <= max(u) * max(coeff) ** 2')
    require(max(u)<=max(v)*max(coeff), 'smooth_gauge: max(u) <= max(v) * max(coeff)')
    require(v2(sum(a*z for a,z in zip(coeff,v))) == ch["K"]-v2(C)+B, "smooth_gauge: v2(sum((a * z for a, z in zip(coeff, v)))) == ch['K'] - v2(C) + B")
    require(gcd(*(a*z for a,z in zip(coeff,v)))==scale, 'smooth_gauge: gcd(*(a * z for a, z in zip(coeff, v))) == scale')
    return 1


if __name__ == "__main__":
    rng=random.Random(3782)
    cases=0
    words=[]
    for ds,sts in [([5,6,7,8,9], [[0]]*4),
                   ([7,8,9,10,11], [[0,1,1,0],[0,1,0],[0,1,1,0],[0,1,0]]),
                   ([7,20,7], [list(map(int,"0010011001001000000")),[0,0,0]])]:
        M=(realizer(word_from_blocks(ds,sts+[[0]]))+1)>>ds[0]
        words.append(chain(ds,sts,M))
    w=orbit_chain(7)+[1,0]*4
    anchors=anchors_stretches(w)
    indices=list(range(min(5,len(anchors)-1)))
    ds,sts,_=select_chain(w,indices)
    words.append(chain(ds,sts,1))
    for ch in words:
        for r in [2,3]:
            if r>len(ch["terms"]):
                continue
            for groups in set_partitions(list(range(len(ch["terms"]))),r):
                for _ in range(20):
                    cases+=check(ch,groups,rng)
    print(json.dumps(dict(exact_rescalings=cases,word_cases=len(words))),flush=True)
