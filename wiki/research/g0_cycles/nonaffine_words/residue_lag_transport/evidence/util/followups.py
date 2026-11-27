"""Residual first tests: primitive-factor coupling, exact spacings, native
transport, and full-support dyadic candidates. All searches are bounded.
"""
from fractions import Fraction as Q
from pathlib import Path
from math import gcd
import json
import random
import sys

ROOT=Path(__file__).resolve().parents[7]; OUT=Path(__file__).resolve().parents[1] / 'output'
sys.path.insert(0,str(ROOT/'wiki/research/g0_cycles/nonaffine_words/positive_convolution/evidence/util'))
from convolution import Cone, canonical, conductor, corrections, guards, numerator, orbit, prefixes, primitive
sys.path.insert(0,str(Path(__file__).resolve().parent))
from checks import necklaces
from mixtures import block_mass, search
from checks import require
import proposals as ugc


def floor_check():
    good={1}; largest=1
    for x in range(1,330750,2):
        y=x; path=[]
        while y not in good:
            path.append(y); z=3*y+1; y=z//(z&-z)
            largest=max(largest,y)
        good.update(path)
    return dict(odd_starts=165375,upper_exclusive=330750,largest_odd_seen=largest)


def primitive_coupling():
    out=[]
    for k,a in [(6,10),(10,16),(12,20)]:
        E=2**(a//2)+3**(k//2); D=conductor((a-k+1,)+(1,)*(k-1))
        ws=necklaces(k,a); sub=[w for w in ws if numerator(w)%E==0]
        rows=[]
        for w in sub:
            stats,succ=search(w)
            rows.append(dict(word=w,block_mass=block_mass(w),mixture_stats=stats,
                             mixture_witnesses=succ))
        out.append(dict(K=k,A=a,D=D,upper_factor=E,words=len(ws),
                        upper_admitted=len(sub),both_admitted=sum(numerator(w)%D==0 for w in ws),
                        block_hits=sum(r['block_mass'] for r in rows),
                        dyadic_hits=sum(bool(r['mixture_witnesses']) for r in rows),rows=rows))
        print('primitive coupling',k,a,'total',len(ws),'E-admitted',len(sub),
              'block',out[-1]['block_hits'],'dyadic',out[-1]['dyadic_hits'],flush=True)
    return out


def full_support_dyadic():
    rng=random.Random(382202910)
    def word(k,a):
        cuts=sorted(rng.sample(range(1,a),k-1))
        return canonical(tuple(y-x for x,y in zip([0]+cuts,cuts+[a])))
    out=[]
    for k,a in [(20,32),(29,46),(41,65)]:
        for sample in range(2):
            w=word(k,a); cone=Cone(w)
            odd=cone.scale//(cone.scale & -cone.scale)
            f=canonical(tuple((j+1)*a//k-j*a//k for j in range(k)))
            H=prefixes(f)
            n=dy=nonneg=guarded=0; witnesses=[]
            for cs in ugc.candidates(cone,w,f):
                n+=1
                rhs=[pow(3,c,odd)*pow(2,H(j-c),odd)%odd for j,c in enumerate(cs)] if odd>1 else [0]*k
                if odd>1 and any(sum(x*y for x,y in zip(row,rhs))%odd for row in cone.integer_inverse):
                    continue
                dy+=1
                beta=cone.solve(f,cs)
                require(all(b.denominator & (b.denominator-1)==0 for b in beta), 'exact retained arithmetic')
                if min(beta)<0 or not any(beta): continue
                nonneg+=1
                beta,lam,X,Y=cone.admit(f,cs,beta)
                g,o,E=guards(w,f,cs,beta)
                guarded+=min(g,o)<2
                witnesses.append(dict(carries=cs,guard=[str(g),str(o)]))
            out.append(dict(K=k,A=a,word=w,target=f,candidates=n,dyadic=dy,
                            nonnegative=nonneg,guarded=guarded,witnesses=witnesses,
                            inverse_scale_odd=odd))
            print('full dyadic',k,a,sample,'candidates',n,'dyadic',dy,'positive',nonneg,'guarded',guarded,flush=True)
    return out


def actual_spacing(seed=1):
    rng=random.Random(seed); k,a=17,27
    cuts=sorted(rng.sample(range(1,a),k-1))
    w=canonical(tuple(y-x for x,y in zip([0]+cuts,cuts+[a])))
    f=canonical(tuple((j+1)*a//k-j*a//k for j in range(k)))
    cone=Cone(w); H=prefixes(f); n=pos=basic=exact=0; witness=None
    for cs in ugc.candidates(cone,w,f):
        n+=1
        hs=[H(j-c) for j,c in enumerate(cs)]; off=max(0,-min(hs))
        rhs=[3**c*2**(h+off) for c,h in zip(cs,hs)]
        ns=[sum(x*y for x,y in zip(row,rhs)) for row in cone.integer_inverse]
        if min(ns)<0: continue
        den=cone.scale*2**off
        if any(gcd(den//gcd(x,den),cone.D)>1 for x in ns): continue
        beta,lam,X,Y=cone.admit(f,cs)
        pos+=1
        g,o,E=guards(w,f,cs,beta)
        basic+=min(g,o)<2
        exact+=max(Y)<max(X)+2
        if witness is None:
            witness=dict(carries=cs,old_guards=[str(g),str(o)],
                         actual_guard=str(max(Y)-max(X)),source_max=str(max(X)),target_max=str(max(Y)),
                         dyadic=all(b.denominator & (b.denominator-1)==0 for b in beta))
    return dict(seed=seed,word=w,target=f,candidates=n,nonnegative_unit=pos,basic_guarded=basic,
                actual_guarded=exact,witness=witness)


def native_all():
    bank=json.loads((ROOT/'wiki/research/g0_cycles/nonaffine_words/native_traces/evidence/assets/plus_sources.json').read_text())
    # Reindexing is an algebraic full-modulus proof, so every bank entry is
    # tested with four coefficient vectors, without pretending to construct f.
    count=0
    for row in bank:
        w=tuple(row['word']); d=row['d']; k=len(w); D=conductor(w); C=numerator(w); S=prefixes(w)
        require(d*C%D==0, 'exact retained arithmetic')
        b=5
        while gcd(b,D)>1: b+=2
        for beta in ((Q(1),Q(1)),(Q(1,2),Q(3,4)),(Q(1,b),Q(2,b)),(Q(0),Q(5,8))):
            # Q modular reduction is valid because 2 and chosen b are units.
            value=sum(Q(3)**(k-1-j)*sum(bt*Q(2)**S(j-t) for t,bt in enumerate(beta)) for j in range(k))
            lam=sum(bt*Q(3)**(-t) for t,bt in enumerate(beta))
            diff=value-lam*C
            require(diff.numerator%D==0 and gcd(diff.denominator,D)==1, 'exact retained arithmetic')
            require((d*value).numerator%D==0, 'exact retained arithmetic')
            count+=1
    return dict(sources=len(bank),coefficient_vectors=4,full_modulus_checks=count,
                new_target_words=0)


def main():
    report={}
    for name,fn in [('floor',floor_check),('primitive',primitive_coupling),
                    ('native',native_all),('actual_spacing',lambda: [actual_spacing(s) for s in (1,2,3,29)]),
                    ('full_dyadic',full_support_dyadic)]:
        report[name]=fn()
        print('finished',name,flush=True)
        (OUT/'followups.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__': main()
