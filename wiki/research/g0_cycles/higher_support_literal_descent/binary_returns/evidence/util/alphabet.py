"""First test of affine descent on the derived binary alphabet U=12,V=122.

Search: one through five blocks in a source packet; target permutes its U/V
block counts. A chart must be shared by at least two distinct source packets,
have smooth coefficients and 0<alpha<=4, and every target prefix must be
strictly below an actual source prefix for every input X>=3b, b>0.
This restricted test is not exhaustive over charts, targets or binary words.
"""
from reach import F,HERE,ASSETS,aff,comp,data,smooth,check,parses
from itertools import product,combinations
from collections import defaultdict
import json

U=(1,2)
V=(1,2,2)


def expand(w):
    return sum((U if x==0 else V for x in w),())


def canon(w):
    return min(w[i:]+w[:i] for i in range(len(w)))


def prim(w):
    return next(k for k in range(1,len(w)+1) if len(w)%k==0 and w==w[:k]*(len(w)//k))


def dominance(T,w,v,z=F(3)):
    choices=[]
    sp=aff(w)
    for tp in aff(v)[:-1]:
        a,c=comp(tp,T)
        dom=[i for i,(sa,sc) in enumerate(sp) if sa>=a and (sa-a)*z+sc-c>0]
        if not dom:return None
        choices.append(dom[0])
    return choices


def main():
    grouped=defaultdict(list)
    for k in range(1,6):
        for w in product((0,1),repeat=k): grouped[k,sum(w)].append(w)
    pairs=[]
    for group in grouped.values():
        for w in group:
            for v in group:
                wp,vp=expand(w),expand(v)
                pairs.append((wp,vp,data(wp)[2][0],data(vp)[2][0],w,v))
    states=defaultdict(set)
    for i,j in combinations(range(len(pairs)),2):
        p,q=pairs[i],pairs[j]
        if p[0]==q[0] or p[2]==q[2]:continue
        a=(p[3]-q[3])/(p[2]-q[2])
        if not 0<a<=4:continue
        c=p[3]-a*p[2]
        if not smooth(a) or not smooth(c):continue
        states[a,c].update((i,j))
    print('block pairs',len(pairs),'smooth chart candidates',len(states),flush=True)
    good=[]
    for T,inds in states.items():
        loops=[]
        for i in sorted(inds):
            w,v,x,y,wb,vb=pairs[i]
            dom=dominance(T,w,v)
            if dom is None:continue
            check(comp(T,aff(w)[-1])==comp(aff(v)[-1],T),'exact block identity')
            loops.append(dict(source=w,target=v,source_blocks=wb,target_blocks=vb,dominators=dom))
        if len({tuple(l['source']) for l in loops})<2:continue
        if not any(l['source']!=l['target'] for l in loops):continue
        if not any(2**sum(l['source'])>3**len(l['source']) for l in loops):continue
        expanding=any(2**sum(l['source'])<3**len(l['source']) for l in loops)
        good.append(dict(T=list(map(str,T)),expanding=expanding,loops=loops))
    good.sort(key=lambda s:(not s['expanding'],-len(s['loops']),s['T']))
    print('rank-valid states',len(good),'with expanding and contracting loops',sum(s['expanding'] for s in good),flush=True)
    for s in good[:5]:
        print('state',s['T'],'loops',[(l['source_blocks'],l['target_blocks']) for l in s['loops']],flush=True)
    # The first named source test is UUVV. Then test every near-critical binary
    # necklace of physical K<=15 with at least one 1 and no 11, and 2-runs <=2.
    grammars=[[tuple(l['source']) for l in s['loops']] for s in good]
    test=expand((0,0,1,1))
    test_hits=[i for i,g in enumerate(grammars) if parses(test,g)]
    population=set()
    for k in range(1,8):
        for w in product((0,1),repeat=k):
            wp=expand(w); K=len(wp); A=sum(wp)
            if K<=15 and A==(3**K).bit_length(): population.add(canon(wp))
    rows=[]; witnesses=[]
    for K in sorted({len(w) for w in population}):
        pop=sorted(w for w in population if len(w)==K)
        hits=[]
        for w in pop:
            gr=[i for i,g in enumerate(grammars) if parses(w,g)]
            if gr:
                hits.append(w);witnesses.append(dict(source=w,states=gr))
        row=dict(K=K,A=(3**K).bit_length(),words=len(pop),primitive_words=sum(prim(w)==K for w in pop),
                 covered=len(hits),primitive_covered=sum(prim(w)==K for w in hits))
        rows.append(row);print(row,flush=True)
    out=dict(alphabet=[U,V],packet_block_cap=5,candidates=len(states),states=good,
             first_test=dict(source=test,states=test_hits),coverage=rows,witnesses=witnesses)
    (HERE/'alphabet.json').write_text(json.dumps(out,indent=1)+'\n')
    print('first test UUVV coverage',test_hits,flush=True)


if __name__=='__main__':main()
