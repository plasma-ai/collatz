"""Finite ordinary-orbit test for the complete positive-reference bank."""
import json
from pathlib import Path
from fractions import Fraction
from guard_code import need
OUT=Path(__file__).resolve().parent.parent/'output'
OUT.mkdir(parents=True,exist_ok=True)
X=2894;n0=2031;theta=Fraction(512,729)
Q=(512*X)//729
visits={};maxval=0;steps=0
for q in range(1,Q+1):
 x=q;l=o=0;seen=set()
 while x not in seen:
  visits.setdefault(x,[]).append((q,l,o));maxval=max(maxval,x);steps+=1
  seen.add(x)
  if x&1:x=(3*x+1)//2;o+=1
  else:x//=2
  l+=1
 need(x in (1,2),'all small originals close in the known cycle')

def closure(start,w):
 ans={start:w};x=start
 while x%3==1:
  y=(2*x+1)//3
  if y in ans:break
  w+='O';ans[y]=w;x=y
 return ans
shadow={1:''};rows=[];sets=[]
for p in range(20):
 if 3**p*X-2**p>maxval:break
 need(all(0<c<=2**p for c in shadow),'complete shadow size bound')
 sets.append({'p':p,'shadows':shadow})
 for s in range(20):
  if 3**p*2**s*X-2**p>maxval:break
  for c,w in sorted(shadow.items()):
   z=3**p*2**s*X-c
   for q,l,o in visits.get(z,[]):
    slope=Fraction(3**p*2**(s+l),3**o)
    # The residual path q -> z is the ordinary path in visits.
    rows.append({'p':p,'s':s,'c':c,'shadow_word':w,'z':z,'q':q,'l':l,'o':o,
                 'slope_num':slope.numerator,'slope_den':slope.denominator,
                 'strict_slope':slope<theta,
                 'equal_slope_payer':slope==theta and q<n0})
 nxt={}
 for c,w in shadow.items():
  for v,ww in closure(2*c,w+'E').items():nxt.setdefault(v,ww)
 shadow=nxt
result={'X':X,'n0':n0,'q_limit':Q,'ordinary_steps':steps,'maxval':maxval,
        'shadow_layers':sets,'hits':rows,
        'payers':[v for v in rows if v['strict_slope'] or v['equal_slope_payer']]}
(OUT/'reference_bank.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='shadow_layers'}),flush=True)
