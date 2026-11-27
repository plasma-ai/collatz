"""First tests of negative-anchor decrease at a permitted reflection.

For each small critical negative seed, follow the deterministic plus branch.
Every possible first negative-sign edge on that path is tested. The finite
reachable-graph closure is checked separately, and a missing vertex is error.
"""
from collections import deque
import sys,json,time
from difference_graph import graph


def valuation3(x):
    x=abs(x);v=0
    if not x:raise ValueError('nonzero valuation argument required')
    while x%3==0:x//=3;v+=1
    return v


def run(t,saturated=False):
    start=time.monotonic();seeds,edges,cut=graph(t,cap=2000000)
    if cut:raise RuntimeError('graph not closed')
    if saturated:
        v=valuation3(2**t-1)
        seeds=[s for s in seeds if valuation3(s)==v]
    best={};q=deque()
    for s in seeds:
        best[s]=-s;q.append(s)
    # Least starting critical magnitude reaching each vertex on plus edges.
    while q:
        x=q.popleft()
        for y,sgn,b in edges[x]:
            if sgn:continue
            if y not in best or best[x]<best[y]:
                best[y]=best[x];q.append(y)
    returns=[];bad=[]
    for x,outs in edges.items():
        for y,sgn,b in outs:
            if not sgn or x not in best:continue
            if y>=0:raise RuntimeError('reflection from an unreflected critical path must be negative')
            row=dict(anchor=best[x],before=x,after=y,exponent=b)
            returns.append(row)
            if -y>=best[x]:
                a=best[x];z=-a;path=[];seen=set()
                while z!=x:
                    if z in seen:raise RuntimeError('minimal anchor path')
                    seen.add(z);yy,ss,bb=edges[z][0]
                    path.append((z,yy,bb));z=yy
                row['path']=path;bad.append(row)
    return dict(t=t,saturated=saturated,seed_count=len(seeds),vertices=len(edges),reflections=returns,bad=bad,
                seconds=round(time.monotonic()-start,3))


if __name__=='__main__':
    saturated='--saturated' in sys.argv
    for t in (int(s) for s in sys.argv[1:] if s!='--saturated'):
        print(json.dumps(run(t,saturated)),flush=True)
