from pathlib import Path
from math import gcd
from fractions import Fraction
import json
BASE=Path(__file__).resolve().parent
OUTPUT=BASE.parent/"output"; OUTPUT.mkdir(exist_ok=True)

def need(q,lab):
 if not q:raise RuntimeError(lab)
def comps(total,length):
 if length==1:
  if total>=1:yield [total]
 else:
  for x in range(1,total-length+2):
   for rest in comps(total-x,length-1):yield [x]+rest

def rational_root(f,g,c):
 rho=0; a=0
 for v in f:rho=g*rho+(1<<a); a+=v
 return Fraction(c*rho,(1<<a)-g**len(f))

def solve(e,c,g,F):
 L=len(e); E=sum(e); B=F-E; Db=(1<<F)-g**L; need(Db>0 and F>=L,'positive counts')
 G=Db//gcd(c,Db); S=E-L; T=F-L; cap=max(S,T)
 weights=[]; a=0
 for i,v in enumerate(e):weights.append(g**(L-1-i)*(1<<a)); a+=v
 best=None; retained=0
 for r in range(max(0,-B),S+1):
  cost=weights[0]*(1<<r); dp={(r,r==0,cost%G):(cost,[r])}
  for i in range(1,L):
   nex={}
   for (last,zero,res),(cost,path) in dp.items():
    for h in range(max(0,last-e[i-1]+1),cap+1):
     value=cost+weights[i]*(1<<h); key=(h,zero or h==0,value%G)
     if key not in nex or value<nex[key][0]:nex[key]=(value,path+[h])
   dp=nex; retained+=len(dp)
  for (last,zero,res),(C,path) in dp.items():
   if res or not(zero or r+B==0) or e[-1]+r+B-last<1:continue
   root=Fraction(c*C,Db*(1<<r)); need(root.denominator==1,'dyadic integrality from legal full admission')
   if best is None or root<best['root']:
    hh=path+[r+B]; f=[ee+hh[i+1]-hh[i] for i,ee in enumerate(e)]
    need(min(f)>=1 and sum(f)==F,'decoded word')
    need(rational_root(f,g,c)==root,'separate affine target root')
    best={'root':int(root),'heights':hh,'word':f,'weighted_power_sum':C}
 return {'B':B,'D_target':Db,'G_target':G,'cap':cap,'best':best,'retained':retained}

def direct(L,F,g,c):
 good=[]; words=0
 for f in comps(F,L):
  words+=1; root=rational_root(f,g,c)
  if root.denominator==1:
   v=int(root); states=[v]
   for ee in f:
    need((g*v+c)%(1<<ee)==0,'direct integer row')
    v=(g*v+c)>>ee
    need(v%2==1 and v>0,'direct oddness');states.append(v)
   need(states[-1]==states[0],'direct closure')
   good.append((int(root),f))
 return {'count':len(good),'words_tested':words,'minimum':min((r for r,f in good),default=None)}

cases=[([1,2,2],5,3),([1,1,3],5,3),([4,4],1547,3),([1,3,3],1,5),([1,1,5],1,5),([2],1,3),([1,2,3,4],1,3)]
# The last word is an algebraic clock only: no integral source premise is used by the target-count optimizer.
results=[]
for e,c,g in cases:
 L=len(e)
 for F in range(L,10):
  if (1<<F)<=g**L:continue
  a=solve(e,c,g,F); b=direct(L,F,g,c)
  need((None if a['best'] is None else a['best']['root'])==b['minimum'],'complete target minimum agrees')
  results.append({'source_clock':e,'forcing':c,'multiplier':g,'target_A':F,'minplus':a,'composition':b})
(OUTPUT/'variable_clock_minplus.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps({'complete_count_cells':len(results),'direct_words_tested':sum(r['composition']['words_tested'] for r in results),'negative_clock_cells':sum(r['minplus']['B']<0 for r in results),'states_retained':sum(r['minplus']['retained'] for r in results)}))
