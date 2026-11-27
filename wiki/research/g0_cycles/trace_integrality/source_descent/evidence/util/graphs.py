"""Complete finite graphs below a source maximum; no capped path cache."""

from .common import need, literal, rank
from .heights import height_caps, examine


def cycle_graph(m,b,M):
    # Integer index j represents odd integer 2*j+1, with 2*j+1<M.
    n=M//2
    done=bytearray(n)
    cycles=[]
    visited=0
    for start in range(n):
        if done[start]: continue
        path=[]; positions={}; j=start
        while j is not None and not done[j] and j not in positions:
            positions[j]=len(path); path.append(j); visited+=1
            z=m*(2*j+1)+b
            if z<=0: j=None; continue
            z//=z & -z
            j=(z-1)//2 if 0<z<M else None
        if j is not None and j in positions:
            xs=[2*k+1 for k in path[positions[j]:]]
            e=[]
            for x in xs:
                z=m*x+b; e.append((z & -z).bit_length()-1)
            need(literal(tuple(e),m,b)==xs,'literal finite graph cycle')
            cycles.append((tuple(e),xs))
        for k in path: done[k]=1
    need(visited==n,'every finite vertex evaluated exactly once')
    return cycles,visited


def test(c):
    m=c['m']; b=c['b']; e=tuple(c['source']); xs=c['source_values']
    K=len(e); A=sum(e); M=max(xs); caps=height_caps(xs)
    need(M<1_000_000,'explicit finite graph size cap')
    cycles,visited=cycle_graph(m,b,M)
    samecell=[]; admitted=[]
    for v,ys in cycles:
        t=len(v)
        if K%t or sum(v)*(K//t)!=A: continue
        samecell.append(dict(e=v,values=ys))
        for rot in range(t):
            w=(v[rot:]+v[:rot])*(K//t)
            z=(ys[rot:]+ys[:rot])*(K//t)
            p=[0]
            for a,aa in zip(e,w): p.append(p[-1]+a-aa)
            need(p[-1]==0,'same-cell height periodicity')
            r=[a-min(p[:-1]) for a in p[:-1]]
            if any(a>cap for a,cap in zip(r,caps)): continue
            result=examine(e,m,b,r,xs)
            need(result is not None and result['integral'] and result['rank_certificate'],
                 'finite graph full-height literal descent')
            need(literal(w,m,b)==z,'cycle phase match')
            admitted.append(result)
    row=dict(m=m,b=b,K=K,M=M,vertices=visited,cycles=len(cycles),
             cycle_ranks=[rank(v,ys) for v,ys in cycles],same_cell_cycles=samecell,
             admissible_heights=admitted)
    print('graph',m,b,'vertices',visited,'cycles',len(cycles),
          'same cell',len(samecell),'heights',len(admitted),flush=True)
    return row
