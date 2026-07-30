#!/usr/bin/env python3
import itertools,json,signal,time
from pathlib import Path
import probe
inp=Path('.fractal/main.collatz.g0.scout/tmp/experiment/P2_area3_nonadjacent/horizon_j12/j12.json')
out=Path('.fractal/main.collatz.g0.scout/tmp/experiment/P2_area3_nonadjacent/horizon_j12/extended_shifts.json')
r=json.load(inp.open());j=12;p,q=probe.CONV[j];pp,qp=probe.CONV[j-1];D=(1<<p)-3**q;U=(1<<pp)-3**qp;A=p+pp-2;eps=(-1)**j
signal.signal(signal.SIGALRM,lambda *_:(_ for _ in()).throw(TimeoutError('120s')));signal.alarm(120)
rows=[]
for x in r['failure_examples']:
 terms=[tuple(x['pair']),tuple(x['single'])];best=None;closed=[]
 raw=[(eps,A,0)]+[(c*U,v,b) for c,v,b in terms]
 for ks in itertools.product(range(-2,3),repeat=2):
  sh=[raw[0]]+[(co,v+k*p,b-k*q) for (co,v,b),k in zip(raw[1:],ks)]
  m2=min(v for _,v,_ in sh);m3=min(b for _,_,b in sh)
  cp=sum(co*(1<<(v-m2))*3**(b-m3) for co,v,b in sh)
  if 0<abs(cp)<abs(D):closed.append({'ks':ks,'abs_Cp_bits':abs(cp).bit_length()})
 rows.append({'input':x,'closed_shift_minus2_plus2':bool(closed),'first_certificates':closed[:5]})
res={'arithmetic':'exact integers','tested_failures':len(rows),'newly_closed':sum(x['closed_shift_minus2_plus2'] for x in rows),'rows':rows};out.write_text(json.dumps(res,indent=2)+'\n');print(json.dumps({'tested':len(rows),'newly_closed':res['newly_closed']},indent=2))
