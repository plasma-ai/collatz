"""Finite reachable signed graphs for the declared two-height alphabets."""
from collections import deque
from fractions import Fraction as F
from checks import need, profile

def edges(state,H):
    h,u=state
    ell,r=max(-h,0),max(h,0)
    top=3*u+2**ell-2**r
    if top==0:
        return []
    v=(abs(top)&-abs(top)).bit_length()-1
    out=[]
    for a in range(1,v+1):
        unext=top//2**a
        for hn in (-H,0,H):
            if (unext%2==1) != (hn!=0):
                continue
            en=a+max(-hn,0)-ell
            fn=a+max(hn,0)-r
            if min(en,fn)>=1:
                out.append(((hn,unext),a,en,fn))
    return out

def path(graph,start,goal):
    todo=deque([start]);prev={start:None}
    while todo:
        v=todo.popleft()
        if v==goal:
            out=[]
            while prev[v] is not None:
                before,a,e,f=prev[v]
                out.append((before,v,a,e,f));v=before
            return list(reversed(out))
        for w,a,e,f in graph.get(v,[]):
            if w not in prev:
                prev[w]=(v,a,e,f);todo.append(w)
    return None

def build(H,cap=30000,max_u=10**10):
    K=2**H-1
    starts=[(H,u) for u in range(1,(K-1)//3+1,2) if 3*u<K]
    todo=deque(starts);seen=set(starts);graph={};cutoff=[]
    while todo:
        s=todo.popleft()
        es=edges(s,H)
        graph[s]=es
        for v,*_ in es:
            if v not in seen:
                seen.add(v)
                if len(seen)>cap or abs(v[1])>max_u:
                    cutoff.append(v)
                else:
                    todo.append(v)
        if len(seen)>cap:
            cutoff+=list(todo);break
    first_crossings=[]
    for start in starts:
        for initial,a,e,f in graph.get(start,[]):
            if initial[1]*start[1]>=0:
                continue
            todo2=deque([initial]);visited={initial}
            while todo2:
                current=todo2.popleft()
                for nxt,a,e,f in graph.get(current,[]):
                    if current[1]*nxt[1]<0:
                        first_crossings.append(dict(start=start,next_crossing=current,
                                                    drift=abs(current[1])-start[1]))
                    elif nxt not in visited:
                        visited.add(nxt);todo2.append(nxt)
    witnesses=[]
    for s in starts:
        p=path(graph,s,(-s[0],-s[1]))
        if p is None:
            continue
        w=[e for _,_,a,e,f in p]+[f for _,_,a,e,f in p]
        t,a=len(p),sum(r[2] for r in p)
        D,M=2**a-3**t,2**a+3**t
        row=dict(start=s,path=p,word=w,t=t,a=a,D=D,M=M)
        if D>0:
            pr=profile(w)
            need(pr['h'][0]==s[0] and pr['U'][0]==s[1], 'exact reconstructed signed start')
            need(all(u.denominator==1 for u in pr['U']), 'entire U')
            need(set(pr['H']).issubset({0,H}), 'two-height realization')
            row.update(denominator=pr['x'][0].denominator,minimum=str(min(pr['x'])),heights=sorted(set(pr['H'])),
                       primitive=all(w!=w[j:]+w[:j] for j in range(1,len(w))),
                       height_gcd_M=__import__('math').gcd(K,M))
        witnesses.append(row)
        if len(witnesses)>=3:
            break
    return dict(H=H,starts=starts,vertices=len(seen),expanded=len(graph),cutoff_count=len(cutoff),
                cutoff_example=cutoff[:3],witnesses=witnesses,
                first_crossings=first_crossings,
                graph=[dict(state=s,edges=es) for s,es in sorted(graph.items())] if H<=5 else None)
