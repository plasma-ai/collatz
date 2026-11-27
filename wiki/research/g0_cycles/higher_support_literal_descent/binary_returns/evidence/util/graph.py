"""A bounded first test of extra centre identities and asynchronous bridges.

States consist of the 61 saved charts, every synchronous interior of their
saved loops, and smooth charts fixing centres of words with D in {-1,1,5,13}.
Every edge is an exact identity. Complete accepted paths are separately checked
for literal closure and original primitive rank; no universal coverage inferred.
"""
from reach import F, HERE,ASSETS, aff, comp, inverse, data, smooth, check, parses
from itertools import product, combinations
from collections import defaultdict
import json


def words(alpha,n):
    for k in range(1,n+1):
        yield from product(alpha,repeat=k)


def canonical(w):
    return min(w[i:]+w[:i] for i in range(len(w)))


def primitive(w):
    return next(k for k in range(1,len(w)+1) if len(w)%k==0 and w==w[:k]*(len(w)//k))


def main():
    saved=json.loads((ASSETS/'seed_charts.json').read_text())['states']
    seeds={(F(s['alpha']),F(s['gamma'])) for s in saved}
    base=set(seeds)
    for s in saved:
        T=(F(s['alpha']),F(s['gamma']))
        for u,v in s['loops']:
            us,vs=aff(tuple(map(int,u))),aff(tuple(map(int,v)))
            for a,b in zip(us,vs):
                base.add(comp(comp(b,T),inverse(a)))
    # Explicit centres witnessing 4-3=1, 3-2=1, 32-27=5, 256-243=13.
    centres=set()
    for w in words((1,2,3),5):
        D,N,_=data(w)
        if D in (-1,1,5,13):
            centres.add(F(N,D))
    slopes={F(2)**p * F(3)**q for p in range(-6,3) for q in range(-3,4)}
    extra=set()
    for z in centres:
        local=set(slopes)
        q=z.denominator
        for r in range(1,9):
            if 2**r > q:
                local.add(F(2**r-q,2**r))
        for a in local:
            T=a,(1-a)*z
            if a!=1 and all(smooth(t) for t in T):
                extra.add(T)
    states=sorted(base|extra)
    idx={s:i for i,s in enumerate(states)}
    src=list(words((1,2),2))
    tgt=[()]+list(words((1,2,3),3))
    maps={w:aff(w)[-1] for w in set(src+tgt)}
    edges=defaultdict(list)
    # The equation T_j L_u = L_v T_i constructs both incident target edges.
    for i,T in enumerate(states):
        for u in src:
            Ti=comp(T,inverse(maps[u]))
            for v in tgt:
                nxt=comp(maps[v],Ti)
                j=idx.get(nxt)
                if j is not None:
                    edges[i].append((j,u,v))
    # Remove vertices outside nontrivial strongly connected components.
    adj={i:{j for j,u,v in edges[i]} for i in range(len(states))}
    rev=defaultdict(set)
    for i,js in adj.items():
        for j in js: rev[j].add(i)
    seen=set(); order=[]
    for root in range(len(states)):
        if root in seen: continue
        stack=[(root,False)]
        while stack:
            q,done=stack.pop()
            if done:
                order.append(q); continue
            if q in seen: continue
            seen.add(q); stack.append((q,True))
            stack.extend((j,False) for j in adj[q] if j not in seen)
    label={}; comps=[]
    for root in reversed(order):
        if root in label: continue
        cc=[]; stack=[root]
        while stack:
            q=stack.pop()
            if q in label: continue
            label[q]=len(comps); cc.append(q)
            stack.extend(j for j in rev[q] if j not in label)
        comps.append(cc)
    edges={i:[(j,u,v) for j,u,v in es if label[i]==label[j]] for i,es in edges.items()}
    active=[i for i,es in edges.items() if es]
    print('base states',len(base),'centre states',len(extra),'total',len(states),
          'active',len(active),'SCC edges',sum(map(len,edges.values())),flush=True)
    print('centres',list(map(str,sorted(centres))),flush=True)
    grams=[[tuple(map(int,u)) for u,v in s['loops']] for s in saved]
    out=[]; witnesses=[]; negative=[]; saved_pairs=set(); saved_negative=set()
    for K in range(4,16):
        A=(3**K).bit_length()
        pop=set()
        for twos in combinations(range(K),A-K):
            w=[1]*K
            for j in twos: w[j]=2
            pop.add(canonical(tuple(w)))
        baseline={w for w in pop if any(parses(w,g) for g in grams)}
        covered=set(); exact_closed=set(); new_from_centres=set(); bad=set()
        for w in sorted(pop):
            source_values=data(w)[2]
            source_rank=primitive(w),max(source_values)
            K=len(w)
            for rot in range(K):
                uword=w[rot:]+w[:rot]
                x=source_values[rot]
                for start in active:
                    T=states[start]
                    y=T[0]*x+T[1]
                    if y<=0 or y.numerator%2==0 or y.denominator%2==0: continue
                    # Cheap exact itinerary prefilter, preserving its reduced denominator.
                    n,d=y.numerator,y.denominator
                    target=[]
                    for j in range(K):
                        z=3*n+d
                        e=(z & -z).bit_length()-1
                        target.append(e); n=z>>e
                    if F(n,d)!=y or sum(target)!=A: continue
                    vword=tuple(target)
                    dp=[{} for _ in range(K+1)]; dp[0][start]=0; pred={}
                    for pos in range(K):
                        for state,used in list(dp[pos].items()):
                            for nxt,u,v in edges[state]:
                                end=pos+len(u); endv=used+len(v)
                                if end<=K and uword[pos:end]==u and vword[used:endv]==v:
                                    check(nxt not in dp[end] or dp[end][nxt]==endv,'prefix uniqueness')
                                    dp[end][nxt]=endv
                                    pred[end,nxt]=(pos,state,u,v)
                    if dp[K].get(start)!=K: continue
                    exact_closed.add(w)
                    target_rank=primitive(vword),max(data(vword)[2])
                    if target_rank<source_rank:
                        covered.add(w)
                        if T in extra: new_from_centres.add(w)
                        pair=(w,canonical(vword))
                        if w not in baseline and pair not in saved_pairs:
                            saved_pairs.add(pair)
                            path=[]; pos,state=K,start
                            while pos:
                                prev,previous,u,v=pred[pos,state]
                                path.append(dict(source=u,target=v,start_chart=list(map(str,states[previous])),
                                                 end_chart=list(map(str,states[state]))))
                                pos,state=prev,previous
                            path.reverse()
                            witnesses.append(dict(source=w,rotation=rot,target=vword,
                              chart=list(map(str,T)),source_rank=[source_rank[0],str(source_rank[1])],
                              target_rank=[target_rank[0],str(target_rank[1])],centre_seed=T in extra,path=path))
                    elif canonical(vword)!=w:
                        bad.add(w)
                        pair=(w,canonical(vword))
                        if len(negative)<10 and pair not in saved_negative:
                            saved_negative.add(pair)
                            negative.append(dict(source=w,target=vword,chart=list(map(str,T)),
                              source_rank=[source_rank[0],str(source_rank[1])],target_rank=[target_rank[0],str(target_rank[1])]))
            # Source-independent construction alone must not be mistaken for a rank proof.
        row=dict(K=K,A=A,population=len(pop),primitive_population=sum(primitive(w)==K for w in pop),
                 baseline=len(baseline),baseline_primitive=sum(primitive(w)==K for w in baseline),
                 graph_ranked=len(covered),graph_ranked_primitive=sum(primitive(w)==K for w in covered),
                 graph_closed=len(exact_closed),centre_ranked=len(new_from_centres),
                 new_ranked=len(covered-baseline),nonphysical_nonlower=len(bad))
        out.append(row); print(row,flush=True)
    result=dict(base_states=len(base),centre_states=len(extra),centres=list(map(str,sorted(centres))),
                states=[list(map(str,s)) for s in states],edges=[(i,j,u,v) for i,es in edges.items() for j,u,v in es],
                coverage=out,new_witnesses=witnesses,nonlower_witnesses=negative)
    (HERE/'graph_catalogue.json').write_text(json.dumps(result,indent=1)+'\n')
    print('done',flush=True)


if __name__=='__main__':
    main()
