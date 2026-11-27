"""Actual compatible maximal-run completion and reset accounting first tests.
Finite source domains only. No exponent cutoff or infinite H1 claim.
"""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import re

ROOT=Path(__file__).resolve().parents[8]

def load(name,path):
    sp=importlib.util.spec_from_file_location(name,ROOT/path)
    mod=importlib.util.module_from_spec(sp); sp.loader.exec_module(mod)
    return mod

base=load('base','wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/evidence/main.py')
tolls=load('tolls','wiki/theory/g1_tower/L3608_toll_record_dictionary/evidence/main.py')
pack=load('pack','wiki/theory/g1_tower/L3606_ranked_spatial_packing/evidence/main.py')
cut=load('cut','wiki/theory/g1_tower/L3609_common_cut_packing_reset/evidence/main.py')

def check(x,msg):
    if not x: raise ValueError(msg)

def runs(z):
    b=bin(z)[2:]; W=len(b)
    return list(reversed([(W-m.end(),W-m.start()) for m in re.finditer('1+',b)]))

def reward(q,s,kind='geometric'):
    lengths=sorted((K-l for a,l,K in q),reverse=True)
    return sum((F(max(0,v-s),2**r if kind=='geometric' else r+1)
                for r,v in enumerate(lengths)),F(0))

def score(q,s,kind='geometric'):
    return reward(q,s,kind)-F(max((a for a,l,K in q),default=0),100)

def valid(B,q):
    pa=pK=0
    for a,l,K in q:
        check(pa<=a and pK<=l<K, 'ordered packing')
        z=3**a*B-1
        check(((z>>l)&((1<<(K-l))-1))==(1<<(K-l))-1,'actual source bits')
        pa,pK=a,K


def complete(B,q,s):
    """Exact best compatible selection of maximal completions of input pieces.
    Same-phase pieces in the same maximal run are merged; no phase is invented.
    On the retained small packing this enumerates every compatible subset.
    """
    candidates=set()
    cache={}
    for a,l,K in q:
        if a not in cache: cache[a]=runs(3**a*B-1)
        containing=[(u,V) for u,V in cache[a] if u<=l<K<=V]
        check(len(containing)==1,'unique containing maximal run')
        u,V=containing[0]
        candidates.add((a,u,V))
    cc=sorted(candidates,key=lambda x:(x[1],x[2],x[0]))
    check(len(cc)<=22, 'finite exact subset enumeration budget')
    best_q=q; best_score=score(q,s)
    compatible=0
    # All maximal choices; retain the original packing as an additional choice.
    # For partial overlaps, a separate two-rank oracle bounds all trimming.
    def visit(i,chosen,pa,pK):
        nonlocal best_q,best_score,compatible
        if i==len(cc):
            compatible+=1
            v=score(chosen,s)
            if v>best_score: best_score=v; best_q=chosen[:]
            return
        visit(i+1,chosen,pa,pK)
        a,l,K=cc[i]
        if pa<=a and pK<=l:
            visit(i+1,chosen+[cc[i]],a,K)
    visit(0,[],0,0)
    valid(B,best_q)
    return best_q,dict(candidates=len(cc),compatible_subsets=compatible,
                      before=str(score(q,s)),after=str(best_score),
                      lengths=[K-l for a,l,K in best_q],
                      phases=[a for a,l,K in best_q])


def chain_rows(orbit,anchors):
    ds=[base.v2(orbit[c]+1) for c in anchors]
    rows=[]
    for i in range(len(anchors)-1):
        e=anchors[i]+ds[i]; c=anchors[i+1]; d=ds[i+1]
        B=orbit[e]+1; m=(orbit[c]+1)>>d
        o=sum(x&1 for x in orbit[e:c]); k=c-e+d
        toll=(m<<k)-3**o*B
        check(0<toll<1<<k, 'complete positive reset domain')
        rows.append(dict(B=B,m=m,o=o,k=k,toll=toll,d=d,G=c-e,
                         e=e,c=c,anchor=anchors[i],depth=ds[i]))
    return rows


def backwards(rows,s,do_complete,terminal=False):
    Bfinal=3**rows[-1]["d"]*rows[-1]["m"]
    q=[(0,l,K) for l,K in runs(Bfinal-1) if K-l>s] if terminal else []
    result=[]
    for i,r in reversed(list(enumerate(rows))):
        B,m,o,k,A0,d=[r[z] for z in ('B','m','o','k','toll','d')]
        new=[]
        bottom=k-A0.bit_length()
        if bottom>0: new.append((o,A0.bit_length(),k))
        for a,l,K in q:
            a+=d
            H=max(0,(3**a*A0).bit_length()-k)
            left=min(K,max(l,H))
            z=3**(a+o)*B-1
            if left<K and not ((z>>(k+left))&1): left+=1
            # Retain every nonempty suffix, even those below threshold:
            # a short piece may extend to a long genuine maximal run.
            if left<K: new.append((a+o,k+left,k+K))
        valid(B,new)
        before=score(new,s)
        if do_complete:
            q,rr=complete(B,new,s)
        else:
            q=new; rr=dict(before=str(before),after=str(before))
        check(max((a for a,l,K in q),default=0)<=sum(t['o']+t['d'] for t in rows[i:]),
              'all complete prefix exponents charged')
        rr.update(i=i,selected=q,geometric=str(score(q,s)),harmonic=str(score(q,s,'harmonic')))
        result.append(rr)
    return result


def rm_test(orbit,anchors):
    ds=[base.v2(orbit[c]+1) for c in anchors]
    stats=dict(pairs=0,structural=0)
    for i in range(len(anchors)-1):
        e=anchors[i]+ds[i]; B=orbit[e]+1
        D=0; a=0; minimum=B; seen=[]
        for t in range(e,anchors[-1]):
            tau=t-e
            if orbit[t]&1: a+=1; D*=3
            else:
                # Prefix toll identity checks eps_s and its own summand.
                check((orbit[t]+1)<<tau == 3**a*B+D, 'prefix exact affine identity')
                summand=F(1<<tau,3**a)
                check(summand==F(B+F(D,3**a),orbit[t]+1),'even toll summand identity')
                seen.append((t,orbit[t]+1)); minimum=min(minimum,orbit[t]+1)
                D+=1<<tau
            target=t+1
            if target in anchors[i+1:]:
                d=base.v2(orbit[target]+1); m=(orbit[target]+1)>>d
                K=target-e+d
                check((m<<K)==3**a*B+D, 'bank to birth identity')
                check(D>0 and D&1,'positive odd toll')
                for ts,y in seen:
                    check(D*y>=B*3**a,'epsilon dominates every earlier even summand')
                if D<1<<K:
                    ell=K-D.bit_length()
                    # 2^ell*m < (B+eps)/eps <= 1+minimum.
                    check((1<<ell)*m*D < 3**a*B+D,'strict bit length bound')
                    check(3**a*B<=minimum*D,'running minimum bound')
                    check((1<<ell)*m < 1+minimum,'exact logarithm-free RM')
                    stats['structural']+=1
                stats['pairs']+=1
    return stats


def finite_identity(rows,s):
    """Matched finite P2 and J; every identity uses that same X and J."""
    caps=[sum(r['o']+r['d'] for r in rows[i:]) for i in range(len(rows))]+[0]
    banks=[r['B'] for r in rows]+[3**rows[-1]['d']*rows[-1]['m']]
    X=[pack.p2(B,A,s)[0] for B,A in zip(banks,caps)]
    J=[]; g=[]; sigma=[]; R=[]
    for i,r in enumerate(rows):
        high,at=cut.hinge2(r['m'],caps[i]-r['o'],r['k'],r['toll'],s)
        birth=F(max(0,r['k']-r['toll'].bit_length()-s))-F(r['o'],100)
        slack=X[i]-birth-high
        check(slack>=0,'finite matched reset slack')
        J.append(high); g.append(birth); sigma.append(slack)
        R.append(X[i+1]-F(r['d'],100)-high)
    for j in range(1,len(rows)+1):
        lhs=sum(R[:j],F(0))
        rhs=X[j]-X[0]+sum((g[i]-F(rows[i]['d'],100)+sigma[i] for i in range(j)),F(0))
        check(lhs==rhs,'unshifted exact reset remainder identity')
        if j<len(rows):
            shifted=sum(sigma[1:j+1],F(0))+sum((g[i+1]-F(rows[i]['d'],100) for i in range(j)),F(0))+J[j]-J[0]
            check(lhs==shifted,'shifted exact reset remainder identity')
    return dict(caps=caps,X=list(map(str,X)),J=list(map(str,J)),g=list(map(str,g)),
                sigma=list(map(str,sigma)),R=list(map(str,R)),sum_R=str(sum(R,F(0))),
                initial=str(X[0]),final=str(X[-1]))


def depth_word_test():
    # Stages n=16,...; depths n,n+1,...,n^2, then a drop to n+1.
    # Every anchor score decreases and every even gap has length one.
    depths=[d for n in range(16,34) for d in range(n,n*n+1)]
    c=0; stats=dict(adjacent_checks=0,interior_checks=0,drop_ratios=[])
    for d,dn in zip(depths,depths[1:]):
        gap=1
        Q=3*dn-2
        check(Q>0,'positive next-exit clearance')
        check(3*d >= 3*dn-2*(d+1),'all formal anchors pd')
        minimum=(Q+4)//5
        check(1<=minimum<=d,'exact pd tail depth in this run')
        # pd iff 3(d-r)-2(c+r)>=3dn-2(c+d+1), i.e. 5(d-r)>=Q.
        for e in set([1,max(1,minimum-1),minimum,min(d,minimum+1),d]):
            score=3*e-2*(c+d-e)
            later=3*dn-2*(c+d+1)
            check((score>=later)==(5*e>=Q),'exact interior pd test')
            stats['interior_checks']+=1
        if dn<d: stats['drop_ratios'].append(str(F(dn,d)))
        c+=d+1; stats['adjacent_checks']+=1
    # Concentrated finite real seeds: d even, x=2^d-1 gives odd run d,
    # followed by g=v2(3^d-1) and often much smaller next depth.
    finite=[]
    for d in (16,32,64,128,256,512):
        B=3**d; x=B-1; g=base.v2(x); next_x=x>>g
        dn=base.v2(next_x+1)
        finite.append(dict(d=d,g=g,next_depth=dn,ratio=str(F(dn,d))))
    stats['concentrated_local_seeds']=finite
    return stats
