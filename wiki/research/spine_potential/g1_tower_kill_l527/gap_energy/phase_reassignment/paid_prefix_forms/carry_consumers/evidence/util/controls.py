"""Small exact chart controls and an independent linear specialization."""
from support import pc, require
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

sys.set_int_max_str_digits(0)
from norm_lifts import norm
from subset_consumer import norm_ratio


def cycle(q,sign,d,g,N):
    require(q**d+sign*((1<<g)-1)==1<<(d+g), 'q**d+sign*((1<<g)-1)==1<<(d+g)')
    require(q!=5 or (1<<d)%3==1, 'q!=5 or (1<<d)%3==1')
    source=q**(d*N)
    tolls=[sign*((1<<g)-1)*(1<<((d+g)*i))*q**(d*(N-1-i)) for i in range(N)]
    z=1<<((d+g)*N)
    require(source+sum(tolls)==z, 'source+sum(tolls)==z')
    best=None;best_r=F(0);tested=0;zeros=0
    for mask in range(1,(1<<N)-1):
        a=sum(t for i,t in enumerate(tolls) if mask>>i&1)
        b=sum(tolls)-a;s=source+a
        if not a or not b or not s:
            zeros+=1;continue
        r=norm_ratio([source,a,-s],q)*norm_ratio([s,b,-z],q)
        tested+=1
        if best is None or r>best_r:
            best_r=r
            first=norm([source,a,-s],q);second=norm([s,b,-z],q)
            best=dict(mask=mask,first=first,second=second,Phi_sum=first['Phi']+second['Phi'],
                      S=first['height']+second['height'])
    old=norm([source]+tolls+[-z],q)
    require(best is not None, 'best is not None')
    best['D']=old['Phi']-best['Phi_sum']
    print('two-comparison control',q,sign,'N',N,'Phi',best['Phi_sum'],'D',best['D'],flush=True)
    return dict(q=q,sign=sign,depth=d,g=g,N=N,source=1,endpoint=1,tested=tested,
                zero_candidates=zeros,old=old,best=best,ratio=str(best_r))
