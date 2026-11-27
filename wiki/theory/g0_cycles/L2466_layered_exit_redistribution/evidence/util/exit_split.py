"""Whole-conductor width-one splitting at arbitrary exits.

One label per block 1^k e, e>=2. Exact zero subset sums give a pair of
ordinary targets when the source is ordinary. Controls are replayed, not
used as presumptive positive 3x+1 sources.
"""
from collections import defaultdict, Counter
from itertools import product
from math import gcd
from donor_cycles import need
from donor_width import source


def nums(w,q=3):
    n=a=0
    for e in w:
        n=q*n+2**a
        a+=e
    delta=2**a-q**len(w)
    ns=[]
    for e in w:
        ns.append(n)
        need((q*n+delta)%2**e == 0,'rotation integral')
        n=(q*n+delta)//2**e
    need(n==ns[0],'rotational closure')
    return ns,delta

def setup(w,q=3):
    ns,delta=nums(w,q)
    cut=min(range(len(w)),key=lambda i:ns[i])
    w=w[cut:]+w[:cut]
    ns,delta=nums(w,q)
    need(w[-1]>1,'minimum at exit boundary')
    groups=[];weight=0;rows=[];a=0
    for j,e in enumerate(w):
        weight+=q**(len(w)-1-j)*2**a
        rows.append(j)
        a+=e
        if e>1:
            groups.append((weight,tuple(rows)))
            weight=0;rows=[]
    need(not rows,'whole blocks')
    return w,ns,delta,groups

def subset_sums(weights,g):
    ans=[(0,0)]
    for j,w in enumerate(weights):
        ans += [((s+w)%g,mask|(1<<j)) for s,mask in ans]
    return ans

def solve(w,q=3,full=True):
    w,ns,delta,groups=setup(w,q)
    E=len(groups);g=gcd(ns[0],delta)
    n=ns[0];cut=E//2
    left=subset_sums([p[0] for p in groups[:cut]],g)
    right=subset_sums([p[0] for p in groups[cut:]],g)
    rd=defaultdict(list)
    for s,m in right:
        rd[s].append(m)
    valid=0;proper=0;saving=Counter();best=None
    mask_all=(1<<E)-1
    for r,lm in left:
        for rm in rd.get((-r)%g,[]):
            mask=lm|(rm<<cut)
            valid+=1
            if mask in (0,mask_all):
                continue
            proper+=1
            # Pick exactly one from each complement pair: its first label is 1,
            # so its phase at the source minimum is strictly smaller.
            if not (mask&1):
                continue
            labels=[0]*len(w)
            W=0
            for j,(wt,inds) in enumerate(groups):
                b=(mask>>j)&1
                W+=wt*b
                for i in inds:
                    labels[i]=b
            f=tuple(e+labels[(i+1)%len(w)]-labels[i] for i,e in enumerate(w))
            need(all(e>=1 for e in f),'positive exponents')
            nt,dt=nums(f,q)
            need(dt==delta and sum(f)==sum(w),'same counts')
            need(2*nt[0]==n+W,'split numerator')
            need(nt[0]%g==0 and W%g==0,'whole gcd')
            need(nt[0]<n,'smaller at original minimum')
            need(all(y<=2*x and x<=2*y for x,y in zip(ns,nt)),'width-one heights')
            loss=E-sum(e>1 for e in f)
            need(loss>=0,'exit rank')
            saving[loss]+=1
            record=dict(mask=mask,labels=labels,word=f,subset_weight=W,numerator=nt[0],loss=loss)
            if best is None or nt[0]<best['numerator']:
                best=record
            if not full:
                return dict(word=w,K=len(w),A=sum(w),E=E,g=g,Delta=delta,N=n,proper_at_least=2,best=best)
    need(valid==proper+2,'two constant labels')
    need(proper%2==0,'complement pairs')
    return dict(word=w,K=len(w),A=sum(w),E=E,g=g,Delta=delta,N=n,total_masks=2**E,
                admitted=valid,proper=proper,smaller_targets=proper//2,loss_hist=dict(saving),best=best)

def controls():
    rows=[]
    for q,b,w,start in [(3,-1,(1,2),5),(3,-1,(1,1,1,2,1,1,4),17),
                         (5,1,(1,3,3),17),(5,1,(1,1,5),13)]:
        ns,d=nums(w,q)
        need(b*ns[0]==d*start,'native closed point')
        out=solve(w,q)
        need(out['proper']==0,'native cycle preserved')
        rows.append(dict(q=q,b=b,start=start,result=out))
    return rows
