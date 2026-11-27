"""Reconstruct the literal packet and arithmetic witnesses with explicit failures, including -O."""
import json
from pathlib import Path
from fractions import Fraction as F
from math import gcd
from arithmetic import carry,disc,orbit
from determinants import detM
from affine import pref,bounded_cycles

def need(ok,msg):
    if not ok:raise ValueError(msg)

def sf6(n):
    n=abs(n)
    for p in (2,3):
        while n and n%p==0:n//=p
    return n

def main():
    out={};ctrl=[]
    for name,w,q,k in [('M5',(1,2),3,-1),('M17',(1,1,1,2,1,1,4),3,-1),
                      ('F13',(1,1,5),5,1),('F17',(1,3,3),5,1),('positive1',(2,),3,1)]:
        xs=orbit(w,q,k);need(all(x.denominator==1 and x%2 for x in xs),'native exact oddness')
        for i,a in enumerate(w):need(q*xs[i]+k==2**a*xs[(i+1)%len(w)],'native edge')
        if q==3 and k==-1:need(orbit(w,3,1)==[-x for x in xs],'negative conjugation')
        ctrl.append(dict(name=name,states=list(map(int,xs))))
    out['controls']=ctrl
    for x in range(1,17,2):
        y=x
        for _ in range(100):
            if y==1:break
            z=3*y+1;y=z//(z&-z)
        need(y==1,'ordinary floor')
    out['ordinary_odd_starts_below17']=8
    # The full-conductor necessary determinant test and its existing false converse.
    w=(1,1,1,1,2,2,1,4);D=disc(w);C=carry(w);N=sf6(detM(w))
    need((D,C,N)==(1631,7553,380023),'L1096 norm counterexample')
    need(N%D==0 and C%D!=0,'full norm false converse')
    out['norm_counterexample']=dict(w=w,D=D,C=C,norm=N)
    # One-prefix defects are not uniformly full-class.
    found=None
    for l in range(2,12):
        for A in range(l+1,2*l):
            if gcd(l,A)!=1 or 2**A-3**l<=1:continue
            b=tuple((i+1)*A//l-i*A//l for i in range(l))
            for i in range(1,l):
                for delta in (-1,1):
                    v=list(b);v[i-1]+=delta;v[i]-=delta
                    if min(v)<1:continue
                    g=gcd(carry(v),disc(v))
                    if g>1:found=dict(base=b,w=v,l=l,A=A,i=i,delta=delta,D=disc(v),C=carry(v),g=g);break
                if found:break
            if found:break
        if found:break
    need(found is not None,'non-full-class defect')
    out['one_prefix_nonfull']=found
    # Fixed donors can return as a measure before individual labelled donors return.
    w=tuple(map(int,'231114121111113'));ph=(0,5,10);a=(F(1,4),F(1,4),F(1,2));n=5
    blocks=[tuple(w[(p+j)%len(w)] for j in range(n)) for p in ph]
    B=8;Ct=sum(c*carry(u) for c,u in zip(a,blocks));mom=sum(c*2**sum(u) for c,u in zip(a,blocks))
    v=(3,1,1,2,1);need(mom==2**B and Ct==carry(v),'permutation block')
    beta=[c*F(2**sum(u),2**B) for c,u in zip(a,blocks)]
    d0={p:c for p,c in zip(ph,a)};d1={(p+n)%len(w):c for p,c in zip(ph,beta)}
    need(d0==d1,'unlabelled return')
    xs=orbit(w);z=sum(c*xs[p] for c,p in zip(a,ph));need(z==orbit(v)[0],'short fixed point')
    out['early_measure_closure']=dict(w=w,l=len(w),A=sum(w),ph=ph,alpha=list(map(str,a)),beta=list(map(str,beta)),
                                      target=v,z=str(z),source_max=str(max(xs)),target_max=str(max(orbit(v))))
    # Explicit H2 one-step resets over denominators prime to its conductor.
    w=(1,1,1,1,3,1,2,1,2,3);v=(1,1,3,1,1,1,3,2,1,2);D=disc(v);k=499
    xs=orbit(w,k=k);zs=orbit(v,k=k)
    data=[((0,2),(112,125),237),((0,3),(560,941),1501),((4,9),(284,315),599),
          ((0,1),(8,71),79),((0,2),(24,371),395),((0,3),(72,1429),1501),
          ((4,9),(1117,81),1198),((0,2,9),(1312,1058,1185),3555),
          ((0,1),(103,845),948),((0,2,9),(502,1868,1185),3555)]
    rows=[]
    for i,(ph,nums,Q) in enumerate(data):
        al=[F(n,Q) for n in nums];be=[a*F(2**w[p],2**v[i]) for a,p in zip(al,ph)]
        need(min(al)>0 and sum(al)==1 and gcd(Q,D)==1,'H2 admissibility')
        need(sum(a*xs[p] for a,p in zip(al,ph))==zs[i],'H2 initial reset')
        need(sum(be)==1 and sum(b*xs[(p+1)%len(w)] for b,p in zip(be,ph))==zs[(i+1)%len(v)],'H2 endpoint')
        need(zs[i]<max(xs) and zs[i]>min(xs),'H2 strict hull')
        rows.append(dict(i=i,phases=ph,numerators=nums,denominator=Q))
    out['H2_one_step_resets']=dict(w=w,v=v,k=k,D=D,rows=rows,source_max=str(max(xs)),target_max=str(max(zs)))
    # Elementary all-range two-donor classification, finite check of the resulting list.
    two=[]
    for d in range(1,301):
        for e in range(1,d):
            al=F(2**(d-e)*(2**e-1),2**d-1)
            if sf6(al.denominator)==1:two.append((d,e,str(al)))
    need(two==[(2,1,'2/3'),(6,3,'8/9')],'two-donor classification sample')
    out['two_donor_checked_to300']=two
    print(json.dumps(out,indent=1));(Path(__file__).resolve().parents[1] / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(out,indent=1))
if __name__=='__main__':main()
