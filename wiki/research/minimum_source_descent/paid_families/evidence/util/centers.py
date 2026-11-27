"""Changing-slope, next-A-run compiler for the core161 cofinite family.

At an A-run of exact length d use f_(d,c)=alpha_d*(x+5)-c,
alpha_d=(161/256)*(9/8)^(d-3). Reading A^d B^m with next run d'
uses an output word of length3(d'+m), odds2(d'+m). This pays the
complete clock by telescoping. Test a finite set of integer centers and
finite B-run alphabet. A finite dead word, found by full subset propagation,
refutes coverage by this finite compiler; an empty causal kernel alone does not.
"""

from .checks import need
from collections import deque
import json,time

POW3=[3**j for j in range(200)]

def decode(c,n,o):
    bits=[]
    for _ in range(n):
        if c&1:
            if o==0:return None
            c=(c-POW3[o-1])//2;o-=1;bits.append('1')
        else:c//=2;bits.append('0')
        if c<0:return None
    return ''.join(bits) if c==o==0 else None

def carry(ci,cj,d,m):
    return ci*9**(d+m)-cj*8**(d+m)+644*9**(d-3)*(9**m-8**m)

def kernel(centers,letters):
    out={};edgecounts=[]
    for d,m in letters:
        edges={ci:set() for ci in centers}
        for ci in centers:
            for cj in centers:
                c=carry(ci,cj,d,m)
                if c>0 and c%3 and decode(c,3*(d+m),2*(d+m)) is not None:
                    edges[ci].add(cj)
        out[d,m]=edges;edgecounts.append([d,m,sum(map(len,edges.values()))])
    live=set(centers);rounds=[]
    while True:
        remove={ci for ci in live if any(not(edges[ci]&live) for edges in out.values())}
        rounds.append(len(live))
        if not remove:break
        live-=remove
    return live,out,rounds,edgecounts

def subset_failure(out,centers,cap=10000):
    """A dead word rejects all paths, including paths chosen with lookahead.

    A safety-game kernel alone would not imply this rejection.
    """
    start=frozenset(centers);todo=deque([(start,[])]);seen={start}
    while todo and len(seen)<cap:
        states,word=todo.popleft()
        for letter,edges in out.items():
            nxt=frozenset(j for i in states for j in edges[i])
            if not nxt:return word+[letter],len(seen),True
            if nxt not in seen:seen.add(nxt);todo.append((nxt,word+[letter]))
    return None,len(seen),not todo

def main():
    started=time.monotonic();summaries=[]
    for bound in [32,64,128]:
        centers=list(range(-bound,bound+1))
        for ds,ms in [([5],range(3,16)),([3,4,5],range(3,16)),([3,4],[3]),([3,4],[3,4])]:
            live,out,rounds,counts=kernel(centers,[(d,m) for d in ds for m in ms])
            dead,subsets,complete=subset_failure(out,centers)
            need(live == {5, 6} if ds == [5] else not live, ('kernel scope', bound, ds, ms))
            if ds != [5]:
                need(dead is not None, ('finite dead word required', bound, ds, ms))
                states=set(centers)
                for letter in dead:
                    states={j for i in states for j in out[tuple(letter)][i]}
                need(not states, ('all-state dead-word replay', bound, dead))
                if bound == 128:
                    states=set(centers)
                    for _ in range(2):
                        states={j for i in states for j in out[3,3][i]}
                    need(not states, 'the stated two-letter dead word (3,3),(3,3)')
            row=dict(bound=bound,ds=ds,ms=list(ms),live=sorted(live),rounds=rounds,edges=counts,
                     dead_word=dead,subsets=subsets,subset_complete=complete)
            summaries.append(row)
            print('bound',bound,'ds',ds,'ms',list(ms),'live',sorted(live),'dead',dead,flush=True)
    out=dict(summaries=summaries,seconds=time.monotonic()-started)
    print(json.dumps(out, indent=2))
    print('seconds',out['seconds'])

if __name__=='__main__':main()
