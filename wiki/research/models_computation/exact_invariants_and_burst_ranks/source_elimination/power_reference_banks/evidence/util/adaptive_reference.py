"""Construct native bank certificates from exact small ternary references."""
import json,sys,time
from fractions import Fraction as F
from pathlib import Path
from guard_code import P,need
from common import OLD_EVIDENCE
sys.path.insert(0,str(OLD_EVIDENCE))
from util.fixed_input import target_parameter
OUT=Path(__file__).resolve().parent.parent/'output'
OUT.mkdir(parents=True,exist_ok=True)
TH=F(512,729);t=target_parameter();N=527+P*t
SHIFTS={0,1,14,15,16,17,24,25,32,33}

def T(x):return (3*x+1)//2 if x&1 else x//2

def close(c,w):
 a={c:w}
 while c%3==1:
  c=(2*c+1)//3
  if c in a:break
  w+='O';a[c]=w
 return a

def one(K):
 mod=3**K;X=pow(2,N%(2*3**(K-1)),mod)
 if X&1:X+=mod
 need(X%729==pow(2,527,729),'same ternary entrance')
 n0=(512*X-1129)//729;Q=(512*X)//729

 if Q>3000000:
  print(json.dumps({'K':K,'X_ref':X,'Q':Q,'status':'reference_size_limit_no_verdict'}),flush=True);return []
 start=time.monotonic();memo={1:2,2:2};maxval=2
 for q in range(1,Q+1):
  x=q;path=[];seen=set()
  while x not in memo:
   need(x not in seen,'no unclassified ordinary cycle')
   seen.add(x);path.append(x);x=T(x)
  mx=memo[x]
  for y in reversed(path):mx=max(mx,y);memo[y]=mx
  maxval=max(maxval,memo[q])
 targets={};shadow={1:''};layers=[]
 for p in range(50):
  if 3**p*X-2**p>maxval:break
  layers.append({'p':p,'count':len(shadow)})
  for s in range(80):
   if 3**p*2**s*X-2**p>maxval:break
   for c,w in shadow.items():
    z=3**p*2**s*X-c
    targets.setdefault(z,[]).append((p,s,c,w))
  nxt={}
  for c,w in shadow.items():
   for v,ww in close(2*c,w+'E').items():nxt.setdefault(v,ww)
  shadow=nxt
 hits=[];tested=0
 for q in range(1,Q+1):
  x=q;l=o=0;w=''
  while x not in (1,2):
   if x in targets:
    for p,s,c,sw in targets[x]:
     a=F(3**p*2**(s+l),3**o);b=F(q)-a*X
     margin=TH-a;const=F(-1129,729)-b
     if margin<0 or margin==0 and const<=0:continue
     den=a.denominator;An=int(a*den);Bn=int(b*den)
     guard=(An*pow(2,N,den)+Bn)%den==0
     row={'q_ref':q,'X_ref':X,'p':p,'s':s,'c':c,'shadow_word':sw,
          'residual_forward':w,'l':l,'o':o,'A':An,'B':Bn,'den':den,
          'price_margin':str(margin),'price_constant':str(const),
          'native_at_hard':guard,'available_shift':s in SHIFTS,'E_bank':p+l-o}
     need(N>abs(const.numerator).bit_length()+margin.denominator.bit_length()+4,'exact actual price sign')
     need(N>abs(Bn).bit_length()+den.bit_length()+4,'positive actual donor')
     hits.append(row)
   c='O' if x&1 else 'E';w+=c
   if c=='O':o+=1
   x=T(x);l+=1;tested+=1
 good=[v for v in hits if v['native_at_hard'] and v['available_shift']]
 result={'K':K,'X_ref':X,'n_ref':n0,'Q':Q,'maxval':maxval,'ordinary_steps':tested,
         'ordinary_unique':len(memo),'targets':len(targets),'layers':layers,
         'favorable_hits':len(hits),'usable_hits':good,'hits':hits,'seconds':time.monotonic()-start}
 (OUT/f'adaptive_ref_{K}.json').write_text(json.dumps(result,indent=2)+'\n')
 print(json.dumps({k:v for k,v in result.items() if k not in ('hits','layers','usable_hits')} | {'usable_hits':good[:5]}),flush=True)
 return good
if __name__=='__main__':
 for K in ([int(x) for x in sys.argv[1:]] or range(6,11)):
  if one(K):break
