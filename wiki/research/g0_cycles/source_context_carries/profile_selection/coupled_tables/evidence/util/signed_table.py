from pathlib import Path
from fractions import Fraction
from itertools import product
from collections import Counter
import json
BASE=Path(__file__).resolve().parent; ROOT=next(p for p in BASE.parents if (p/"pyproject.toml").is_file())
OUTPUT=BASE.parent/"output"; OUTPUT.mkdir(exist_ok=True)
Q=65; AA=878
B={64:358,32:179,16:1877,57:6504,54:3418}
T={64:6,32:3,16:-27,57:-104,54:-54}
# (residue, exponent): (next residue, sign multiplier, low height, high height)
EDGES={(64,1):(64,1,1,3),(64,2):(32,1,1,3),
       (32,1):(16,1,0,6),(16,1):(57,1,0,7),
       (57,3):(54,1,3,7),(54,2):(57,1,1,8),
       (54,5):(64,-1,1,5)}
def need(v,s):
 if not v:raise RuntimeError(s)
def source(word):
 a=0; rho=0
 for e in word:rho=3*rho+(1<<a);a+=e
 d=(1<<a)-3**len(word)
 if d<=0:return None
 x=Fraction(rho,d); c=x.denominator; xx=[int(c*x)]; v=x
 for e in word:v=(3*v+1)/(1<<e);xx.append(int(c*v));need((c*v).denominator==1,'native states')
 need(xx.pop()==xx[0],'native closure')
 return xx,c

def construct(word,X,c):
 need(len(word)==len(X) and c>0 and c%2==1,'source domain')
 K=len(word); need(all(x>0 and x%2==1 for x in X),'positive odd source')
 need(all((1<<e)*X[(i+1)%K]-3*X[i]==c for i,e in enumerate(word)),'literal input')
 state=64; signs=[]; rs=[]; sg=1
 for i,e in enumerate(word):
  need((state,e) in EDGES,'input grammar')
  need((X[i]-c*state)%65==0,'input source congruence')
  rs.append(state);signs.append(sg); state,eps,lo,hi=EDGES[state,e];sg*=eps
 need(state==64,'closed residue source')
 laps=1 if sg==1 else 2
 minimum_phase=min(range(K),key=X.__getitem__)
 need(rs[minimum_phase]==64,'minimum root in distinguished residue')
 seed_sign=signs[minimum_phase]
 HH=[]; UU=[]; YY=[]; labels=[]; sg=seed_sign; state=64
 for i in range(laps*K):
  j=i%K; e=word[j]; next_state,eps,lo,hi=EDGES[state,e]
  h=hi if sg==1 else lo
  mean_num=AA*X[j]+c*B[state];need(mean_num%65==0,'source-only mean integral')
  mean=mean_num//65; diff=c*sg*T[state];need((mean-diff)%2==0,'source-only parity')
  u=(mean-diff)//2;need((X[j]+u)%(1<<h)==0,'direct dyadic division')
  y=(X[j]+u)>>h
  HH.append(h);UU.append(u);YY.append(y);labels.append([state,sg]);state=next_state;sg*=eps
 need(state==64 and sg==seed_sign,'finite sign closure')
 F=[word[i%K]+HH[(i+1)%len(HH)]-HH[i] for i in range(len(HH))]
 need(min(F)>=1 and sum(F)==laps*sum(word),'literal target counts')
 need(min(UU)>=0 and all((1<<word[i%K])*UU[(i+1)%len(UU)]-3*UU[i]==c*((1<<HH[i])-1) for i in range(len(UU))),'all full carry rows')
 need(min(YY)>0 and all(y%2 and (1<<F[i])*YY[(i+1)%len(YY)]==3*y+c for i,y in enumerate(YY)),'literal decoded target')
 j=minimum_phase; need(YY[j]*65==63*X[j]-2*c and YY[j]<min(X),'strict distinguished minimum')
 need(min(YY)<min(X),'strict cycle minimum')
 d=(1<<(laps*sum(word)))-3**(laps*K); rho=0;a=0
 for i,h in enumerate(HH):rho=3*rho+(1<<a)*((1<<h)-1);a+=word[i%K]
 need(c*rho%d==0 and c*rho//d==UU[0],'entire repeated determinant')
 return {'laps':laps,'source_minimum':min(X),'target_minimum':min(YY),'minimum_phase':j,'source_word':word,'source_states':X,'forcing':c,'height':HH,'carry':UU,'target_word':F,'target_states':YY,'labels':labels,'D_target':d,'weighted_charge':rho}

# All finite identities that prove the unbounded grammar theorem.
for r in B:
 need((AA*r+B[r])%65==0,'mean congruence on every ordinary residue class')
 need((B[r]-T[r])%2==0,'mean/difference parity')
transition_checks=0
for (r,e),(v,eps,lo,hi) in EDGES.items():
 p=1<<e
 need((3*r+1-p*v)%65==0,'residue transition')
 need(AA+p*B[v]-3*B[r]==65*((1<<lo)+(1<<hi)-2),'mean charge identity')
 need(p*eps*T[v]-3*T[r]==(1<<lo)-(1<<hi),'signed difference identity')
 for (r2,e2),(v2,eps2,lo2,hi2) in EDGES.items():
  if r2!=v:continue
  for sgn in (-1,1):
   h=hi if sgn==1 else lo; hn=hi2 if sgn*eps==1 else lo2
   need(e+hn-h>=1,'all local orientation legality')
   transition_checks+=1

# The first construction consumes the source only, never a retained target.
data=json.loads((ROOT/'wiki/research/g0_cycles/source_context_carries/profile_selection/evidence/assets/native_witnesses.json').read_text())['repeated_source']
first=construct(data['word'],data['states'],data['forcing'])
need(first['target_minimum']==372769,'independent reconstructed first target')
# An unseen source-language test: every one/two-block tuple in this exact box.
params=list(product(range(15),range(5))); counts=Counter(); kept=[]
def block(a,b):return [1]*a+[2,1,1]+[3,2]*b+[3,5]
for n in (1,2):
 for ps in product(params,repeat=n):
  word=sum((block(*p) for p in ps),[]); counts['tuples']+=1
  sc=source(word)
  if sc is None:counts['nonpositive_D']+=1;continue
  X,c=sc
  if 5*min(X)<=19*c:counts['below_minimum_guard']+=1;continue
  if (X[0]+c)%65:counts['source_residue_failure']+=1;continue
  row=construct(word,X,c);counts['constructed']+=1;counts['laps_'+str(row['laps'])]+=1
  if len(kept)<12:kept.append(row)
output={'table':{'q':65,'a':AA,'b':B,'t':T,'edges':{str(k):v for k,v in EDGES.items()}},'transition_checks':transition_checks,'first':first,'box_counts':dict(counts),'sample_constructions':kept}
(OUTPUT/'five_residue_constructor.json').write_text(json.dumps(output,indent=2)+'\n')
print(json.dumps({'local_legality_checks':transition_checks,'first_source':first['source_minimum'],'first_target':first['target_minimum'],'first_laps':first['laps'],'box_counts':dict(counts)}),flush=True)
