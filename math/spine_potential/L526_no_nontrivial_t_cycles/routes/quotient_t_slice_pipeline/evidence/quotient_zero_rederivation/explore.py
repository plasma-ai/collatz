#!/usr/bin/env python3
"""Independent exact implementation from L372/L576 prose; exploratory bounded probe."""
from itertools import combinations, product
from math import gcd
import argparse, json, time

PQS=[(1,1),(2,1),(3,2),(8,5),(19,12),(65,41),(84,53),(485,306),(1054,665),(24727,15601)]

def partial(j):
    if j<2: return None
    p,q=PQS[j]; p1,q1=PQS[j-1]; p2,q2=PQS[j-2]
    assert (p-p2)%p1==0 and (q-q2)%q1==0
    a=(p-p2)//p1
    assert q==a*q1+q2
    return a

def stdword(j):
    s0=(1,); s1=(2,)
    if j==0:return s0
    if j==1:return s1
    a0,a1=s0,s1
    for k in range(2,j+1):
        a=partial(k)
        a0,a1=a1,a1*a+a0
    return a1

def val(n,p):
    if n==0:return 10**9
    n=abs(n); v=0
    while n%p==0:
        v+=1;n//=p
    return v

def norm_value(terms, us, p,q):
    # term = (sigma, N, alpha, beta)
    lam=min(t[2]+u*p for t,u in zip(terms,us))
    mu=min(t[3]-u*q for t,u in zip(terms,us))
    out=0
    for (sg,N,a,b),u in zip(terms,us):
        e=a+u*p-lam; f=b-u*q-mu
        assert e>=0 and f>=0
        out += sg*N*(1<<e)*pow(3,f)
    return out,(lam,mu)

def systems(j, seams, signs, collapse='D1'):
    p,q=PQS[j]; p1,q1=PQS[j-1]; p2,q2=PQS[j-2]
    w=stdword(j); assert len(w)==q and sum(w)==p
    heights=[0]
    for x in w: heights.append(heights[-1]+x)
    if collapse=='D1':
        U=(1<<p1)-pow(3,q1)
        base=((-1)**j,1,p+p1-2,1)
    elif collapse=='D2':
        a=partial(j)
        U=(1<<p2)-pow(3,q2)
        S=sum(pow(3,(a-1-t)*q1)*(1<<(t*p1)) for t in range(a))
        base=((-1)**(j-1),S,p1+p2-2,q2+1)
        assert gcd((1<<p)-pow(3,q),U)==1
    else: raise ValueError
    terms=[base]
    for s,c in zip(seams,signs):
        V=heights[s]-(1 if c<0 else 0)
        terms.append((c*(1 if U>0 else -1),abs(U),V,q-s))
    return terms

def shifts(n):
    # base u=0, defect shifts monotone: (0...0),(1,0...),(1,1,0...),...
    for r in range(n+1):
        yield (0,)+((1,)*r)+((0,)*(n-r))

def scan(j,n,also_d2=False,collect_bounds=False):
    p,q=PQS[j]; D=(1<<p)-pow(3,q); assert D!=0
    cnt=res=0; maxbound=0; hist={}; direct=0
    worst=None
    for seams in combinations(range(1,q+1),n):
      for signs in product((-1,1),repeat=n):
        cnt+=1
        cand=[]
        for col in (('D1','D2') if also_d2 else ('D1',)):
          terms=systems(j,seams,signs,col)
          for us in shifts(n):
            C,meta=norm_value(terms,us,p,q)
            cand.append((abs(C),C,col,us,meta))
        best=min(cand)
        b=best[0]//abs(D)
        if b:
            res+=1
            if b>maxbound: maxbound=b; worst=(seams,signs,b,best)
            # actual truncating quotient of best C by D; inventory only diagnostic
            tq=abs(best[1])//abs(D)
            hist[tq]=hist.get(tq,0)+1
        # direct divisibility of rho-equivalent collapsed object, use D1 any shift
        C0=norm_value(systems(j,seams,signs,'D1'),next(shifts(n)),p,q)[0]
        if C0%D==0: direct+=1
    return dict(j=j,n=n,q=q,configs=cnt,residual=res,tmax=maxbound,hist=hist,direct_hits=direct,worst=worst)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--min-j',type=int,required=True);ap.add_argument('--max-j',type=int,required=True);ap.add_argument('--area',type=int,choices=[2,3],required=True);ap.add_argument('--d2',action='store_true');ap.add_argument('--output',required=True)
    a=ap.parse_args(); out=[]
    for j in range(a.min_j,a.max_j+1):
        t=time.time(); r=scan(j,a.area,a.d2,True);r['seconds']=time.time()-t;out.append(r);print(json.dumps(r,default=str))
    with open(a.output,'w') as f: json.dump(out,f,indent=2,default=str)
if __name__=='__main__':main()
