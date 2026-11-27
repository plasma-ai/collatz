"""First test of maximal common-parity run coordinates at the actual EOE chart."""
import json,sys
from pathlib import Path
from core import need,val,T
from runtime import step
from runtime import OUT
expected={'00':(3,23),'01':(3,56),'10':(4,188),'11':(2,58)}
for w,goal in expected.items():
    st=(3,92)
    for p in w:st=step(st,int(p))
    need(st==goal,'complete two-letter successor cover')
checks=0
for e in range(1,7):
    for c in range(2,160,2):
        for p in (0,1):
            delta=c if p==0 else c-(3**e-1)
            if delta==0:continue
            v=val(abs(delta),2);st=(e,c)
            for r in range(v):
                st=step(st,p)
                want=c//2**(r+1) if p==0 else 3**e-1+3**(r+1)*delta//2**(r+1)
                need(st==(e,want),'common-run closed form before opposite parity')
            need(st[1]%2==1,'first constant parity split')
            checks+=1
row=next(r for r in json.loads((OUT/'exit_panel.json').read_text()) if r['exit']=='010')
st=(3,92);trace=[]
for t,p in enumerate(row['bits'][131:163],start=131):
    old=st;st=step(st,int(p));trace.append(dict(relative_clock=t,bit=p,before=old,after=st))
out=dict(two_letter_cover=expected,common_run_checks=checks,actual_trace=trace)
(OUT/'induced_first_test.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(two_letter_cover=expected,common_run_checks=checks,actual_trace_steps=len(trace)),indent=2))
