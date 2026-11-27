"""Find ordinary first-integer heads at the prescribed ternary mismatch depth."""
import sys,json,time
from pathlib import Path
from fractions import Fraction as F
from guard_code import P,need
from adaptive_reference import close
from util.fixed_input import target_parameter
OUT=Path(__file__).resolve().parent.parent/'output'
OUT.mkdir(parents=True,exist_ok=True)
X=2894;K=7;HMAX=100000;t=target_parameter();N=527+P*t
mod=3**8;J3=((pow(2,N%(2*3**7),mod)-X)%mod)//3**7
need(J3 in (1,2),'actual first mismatch')
memo={1:2,2:2};M=2;start=time.monotonic()
for h in range(1,HMAX+1):
 x=h;path=[];seen=set()
 while x not in memo:
  need(x not in seen,'ordinary heads close')
  seen.add(x);path.append(x);x=(3*x+1)//2 if x&1 else x//2
 mx=memo[x]
 for y in reversed(path):mx=max(mx,y);memo[y]=mx
 M=max(M,memo[h])
shadow={1:''};targets={};layers=[]
for p in range(50):
 if 3**p*X-2**p>M:break
 layers.append((p,len(shadow)))
 for s in range(50):
  if 3**p*2**s*X-2**p>M:break
  for c,w in shadow.items():targets.setdefault(3**p*2**s*X-c,[]).append((p,s,c,w))
 nxt={}
 for c,w in shadow.items():
  for v,ww in close(2*c,w+'E').items():nxt.setdefault(v,ww)
 shadow=nxt
rows=[];vis=0
for h in range(1,HMAX+1):
 if h%3==2:continue
 x=h;l=o=0;w=''
 while x not in (1,2):
  if x in targets:
   for p,s,c,sw in targets[x]:
    if o-p!=K:continue
    admits=(pow(2,s+l,3)*J3+h)%3==2
    coeff=1<<(s+l);B=h*3**K-coeff*X
    e=0
    for k in range(1,128):
     mod=3**(K+k)
     z=(coeff*pow(2,N,mod)+B+3**K)%mod
     if z:e=k-1;break
    else:raise RuntimeError('valuation precision exhausted')
    need((e>=1)==admits,'first mismatch O guard')
    aa=F(coeff*2**e,3**(K+e))
    price=aa<F(512,729)
    row={'h':h,'p':p,'s':s,'c':c,'shadow_word':sw,'target':x,'l':l,'o':o,
         'forward_word':w,'A':coeff,'B':B,'D':3**K,'admits_first_fraction':admits,
         'odd_tail':e,'tail_alpha':str(aa),'tail_pays':price}
    rows.append(row)
  w+='O' if x&1 else 'E';o+=x&1;l+=1;vis+=1
  x=(3*x+1)//2 if x&1 else x//2
result={'X_ref':X,'K':K,'head_bound':HMAX,'maximum':M,'J_mod3':J3,'visited':vis,
        'target_count':len(targets),'rows':rows,'layers':layers,'seconds':time.monotonic()-start}
(OUT/'integer_heads.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ('rows','layers')} |
 {'heads':len(rows),'first_rows':rows[:8],'admitted':sum(r['admits_first_fraction'] for r in rows),
  'tail_payers':sum(r['tail_pays'] for r in rows)}),flush=True)
