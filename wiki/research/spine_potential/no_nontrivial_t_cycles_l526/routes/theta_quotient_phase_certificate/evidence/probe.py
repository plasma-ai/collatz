#!/usr/bin/env python3
"""High-precision interval probe of literal-phase theta quotients."""
from decimal import Decimal, getcontext
from itertools import combinations, product
import json

getcontext().prec=80
PI_LO=Decimal('3.14159265358979323846264338327950288419716939937510')
PI_HI=Decimal('3.14159265358979323846264338327950288419716939937511')
R=12

def carries(a,k):
    return [sum(3**(k-1-j)*2**q for j,q in enumerate(qs))
            for qs in combinations(range(a),k)]

def model(A,K,parts):
    N=abs(2**A-3**K); cs=[carries(a,k) for a,k in parts]; u=[]
    for i in range(len(parts)):
        u.append(2**sum(a for a,_ in parts[:i])*3**sum(k for _,k in parts[i+1:]))
    a=[(-pow(u[-1],-1,N)*x)%N for x in u[:-1]]
    P=list(product(*cs[:-1])); C=cs[-1]
    hits=sorted({(sum(x*y for x,y in zip(a,p))-c)%N for p in P for c in C})
    return N,a,P,C,hits

def tail_bound(n,s):
    s2=s*s; e1=(-Decimal(3)*(R+1)**2/s2).exp()
    t1=2*e1/(1-(-Decimal(3)*(2*R+3)/s2).exp())
    all1=1+2*(-Decimal(3)/s2).exp()/(1-(-Decimal(9)/s2).exp())
    return Decimal(n)*t1*all1**(n-1)

def theta_interval(N,a,r,s):
    n=len(a); lo=Decimal(0); hi=Decimal(0); s2=s*s
    for v in product(range(-R,R+1),repeat=n):
        if sum(x*y for x,y in zip(a,v))%N != r%N: continue
        q=sum(x*x for x in v)
        lo += (-PI_HI*Decimal(q)/s2).exp()
        hi += (-PI_LO*Decimal(q)/s2).exp()
    return lo,hi+tail_bound(n,s)

def aggregate(N,a,P,C,t,s):
    den=theta_interval(N,a,0,s); cache={0:(Decimal(1),Decimal(1))}
    lo=hi=Decimal(0)
    for p in P:
        for c in C:
            r=(sum(x*y for x,y in zip(a,p))-c-t)%N
            if r not in cache:
                num=theta_interval(N,a,r,s)
                cache[r]=(num[0]/den[1],num[1]/den[0])
            lo+=cache[r][0]; hi+=cache[r][1]
    return lo,hi,len(cache)

specs=[("corner-format",7,3,[(4,2),(3,1)]),
       ("corner-format",9,4,[(5,2),(4,2)]),
       ("corner-format",11,4,[(4,1),(4,2),(3,1)]),
       ("c=-1 twin",11,7,[(5,3),(6,4)])]
rows=[]; failures=[]
for label,A,K,parts in specs:
    N,a,P,C,hits=model(A,K,parts); avoid=next(t for t in range(N) if t not in hits)
    phases=sorted(set([0,hits[0],avoid])); vals=[]; avoid_certificates=0
    for s in map(Decimal,('0.5','1','2')):
        for t in phases:
            lo,hi,nr=aggregate(N,a,P,C,t,s)
            hit=t in hits
            vals.append({"s":str(s),"phase":t,"hit":hit,
                         "Q_interval":[f"{lo:.18E}",f"{hi:.18E}"],"residues":nr,
                         "avoidance_certificate":(not hit and hi<1)})
            if hit and lo<1: failures.append([N,str(s),t,"hit lower < 1"])
        alo,ahi,_=aggregate(N,a,P,C,avoid,s)
        avoid_certificates += ahi<1
    if not avoid_certificates: failures.append([N,"no s certified chosen avoid"])
    rows.append({"label":label,"cell":[K,A],"N":N,"dimension":len(a),"coefficients":a,
                 "source_size":len(P),"target_size":len(C),
                 "hit_phases":len(hits),"actual_phase_hit":0 in hits,
                 "chosen_hit":hits[0],"chosen_avoid":avoid,
                 "chosen_avoid_certified_scales":avoid_certificates,
                 "tail_upper_at_s2":f"{tail_bound(len(a),Decimal(2)):.18E}",
                 "values":vals})
out={"arithmetic":"80-digit Decimal with directed pi endpoints and analytic tail",
     "truncation_linf":R,"models":rows,"failures":failures}
print(json.dumps(out,indent=2,sort_keys=True))
raise SystemExit(0 if not failures else 1)
