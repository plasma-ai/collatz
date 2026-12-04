"""Escape an ordinary source component by cyclic projection and two-edge edits.

All integer states retain full cyclic D compatibility. A projected literal
forcing row supplies new coordinate values without a target endpoint. Both
incident edges may fail temporarily; bounded literal block repairs follow.
"""
from collections import deque
from fractions import Fraction as F

from util.branch_shooting import OWNER, profile, envelope, require, valuation
from util.cyclic_compatibility import solve
from util.branch_phases import odd_neighbors
from util.literal_blocks import descend, check_state, score


def legal_envelopes(alpha, heights):
    """Least legal majorant and greatest legal minorant, before normalization."""
    t=len(alpha);beta=[x-1 for x in alpha]
    major=list(heights);minor=list(heights)
    for i in range(t):
        cost=0
        for k in range(t):
            j=(i+k)%t
            major[j]=max(major[j],heights[i]-cost)
            minor[i]=min(minor[i],heights[j]+cost)
            cost+=beta[j]
    out=[]
    for q,side in [(major,'majorant'),(minor,'minorant')]:
        require(all(q[i]-q[(i+1)%t]<=beta[i] for i in range(t)), 'legal difference bounds')
        if side=='majorant':require(all(x>=y for x,y in zip(q,heights)),'majorant')
        else:require(all(x<=y for x,y in zip(q,heights)),'minorant')
        b=min(q);q=tuple(x-b for x in q)
        require(min(q)==0 and max(q)<=sum(alpha)-t,'complete canonical height range')
        if q not in [z[1] for z in out]:out.append((side,q))
    return out


def repair_graph(p,d,limit=300,width=2):
    t=p['t'];alpha=p['alpha'][:t];caps=envelope(p,d)
    start=descend(p,d,width=width);initial=tuple(start['final'])
    queue=deque([initial]);parents={initial:None};seen={};trace={initial:start}
    accepted=None;edges=[]
    while queue and len(seen)<limit:
        R=queue.popleft()
        check_state(R,p,d,caps)
        seen[R]=score(R,alpha,d)
        if 'target' in trace[R]:accepted=R;break
        heights=[valuation(x) for x in R]
        for side,q in legal_envelopes(alpha,heights):
            Z=solve(alpha,[d*(1 << z) for z in q])
            for phase in range(t):
                odd=Z[phase]/(1 << q[phase])
                for n in odd_neighbors(odd):
                    value=n << q[phase]
                    if n<=0 or n%3==0 or value>caps[phase] or value==R[phase]:
                        continue
                    new=list(R);new[phase]=value;new=tuple(new)
                    check_state(new,p,d,caps)
                    result=descend(p,d,width=width,seed=new)
                    dest=tuple(result['final'])
                    if dest not in parents:
                        parents[dest]=R;trace[dest]=result;queue.append(dest)
                        edges.append(dict(before=R,phase=phase,side=side,q=q,
                                          root=[str(x) for x in Z],jump=new,
                                          jump_score=score(new,alpha,d),after=dest,
                                          after_score=result['score']))
                    if 'target' in result:
                        accepted=dest;queue.clear();break
                if accepted is not None:break
            if accepted is not None:break
        if accepted is not None:break
    result=dict(complete=not queue and accepted is None,exhausted=len(seen),
                generated=len(parents),start=start,edges=edges,accepted=None)
    if accepted is not None:
        chain=[];cursor=accepted
        while parents[cursor] is not None:
            edge=next(e for e in edges if tuple(e['after'])==cursor)
            chain.append(dict(edit=edge,relaxation=trace[cursor]))
            cursor=parents[cursor]
        result['accepted']=dict(chain=chain[::-1],target=trace[accepted]['target'])
    return result
