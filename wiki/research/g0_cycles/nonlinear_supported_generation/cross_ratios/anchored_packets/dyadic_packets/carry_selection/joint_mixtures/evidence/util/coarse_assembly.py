"""First closed-assembly tests for fixed quarter-weight source-phase packets."""
from fractions import Fraction as F
from pathlib import Path
import json
from transports import carry,disc,orbit,need,canon

def decode(c,n,A):
    w=[]
    while n>1:
        e=c-3**(n-1)
        if e<=0 or e%2:
            return None
        a=(e&-e).bit_length()-1
        w.append(a); A-=a; c=e>>a; n-=1
        if A<n:
            return None
    if c!=1 or A<1:
        return None
    return tuple(w+[A])

def segment(w,i,d):
    return tuple(w[(i+j)%len(w)] for j in range(d))

def cycle(edges,n):
    active=set(); done=set(); vertices=[]; path=[]
    def walk(i):
        active.add(i); vertices.append(i)
        for e in edges.get(i,[]):
            j=e['end']
            if j in active:
                start=vertices.index(j)
                return path[start:]+[e]
            if j not in done:
                path.append(e)
                ans=walk(j)
                if ans is not None:
                    return ans
                path.pop()
        vertices.pop(); active.remove(i); done.add(i)
        return None
    for i in range(n):
        if i not in done:
            ans=walk(i)
            if ans is not None:
                return ans
    return None

def panel(w):
    n=len(w); xs=orbit(w); M=max(xs)
    totals={'clock_returns':0,'literal_edges':0,'peak_edges':0}
    hits=[]
    for shift in range(1,n):
        zs=[(3*xs[i]+xs[(i+shift)%n])/4 for i in range(n)]
        edges={}
        for i in range(n):
            for d in range(1,n+1):
                u=segment(w,i,d); t=segment(w,i+shift,d)
                if sum(u)!=sum(t):
                    continue
                totals['clock_returns']+=1
                c=F(3*carry(u)+carry(t),4)
                if c.denominator!=1:
                    continue
                v=decode(int(c),d,sum(u))
                if v is None:
                    continue
                totals['literal_edges']+=1
                y=zs[i]; yy=[y]
                for a in v:
                    y=(3*y+1)/2**a; yy.append(y)
                need(y==zs[(i+d)%n],'literal paired endpoint')
                if min(yy)<=0 or max(yy)>=M:
                    continue
                totals['peak_edges']+=1
                edges.setdefault(i,[]).append(dict(start=i,end=(i+d)%n,length=d,
                                                   v=v,peak=str(max(yy))))
        cyc=cycle(edges,n)
        if cyc is not None:
            v=tuple(a for e in cyc for a in e['v'])
            need(sum(e['length'] for e in cyc)%n==0,'whole winding')
            yy=orbit(v)
            need(max(yy)<M and min(yy)>0,'closed target maximum')
            hits.append(dict(shift=shift,edges=cyc,target=v,source_max=str(M),
                             target_max=str(max(yy)),source_min=str(min(xs))))
    return dict(w=w,minimum=str(min(xs)),maximum=str(M),**totals,hits=hits[:2],
                successful_shifts=len(hits))

if __name__=='__main__':
    words=[(1,2,1,2,2),
           (2,2,2,1,2,2,2,2,2,1,1,1,1),
           (1,2,1,2,1,2,1,2,2,1,2,2,2),
           (1,1,1,1,3,1,2,1,2,3)]
    res=[panel(w) for w in words]
    print(json.dumps(res),flush=True)
    (Path(__file__).resolve().parents[1]/'output'/f'{Path(__file__).stem}.json').write_text(json.dumps(res,indent=2)+'\n')
