"""Exact independent topological replay for all source-paid ternary ladder seeds."""
from quotient_graph_replay import reconstruct,valuation,check,HERE,OUTPUT
from collections import deque,Counter
from math import gcd
import json


def main():
    data=json.loads((HERE/'quotient_graph_witness.json').read_text());w=data['word']
    c,xs,phases,D=reconstruct(w);B=sum(w)-len(w)
    seeds=[]
    for x in xs:
        q=(x-c)//(1<<valuation(x-c,2))
        check(q%2==1 and gcd(q,c)==1,'actual full dyadic quotient and native coprimality')
        seeds.append(q)
    seeds=sorted(set(seeds));check(len(seeds)==306,'complete ternary ladder distinctness')
    cap=0
    while 1<<(cap+B+1)>3**(cap+1):cap+=1
    outgoing=[set() for _ in seeds];indeg=[0]*len(seeds)
    stop=Counter();total=eligible=0
    for i,q in enumerate(seeds):
        y=q;b=mu=0;seen=set()
        for k in range(1,cap+1):
            if y in seen:stop['repeat']+=1;break
            seen.add(y)
            z=3*y+c;e=valuation(z,2);y=z>>e;total+=1
            b+=e-1;mu+=e>1
            if y<=c:
                check(y<c,'coprimality excludes native exact base')
                stop['strict_base_exit']+=1;break
            if (b,mu)>=(B,B):stop['rank']+=1;break
            eligible+=1
            for j,v in enumerate(seeds):
                if abs(y-v)<2*c:outgoing[i].add(j)
        else:stop['period_bound']+=1
    for row in outgoing:
        for j in row:indeg[j]+=1
    edges=sum(map(len,outgoing));check(edges==1223,'all admitted ladder edge pairs')
    work=deque(i for i,d in enumerate(indeg) if d==0);order=[]
    while work:
        i=work.popleft();order.append(i)
        for j in outgoing[i]:
            indeg[j]-=1
            if indeg[j]==0:work.append(j)
    check(len(order)==len(seeds),'entire ladder graph is acyclic')
    check(dict(stop)=={'strict_base_exit':306},'all clocks stop strictly below base')
    check((total,eligible)==(13982,13676),'all ladder prefix counts')
    out=dict(vertices=len(seeds),edges=edges,examined_prefix_steps=total,
             eligible_prefixes=eligible,stops=dict(stop),topological_order=order,
             rank_budget=[B,B],period_cap=cap)
    (OUTPUT / "quotient_ladder_replay_results.json").write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='topological_order'},indent=2))

if __name__=='__main__':main()
