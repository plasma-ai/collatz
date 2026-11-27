"""Fresh explicit checks of the complete-cut and reference-core arguments."""
from pathlib import Path
from collections import deque
from fractions import Fraction as F
import json,sys
OUT=Path(__file__).resolve().parent.parent/'output'
OUT.mkdir(parents=True,exist_ok=True)

def need(x,m):
 if not x:raise RuntimeError(m)
def T(x,m=3,b=1):return (m*x+b)//2 if x&1 else x//2
# Independent finite-state enumeration of the minus shadow, including O loops.
seen={(1,0)};todo=deque(seen)
while todo:
 c,p=todo.popleft();nxt=[]
 if p<4:nxt.append((2*c,p+1))
 if (2*c+1)%3==0:nxt.append(((2*c+1)//3,p))
 for v in nxt:
  need(1<=v[0]<=2**v[1],'minus shadow bound')
  if v not in seen:seen.add(v);todo.append(v)
shadows={p:sorted(c for c,e in seen if e==p) for p in range(5)}
X=2894;MAX=638468;targets={}
for p,cs in shadows.items():
 s=0
 while 3**p*2**s*X-2**p<=MAX:
  for c in cs:targets.setdefault(3**p*2**s*X-c,[]).append((p,s,c))
  s+=1
need(3**5*X-2**5>MAX,'all larger p excluded')
need(sum(len(v) for v in targets.values())==39,'complete reference target list')
hits=[];mx=0;steps=0;max_l=0
for q in range(1,2033):
 x=q;l=o=0;visited=set()
 while x not in visited:
  for p,s,c in targets.get(x,[]):hits.append((p,s,c,q,l,o))
  visited.add(x);mx=max(mx,x);steps+=1
  o+=x&1;x=T(x);l+=1
 need(x in (1,2),'all reference originals terminate')
 max_l=max(max_l,l)
need(mx==MAX,'exact reference maximum')
need(hits==[(1,0,2,2031,9,7)],'only the original full-price identity remains')
need(F(3*2**9,3**7)==F(512,729),'original slope exactly retained')
# Test the N+s reverse cut directly on independently enumerated native paths.
prefixes=payers=0
for N in range(1,11):
 for s in range(3):
  M=N+s;start=3**M-1
  stack=[(start,'')]
  while stack:
   x,w=stack.pop();L=len(w)
   if L>=M:
    z=start;c=1;p=0
    for a in w[:M]:
     if a=='E':z*=2;c*=2;p+=1
     else:
      need((2*z-1)%3==0 and (2*c+1)%3==0,'native comparison cut')
      z=(2*z-1)//3;c=(2*c+1)//3
    need(z==3**p*2**M-c and 1<=c<=2**p,'whole first-M identity')
    prefixes+=1
    ell=v=B=0
    for a in w[M:]:
     B*=2;ell+=1
     if a=='O':B+=3**v;v+=1
    need((2**ell*z-B)==x*3**v,'residual word identity')
    if x<2**N-1:
     need(w.count('O')>M,'a payer has more than M odd steps')
     payers+=1
   if L==M+8:continue
   if w.count('E')<4:stack.append((2*x,w+'E'))
   if x%3==2:stack.append(((2*x-1)//3,w+'O'))
need(payers>0,'nonempty positive payer controls')
# Negative rational references must cross sign before becoming an integer.
need(all(3**d<2032*2**d for d in range(1,19)),'negative depth18 integer-head bound')
q=F(2032*2**19-3**19,3**19);need(q<0,'first possible negative-reference depth')
x=q
for _ in range(19):
 need(x.numerator%2==1,'literal rational O parity')
 x=(3*x+1)/2
need(x==2031,'depth19 negative family reaches the original reference')
# Exact finite radix transformation, not a source descent.
P=243*(1<<3940)
for u in range(4):
 for d in range(3):need(527+P*(3*u+d)==3*(527+P*u)+P*d-1054,'cubic radix identity')
# Four complete native controls, with their cycles intact.
controls=[(3,-1,[5,7,10]),(3,-1,[17,25,37,55,82,41,61,91,136,68,34]),
          (5,1,[13,33,83,208,104,52,26]),(5,1,[17,43,108,54,27,68,34])]
for m,b,cyc in controls:
 need(1 not in cyc and all(T(x,m,b)==cyc[(i+1)%len(cyc)] for i,x in enumerate(cyc)),'native control cycle')
# Reconstruct the known ternary certificate and the distinct original guards.
from common import OLD_EVIDENCE
sys.path.insert(0,str(OLD_EVIDENCE))
from util.fixed_input import target_parameter
hard=target_parameter();Nh=527+P*hard
need((pow(2,Nh%(2*3**7),3**8)-2894)%3**7==0,'hard reference agreement')
need((pow(2,Nh%(2*3**7),3**8)-2894)%3**8!=0,'hard first reference mismatch K7')
for t,expected in [(7429,True),(7429+(1<<2048),False)]:
 N=527+P*t;need(((4096*pow(2,N,6561)-12677)%6561==0)==expected,'distinct t0/t* ternary guards')
N=4952381;n=(512*(1<<N)-1129)//729;q=((1<<(N+23))-29697163)//3**15
need(0<q<n,'known nonpower full price')
y=n
for a in 'OOOOEOOOEE':
 need((y&1)==(a=='O'),'known source word native');y=T(y)
z=q
for a in 'OOOOOEOOEOEOEOOOOOEEOOEE':
 need((z&1)==(a=='O'),'known donor word native');z=T(z)
need(z==y,'known whole nonpower merger')
result={'reference_originals':2032,'reference_steps':steps,'reference_max':mx,'reference_max_clock':max_l,
        'reference_targets':39,'reference_hits':hits,'shadow_layers':shadows,
        'factorization_prefixes':prefixes,'factorization_payers':payers,
        'negative_reference_bound':18,'hard_mismatch_depth':7,'controls':4}
(OUT/'core_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result),flush=True)
# The existing full fiber decoder is a separate paid calibration. Redirect output locally.
from util import calibration
calibration.HERE=OUT
calibration.main()
