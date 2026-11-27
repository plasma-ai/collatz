"""Ordinary open-window test for the genuinely joint native word pair."""
from fractions import Fraction as F
from pathlib import Path
import json
from transports import carry, disc, need, support

w=(1,1,1,1,3,1,2,1,2,3)
v=(1,1,3,1,1,1,3,2,1,2)
p,Q,s=25,128,2745
X,Y=2**sum(w),3**len(w)
C,V=carry(w),carry(v)
need(Q*V==p*C+s*(X-Y),'functional matching')

def lines(word,a=F(1),b=F(0)):
    ans=[(a,b)]
    for e in word:
        a,b=3*a/2**e,(3*b+1)/2**e
        ans.append((a,b))
    return ans

src=lines(w); dst=lines(v,F(p,Q),F(s,Q))
a,b=src[4]
need(all(a>c for c,d in dst),'positive comparison slopes')
floor=max((d-b)/(a-c) for c,d in dst)
need(all(17*(a-c)+b-d>0 for c,d in dst),'strict peak bound at 17')
need(dst[-1]==(p*src[-1][0]/Q,(p*src[-1][1]+s)/Q),'matched endpoints')
mod=2*Q*X
x=((Q*X-p*C-s*X)*pow(p*Y,-1,mod))%mod

def path(x,word):
    out=[x]
    for e in word:
        n=3*out[-1]+1
        need(n%(2**e)==0 and (n//2**e)%2==1,'literal odd transition')
        out.append(n//2**e)
    return out

need((p*x+s)%Q==0,'integer entry')
xs=path(x,w); zs=path((p*x+s)//Q,v)
need(Q*zs[-1]==p*xs[-1]+s,'integer endpoint matching')
need(min(xs)>=17 and min(zs)>1 and max(zs)<max(xs),'positive ordinary peak decrease')
def to_one(t):
    out=[t]
    while t!=1 and len(out)<=10000:
        n=3*t+1
        while n%2==0:
            n//=2
        t=n; out.append(t)
    need(t==1,'bounded witness reached 1')
    return out

complete=to_one(x)
for t in range(1,17,2):
    to_one(t)
missing=sorted(support([F(t) for t in zs])-support([F(t) for t in complete]))
result=dict(source_word=w,target_word=v,p=p,Q=Q,s=s,D=X-Y,C=C,V=V,
            threshold=str(floor),source=xs,target=zs,source_max=max(xs),target_max=max(zs),
            full_source_path_to_one=complete,new_support_after_full_source_path=missing)
print(json.dumps(result),flush=True)
(Path(__file__).resolve().parents[1]/'output'/f'{Path(__file__).stem}.json').write_text(json.dumps(result,indent=2)+'\n')
