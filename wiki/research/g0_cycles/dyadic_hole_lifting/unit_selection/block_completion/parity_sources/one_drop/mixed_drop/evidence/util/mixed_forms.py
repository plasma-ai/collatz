"""Exact mixed-source tests for matched-top transport and ordinary size."""
from pathlib import Path
from collections import Counter
from itertools import combinations
from math import gcd
import json
import random
import sys

from closing_entropy import mixed_word, require, g, literal, BLOCKS

EVIDENCE = Path(__file__).resolve().parents[1]
UTIL = EVIDENCE.parents[1] / 'evidence' / 'util'
sys.path.insert(0, str(UTIL))
import matched_top
import projection
from source import canonical, strip, val
from forms import bounded


def word_adapter(seed):
    w,tau=mixed_word(seed)
    return w,len(tau),w[-1]


def transport(seed):
    w,tau=mixed_word(seed)
    src=literal(w)
    H=min(src['h'])
    B=next(b for b in range(H+35,H+100) if len(src['byh'][b])>=2)
    b,bp=src['byh'][B][:2]
    if b>bp:
        b,bp=bp,b
    P=[g.mpq(1)]
    for e in w:
        P.append(3*P[-1]/(1<<e))
    rho=P[-1]
    R=P[bp]-P[b]
    choices=[]
    for side,predicate in [('before',lambda j:4*j+4<=b),('after',lambda j:4*j>bp)]:
        block=next(j for j,t in enumerate(tau) if not t and predicate(j))
        start=4*block
        old=tuple(w[start:start+4])
        new=next(v for v in BLOCKS if v!=old)
        old_beta=(65,89,125,179)[BLOCKS.index(old)]
        new_beta=(65,89,125,179)[BLOCKS.index(new)]
        offset=g.mpq(new_beta-old_beta,64)
        expected=offset*R/((1-rho)*P[start+4])*(rho if side=='after' else 1)
        altered=list(w)
        altered[start:start+4]=new
        other=literal(altered)
        actual=g.mpq(other['n'][bp]-other['n'][b]-src['n'][bp]+src['n'][b],src['D'])
        require(actual==expected,'full cyclic response with fixed mixed block types')
        choices.append(dict(side=side,block=block,exact=True))
    # Responses of a selected ten-spaced free subsequence stay separated.
    free=[j for j in range(min(500,len(tau))) if not tau[j]]
    selected=[]
    for j in free:
        if not selected or j-selected[-1]>=10:
            selected.append(j)
    for i,j in zip(selected,selected[1:]):
        require(P[4*j+4]/P[4*i+4]*g.mpq(24,54)>3,'uniform fair-pair response separation')
    return dict(seed=seed,labels=[b,bp],height=B,responses=choices,separated_free_blocks=len(selected))


def collapse_local(src,vec):
    labs=sorted(i for i,c in vec.items() if c)
    f,z=labs[0],labs[-1]
    p,b=g.mpq(1),g.mpq(0)
    A,C=g.mpq(0),g.mpq(0)
    for i in range(f,z+1):
        if i in vec:
            A+=vec[i]*p
            C+=vec[i]*b
        if i<z:
            p,b=3*p/(1<<src['w'][i]),(3*b+1)/(1<<src['w'][i])
    return A,C


def ordinary(seed):
    w,tau=mixed_word(seed)
    src=literal(w)
    rng=random.Random(seed+10000)
    H=min(src['h'])
    J=H+100
    pool=[i for h in range(H+5,J+1) for i in src['byh'][h]]
    stats=Counter()
    smallest={}
    constants=[]
    # Sample complete primitive original forms, including inactive anchors.
    for _ in range(4000):
        labs=rng.sample(pool,3)
        tri=canonical(src,labs)
        forms=[('triangle',tri)]
        anchors=[(t,s) for t in labs for s in src['byh'][src['h'][t]] if s!=t]
        if anchors:
            t,s=rng.choice(anchors)
            p,q=rng.choice([(p,q) for p in (-3,-2,-1,1,2,3) for q in (1,2,3) if gcd(p,q)==1])
            vec,divisor=bounded(tri,(s,t),p,q)
            forms.append(('bounded',vec))
            if len(set(src['h'][i] for i in labs))==3:
                require(divisor<=abs(p),'primitive divisor for three-height bounded form')
            stats['inactive_anchor']+=tri.get(t,0)==0
        for kind,vec in forms:
            vec={i:c for i,c in vec.items() if c}
            if not vec:
                continue
            stats[kind]+=1
            z=sum(c*src['n'][i] for i,c in vec.items())
            if not z:
                stats[kind+'_zero']+=1
                continue
            top=max(src['h'][i] for i in vec)
            ratio=g.mpq(abs(z),src['D']*(g.mpz(1)<<top))
            if ratio<g.mpq(1,16):
                A,C=collapse_local(src,vec)
                if not A:
                    require(C.denominator==1,'formal local constant is an integer')
                    require(strip(z)>=src['D'],'constant is not strict')
                    stats[kind+'_constant']+=1
                    if len(constants)<8:
                        constants.append(dict(kind=kind,labels=sorted(vec),coefficients=[int(vec[i]) for i in sorted(vec)],constant=str(C)))
                    continue
            if kind not in smallest or ratio<g.mpq(smallest[kind]['ratio']):
                smallest[kind]=dict(ratio=str(ratio),log2_ratio=float(g.log2(ratio)),
                                    labels=sorted(vec),coefficients=[int(vec[i]) for i in sorted(vec)],height=top)
    return dict(seed=seed,stats=dict(stats),smallest=smallest,constants=constants)


def main():
    matched_top.uod_word=word_adapter
    matched_top.require=require
    projection.uod_word=word_adapter
    projection.require=require
    out={'matched':[],'projection':[],'transport':[],'ordinary':[]}
    for seed in (10,27,2473):
        out['matched'].append(matched_top.run(seed))
        out['projection'].append(projection.run(seed))
        out['transport'].append(transport(seed))
        out['ordinary'].append(ordinary(seed))
        print('completed',seed,flush=True)
    Path(sys.argv[1]).write_text(json.dumps(out,indent=2))
    print('all passed',flush=True)


if __name__=='__main__':
    main()
