#!/usr/bin/env python3
"""Deterministic adversarial horizon sample for the F1 three-frame normal form."""
import argparse,itertools,json,math,random,signal,time
from collections import Counter
from pathlib import Path
import probe

def run_level(j,npairs,seed,deadline):
 p,q=probe.CONV[j];pp,qp=probe.CONV[j-1];w=probe.WORDS[j];E=[0]
 for e in w:E.append(E[-1]+e)
 D=(1<<p)-3**q;U=(1<<pp)-3**qp
 pairs=set();grid=sorted(set(max(1,min(q-3,int(x*(q-3)))) for x in (0,.001,.01,.05,.1,.25,.5,.75,.9,.95,.99,.999,1)))
 for r in grid:
  for t in grid:
   if t not in (r-1,r,r+1,r+2) and 1<=t<q:pairs.add((r,t))
 rng=random.Random(seed+j)
 while len(pairs)<npairs:
  r=rng.randrange(1,q-2);t=rng.randrange(1,q)
  if t not in (r-1,r,r+1,r+2):pairs.add((r,t))
 stats=Counter();patterns=Counter();fails=[]
 for ix,(r,t) in enumerate(sorted(pairs)):
  for signs in itertools.product((1,-1),repeat=3):
   seams=(r,r+1,t)
   if not probe.valid(w,seams,signs):continue
   stats['valid']+=1;d0,d1,dt=signs;a=2 if d0>0 else -1;b=2 if d1>0 else -1;c=3*a+(1<<w[r])*b;cs,v2,v3=probe.strip(c);pair=(cs,E[r]-1+v2,q-r-2+v3);single=probe.term_single(E,q,t,dt);terms=(pair,single)
   vals=[abs(probe.value(x)) for x in terms];dom=max(vals)>=2*min(vals);stats['dominant']+=dom
   cert=probe.normalized_certificate(p,q,pp,qp,D,U,list(terms))
   if cert:
    stats['closed']+=1;patterns[(('L' if t<r else 'R'),tuple(cert[1]),dom)]+=1
   elif len(fails)<100:fails.append({'r':r,'t':t,'signs':signs,'pair':pair,'single':single,'dominant':dom})
  if ix%128==0 and time.monotonic()>deadline:raise TimeoutError(f'j{j} pair={ix}')
 return {'j':j,'p':p,'q':q,'qprev':qp,'pairs':len(pairs),'valid':stats['valid'],'closed':stats['closed'],'dominant':stats['dominant'],'failures':stats['valid']-stats['closed'],'shift_patterns':[{'side':k[0],'shifts':list(k[1]),'dominant':k[2],'count':v} for k,v in patterns.most_common()],'failure_examples':fails}

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);ap.add_argument('--pairs',type=int,default=500);ap.add_argument('--timeout-seconds',type=int,default=240);ap.add_argument('--levels',default='9,10,11,12,13');a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True);signal.signal(signal.SIGALRM,lambda *_:(_ for _ in()).throw(TimeoutError('alarm')));signal.alarm(a.timeout_seconds);deadline=time.monotonic()+a.timeout_seconds
 rows=[]
 for j in [int(x) for x in a.levels.split(',')]:
  r=run_level(j,a.pairs,271828,deadline);rows.append(r);(a.out/f'j{j}.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({k:r[k] for k in ('j','q','pairs','valid','closed','dominant','failures')}),flush=True)
 result={'arithmetic':'Python arbitrary-precision integers','sampling':'fixed quantile grid plus Random(271828+j), exact certificates','rows':rows};(a.out/'result.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
