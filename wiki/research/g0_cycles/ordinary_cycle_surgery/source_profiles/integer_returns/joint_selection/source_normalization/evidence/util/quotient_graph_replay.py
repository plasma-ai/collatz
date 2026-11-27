"""Independent exact replay of one source and its complete rank-feasible graph.

The input is the explicit exponent word, never an optimizer score or cached
success. Checks remain active under Python -O. This is author verification,
not a separate independent examination. Typical runtime under five seconds.
"""
from __future__ import annotations
from fractions import Fraction as F
from pathlib import Path
from math import gcd
from collections import deque
import json

HERE = Path(__file__).resolve().parents[1] / "assets"
OUTPUT = HERE.parent / "output"
OUTPUT.mkdir(exist_ok=True)
count=0

def check(test,why):
    global count
    count+=1
    if not test:raise RuntimeError(why)

def valuation(n,p):
    check(n!=0,'valuation has nonzero argument')
    v=0
    while n%p==0:n//=p;v+=1
    return v

def oddpart(n):
    n=abs(n)
    return n//(n&-n)

def reconstruct(word,mult=3,c=None):
    K=len(word);A=sum(word);s=0;rho=0
    for i,e in enumerate(word):
        rho+=mult**(K-i-1)*(1<<s);s+=e
    D=(1<<A)-mult**K
    if c is None:c=D//gcd(D,rho)
    check(c*rho%D==0,'source admitted by the complete determinant')
    x=c*rho//D;xs=[];phases=[]
    for e in word:
        check(x%2==1,'source odd')
        xs.append(x);phases.append(x)
        z=mult*x+c
        check(valuation(z,2)==e,'exact source exponent')
        z//=2
        for _ in range(e-1):phases.append(z);z//=2
        x=z
    check(x==xs[0],'complete source seam')
    return c,xs,phases,D

def replay():
    data=json.loads((HERE/'quotient_graph_witness.json').read_text())
    word=data['word'];K=len(word);A=sum(word);B=A-K
    check((K,A,B)==(306,485,179),'exact counts')
    check(set(word)=={1,2},'binary word')
    check(all(word!=word[k:]+word[:k] for k in range(1,K)),'primitive source word')
    c,xs,phases,D=reconstruct(word)
    check(c==D,'minimal native forcing and content one')
    check(min(xs)>33*c and 5*A<8*K,'actual minimum and density guards')
    check(len(phases)==A and len(set(phases))==A,'all shortcut phases retained')
    sep=min(oddpart(x-y) for i,x in enumerate(phases) for y in phases[i+1:])
    check(100022*c<100000*sep<100023*c,'strict old-separator interval')
    cuts=[i for i,e in enumerate(word) if e==1]
    ts=[(cuts[(j+1)%len(cuts)]-i-1)%K for j,i in enumerate(cuts)]
    us=[]
    for j,i in enumerate(cuts):
        den=2*3**ts[j-1]
        check((xs[i]-c)%den==0,'source-paid quotient division')
        u=(xs[i]-c)//den
        check(u%2==1 and (u+c)%3==0,'whole-source quotient residues')
        us.append(u)
    for j,u in enumerate(us):
        check((1<<(2*ts[j]+1))*us[(j+1)%len(us)]==3**(ts[j-1]+1)*u+c,
              'every source normalized row and its seam')
    check(min(us)>5*c,'normalized minimum guard')
    seeds=sorted(set(us));n=len(seeds)
    check(n==127,'all quotient vertices distinct')
    cap=0
    while (1<<(cap+1+B))>3**(cap+1):cap+=1
    check(cap==306,'complete positive-cycle period bound')
    cutoff=B*(B+2);inf=10**20
    edges={};prefixes=0;attempted=0;loop_error=None
    for i,u in enumerate(seeds):
        y=u;word_so_far=[];b=mu=0;seen=set()
        for k in range(1,cap+1):
            if y in seen:break
            seen.add(y)
            z=3*y+c;e=valuation(z,2);y=z//(1<<e)
            b+=e-1;mu+=int(e>1);word_so_far.append(e);attempted+=1
            if y<=c or (b,mu)>=(B,B):break
            prefixes+=1
            loop_error=abs(y-u) if loop_error is None else min(loop_error,abs(y-u))
            for j,v in enumerate(seeds):
                if abs(y-v)<2*c:
                    weight=(B+1)*b+mu
                    rec=(weight,list(word_so_far),y-v)
                    if (i,j) not in edges or weight<edges[i,j][0]:edges[i,j]=rec
    check(len(edges)==336,'complete ordered-pair graph')
    check(all(i!=j for i,j in edges),'no one-vertex near return')
    check(loop_error>F(457781,100000)*c and loop_error<F(457782,100000)*c,'least loop-error interval')
    # Independent all-pairs shortest-path method, with integer rank encoding.
    distance=[[inf]*n for _ in range(n)]
    for i in range(n):distance[i][i]=0
    for (i,j),(cost,word_e,err) in edges.items():distance[i][j]=min(distance[i][j],cost)
    for k in range(n):
        dk=distance[k]
        for i in range(n):
            d=distance[i][k]
            if d==inf:continue
            di=distance[i]
            for j in range(n):
                v=d+dk[j]
                if v<di[j]:di[j]=v
    shortest=min(cost+distance[j][i] for (i,j),(cost,_,_) in edges.items())
    check(shortest>=cutoff,'no cycle below original primitive rank')
    indeg=[0]*n;out=[[] for _ in range(n)]
    for i,j in edges:indeg[j]+=1;out[i].append(j)
    q=deque(i for i in range(n) if indeg[i]==0);order=[]
    while q:
        i=q.popleft();order.append(i)
        for j in out[i]:
            indeg[j]-=1
            if indeg[j]==0:q.append(j)
    check(len(order)==n,'entire fully stripped graph is acyclic')
    check((attempted,prefixes)==(6088,5961),'complete prefix counts')
    i,j=data['repair_cut_indices']
    diff=us[i]-us[j]
    check(diff!=0 and diff%6==0,'nonzero source-paid ternary difference')
    qdiff=diff//3;v2=valuation(qdiff,2);small=abs(qdiff)//(1<<v2)
    check(0<small<c,'repair separates this exact whole source')
    check(F(71723,1000000)<F(small,c)<F(71724,1000000),'separator interval')
    # Literal sign/multiplier controls and their relevant hypothesis failures.
    control=[]
    for name,w,m,c0 in [('ordinary',[2],3,1),('minus5',[1,2],3,-1),
                       ('minus17',[1,1,1,2,1,1,4],3,-1),
                       ('times5_13',[1,1,5],5,1),('times5_17',[1,3,3],5,1)]:
        cc,ys,pp,dd=reconstruct(w,m,c0)
        check(min(ys)>0,'positive literal control')
        control.append(dict(name=name,states=ys,word=w))
    cc,neg,_,_=reconstruct([1,2],3,1)
    check(max(neg)<0,'negative ordinary control fails positive domain')
    return dict(checks=count,K=K,A=A,forcing=c,minimum=xs and str(F(min(xs),c)),
                old_separator=str(F(sep,c)),min_u=str(F(min(us),c)),vertices=n,
                examined_prefix_steps=attempted,eligible_prefixes=prefixes,edges=len(edges),
                shortest_encoded_cycle=None if shortest>=inf else shortest,
                original_rank_cutoff=cutoff,topological_vertices=len(order),
                topological_order=order,least_loop_error=str(F(loop_error,c)),
                repair=dict(cut_indices=[i,j],source_phase_indices=[cuts[i],cuts[j]],
                            value=small,ratio=str(F(small,c)),dyadic_valuation=v2),controls=control)

if __name__=='__main__':
    r=replay()
    (OUTPUT / "quotient_graph_replay_results.json").write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps({k:v for k,v in r.items() if k not in ('topological_order','forcing','controls')},indent=2))
