"""First test: allow small ternary denominators at the positive reference."""
import json,sys,time,math
from fractions import Fraction as F
from pathlib import Path
from guard_code import P,need
from adaptive_reference import close,TH
from util.fixed_input import target_parameter
OUT=Path(__file__).resolve().parent.parent/'output'
OUT.mkdir(parents=True,exist_ok=True)
X=2894;D=4;t=target_parameter();N=527+P*t
SHIFTS={0,1,14,15,16,17,24,25,32,33}
head_bound=(2034*3**D+2**D-1)//2**D
memo={1:2,2:2};M=2
for q in range(1,head_bound+1):
 x=q;path=[];seen=set()
 while x not in memo:
  need(x not in seen,'integer heads terminate')
  seen.add(x);path.append(x);x=(3*x+1)//2 if x&1 else x//2
 mx=memo[x]
 for y in reversed(path):mx=max(mx,y);memo[y]=mx
 M=max(M,memo[q])
shadow={1:''};targets={}
for p in range(50):
 if 3**p*X-2**p>M:break
 for s in range(50):
  if 3**p*2**s*X-2**p>M:break
  for c,w in shadow.items():targets.setdefault(3**p*2**s*X-c,[]).append((p,s,c,w))
 nxt={}
 for c,w in shadow.items():
  for v,ww in close(2*c,w+'E').items():nxt.setdefault(v,ww)
 shadow=nxt
hits=[];counts={};first={};steps=0;inputs=0;max_l=max_o=0;started=time.monotonic()
for d in range(1,D+1):
 den0=3**d;limit=(512*X*den0)//729
 for a in range(1,limit+1):
  if a%3==0:continue
  inputs+=1;x=a;k=d;l=o=0;w=''
  while k or x not in (1,2):
   if k==0 and x in targets:
    for p,s,c,sw in targets[x]:
     alpha=F(3**p*2**(s+l),3**o)
     K=o-p-d
     if K<6:continue
     b=F(a,den0)-alpha*X
     den=math.lcm(b.denominator,alpha.denominator)
     A=int(alpha*den);B=int(b*den)
     guard=(A*pow(2,N,den)+B)%den==0
     margin=TH-alpha;const=F(-1129,729)-b
     need(N>abs(const.numerator).bit_length()+margin.denominator.bit_length()+4,'exact full-price sign')
     pays=margin>0 or margin==0 and const>0
     row={'d':d,'a':a,'p':p,'s':s,'c':c,'shadow_word':sw,'l':l,'o':o,
          'forward_word':w,'K':K,'alpha':str(alpha),'A':A,'B':B,'den':den,
          'native_at_hard':guard,'price_at_hard':pays,'available_shift':s in SHIFTS,'E_bank':p+l-o}
     hits.append(row);counts[K]=counts.get(K,0)+1;first.setdefault(K,row)
   z='O' if x&1 else 'E';w+=z;l+=1;steps+=1
   if x&1:
    o+=1
    if k:x=(x+3**(k-1))//2;k-=1
    else:x=(3*x+1)//2
   else:x//=2
  need(x in (1,2),'whole rational path terminates')
  max_l=max(max_l,l);max_o=max(max_o,o)
 good=[r for r in hits if r['native_at_hard'] and r['price_at_hard'] and r['available_shift']]
result={'reference_X':X,'denominator_depth_max':D,'integer_head_bound':head_bound,
        'integer_maximum':M,'inputs':inputs,'steps':steps,'max_l':max_l,'max_o':max_o,'compatible_hits':len(hits),'favorable_compatible_hits':sum(r['price_at_hard'] for r in hits),
        'by_first_mismatch_depth':counts,'one_per_depth':first,'usable_hits':good,
        'seconds':time.monotonic()-started,'hits':hits,
        'scope':'all slopes, positive reference donors with reduced denominator3^d,1<=d<=4; negative reference donors and larger denominators excluded from this test'}
(OUT/'rational_reference.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ('hits','one_per_depth','usable_hits')} | {'usable_hits':good[:3]}),flush=True)
