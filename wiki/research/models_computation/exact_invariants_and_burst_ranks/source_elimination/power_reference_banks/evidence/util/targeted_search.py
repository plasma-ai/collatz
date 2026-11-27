"""Bounded heuristic repair on the SAME original. A miss has no exclusion scope."""
import json,math,sys,time
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from guard_code import P,need
from common import OLD_EVIDENCE
sys.path.insert(0,str(OLD_EVIDENCE))
from util.fixed_input import target_parameter
OUT=Path(__file__).resolve().parent.parent/'output'
OUT.mkdir(parents=True,exist_ok=True)
t=target_parameter();N=527+P*t;p3=[3**i for i in range(600)]
@lru_cache(None)
def xp(k):return pow(2,(N-1)%(2*p3[k-1]),p3[k])
def val(l,o,C):
 for k in range(o+1,599):
  if (3*(1<<l)*xp(k)+p3[o]-C)%p3[k]:return k-1-o
 raise RuntimeError('precision limit, no verdict')
def dead(l,o,C):return ((3*(1<<l)*xp(o+1)-C)%p3[o+1])//p3[o]==0
def pays(l,o,C):
 D=1024*p3[o]-2187*(1<<l);F=729*C-1129*p3[o]
 need(N>abs(F).bit_length()+5,'exact price sign')
 return D>0 or D==0 and F>0
front={(0,0,1):''};rows=[];hit=None;count=0;started=time.monotonic()
# Complete initial O choices.
for j in range(1,val(0,0,1)+1):front[(j,j,(1<<j)+p3[j]-(1<<j))]='O'*j
width=5000
for R in range(1,81):
 nxt={}
 for (l,o,C),w in front.items():
  l+=1;C*=2;w+='E';v=val(l,o,C)
  for j in range(v+1):
   ll=l+j;oo=o+j;CC=(C<<j)+p3[o]*(p3[j]-(1<<j));ww=w+'O'*j;count+=1
   if pays(ll,oo,CC):hit={'l':ll,'o':oo,'C':CC,'word':ww,'E':R};break
   if not dead(ll,oo,CC):nxt.setdefault((ll,oo,CC),ww)
  if hit:break
 if hit:break
 before=len(nxt)
 # Heuristic only: prefer small leading originals, retaining distinct constants.
 keys=sorted(nxt,key=lambda v:(Fraction(1<<v[0],p3[v[1]]),-v[2]))[:width]
 front={v:nxt[v] for v in keys}
 row={'E':R,'candidates':before,'retained':len(front),'discarded':max(0,before-width)};rows.append(row)
 if not front:break
result={'input':'fixed h=3500 original from fixed_input.py','endpoint':'T^10(n)',
        'width':width,'E_max':80,'visited':count,'hit':hit,'layers':rows,
        'seconds':time.monotonic()-started,'scope':'heuristic positive search; any discarded state prevents a nonpayment conclusion'}
(OUT/'targeted_search.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='layers'}),flush=True)
