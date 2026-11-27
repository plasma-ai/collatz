"""Full finite maxima, specifically testing a strict gain after a prior GE block.

Every source <=N and every state in its forward closure is resolved to 1.
For targets <=N, positivity excludes outside sources from all Q>=1 maxima.
"""
import json
from time import monotonic

N=2100000
def T(n):return (3*n+1)//2 if n%2 else n//2
times={1:0};start=monotonic()
for y in range(1,N+1):
    todo=[];x=y
    while x not in times:
        todo.append(x);x=T(x)
        if len(todo)>10000:raise RuntimeError('unresolved finite orbit')
    dist=times[x]
    for v in reversed(todo):dist+=1;times[v]=dist

def better(a,b):
    x=a[0]-b[0];y=a[1]-b[1]
    return 3**max(x,0)*2**max(-y,0)>3**max(-x,0)*2**max(y,0)

best={v:(0,0,v) for v in range(1,N+1)}
for v,_ in sorted(times.items(),key=lambda p:-p[1]):
    if v==1 or v not in best:continue
    o,t,s=best[v];cand=(o+v%2,t+1,s);w=T(v)
    if w not in best or better(cand,best[w]):best[w]=cand

def path(source,target):
    out=[source]
    while out[-1]!=target:
        out.append(T(out[-1]))
        if len(out)>10000:raise RuntimeError('bad maximizing source')
    return out

def past(m):
    out=[]
    while m>0:
        found=[]
        for e in (0,1):
            d=128*m-106-e
            if d>=0 and d%243==0:found.append((e,d//243))
        if not found:break
        if len(found)!=1:raise RuntimeError('GE past not unique')
        e,m=found[0];out.append(dict(e=e,m=m))
    return out

hits=[];tested=0;past_tested=0;two_blocks=[]
for m in range((N-31)//36+1):
    if m%128 not in (18,87):continue
    n=36*m+31;x=n
    for _ in range(7):x=T(x)
    if x>N:continue
    history=past(m);tested+=1;past_tested+=bool(history)
    o,t,s=best[n];inherited=(o+5,t+7,s)
    if better(best[x],inherited):
        left=path(s,n);right=path(best[x][2],x)
        hits.append(dict(m=m,n=n,x=x,origin=best[n],later=best[x],past=history,
                         original_word=''.join(str(v%2) for v in left[:-1]),
                         competitor_word=''.join(str(v%2) for v in right[:-1]),
                         original_path=left,competitor_path=right))
    if history:two_blocks.append(dict(m=m,n=n,x=x,past=history,
                                     origin=best[n],later=best[x],strict=better(best[x],inherited)))

print(json.dumps(dict(N=N,states=len(times),tested=tested,past_tested=past_tested,
                     strict_increases=hits,two_block_tests=two_blocks,
                     seconds=monotonic()-start),indent=2))
