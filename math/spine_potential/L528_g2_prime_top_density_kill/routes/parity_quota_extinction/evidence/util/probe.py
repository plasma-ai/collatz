#!/usr/bin/env python3
"""Scaled exact U' falsification census fixed in FORMULATION.md."""
import json,random,time
from pathlib import Path
HERE=Path(__file__).resolve().parent
SEED=20260730; NSTATES=5000; HOPS=160; DEPTH=400; NODE_CAP=5_000_000; INTERNAL=190

def b_of(D,H,C):
 P=3**D;r=(C*pow(pow(2,H,P),-1,P))%P
 return r or P
class State:
 __slots__=('b','P','dp')
 def __init__(self,b,P,dp):self.b,self.P,self.dp=b,P,dp

def child_rows(b,P,dp,sign=1):
 mul=9 if dp==2 else 3; Pp=P*mul;num=mul*b+sign; inv=pow(Pp%32,-1,32)
 out=[]
 for dn in (1,2):
  m=1<<(1+dn);j=(-num*inv)%m;b2=(num+j*Pp)>>(1+dn)
  out.append((b2,Pp,dn))
 return out

def reachable(rng,style):
 D=H=C=0;dp=1
 for _ in range(HOPS):
  if style=='nt':dn=2 if rng.random()<.72 else 1
  elif style=='uniform':dn=rng.choice((1,2))
  else:dn=1 if rng.random()<2/3 else 2
  D+=dp;H+=1+dn;C=3**dp*C+(1<<(H-(1+dn)));dp=dn
 return State(b_of(D,H,C),3**D,dp)

def shallow_score(st,depth=12):
 level=[(st.b,st.P,st.dp,0)];best=0
 for ell in range(1,depth+1):
  nxt=[]
  for b,P,dp,cr in level:
   for b2,Pp,dn in child_rows(b,P,dp):
    if b2&1:
     cr2=cr+(2905 if dn==2 else -7095)
     if cr2>=-400000:nxt.append((b2,Pp,dn,cr2));best=max(best,cr2)
  level=nxt
  if not level:return (ell-1,best)
 return (depth,best)

def make_states():
 rng=random.Random(SEED); out=[]
 for style,n in (('nt',2000),('uniform',1000),('orbit',1000)):
  for _ in range(n):out.append((style,reachable(rng,style)))
 cand=[]
 for _ in range(5000):
  st=reachable(rng,('nt','uniform','orbit')[rng.randrange(3)])
  cand.append((shallow_score(st),st))
 cand.sort(key=lambda z:z[0],reverse=True)
 out.extend(('adversarial12',st) for _,st in cand[:1000])
 return out

def rail_states():
 level=[(1,3,1,0,'')]; out=[]
 for ell in range(1,81):
  nxt=[]
  for b,P,dp,cr,path in level:
   for b2,Pp,dn in child_rows(b,P,dp):
    if b2&1:nxt.append((b2,Pp,dn,cr+(2905 if dn==2 else -7095),path+str(dn)))
  if not nxt:break
  nxt.sort(key=lambda x:(x[3],x[2]),reverse=True);level=nxt[:256]
  if ell>=8: b,P,dp,cr,path=level[0];out.append((f'rail{ell}',State(b,P,dp),cr,path))
 return out

def extinction(st,slack):
 level=[(st.b,st.P,st.dp,0)];nodes=0;maxcs=[];levels=[]
 for ell in range(1,DEPTH+1):
  nxt=[]
  for b,P,dp,cr in level:
   for b2,Pp,dn in child_rows(b,P,dp):
    if not b2&1:continue
    cr2=cr+(2905 if dn==2 else -7095)
    if cr2 < -slack*10000:continue
    nxt.append((b2,Pp,dn,cr2))
  nodes+=len(nxt);levels.append(len(nxt))
  if not nxt:return {'depth':ell,'extinct':True,'censored':False,'nodes':nodes,'peak':max(levels),'max_credit':max(maxcs) if maxcs else 0}
  maxcs.append(max(z[3] for z in nxt));level=nxt
  if nodes>NODE_CAP:return {'depth':ell,'extinct':False,'censored':True,'reason':'node_cap','nodes':nodes,'peak':max(levels),'max_credit':max(maxcs),'last_max_credit':maxcs[-1]}
 return {'depth':DEPTH,'extinct':False,'censored':True,'reason':'depth_cap','nodes':nodes,'peak':max(levels),'max_credit':max(maxcs),'last_max_credit':maxcs[-1]}

def twin():
 st=State(1,3,2);b,P,dp=st.b,st.P,st.dp;path=[]
 for ell in range(400):
  opts=[z for z in child_rows(b,P,dp,sign=-1) if z[0]&1]
  pick=next((z for z in opts if z[0]==1 and z[2]==2),None)
  if pick is None:return {'alive':False,'depth':ell,'state':[b,P,dp]}
  b,P,dp=pick;path.append(2)
 return {'alive':True,'depth':400,'b':b,'dp':dp,'all_d2':all(x==2 for x in path)}

def main():
 start=time.monotonic();tw=twin();print('TWIN',json.dumps(tw),flush=True)
 states=make_states();rails=rail_states(); print(f'DATASET base={len(states)} rails={len(rails)}',flush=True)
 rows=[];completed={str(s):0 for s in (40,20,6)};stop=False
 with (HERE/'rows.jsonl').open('w') as f:
  # Strongest slack first; a time-bound still returns the most falsifying pass.
  for slack in (40,20,6):
   seq=states+[(tag,st) for tag,st,_,_ in rails]
   for idx,(style,st) in enumerate(seq):
    r=extinction(st,slack);r.update({'slack':slack,'index':idx,'style':style})
    f.write(json.dumps(r)+'\n');f.flush();rows.append(r);completed[str(slack)]+=1
    if not r['extinct']:print('CENSORED',json.dumps(r),flush=True)
    if time.monotonic()-start>=INTERNAL:stop=True;break
   print('SLACK_DONE',slack,completed[str(slack)],flush=True)
   if stop:break
 result={'formulation':'FORMULATION.md','seed':SEED,'base_states':len(states),'rail_states':len(rails),
         'twin':tw,'completed_by_slack':completed,'internal_time_bound':INTERNAL,'stopped':stop,
         'rows':rows,'censored':[r for r in rows if not r['extinct']],
         'scope':'exact completed rows only; censored means finite cap, never an infinite-path certificate'}
 out=HERE.parent/'output';out.mkdir(exist_ok=True)
 (out/'results.json').write_text(json.dumps(result,indent=2)+'\n')
 ds=sorted(r['depth'] for r in rows if r['extinct'])
 summ={'completed':len(rows),'completed_by_slack':completed,'censored':len(result['censored']),'twin':tw,
       'ext_depth_min':ds[0] if ds else None,'ext_depth_median':ds[len(ds)//2] if ds else None,'ext_depth_max':ds[-1] if ds else None}
 print('RESULT',json.dumps(summ),flush=True)
if __name__=='__main__':main()
