"""Native one-bit tests and exact support-span bounds for retained clusters."""
from fractions import Fraction as F

from .native_clusters import tagged_cube
from .joint_majorant import classes
from .core import require as req
from .residue_cubes import bounds


def all_one_bit(r,A):
    low,hi=bounds(r,A)
    high=3*hi+1; W=high-low; M=high.bit_length(); n=0
    while 3**n<=high:n+=1
    Q2,Q3=2**M,3**n; Q=Q2*Q3; inv=pow(Q2,-1,Q3)
    total=0; hits=[]; best=None
    for q,s0,_,_,_ in classes(r,A,M,n):
        left,right,_,_=tagged_cube(r,A,M,n,q,s0)
        for a,(p,i,u) in enumerate(left):
            f=u.numerator*pow(u.denominator,-1,Q2)%Q2
            for b,(qv,t,v) in enumerate(right):
                for sign in [-1,1]:
                    g=sign*v.numerator*pow(v.denominator,-1,Q3)%Q3
                    d=f+Q2*((g-f)*inv%Q3)
                    d=min(d,Q-d)
                    req(d>0 and d % (2**p*3**qv)==0, 'forced native valuations')
                    req(Q<=d*(d/u+1)*(d/abs(v)+1), 'pure-prime separation')
                    record=dict(q=q,s0=s0,left_index=a,right_index=b,sign=sign,d=d,
                                u=str(u),v=str(v))
                    if best is None or d<best['d']:best=record
                    if d<=W:hits.append(record)
                    total+=1
    return dict(r=r,A=A,M=M,n=n,W=W,tested=total,minimum=best,
                number_within_W=len(hits),first_hits=hits[:8])


def span_for_cluster(row):
    r,A,M,n,q,s0=[row[k] for k in ['r','A','M','n','rank','s0']]
    left,right,L,R=tagged_cube(r,A,M,n,q,s0)
    Q2,Q3=2**M,3**n
    out=[]
    for a,x in enumerate(row['points']):
        for b,y in enumerate(row['points'][a+1:],a+1):
            delta=y['x']-x['x']
            ds2=[(((y['left_mask']>>i)&1)-((x['left_mask']>>i)&1),term)
                 for i,term in enumerate(left) if ((y['left_mask']^x['left_mask'])>>i)&1]
            ds3=[(((y['right_mask']>>j)&1)-((x['right_mask']>>j)&1),term)
                 for j,term in enumerate(right) if ((y['right_mask']^x['right_mask'])>>j)&1]
            U=sum((e*t[2] for e,t in ds2),F(0))
            V=sum((e*t[2] for e,t in ds3),F(0))
            pmin=min(t[0] for _,t in ds2)
            qmin=min(t[0] for _,t in ds3)
            imax=max(t[1] for _,t in ds2)
            tmax=max(t[1] for _,t in ds3)
            I=3**imax; T=2**tmax; g=2**pmin*3**qmin
            req(delta%g==0,'lowest native valuations divide the integer difference')
            req(U.denominator==I,'last ternary denominator is not cancelled')
            req(V.denominator==T,'last binary denominator is not cancelled')
            a2=I*(delta-U); a3=T*(delta-V)
            req(a2.denominator==a3.denominator==1,'integer cleared differences')
            req(a2!=0 and a3!=0,'pure-prime rational differences are not integers')
            req(int(a2)%Q2==0 and int(a3)%Q3==0,'both native congruences')
            RU=sum((abs(t[2]) for _,t in ds2),F(0))
            RV=sum((abs(t[2]) for _,t in ds3),F(0))
            H=F(I*T,g)
            req(Q2*Q3<=H*abs(delta)*(abs(delta)+RU)*(abs(delta)+RV),
                'exact full-support span inequality')
            out.append(dict(i=a,j=b,delta=delta,hamming_left=len(ds2),hamming_right=len(ds3),
                            real_U=str(U),real_V=str(V),g=g,imax=imax,tmax=tmax,
                            H=str(H),RU=str(RU),RV=str(RV),
                            congruence_multipliers=[str(a2/Q2),str(a3/Q3)]))
    return dict(r=r,A=A,pairs=out)
