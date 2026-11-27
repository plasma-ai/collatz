"""Positive three-phase boundary mixture for the joint word pair."""
from fractions import Fraction as F
from pathlib import Path
import json
from transports import carry,disc,orbit,need
from mixtures import odd_path

def lines(word,a=F(1),b=F(0)):
    out=[(a,b)]
    for e in word:
        a,b=3*a/2**e,(3*b+1)/2**e
        out.append((a,b))
    return out

w=(1,1,1,1,3,1,2,1,2,3)
v=(1,1,3,1,1,1,3,2,1,2)
alpha=[F(717,4096),F(1983,4096),F(1396,4096)]
phases=(0,1,7)
src=lines(w)
r=sum(a*src[j][0] for a,j in zip(alpha,phases))
t=sum(a*src[j][1] for a,j in zip(alpha,phases))
Q=2**20; p=1708287; s=1139935
need((r,t)==(F(p,Q),F(s,Q)),'positive source-phase map')
need(sum(alpha)==1 and min(alpha)>0,'positive weights')
D=disc(w); C,V=carry(w),carry(v)
need(Q*V==p*C+s*D,'full conductor transfer identity')
tar=lines(v,r,t)
a,b=src[4]
need(all(a>c for c,d in tar),'strict comparison slopes')
threshold=max((d-b)/(a-c) for c,d in tar)
need(all(17*(a-c)+b-d>0 for c,d in tar),'whole half-line peak bound')
need(tar[-1]==(r*src[-1][0],r*src[-1][1]+t),'functional endpoint identity')
native=orbit(w,3,499); target=orbit(v,3,499)
need(sum(x*native[j] for x,j in zip(alpha,phases))==target[0],
     'native positive three-phase mixture')
X,Y=2**sum(w),3**len(w)
mod=2*Q*X
x=((Q*X-p*C-s*X)*pow(p*Y,-1,mod))%mod
need((p*x+s)%Q==0,'ordinary integer entry')
xs=odd_path(x,w); zs=odd_path((p*x+s)//Q,v)
need(xs is not None and zs is not None,'ordinary exact valuations')
need(Q*zs[-1]==p*xs[-1]+s,'ordinary matched endpoints')
need(min(xs)>=17 and min(zs)>=17 and max(zs)<max(xs),'ordinary peak decrease')
res=dict(w=w,v=v,phases=phases,weights=list(map(str,alpha)),p=p,Q=Q,s=s,
         threshold=str(threshold),source=xs,target=zs,source_max=max(xs),target_max=max(zs))
print(json.dumps(res),flush=True)
(Path(__file__).resolve().parents[1]/'output'/f'{Path(__file__).stem}.json').write_text(json.dumps(res,indent=2)+'\n')
