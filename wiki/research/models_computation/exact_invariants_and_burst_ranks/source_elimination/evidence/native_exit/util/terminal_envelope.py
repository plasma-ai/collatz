"""First-hit envelope for a covered companion, with an actual native failure."""
from pathlib import Path
import json,sys
from core import need,T
from runtime import step
from runtime import OUT
R=1820;x=3**11-1;z=3**9-1;st=(-2,-8);rows=[];t=0
while True:
    e,c=st;u,v=3**max(-e,0),3**max(e,0)
    need(u*z==v*x+c,'whole native pair relation')
    J=(R-1)*v-u+c
    need(J==v*(R-1-x)+u*(z-1),'exact first-hit envelope')
    rows.append(dict(t=t,x=x,z=z,state=st,J=J))
    if z==1:break
    p=x&1;need(z&1==p^(c&1),'companion bit from whole relation')
    st=step(st,p);x,z=T(x),T(z);t+=1
    need(t<1000,'finite reference companion')
need(t==32 and x==47942 and rows[0]['J']>0 and rows[-1]['J']<0,
     'positive initial envelope does not persist to companion 1')
bad=next(r for r in rows if r['J']<=0)
out=dict(R=R,companion_rank=512,source_initial_head_clock=14,
         first_failure=bad,initial=rows[0],terminal=rows[-1],rows=rows)
(OUT/'terminal_envelope.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='rows'},indent=2))
