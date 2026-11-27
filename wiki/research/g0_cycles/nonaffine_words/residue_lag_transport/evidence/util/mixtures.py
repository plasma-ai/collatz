"""Bounded dyadic carry experiment, with all row and rank data retained.

Pure powers of two at two or three taps, shifts 0..4, relative coefficients
2^b for -6<=b<=6. Variable powers of three are allowed at every row.
No null result is a claim about full-support or unbounded coefficients.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd
from pathlib import Path
import json
import random
import sys

ROOT=Path(__file__).resolve().parents[7]
sys.path.insert(0,str(ROOT/'wiki/research/g0_cycles/nonaffine_words/positive_convolution/evidence/util'))
from convolution import require, Cone, canonical, compositions, conductor, guards, numerator, prefixes, primitive
OUT=Path(__file__).resolve().parents[1] / 'output'


def decode(w,shifts,offsets):
    k=len(w); a=sum(w); S=prefixes(w)
    cs=[]; hs=[]
    for j in range(k):
        ex=[S(j-t)+b for t,b in zip(shifts,offsets)]
        low=min(ex)
        z=sum(1<<(e-low) for e in ex)
        v=(z & -z).bit_length()-1
        z>>=v
        c=0
        while z%3==0:
            z//=3; c+=1
        if z!=1: return None
        cs.append(c); hs.append(low+v)
    if len({(j-c)%k for j,c in enumerate(cs)})<k: return ('collision',)
    H=[None]*k
    for j,c in enumerate(cs):
        q,r=divmod(j-c,k)
        H[r]=hs[j]-q*a
    f=tuple(H[j+1]-H[j] for j in range(k-1))+(H[0]+a-H[-1],)
    if min(f)<1: return ('negative_letter',)
    if canonical(f)==canonical(w): return ('rotation',)
    beta=[Q(0)]*k
    for t,b in zip(shifts,offsets):
        beta[t]+=Q(2)**(b-H[0])
    return dict(target=f,carries=cs,beta=beta)


def search(w,all_witnesses=False):
    stats=dict(candidates=0,smooth=0,collision=0,negative_letter=0,rotation=0,
               literal=0,guarded=0)
    successes=[]
    for r in (2,3):
        for rest in combinations(range(1,5),r-1):
            for bs in product(range(-6,7),repeat=r-1):
                stats['candidates']+=1
                row=decode(w,(0,)+rest,(0,)+bs)
                if row is None: continue
                stats['smooth']+=1
                if isinstance(row,tuple):
                    stats[row[0]]+=1; continue
                stats['literal']+=1
                if not successes:
                    cone=Cone(w)
                beta,lam,X,Y=cone.admit(row['target'],row['carries'],row['beta'])
                g,o,E=guards(w,row['target'],row['carries'],beta)
                if min(g,o)<2:
                    stats['guarded']+=1
                successes.append(dict(shifts=(0,)+rest,offsets=(0,)+bs,
                                      target=row['target'],carries=row['carries'],
                                      beta=[str(b) for b in beta],
                                      guards=[str(g),str(o)],
                                      source_max=str(max(X)),target_max=str(max(Y))))
                if not all_witnesses:
                    return stats,successes
    return stats,successes


def block_mass(w):
    k,a=len(w),sum(w); S=prefixes(w); g=gcd(k,a)
    for r in range(2,g+1):
        if g%r: continue
        t,R=k//r,a//r
        mass=None
        for i in range(k):
            ex=[S(i+j*t)-S(i)-j*R for j in range(r)]
            lo=min(ex); z=sum(1<<(e-lo) for e in ex)
            z//=z&-z
            if mass is None: mass=z
            elif mass!=z: break
        else: return True
    return False


def run():
    rng=random.Random(3822029)
    report={}
    samples=[]
    for k,a in [(20,32),(29,46),(41,65)]:
        hits=0; rows=[]
        for n in range(20):
            cuts=sorted(rng.sample(range(1,a),k-1))
            w=tuple(y-x for x,y in zip([0]+cuts,cuts+[a]))
            stats,succ=search(w)
            hits+=bool(succ)
            rows.append(dict(word=w,stats=stats,witnesses=succ))
        samples.append(dict(K=k,A=a,hits=hits,total=len(rows),rows=rows))
        print('generic',k,a,'hits',hits,'of',len(rows),flush=True)
    report['generic']=samples
    # Two hard controls plus an actual dyadic success already held in L2787.
    report['control_rows']=[]
    for name,w in [('prime',(1,)*12+(2,3,7)),
                   ('odd13',(1,3,1,1,3,1,1,3)),
                   ('binary',(1,1,2,2,1,2,2,2))]:
        st,ss=search(w,True)
        report['control_rows'].append(dict(name=name,word=w,stats=st,witnesses=ss))
        print('control',name,st,flush=True)
    # Direct original strong dyadic witness: finite tap search must not be
    # mistaken for failure of the entire dyadic class.
    w=(1,1,2,2,1,2,2,2); f=(1,2,1,2,1,2,2,2)
    cs=(14,11,7,12,11,0,10,15)
    beta,lam,X,Y=Cone(w).admit(f,cs)
    require(all(b.denominator & (b.denominator-1)==0 for b in beta), 'exact retained arithmetic')
    g,o,E=guards(w,f,cs,beta)
    report['full_support_control']=dict(word=w,target=f,carries=cs,
                                        guard=[str(g),str(o)],beta=[str(b) for b in beta])
    (OUT/'mixtures.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__': run()
