"""Exact first tests of conductor payment; author checks only."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
import json
from pathlib import Path
from sympy import factorint

OUT = Path(__file__).resolve().parents[1]/'output'/'transports.json'

def need(ok, msg):
    if not ok:
        raise ValueError(msg)

def data(w, q=3):
    x, y, c = 1, 1, 0
    for a in w:
        c = q*c+x
        x *= 2**a
        y *= q
    return x, y, c

def carry(w, q=3):
    return data(w,q)[2]

def disc(w,q=3):
    x,y,c=data(w,q)
    return x-y

def canon(w):
    return min(w[i:]+w[:i] for i in range(len(w)))

def orbit(w,q=3,k=1):
    x=F(k*carry(w,q),disc(w,q))
    z=x
    ans=[]
    for a in w:
        ans.append(z)
        z=(q*z+k)/2**a
    need(z==x,'closure')
    return ans

def support(xs):
    return set().union(*(set(factorint(abs(x.numerator))) for x in xs))

def panel(name,w,q=3,k=1):
    D=abs(disc(w,q)); xs=orbit(w,q,k)
    need(min(xs)>0,'positive control')
    denom=F(carry(w,q),disc(w,q)).denominator
    eff=D//gcd(D,k)
    allrows=[]; closed={}; distinct={}
    for r in range(len(w)):
        rw=w[r:]+w[:r]
        for i in range(1,len(w)-1):
            for j in range(i+1,len(w)):
                pre,u,v=rw[:i],rw[i:j],rw[j:]
                vw=pre+v+u
                if canon(vw)==canon(w):
                    continue
                du,dv=disc(u,q),disc(v,q)
                K=dv*carry(u,q)-du*carry(v,q)
                need(carry(vw,q)-carry(rw,q)==2**sum(pre)*K,'swap identity')
                paid_clock=gcd(D,gcd(du,dv))
                paid_eff=gcd(eff,gcd(du,dv))
                residual=eff//paid_eff
                row=dict(rotation=r,cuts=[i,j],u=u,v=v,K=K,paid_clock=paid_clock,
                         effective_residual=residual,all_paid=gcd(D,K),
                         rational_same_denominator=(denom*K)%D==0,
                         native_integral=(k*carry(vw,q))%D==0,
                         target=vw)
                allrows.append(row); distinct[canon(vw)]=row
                if row['native_integral']:
                    zs=orbit(vw,q,k)
                    row['maximum']=str(max(zs))
                    row['support_new']=sorted(support(zs)-support(xs))
                    row['states']=list(map(str,zs))
                    closed[canon(vw)]=row
    lower=[z for z in closed.values() if F(z['maximum'])<max(xs)]
    rational=[z for z in distinct.values() if z['rational_same_denominator']]
    best=min(allrows,key=lambda z:z['effective_residual']) if allrows else None
    res=dict(name=name,w=w,q=q,k=k,D=D,factors={str(p):e for p,e in factorint(D).items()},
             source= list(map(str,xs)),source_max=str(max(xs)),source_denominator=xs[0].denominator,
             normalized_denominator=denom,
             effective_conductor=eff,swaps=len(allrows),distinct=len(distinct),
             min_clock_residual=best['effective_residual'] if best else None,
             min_full_clock_residual=D//max(z['paid_clock'] for z in allrows) if allrows else None,
             best_clock=best,closed=len(closed),lower=len(lower),
             rational_same_denominator=len(rational),first_lower=lower[:3])
    print(json.dumps(res),flush=True)
    return res

def local_payment_counterexample():
    # A local factor is paid by a source iff p divides gcd(C_w,D_w).
    for l in range(3,9):
        for w in product(range(1,5),repeat=l):
            if w != canon(w) or disc(w)<=0:
                continue
            g=gcd(disc(w),carry(w))
            if g==1:
                continue
            for p in factorint(g):
                for i in range(1,l-1):
                    for j in range(i+1,l):
                        a,u,v=w[:i],w[i:j],w[j:]
                        du,dv=disc(u),disc(v)
                        K=dv*carry(u)-du*carry(v)
                        if du%p==0 and K%p!=0:
                            res=dict(w=w,p=int(p),C=carry(w),D=disc(w),
                                     blocks=[a,u,v],du=du,dv=dv,
                                     Cu=carry(u),Cv=carry(v),K=K)
                            print('single_clock_failure',json.dumps(res),flush=True)
                            return res
    return None

def two_clock_gcd():
    checks=0
    for l in range(1,9):
        for A in range(l,4*l+1):
            for m in range(1,9):
                for B in range(m,4*m+1):
                    det=A*m-B*l
                    g=gcd(abs(2**A-3**l),abs(2**B-3**m))
                    if det:
                        need((pow(2,abs(det),g)-1)%g==0,'2 resultant')
                        need((pow(3,abs(det),g)-1)%g==0,'3 resultant')
                        need(abs(det)>=4 or g==1,'small determinant')
                    checks+=1
    print('clock_resultant_checks',checks,flush=True)
    return checks

if __name__=='__main__':
    w8=(1,1,1,1,1,1,5,2)
    v16=(1,1,1,2,1,1,2,1,1,2,1,2,2,1,3,4)
    specs=[('positive1',(2,),3,1),('M5',(1,2),3,-1),
           ('M17',(1,1,1,2,1,1,4),3,-1),
           ('F13',(1,1,5),5,1),('F17',(1,3,3),5,1),
           ('rational13',(1,2,1,2,2),3,1),
           ('native13',(1,2,1,2,2),3,13),
           ('rational8',w8,3,1),('native233_source',w8,3,233),
           ('rational16',v16,3,1),('native233_target',v16,3,233),
           ('native497',(1,1,1,1,1,3,6,2,2,2),3,497)]
    panels=[panel(*s) for s in specs]
    need(orbit((1,3,3),5)==[F(17),F(43),F(27)],'F17 native cycle')
    need(orbit((1,1,5),5)==[F(13),F(33),F(83)],'F13 native cycle')
    for w in ((1,2),(1,1,1,2,1,1,4)):
        native=orbit(w,3,-1)
        negative=orbit(w,3,1)
        need(negative==[-x for x in native],'negative ordinary mirror')
    need((disc((5,1,1,5)),carry((5,1,1,5)))==(4015,635),'open 245 window')
    res=dict(panels=panels,single_clock=local_payment_counterexample(),
             clock_checks=two_clock_gcd())
    OUT.write_text(json.dumps(res,indent=2)+'\n')
