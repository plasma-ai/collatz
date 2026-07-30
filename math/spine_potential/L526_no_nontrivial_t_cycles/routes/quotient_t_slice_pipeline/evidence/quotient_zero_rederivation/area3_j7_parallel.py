#!/usr/bin/env python3
"""Bounded j=7 area-3 exact enumeration, independent from survey code."""
import argparse, json, multiprocessing as mp, time
from itertools import combinations

PQS=[(1,1),(2,1),(3,2),(8,5),(19,12),(65,41),(84,53),(485,306),(1054,665),(24727,15601)]

def stdword(j):
    words=[(1,),(2,)]
    for k in range(2,j+1):
        p,q=PQS[k]; p1,q1=PQS[k-1]; p2,q2=PQS[k-2]
        a=(q-q2)//q1
        words.append(words[-1]*a+words[-2])
    return words[j]

def setup(j):
    global J,P,Q,D,BASE,DEF,POW2,POW3,SHIFTS
    J=j; P,Q=PQS[j]; p1,q1=PQS[j-1]
    d1=(1<<p1)-3**q1
    D=abs((1<<P)-3**Q)
    w=stdword(j); heights=[0]
    for x in w: heights.append(heights[-1]+x)
    BASE=((-1 if j%2 else 1),1,P+p1-2,1)
    # keyed by sign index 0=-1, 1=+1 and seam
    DEF={}
    for c in (-1,1):
        DEF[c]=[None]+[(c*(1 if d1>0 else -1),abs(d1),heights[s]-(c<0),Q-s) for s in range(1,Q+1)]
    POW2=[1<<(e) for e in range(2*P+5)]
    POW3=[3**e for e in range(2*Q+5)]
    SHIFTS=((0,0,0,0),(0,1,0,0),(0,1,1,0),(0,1,1,1))

def norm(terms,us):
    lam=min(t[2]+u*P for t,u in zip(terms,us))
    mu=min(t[3]-u*Q for t,u in zip(terms,us))
    c=0
    for (sg,n,a,b),u in zip(terms,us):
        c += sg*n*POW2[a+u*P-lam]*POW3[b-u*Q-mu]
    return c

def worker(signs):
    count=res=zeros=0; tmax=0; first=None; shift_counts=[0,0,0,0]
    c1,c2,c3=signs
    d1,d2,d3=DEF[c1],DEF[c2],DEF[c3]
    for s1,s2,s3 in combinations(range(1,Q+1),3):
        count+=1
        terms=(BASE,d1[s1],d2[s2],d3[s3])
        hit=False; best=None
        for ix,u in enumerate(SHIFTS):
            c=norm(terms,u); ac=abs(c)
            if best is None or ac<best: best=ac
            if c and ac<D:
                shift_counts[ix]+=1; hit=True; break
            if c==0: zeros+=1
        if not hit:
            res+=1; b=best//D
            if b>tmax: tmax=b; first=(s1,s2,s3,signs,b)
    return dict(signs=signs,configs=count,residual=res,zeros=zeros,tmax=tmax,first=first,first_shift=shift_counts)

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--j',type=int,choices=[7],required=True);ap.add_argument('--workers',type=int,choices=range(1,5),required=True);ap.add_argument('--output',required=True)
    a=ap.parse_args(); setup(a.j)
    signs=[(c1,c2,c3) for c1 in (-1,1) for c2 in (-1,1) for c3 in (-1,1)]
    t=time.time()
    # fork inherits immutable exact tables on macOS invocation context where available.
    ctx=mp.get_context('fork')
    with ctx.Pool(a.workers, initializer=setup, initargs=(a.j,)) as pool:
        rows=pool.map(worker,signs)
    out=dict(j=a.j,workers=a.workers,configs=sum(x['configs'] for x in rows),residual=sum(x['residual'] for x in rows),zeros=sum(x['zeros'] for x in rows),tmax=max(x['tmax'] for x in rows),first_shift=[sum(x['first_shift'][i] for x in rows) for i in range(4)],seconds=time.time()-t,rows=rows)
    with open(a.output,'w') as f: json.dump(out,f,indent=2)
    print(json.dumps({k:out[k] for k in ('j','workers','configs','residual','zeros','tmax','first_shift','seconds')}))
if __name__=='__main__':main()
