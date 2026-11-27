"""Bounded existence-only refuter for one-retained-exit supply.

Primitive binary necklaces, K<=16, D>0, G>1.  Only empty complementary
faces trigger the one-extra-site test.  Stop at the first failure.  Checks
remain active under python -O; no external packages or parallelism.
"""
from collections import defaultdict
from fractions import Fraction as Q
from math import comb, gcd
from pathlib import Path
import json



from .core import need


def necklaces(K):
    a=[0]*(K+1)
    def rec(t,p):
        if t>K:
            if p==K:
                yield tuple(v+1 for v in a[1:])
        else:
            a[t]=a[t-p]
            yield from rec(t+1,p)
            for j in range(a[t-p]+1,2):
                a[t]=j
                yield from rec(t+1,t)
    yield from rec(1,1)


def weak(total,parts):
    if parts==0:
        if total==0:
            yield ()
    elif parts==1:
        yield (total,)
    else:
        for a in range(total+1):
            for tail in weak(total-a,parts-1):
                yield (a,)+tail


def cofactor(e):
    p,rho=1,0
    K=len(e)
    for i,a in enumerate(e):
        rho+=3**(K-1-i)*p
        p<<=a
    return rho


def primitive(e):
    e=tuple(e)
    return next(e[:d] for d in range(1,len(e)+1)
                if len(e)%d==0 and e[:d]*(len(e)//d)==e)


def rank(e):
    p=primitive(e)
    return (sum(p)-len(p),sum(a>1 for a in p))


def states(e,b):
    K,A=len(e),sum(e)
    D=2**A-3**K
    xs=[Q(b*cofactor(e),D)]
    for a in e[:-1]:
        xs.append((3*xs[-1]+b)/2**a)
    need(3*xs[-1]+b==2**e[-1]*xs[0],'full source or witness wrap')
    need(all(x>0 and x.denominator==1 and x.numerator%2 for x in xs),'positive odd admitted states')
    return [int(x) for x in xs]


def half_rows(mask,extra,mod):
    count=sum(mask)
    N=len(mask)
    weights=[pow(3,N-1-i,mod) for i in range(N)]
    for c in weak(extra,count):
        it=iter(c)
        f=tuple(1+next(it) if free else 1 for free in mask)
        p,rho=1,0
        for a,w in zip(f,weights):
            rho=(rho+w*p)%mod
            p=p*pow(2,a,mod)%mod
        yield rho,f


def setup(e,free):
    K=len(e)
    mask=tuple(i in free for i in range(K))
    cut=min(range(1,K),key=lambda m:(abs(sum(mask[:m])-sum(mask[m:])),abs(2*m-K)))
    return mask,cut


def exists(e,free,G):
    K=len(e);b2=sum(e)-K
    mask,cut=setup(e,free)
    expected=comb(b2+len(free)-1,len(free)-1)
    rotations={e[i:]+e[:i] for i in range(K)}
    represented=0;left_rows=right_rows=lookups=0
    rotation_matches_skipped=0
    for u in range(b2+1):
        right=defaultdict(list)
        nr=0
        for r,word in half_rows(mask[cut:],b2-u,G):
            right[r].append(word)
            nr+=1
        right_rows+=nr
        factor=-pow(3,K-cut,G)*pow(pow(2,cut+u,G),-1,G)%G
        np=0
        for r,wp in half_rows(mask[:cut],u,G):
            np+=1;lookups+=1
            for wq in right.get(factor*r%G,()):
                f=wp+wq
                if f in rotations:
                    rotation_matches_skipped+=1
                    continue
                need(cofactor(f)%G==0,'joined witness exact full cofactor')
                need(min(f)>=1 and sum(f)==sum(e),'joined witness literal counts')
                need(all(f[i]==1 for i in range(K) if i not in free),'joined witness face constraints')
                return f,dict(cut=cut,face_size=expected,left_rows=left_rows+np,
                    right_rows=right_rows,lookups=lookups,rotation_matches_skipped=rotation_matches_skipped)
        left_rows+=np
        represented+=np*nr
    need(represented==expected,'complete negative half-join accounting')
    return None,dict(cut=cut,face_size=expected,left_rows=left_rows,right_rows=right_rows,
        lookups=lookups,represented=represented,rotation_matches_skipped=rotation_matches_skipped)


def histogram(e,free,G):
    """Exact modular certificate only for the first retained failure."""
    K=len(e);b2=sum(e)-K
    mask,cut=setup(e,free)
    hist=defaultdict(int)
    for u in range(b2+1):
        left=defaultdict(int);right=defaultdict(int)
        for r,_ in half_rows(mask[:cut],u,G):
            left[r]+=1
        for r,_ in half_rows(mask[cut:],b2-u,G):
            right[r]+=1
        ca=pow(3,K-cut,G);cb=pow(2,cut+u,G)
        for r,a in left.items():
            for s,b in right.items():
                hist[(ca*r+cb*s)%G]+=a*b
    expected=comb(b2+len(free)-1,len(free)-1)
    need(sum(hist.values())==expected,'negative residue histogram complete')
    need(hist.get(0,0)==0,'no admitted target including rotations')
    return dict(free=sorted(free),targets=expected,residues_mod_G=dict(sorted(hist.items())),admitted=0)


def certificate(e,G,D,face_logs):
    K,A=len(e),sum(e)
    b=D//G;b2=A-K;O=2*K-A
    need(all(e[i:]+e[:i]>e for i in range(1,K)),'source canonical and primitive')
    xs=states(e,b)
    oldones={i for i,a in enumerate(e) if a==1}
    cert=[histogram(e,oldones,G)]
    for j,a in enumerate(e):
        if a==2:
            row=histogram(e,oldones|{j},G)
            row['retained_site']=j
            cert.append(row)
    rotations=[e[i:]+e[:i] for i in range(K)]
    rotations_in_union=[i for i,f in enumerate(rotations)
        if sum(f[j]>1 for j,a in enumerate(e) if a==2)<=1]
    need(not rotations_in_union,'no source rotation belongs to the one-extra union')
    E=2**b2-1;B=[0]
    for a in e[:-1]: B.append(B[-1]+a)
    W=[2**v for v in B]
    H=[Q(sum(2**(B[i]-i) for i in range(K)),2)]
    for i in range(K-1): H.append(2*H[-1]+E*W[i])
    V=[2*h-E*w for h,w in zip(H,W)]
    JV=[E*w*x-2*b*h for w,x,h in zip(W,xs,H)]
    need(all(v>0 and v.denominator==1 for v in V),'counterexample positive integral V')
    need(all(j>0 and j.denominator==1 for j in JV),'counterexample positive integral JV')
    need(all((JV[(i+1)%K]*2**(A*(i==K-1))-3*JV[i])==b*V[i] for i in range(K)),
         'counterexample full shadow cofactor identity')
    return dict(source=e,K=K,A=A,D=D,G=G,forcing=b,source_states=xs,
        source_min=min(xs),source_max=max(xs),primitive_rank=[b2,b2],
        old_ones=sorted(oldones),old_twos=[i for i,a in enumerate(e) if a==2],
        strict_rank_room=O+1<b2,max_target_exits=O+1,
        source_rotations_in_union=rotations_in_union,
        V=list(map(int,V)),JV=list(map(int,JV)),face_logs=face_logs,certificates=cert)


def run():
    out=dict(limit=16,order='increasing K, then lexicographic primitive necklace',
        nonrotation_targets_required=True,by_K=[],nontrivial_gates=0,
        empty_complements=0,one_extra_repaired=0,counterexample=None,
        repairs=[],repaired_examples=[])
    known_counts={1:2,2:1,3:2,4:3,5:6,6:9,7:18,8:30,9:56,10:99,11:186,12:335,13:630,14:1161,15:2182,16:4080}
    for K in range(1,17):
        counts=dict(K=K,primitive_necklaces=0,positive_D=0,nontrivial_G=0,
                    empty_complement=0,repaired=0,extra_faces_tested=0)
        for e in necklaces(K):
            counts['primitive_necklaces']+=1
            A=sum(e);D=2**A-3**K
            if D<=0:
                continue
            counts['positive_D']+=1
            G=gcd(D,cofactor(e))
            if G==1:
                continue
            need(all(e[i:]+e[:i]>e for i in range(1,K)),
                 'every gated source is canonical and primitive')
            counts['nontrivial_G']+=1;out['nontrivial_gates']+=1
            oldones={i for i,a in enumerate(e) if a==1}
            need(oldones and len(oldones)<K,'mixed candidate source')
            f,base=exists(e,oldones,G)
            if f is not None:
                continue
            counts['empty_complement']+=1;out['empty_complements']+=1
            logs=[dict(retained_site=None,**base)]
            found=None
            for j,a in enumerate(e):
                if a!=2:
                    continue
                counts['extra_faces_tested']+=1
                f,log=exists(e,oldones|{j},G)
                logs.append(dict(retained_site=j,**log))
                if f is not None:
                    found=(j,f)
                    break
            if found is None:
                out['counterexample']=certificate(e,G,D,logs)
                break
            counts['repaired']+=1;out['one_extra_repaired']+=1
            j,f=found
            need((2*K-A)+1<A-K,'strict exit-rank room for each repaired source')
            need(all(f!=e[i:]+e[:i] for i in range(K)),'nonrotation repair')
            need(rank(f)<rank(e),'strict primitive-rank repair')
            out['repairs'].append(dict(source=e,K=K,A=A,D=D,G=G,forcing=D//G,
                retained_site=j,target=f,source_rank=rank(e),target_rank=rank(f),
                target_cofactor=cofactor(f),complement_face_size=base['face_size'],
                extra_faces_tested=len(logs)-1))
            if len(out['repaired_examples'])<4:
                ys=states(f,D//G)
                out['repaired_examples'].append(dict(source=e,K=K,D=D,G=G,
                    retained_site=j,target=f,target_states=ys,
                    strict_rank_room=(2*K-A)+1<A-K))
        out['by_K'].append(counts)
        if out['counterexample'] is not None:
            break
        need(counts['primitive_necklaces']==known_counts[K],'complete primitive necklace count')
    return out
